"""Bare "What about X?" follow-ups, rewritten as the previous ask about X (task #813).

After "What does the color blue mean?" comes "What about the color red?"; after "What kind of pet
is good for seniors?" comes "What about dogs? My mom loves dogs."; after "Do you have any tips
for organizing digital files?" comes "What about organizing paper documents?". On its own such a
message names only X, so it gets X's most general answer (home lighting for "What about
lighting?" in a talk about underwater photos) or the fallback.

resolve(raw, history) puts X in the place of what the previous user message asked about, keeps
that message's context sentences and the new message's own statements in front, and returns
the result ("My mom loves dogs. what kind of dogs is good for seniors ?"):

- X replaces the previous ask's subject ("color blue" -> "color red"). A qualifier X ("for
  kids", "in winter") replaces the ask's phrase with the same preposition ("for men" -> "for
  women") or is added to the ask. "Cheaper options" or "something healthier" keep the subject
  and add the new quality ("cheaper eco friendly brands").
- When the previous ask names nothing ("Do you have any tips?" after "I'm organizing my
  closet."), X becomes what the ask is for ("do you have any tips for shoes ?"); any other ask
  that names nothing keeps the new message as asked, after the earlier context sentences.

A second question right after, whose "that" or "this" is X, is answered instead, after the
previous message's context sentences: "What about salt? Should I add that too?" after "I'm
making chicken soup. What herbs do I need?" becomes "I'm making chicken soup. should i add salt
too ?".

It returns "" when nothing should change: a first turn, no "what/how about" ask, a message that
asks something else as well ("What about colors? Are light washes in style?"), a suggestion or
small talk ("How about we meet at noon?", "What about you?"), an X with a pronoun (coref.py
resolves those) and an X that names nothing ("What about now?").

second(raw, history) takes the "asks something else as well" case (task #849): "What about
dryers? Are there any specific types I should consider?" after "I'm looking for a new washing
machine." becomes "I'm looking for a new washing machine. are there any specific types i should
consider for dryers ?", X put in the question (as asked when it names X already, else for its
"ones", closing "then" or place "there", else at the end) behind the earlier context sentences.
Pronouns that coref.py or demonstrative.py resolve are left to them.
"""

import re

from . import asks, coref, demonstrative
from .normalize import normalize

_WHAT_ABOUT = re.compile(r"^(?P<pre>(?:[\w']+ )*?)(?:what|how) about (?P<x>[^?]+?) ?\?*$")
# Words that may come before "what about" in its sentence: "That sounds good, but what about X?"
_LEAD = coref._ACK_WORDS | frozenset("also then hmm oh um well alright".split())
_SELF = frozenset("i me we us you yourself yourselves he him she her it".split())
# An X made only of these names nothing: "what about now?", "how about that one?"
_EMPTY = frozenset("""
    now then today tomorrow tonight later that this one ones other others else instead there
    here more less them those these again too also
""".split()) | coref._DETERMINERS
# Prepositions that make X a qualifier of the earlier ask ("for women", "in the winter").
_QUALIFY = frozenset("""
    for in with without during on at near from inside outside under over around
""".split())
# Heads that say nothing of their own: "cheaper options" qualifies the earlier subject.
_VAGUE_HEADS = frozenset("""
    option options one ones alternative alternatives choice choices idea ideas version versions
    kind kinds type types pick picks thing things
""".split())
_SOMETHING = frozenset(("something", "anything", "somewhere", "anywhere"))
_DEGREE = frozenset("a bit little lot slightly more much even somewhat".split())
_ARTICLES = frozenset(("a", "an", "the", "some", "any"))
# An ask that names nothing but the advice it wants: "do you have any tips ?"
_BARE_ADVICE = frozenset("""
    do you have any some tips tip suggestions suggestion ideas idea advice recommendations
    recommendation can could would give me share offer what are there good other more ?
""".split())
_ADVICE_NOUNS = frozenset("tips tip suggestions suggestion ideas idea advice recommendations recommendation".split())
# Asks whose subject is a predicate ("often dream about being chased"): X replaces its object.
_PREDICATE = frozenset(("yesno", "quantity", "when", "why", "fact"))
# Nouns that relate the subject to something else: "swaps" + "for sugar", "alternatives to X".
_RELATION = frozenset("""
    swap swaps alternative alternatives substitute substitutes replacement replacements option
    options use uses way ways tip tips idea ideas benefit benefits risk risks rule rules
""".split())
_NOT_THINGS = frozenset("true false correct real possible likely normal okay ok".split())
_CLAUSE_START = frozenset("that which who to for i we you so".split())
# A second ask inside the what-about sentence: "What about shoes - how many should I bring?"
_INLINE_ASK = re.compile(r" (?:how|what|which|why|who)\b| (?:is|are|can|could|should|do|does|will|would)"
                         r" (?:i|you|we|there|it|they|that|this|these|those|people|kids|my)\b")
_AUX = frozenset("is was are were does did do can could will would should has have".split())
_WH = frozenset("how what why when where which who".split())
_AFTER_THAT = frozenset("? too also as well again first then more".split())
DEPTH = 3   # earlier what-about turns resolved in a chain ("And what about cufflinks?")


def _opening(raw):
    """(X, sentences, k) when sentence k of the message is a bare "what/how about X" with only
    acknowledgements before it, else None."""
    sents = asks.split_sentences(raw)
    for k, (sent, _) in enumerate(sents):
        m = _WHAT_ABOUT.match(normalize(sent))
        if m:
            break
    else:
        return None
    if not all(coref._is_ack(s) for s, _ in sents[:k]):
        return None
    if any(w not in _LEAD for w in m.group("pre").split()):
        return None
    x = m.group("x").split()
    if not x or len(x) > 12 or x[0] in _SELF or any(w in coref.PRONOUNS for w in x):
        return None
    if all(w in _EMPTY for w in x) or _INLINE_ASK.search(" " + " ".join(x[1:])):
        return None
    return x, sents, k


def _split(raw):
    """(X, statements, follow) for a message whose ask is a bare "what/how about X", else None."""
    found = _opening(raw)
    if not found:
        return None
    x, sents, k = found
    if any(q for _, q in sents[k + 1:]):
        # "What about salt? Should I add that too?": one question right after, whose "that"
        # is X.
        if len(sents) != k + 2:
            return None
        follow = normalize(sents[k + 1][0]).split()
        i = _that_at(follow)
        if i < 0 or coref._pronoun_at(follow) >= 0:
            return None
        return x, [], follow[:i] + x + follow[i + 1:]
    return x, [s for s, _ in sents[k + 1:]], None


def _that_at(toks):
    """Index of a "that" or "this" standing for a thing in a question ("Is that related to
    genetics?", "How does that relate to forces?", "Should I add that too?"), or -1: not a
    determiner ("that recipe") or a relative clause ("herbs that go well")."""
    for i, w in enumerate(toks):
        if w not in ("that", "this"):
            continue
        prev = toks[i - 1] if i else ""
        nxt = toks[i + 1] if i + 1 < len(toks) else "?"
        if prev in _AUX and (i == 1 or toks[i - 2] in _WH):
            return i
        if nxt in _AFTER_THAT and i and prev not in coref._DETERMINERS and prev not in coref.BE:
            return i
    return -1


def _ask_sentence(sents, focus):
    """(index, start) of the ask: the sentence holding the focus and the focus's first token in
    it, else the last question from its start; (-1, 0) when there is no ask."""
    head = focus.replace("?", "").split()
    for k in range(len(sents) - 1, -1, -1):
        toks = normalize(sents[k][0]).split()
        for i in range(len(toks)):
            if head and toks[i:i + len(head)] == head:
                return k, i
    qs = [k for k, (_, q) in enumerate(sents) if q]
    return (qs[-1], 0) if qs else (-1, 0)


def _span(toks, words):
    """(start, end) of `words` in the ask's tokens, determiners in between skipped ("convert
    between the two" holds "convert between two"), or None."""
    for i in range(len(toks)):
        j = i
        for w in words:
            while j < len(toks) and toks[j] != w and toks[j] in coref._DETERMINERS and j > i:
                j += 1
            if j >= len(toks) or toks[j] != w:
                break
            j += 1
        else:
            return i, j
    return None


def _content(words):
    return [w for w in words if w not in coref._FUNCTION and w not in coref._VAGUE
            and w not in coref._PREPOSITIONS and w not in _NOT_THINGS]


def _target(toks, start, qtype, subject, x):
    """(start, end, mode) of the tokens X replaces: the whole subject, the thing before its
    preposition ("pet" of "pet for seniors"), the object after it ("being chased" of "dream
    about being chased"), or after a relation noun ("swaps" + "for X"). None when the ask does
    not name a thing X can stand for."""
    words = subject.split()
    preps = [k for k, w in enumerate(words) if w in coref._PREPOSITIONS and k]
    span = _span(toks[start:], words) if _content(words) else None
    if span is None:
        # "pet for seniors" in "what kind of pet is good for seniors": the head alone.
        head = words[:preps[0]] if preps else []
        span = _span(toks[start:], head) if _content(head) and qtype not in _PREDICATE else None
        if span is None:
            return None
        return span[0] + start, span[1] + start, "whole"
    i, j = span[0] + start, span[1] + start
    verbal = qtype in _PREDICATE or toks[i - 1:i] == ["to"] or words[0] in coref._VERBS
    if verbal:
        tail = words[preps[-1] + 1:] if preps else []
        gerund = x[0].endswith("ing") and len(x[0]) > 4
        if gerund and not (tail and tail[0].endswith("ing")):
            return i, j, "whole"                   # "convert between two" -> "converting ..."
        if not preps:
            # "red rose symbolize" with X "a yellow rose": up to the head noun they share.
            head = _content(x)[-1:]
            if head and head[0] in words[:-1]:
                return i, i + words.index(head[0]) + 1, "whole"
            return (i, j, "whole") if qtype in _PREDICATE and len(_content(words)) <= 2 else None
        sub = _span(toks[i:j], tail) if _content(tail) else None
        return (i + sub[0], i + sub[1], "whole") if sub else None
    if set(_content(x)) & set(words):
        return i, j, "whole"
    if preps:
        head = words[:preps[0]]
        if head[-1] in _RELATION:
            sub = _span(toks[i:j], words[preps[0] + 1:])
            return (i + sub[0], i + sub[1], "whole") if sub else None
        sub = _span(toks[i:j], head) if _content(head) else None
        return (i + sub[0], i + sub[1], "whole") if sub else None
    if words[-1] in _RELATION:
        return i, j, "relation"
    return i, j, "whole"


def _modifier(x):
    """(quality, rest) of "cheaper options" or "something smaller that I can give" (["cheaper"],
    []), (["smaller"], ["that", "i", ...]), or None when X names a thing of its own."""
    if x[0] in _SOMETHING:
        rest = [w for w in x[1:] if w not in _DEGREE]
        k = next((n for n, w in enumerate(rest) if w in _CLAUSE_START), len(rest))
        return (rest[:k], rest[k:]) if k else None
    if len(x) > 1 and x[-1] in _VAGUE_HEADS:
        rest = [w for w in x[:-1] if w not in _ARTICLES and w not in _DEGREE]
        return (rest, []) if rest else None
    return None


def _rewrite_ask(toks, start, qtype, subject, x):
    """The ask's tokens with X in place of what it asked about, or None when it names nothing."""
    if x[0] in _QUALIFY:
        p = x[0]
        for i in range(start, len(toks)):
            nxt = toks[i + 1] if i + 1 < len(toks) else "?"
            if toks[i] == p and nxt != "?" and nxt not in coref._FUNCTION and nxt not in coref._VERBS:
                j = i + 1
                while j < len(toks) and toks[j] != "?" and toks[j] not in coref._PREPOSITIONS:
                    j += 1
                return toks[:i] + x + toks[j:]
        end = len(toks) - 1 if toks and toks[-1] == "?" else len(toks)
        return toks[:end] + x + toks[end:]
    target = _target(toks, start, qtype, subject, x) if subject else None
    if target is None:
        return None
    i, j, mode = target
    mod = _modifier(x)
    if mod is not None:
        new = mod[0] + toks[i:j] + mod[1]
    elif mode == "relation":
        new = toks[i:j] + ["for"] + x
    elif i and toks[i - 1] in ("a", "an", "the") and x[0] in ("a", "an", "the"):
        i, new = i - 1, x                        # "an offside penalty" -> "a handball"
    elif i and toks[i - 1] in coref._DETERMINERS and x[0] in _ARTICLES:
        new = x[1:]
    else:
        new = x
    return toks[:i] + new + toks[j:]


def _previous(history, depth):
    """The latest earlier user message that asks something, with its own "what about" or
    pronoun resolved from the turns before it."""
    for k in range(len(history) - 1, max(-1, len(history) - 4), -1):
        msg = history[k][0]
        if not msg:
            continue
        earlier = history[:k]
        fixed = (resolve(msg, earlier, depth + 1) if depth < DEPTH else "") \
            or coref.resolve(msg, earlier) or msg
        if asks.parse(fixed).asks:
            return fixed
    return ""


def resolve(raw, history, depth=0):
    """The follow-up rewritten as the previous ask about X, or "" (see the module docstring)."""
    if not history or not raw or " about " not in " " + raw.lower() + " ":
        return ""
    found = _split(raw)
    if not found:
        return ""
    x, statements, follow = found
    if follow is not None:
        last = history[-1][0] or ""
        context = [s for s, q in asks.split_sentences(last) if not q]
        return " ".join(context + [" ".join(follow)])
    prev = _previous(history, depth)
    if not prev:
        return ""
    p = asks.parse(prev)
    sents = asks.split_sentences(prev)
    k, at = _ask_sentence(sents, p.focus)
    if k < 0:
        return ""
    toks = normalize(sents[k][0]).split()
    if toks and toks[-1] != "?" and sents[k][1]:
        toks.append("?")
    new = _rewrite_ask(toks, at, p.qtype, p.subject, x)
    keep = k
    if new is None:
        bare = [w for w in toks[at:] if w not in _BARE_ADVICE]
        if not bare and _ADVICE_NOUNS & set(toks[at:]):
            new = toks[:-1] + ["for"] + x + ["?"] if toks[-1:] == ["?"] else toks + ["for"] + x
        else:
            new = ["what", "about"] + x + ["?"]
            keep = -1 if not sents[k][1] else k
    context = [s for i, (s, q) in enumerate(sents) if i != keep and (not q or i == k != keep)]
    return " ".join(context + statements + [" ".join(new)])


def subject(raw):
    """X's normalized words for a "what/how about X" message, or [] (see the module docstring)."""
    found = _split(raw)
    return found[0] if found else []


# A second question of its own after "What about X?" (task #849): "What about dryers? Are there
# any specific types I should consider?" after "I'm looking for a new washing machine.", "What
# about colors? Are light washes still in style?" after jeans styles.
_WHEN = frozenset("when whenever while if once after before during".split())


def _stem(w):
    if w.endswith("s") and not w.endswith("ss"):
        w = w[:-1]
    return w[:5]


def _merge(x, follow):
    """The second question's tokens naming X: as asked when it already names X ("What type of bag
    is good for summer?"), with X for its "ones" ("which vegetables are the healthiest ?"), its
    closing "then" (a when-X) or place "there" ("being used in the construction industry ?"),
    else with X added at the end ("... should i consider for dryers ?"). None when the question
    has no words of its own ("Why?")."""
    q = follow[:-1] if follow[-1:] == ["?"] else list(follow)
    if len(q) < 2:
        return None
    named = set(_stem(w) for w in q)
    content = _content(x)
    if content and all(_stem(w) in named for w in content):
        return q + ["?"]
    bare = x[1:] if x[0] in _ARTICLES and len(x) > 1 else x
    if "ones" in q:
        i = q.index("ones")
        return q[:i] + bare + q[i + 1:] + ["?"]
    if q[-1] == "then" and x[0] in _WHEN:
        return q[:-1] + x + ["?"]
    if q[-1] == "there" and q[-2] not in coref.BE:
        return q[:-1] + (x if x[0] in _QUALIFY else ["in"] + x) + ["?"]
    if x[0] in _QUALIFY or x[0] in _WHEN or q[-1] in _QUALIFY:
        return q + x + ["?"]                     # "... should i look for microwaves ?"
    return q + ["for"] + x + ["?"]


def _context(history):
    """The statements of the latest of the last three user messages that says more than thanks
    ("I'm looking for a new washing machine."), or []."""
    for k in range(len(history) - 1, max(-1, len(history) - 4), -1):
        sents = [s for s, q in asks.split_sentences(history[k][0] or "")
                 if not q and not coref._is_ack(s)]
        if sents:
            return sents
    return []


def second(raw, history):
    """(rewrite, X, question tokens) for "What about X? <a question of its own>": the earlier
    context sentences, then the question naming X ("I'm looking for a new washing machine. are
    there any specific types i should consider for dryers ?"). None on a first turn, without
    exactly one question after the what-about, or when coref or demonstrative resolve a pronoun
    in it ("Are they good for city driving?", "Should I add that too?")."""
    if not history or not raw or " about " not in " " + raw.lower() + " ":
        return None
    found = _opening(raw)
    if not found:
        return None
    x, sents, k = found
    if len(sents) != k + 2 or not sents[k + 1][1]:
        return None
    follow = normalize(sents[k + 1][0]).split()
    if _that_at(follow) >= 0 or coref._pronoun_at(follow) >= 0:
        return None
    if coref.resolve(raw, history) or demonstrative.resolve(raw, history):
        return None
    ask = _merge(x, follow)
    if ask is None:
        return None
    return " ".join(_context(history) + [" ".join(ask)]), x, follow
