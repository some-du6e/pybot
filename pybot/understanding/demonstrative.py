"""Demonstrative pronouns in a follow-up question, replaced with what they point at (task #814).

"What about salt? Should I add that too?" asks about salt, "I've been hearing a lot about
hip-hop lately. Is that a type of rock music?" about hip-hop, and "Why do governments do this?"
after a question on internet censorship about censorship. resolve(raw, history) rewrites the
question with its referent ("should i add salt too ?"), like coref.resolve does for it/they,
and returns "" when nothing should change.

"that" and "this" count as pronouns only where a noun could stand: after a verb, a preposition
or an inverted "is"/"does" ("is that true", "add that too", "for that"), and not before a noun
("that place": a determiner), after a noun ("websites that show deals": relative), as a
conjunction ("so that", "I heard that ..."), or in "does that mean ..." (asking what follows).
"those" and "these" are handled here only when the same message names their referent; coref
handles them after earlier turns.

The referent is, in order: a "what about X" opening of the question itself, the sentence of
the same message just before the question ("What about X?", "I'm interested in X", "I've heard
that P" for "is that true?"), then (for that/this only, and only when the message has no
sentence of its own) what the previous user message asked about, as coref ranks it.

A demonstrative before a noun ("Do these resorts have a kids' club?") is a determiner; the
noun gets the modifiers or the place it had in an earlier user message ("all-inclusive resorts",
"hotels near Times Square"), so the question names the same thing in full.
"""

import re

from . import asks, coref
from .normalize import normalize

WORDS = frozenset(("that", "this", "those", "these"))
_SINGLE = frozenset(("that", "this"))

_BE = frozenset("is are was were be am".split())
_AUX = _BE | frozenset("do does did can could would will should might may must has have had".split())
_WH = frozenset("what why how where when which who".split())
# Words before a pronoun "that": it is an object or an inverted subject there.
_VERB_BEFORE = frozenset("""
    add include use try recycle fix cook eat drink wear treat handle manage change practice watch
    read afford clean store apply wash mix freeze reheat replace repair install book visit combine
    pair substitute explain consider do achieve organize label plant grow train teach encourage
    support measure check test track remove cut avoid prevent stop reduce improve build boost
    find get buy make keep need want recommend suggest learn see know hear call give take put
    prepare plan start choose pick bring order rent share pack ship send carry fit wrap serve
    happen mean say tell
""".split()) | coref._VERBS
_PREP = coref._PREPOSITIONS - frozenset(("than", "versus", "vs", "via", "per", "like"))
# Words after a pronoun "that" or "this": the question goes on without a noun of its own.
_AFTER = frozenset("""
    ? too also really actually still even just first again instead anymore now later yet here
    there myself yourself ourselves themselves at in on with for to from into by without before
    after during around as or every each while safely properly regularly often online anywhere
    take takes cost costs work works help helps affect affects happen happens apply applies
    matter matters count counts make makes cause causes include includes change changes hurt hurts
    seem seems look looks feel feels go goes come comes require requires need needs involve
    involves last lasts usually typically normally ever generally
""".split()) | _AUX
# Adjectives after "is that": "is that true", "is that normal".
_ADJ = frozenset("""
    true normal safe okay ok good bad healthy unhealthy expensive cheap common possible necessary
    enough right wrong real important better worse worth legal available hard easy difficult
    dangerous effective popular related different similar accurate correct likely bad harmful
    allowed appropriate polite rude weird strange unusual typical usual fine better best enough
    healthier safer cheaper easier faster harder something why what how
""".split()) | frozenset(("a", "an", "the"))
_ARTICLES = frozenset("a an the some any".split())

# A statement that says what the next question is about, strongest cue first: "I've been
# hearing a lot about X", "I'm interested in X", "I want to try X", "I also like X".
_CUES = (re.compile(r"\b(?:about|interested in|into|thinking of|heard of|considering)\s+(.+)$"),
         re.compile(r"\b(?:want to try|like to|love to|want to|need to|try to|trying to|planning to|"
                    r"going to|hoping to|like|love|enjoy|tried|trying)\s+(.+)$"))
# A statement that reports a claim: "I've heard that French is harder than Spanish".
_CLAIM = re.compile(r"\b(?:heard|read|noticed|seen|told|learned|believe|say|says|said)\s+"
                    r"(?:that\s+(.+)|((?:\w+\s+){1,4}?(?:is|are|was|were|can|will|has|have|does|do|"
                    r"often|always|usually|never|makes|make|causes|cause|helps|help|sleep|eat|need)\b.*))$")
_TRUE = frozenset("true right correct accurate real myth fact".split())
_WHAT_ABOUT = re.compile(r"^(?:(?:ok|okay|so|and|also|but|oh|hmm|well|then)\s+)*(?:what|how)\s+about\s+(.+?)\s*\??$")
# "What about cheese - is there a healthier option for that too?": the opening names it.
_OPENING = re.compile(r"^(?:what|how) about (.+?) (?=(?:is|are|can|should|do|does|would|will|could|"
                      r"how|what|why|where|which|any)\b)")
_WHAT_IF = re.compile(r"^(?:(?:ok|okay|so|and|also|but|oh|hmm|well|then)\s+)*what\s+if\s+(?:i|we)\s+(.+?)\s*$")
_LEAD_ACK = re.compile(r"^(?:that|this|it)\s+(?:is|sounds|seems|looks)\s+(?:\w+\s+){0,2}?"
                       r"(?:great|good|helpful|interesting|perfect|amazing|cool|useful|awesome|nice|"
                       r"fascinating|wonderful|lovely|fun|easy|delicious|like a good idea|a good idea)\s+"
                       r"(?:but|and|though|although|so)?\s*")
# Where a clause ends inside a sentence, and the parts of a statement to read last-first.
_CLAIM_END = re.compile(r"\s+(?:but|because|since|so|and then|and i|and we|and my|which|who|"
                        r"when|if|while|though|although)\b.*$")
_CLAUSE_END = re.compile(r"\s+(?:but|because|since|so|and then|and i|and we|and my|which|who|that|"
                         r"when|if|while|though|although)\b.*$")
_CLAUSES = re.compile(r"\s+(?:but|and (?=i |we |my |it ))\s*")
_TAIL = re.compile(r"(?:\s+(?:lately|recently|now|too|also|anymore|soon|from now on|these days|"
                   r"at the moment|right now|every day|this year))+$")
# A word that starts a verb phrase or a participle, never a noun phrase.
_NOT_NP = frozenset("""
    been being heard noticed seen read told hearing thinking feeling getting going trying
""".split())
# "this weekend", "that season": a time, not something said earlier.
_TIME = frozenset("""
    weekend weekends week weeks month months year years morning afternoon evening night time
    season summer winter spring fall autumn day days moment semester holiday holidays
""".split())
# "hotels near times square": where an earlier message put the noun.
_PLACE = re.compile(r"\b(\w+) ((?:in|near|at|around) (?:the )?\w+(?: (?!and|or|with|for|to)\w+)?)")


def _pronoun_at(toks):
    """Index of the first demonstrative used as a pronoun in a question's tokens, or -1."""
    for i, w in enumerate(toks):
        if w not in WORDS:
            continue
        prev = toks[i - 1] if i else ""
        nxt = toks[i + 1] if i + 1 < len(toks) else "?"
        if w in _SINGLE:
            if not prev or prev in ("so", "such", "now", "given", "except"):
                continue                        # sentence-initial ack or a conjunction
            if nxt in ("mean", "means"):
                continue                        # "does that mean ...": asks what follows
            if prev in _AUX or prev in _WH:
                if nxt in _AFTER or nxt in _ADJ:
                    return i                    # "is that true", "how long does that take"
                continue                        # "is that place good": a determiner
            if prev == "like":
                continue                        # "options like that": such options
            if prev in _VERB_BEFORE or prev in _PREP:
                if nxt in _AFTER and nxt not in _BE:
                    return i                    # "add that too", "for that ?"
                continue
            continue                            # after a noun: "websites that show deals"
        # these / those
        if nxt == "?" or nxt in _AUX or nxt in _AFTER or nxt in ("two", "three", "ones"):
            if prev not in ("of",) or nxt == "?" or nxt in _AUX:
                return i
    return -1


def _strip(np, verbs=True):
    """A referent without articles, a time tail ("lately") or, unless `verbs`, a leading verb
    ("make a list")."""
    words = [w for w in _TAIL.sub("", np.replace("?", " ").strip()).split() if w not in _ARTICLES]
    while verbs and len(words) > 1 and (words[0] in _VERB_BEFORE or words[0] in _NOT_NP):
        words.pop(0)
    return " ".join(words)


def _about(sentence, plural):
    """What one earlier sentence of the message is about, as (text, kind): kind is "claim" for a
    reported claim, "act" for something the user wants to do, else "thing"; ("", "") if unclear.
    A plain statement with no cue names a situation, which only a plural pronoun replaces with
    one of its noun phrases ("I have Philips Hue lights. Which is better for controlling those?")."""
    s = normalize(sentence).replace("?", " ").strip()
    s = _LEAD_ACK.sub("", s)
    m = _WHAT_ABOUT.match(s + " ?")
    if m:
        return (_strip(m.group(1), verbs=False), "thing")
    m = _WHAT_IF.match(s)
    if m:
        return (_strip(m.group(1), verbs=False), "act")
    m = _CLAIM.search(s)
    if m:
        return (_CLAIM_END.sub("", m.group(1) or m.group(2)).strip(), "claim")
    clauses = _CLAUSES.split(s)[::-1]
    for k, cue in enumerate(_CUES):
        for clause in clauses:
            m = cue.search(clause)
            if not m:
                continue
            act = k == 1 and " to " in m.group(0) + " "
            x = _strip(_CLAUSE_END.sub("", m.group(1)), verbs=not act)
            words = x.split()
            if words and len(words) <= 6 and words[0] not in _NOT_NP \
                    and not set(words) <= coref._VAGUE | coref._FUNCTION:
                return (x, "act" if act else "thing")
    if not plural:
        return ("", "")
    nps = [np for np in coref.phrases(s) if np.split()[0] not in _VERB_BEFORE and coref.plural(np)]
    return (nps[0], "thing") if nps else ("", "")


def _rewrite(toks, i, referent, kind):
    """The question with toks[i] replaced; a claim makes "is that true?" ask about the claim, and
    an act replaces "do that" whole ("easy ways to do that" -> "easy ways to use less water")."""
    rest = toks[i + 1:]
    if _asks_true(toks, i):
        if kind != "claim":
            return ""                           # "Is that right?" after a plain statement
        return " ".join(["is", "it", "true", "that"] + referent.split() + ["?"])
    if kind == "act" and i and toks[i - 1] == "do":
        return " ".join(toks[:i - 1] + referent.split() + rest)
    if kind == "act":
        referent = _strip(referent)
    return " ".join(toks[:i] + referent.split() + rest)


def _asks_true(toks, i):
    """Whether the question is "is that true?" (or right, correct, a myth...)."""
    rest = [w for w in toks[i + 1:] if w not in ("?", "really", "actually", "a")]
    return toks[i] in _SINGLE and i >= 1 and toks[i - 1] in _BE and bool(rest) and rest[0] in _TRUE


def _stem(w):
    if w.endswith("ies") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith(("ches", "shes", "sses", "xes")):
        return w[:-2]
    return w[:-1] if w.endswith("s") and not w.endswith("ss") else w


def _named(toks, history):
    """ "Do these resorts have a kids' club?" after "Any all-inclusive resorts in the Caribbean?":
    a demonstrative before a noun takes what that noun had in an earlier message, its modifiers
    ("do inclusive resorts usually have a kids club ?") or else its place ("hotels near times
    square"); "" when no earlier message has more to say about the noun."""
    for i, w in enumerate(toks[:-1]):
        if w not in WORDS:
            continue
        noun = toks[i + 1]
        if (len(noun) < 3 or not noun.isalpha() or noun in _AFTER or noun in _ADJ
                or noun in coref._FUNCTION or noun in coref._VAGUE or noun in _TIME):
            continue
        head = _stem(noun)
        for prev in reversed([u for u, _ in history if u][-2:]):
            text = normalize(prev).replace("?", " ")
            for np in coref.phrases(text):
                words = np.split()
                if len(words) > 1 and _stem(words[-1]) == head:
                    return " ".join(toks[:i] + words[:-1] + toks[i + 1:])
            for m in _PLACE.finditer(text):
                place = [x for x in m.group(2).split() if x != "the"]
                if _stem(m.group(1)) == head and place[-1] not in coref._FUNCTION:
                    return " ".join(toks[:i] + [noun] + place + toks[i + 2:])
        return ""
    return ""


def resolve(raw, history):
    """The follow-up question with its demonstrative replaced, or "" (see the module docstring)."""
    if not history or not raw:
        return ""
    sents = asks.split_sentences(raw)
    qi = max((k for k, (s, q) in enumerate(sents) if q), default=-1)
    if qi < 0:
        return ""
    toks = normalize(sents[qi][0]).split()
    i = _pronoun_at(toks)
    if i < 0:
        own = any(not coref._is_ack(s) for s, _q in sents[:qi])
        return "" if own else _named(toks, history)
    w = toks[i]
    referent, kind = "", "thing"
    # "What about cheese - is there a healthier option for that too?"
    m = _OPENING.match(" ".join(toks[:i]))
    if m:
        referent = _strip(m.group(1), verbs=False)
        cut = len(m.group(0).split())
        toks, i = toks[cut:], i - cut
    own = False                                 # the message has a sentence of its own
    if not referent:
        for s, _q in reversed(sents[:qi]):
            if coref._is_ack(s):
                continue
            own = True
            referent, kind = _about(s, w not in _SINGLE)
            break
    if not referent and not own and w in _SINGLE:
        users = [u for u, _ in history if u]
        if users:
            prev = users[-1]
            cands = [c for c in coref._candidates(prev) if c.split()[0] not in _VERB_BEFORE
                     and not all(x in coref._ACK_WORDS for x in c.split())]
            referent = cands[0] if cands else ""
    if not referent or set(referent.split()) <= set(toks):
        return ""
    return _rewrite(toks, i, referent, kind)
