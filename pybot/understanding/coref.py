"""Pronouns in a follow-up question, replaced with what the conversation is about (task #707).

resolve(raw, history) rewrites "Is it free?" after "What's a good budgeting app?" into
"is budgeting app free ?" so the modules can answer the follow-up as if it named its subject.
It returns "" when nothing should change: a first turn, no question, a question that names its
own subject before the pronoun ("My dog barks, how do I stop it?"), or a dummy "it" ("is it
going to rain", "it depends", "is it safe to swim after eating").

The referent is a noun phrase of the previous user message (itself resolved first, so "it" can
chain across turns), taken from what that message asked about before its context sentences,
agreeing in number with the pronoun; the first message is the fallback.
"""

import re

from . import asks
from .normalize import normalize

SINGULAR = frozenset(("it", "its"))
PLURAL = frozenset(("they", "them", "their", "these", "those"))
PRONOUNS = SINGULAR | PLURAL

# Sentences that only acknowledge the last reply: "That sounds great.", "Okay, thanks!"
_ACK_WORDS = frozenset("""
    a ah alright all amazing and appreciate awesome but cool definitely delicious doable easy
    enough exactly excellent fair fantastic fascinating fine for fun gotcha good great handy
    helpful helps hmm i idea in info information interesting is it just know like lot lots love
    makes me mind much neat nice noted now oh ok okay perfect plan pretty quite really reasonable
    right see sense simple so sounds super sure that the thank thanks this tip tips to too true
    understand useful very well what wonderful wow yeah yes yep you will try keep do look into
    check out give shot remember consider probably maybe think guess got those these them glad
    sweet brilliant
""".split())

BE = frozenset(("is", "are", "was", "were", "be", "am", "been"))
_MODALS = frozenset("can could should would will might must may shall do does did".split())
_DETERMINERS = frozenset("""
    a an the this that these those my your our his her their its some any each every all both
    no another other such which what whose
""".split())
_PREPOSITIONS = frozenset("""
    about above across after against along among around as at before behind below beneath
    beside besides between beyond by despite down during except for from in inside into like
    near of off on onto out outside over per since than through throughout till to toward
    towards under until up upon versus via vs with within without
""".split())
_FUNCTION = frozenset("""
    and or but nor so yet if then because while whether also just even only still really very
    too quite pretty much many more most less least lot lots few several not no yes please
    i me my mine we us our you your he him his she her it its they them their there here who
    whom how why when where what which whose that this these those am is are was were be been
    being do does did done have has had can could should would will might must may shall
    some any each every all both either neither one ones another other others own same such
    long often far big soon ago exactly actually usually generally
""".split())
# Verbs common in asks; a run of content words stops at them.
_VERBS = frozenset("""
    ask asked buy bought call come comes find get gets give go goes going got help helps hear
    keep keeps know learn let like look looking love make makes need needs put say see seem
    seems start take takes tell think try trying use used want wants wonder wondering work
    works feel feeling plan planning thinking getting doing making having taking using
    keeping finding wanting needing coming spreading struggling hoping happen happens mean
    means recommend suggest stay stop choose pick improve avoid prevent prepare ate eat eaten
    had made took went saw felt found said told thought knew gave ran wrote heard seen done
    gone known taken given happening
""".split())
# Vague or evaluative words that never name the thing itself.
_VAGUE = frozenset("""
    good best better great nice popular common main top favorite favourite fun cool interesting
    important different similar same certain specific general basic right perfect ideal proper
    effective useful helpful easy easiest simple quick way ways thing things tip tips idea ideas
    option options kind kinds type types sort sorts bit stuff example examples recommendation
    recommendations suggestion suggestions advice information info difference differences
    benefit benefits reason reasons step steps something anything everything nothing someone
    anyone everyone question questions problem problems issue issues trouble sense today
    tomorrow tonight now moment while part list new old usual typical normal possible okay ok
    safe worth necessary
""".split())
_ED_NOUNS = frozenset("speed breed feed need greed hundred bed shed sled seed weed tweed".split())
_LY_NOUNS = frozenset("family italy july belly jelly rally ally reply supply assembly butterfly lily".split())
_SUBJECTS = frozenset(("i", "we", "you", "they", "he", "she", "it"))
_ING_NOUNS = frozenset("""
    building ceiling clothing evening morning painting wedding spring string ring king wing
    sibling pudding dumpling icing frosting filling seasoning dressing topping lighting
    heating flooring plumbing parking
""".split())
_SINGULAR_S = frozenset("""
    news physics mathematics economics politics gymnastics athletics aerobics pilates christmas
    tennis chess diabetes measles rabies lens gas atlas canvas bus series species
""".split())
_IRREGULAR_PLURAL = frozenset("children people men women feet teeth mice geese police cattle".split())
_PEOPLE = frozenset("""
    friend friends kid kids child children parent parents family partner boss coworker coworkers
    colleague colleagues team students student teacher teachers guest guests sibling siblings
    son sons daughter daughters wife husband mom dad mum mother father brother sister brothers
    sisters grandparents neighbor neighbors neighbour neighbours roommate roommates players
    athletes people employees staff customers clients
""".split())

# Dummy "it": weather and time, set phrases, and extraposition ("is it safe to swim after eating").
_WEATHER = frozenset("""
    rain raining rainy snow snowing snowy sunny cloudy windy cold hot warm chilly humid freezing
    stormy foggy dark late early
""".split())
_WEATHER_GAP = frozenset("""
    is be going to get gets getting supposed likely usually often very really too so still
    always ever typically normally generally
""".split())
_CLAUSE = frozenset(("if", "whether", "that", "when"))
_PARTICLES = frozenset(("up", "out", "in", "on", "off", "down", "away", "with", "for", "at",
                        "over", "around", "back", "by", "about", "through", "again", "?"))


def plural(np):
    last = np.split()[-1]
    if " and " in np or last in _IRREGULAR_PLURAL:
        return True
    if last in _SINGULAR_S:
        return False
    return len(last) > 3 and last.endswith("s") and not last.endswith(("ss", "us", "is", "'s"))


def agrees(np, pronoun):
    return plural(np) == (pronoun in PLURAL)


def phrases(text):
    """Noun phrases of normalized text, in order: runs of content words between function words,
    prepositions, verbs and vague words ("tips for roasting vegetables" -> ["roasting vegetables"])."""
    words = text.replace("?", " ").split()
    out, run = [], []
    prev = before = ""
    for w in words:
        # A word after "to", a subject pronoun or "I can" is a verb ("do dogs" in a question is
        # not); "-ed" after a noun is a participle ("names repeated"), before one an adjective.
        verb = (w in _VERBS or prev == "to" or prev in _SUBJECTS
                or (prev in _MODALS and before in _SUBJECTS)
                or (w.endswith("ing") and w not in _ING_NOUNS and prev in BE)
                or (w.endswith("ed") and len(w) > 4 and w not in _ED_NOUNS and run))
        if w.endswith("ly") and len(w) > 4 and w not in _LY_NOUNS:
            if run:                                           # adverbs: "i accidentally ate"
                out.append(" ".join(run))
            run = []
            continue
        if verb or w in _FUNCTION or w in _PREPOSITIONS or w in _DETERMINERS or w in _VAGUE \
                or not w.isalpha() and "'" not in w:
            if run:
                out.append(" ".join(run))
            run = []
        else:
            run.append(w)
        before, prev = prev, w
    if run:
        out.append(" ".join(run))
    out = [p for p in out if len(p) > 2]
    # "cotton and linen": the pair first, so "they" can mean both.
    pairs = [m.group(0) for m in re.finditer(r"\b(\w+) (?:and|or) (\w+)\b", " ".join(words))
             if m.group(1) in out and m.group(2) in out]
    return pairs + out


def _is_ack(sentence):
    words = normalize(sentence).replace("?", " ").split()
    return bool(words) and len(words) <= 10 and all(w in _ACK_WORDS for w in words)


def _dummy_it(toks, i):
    """Whether toks[i] == "it" is a dummy subject, not a reference to something."""
    nxt = toks[i + 1:i + 7]
    if toks[i - 1:i] == ["worth"] or nxt[:1] == ["depends"] or nxt[:1] == ["seems"]:
        return True
    if i >= 2 and toks[i - 2:i] == ["time", "is"]:          # what time is it
        return True
    k = 0
    while k < len(nxt) and nxt[k] in _WEATHER_GAP:
        k += 1
    if k < len(nxt) and nxt[k] in _WEATHER:                  # "will it be sunny", "is it going to rain"
        return True
    if nxt[:2] == ["is", "like"] or nxt[:1] == ["like"] and toks[i - 1:i] in (["is"], ["was"]):
        return True                                           # what is it like to ...
    # Extraposition: "is it ADJ to VERB OBJECT", "does it take long to VERB OBJECT", "if" clauses.
    for k, w in enumerate(nxt):
        if w in _CLAUSE:
            return True
        if w == "to" and k + 1 < len(nxt):
            after = toks[i + 1 + k + 1:]
            if not after or after[0] in _DETERMINERS or after[0] in PRONOUNS or after[0] == "?":
                return False
            rest = [t for t in after[1:] if t not in _PARTICLES]
            return bool(rest)
        if w == "for":                                        # "is it possible for a kid to ..."
            continue
        if w in _PREPOSITIONS or w == "?":
            return False
    return False


def _pronoun_at(toks):
    """Index of the first referring pronoun in a question's tokens, or -1."""
    for i, w in enumerate(toks):
        if w not in PRONOUNS:
            continue
        if w == "it" and _dummy_it(toks, i):
            continue
        if w in ("these", "those"):
            nxt = toks[i + 1] if i + 1 < len(toks) else "?"
            if not (nxt == "?" or nxt in BE or nxt in _MODALS or nxt in _VERBS
                    or nxt in _PREPOSITIONS or nxt in ("also", "really", "free", "safe", "good",
                                                       "expensive", "cheap", "available", "worth")):
                continue                                      # "those stores": a determiner
        if w == "their" and i + 1 < len(toks) and toks[i + 1] in ("own",):
            continue
        return i
    return -1


def _candidates(message):
    """Noun phrases of an earlier user message, best first: those in what it asked about, then
    in its other asks, its other question sentences, its context topic, and the rest."""
    p = asks.parse(message)
    subject = set(p.subject.split())
    asked = {w for _, s in p.asks for w in s.split()}
    topic = set(p.topic.split())
    ranked = []
    for sent, is_q in asks.split_sentences(message):
        for np in phrases(normalize(sent)):
            words = set(np.split())
            rank = 0 if words & subject else 1 if words & asked else 2 if is_q else 3 if words & topic else 4
            ranked.append((rank, len(ranked), np))
    seen, out = set(), []
    for _, _, np in sorted(ranked):
        if np not in seen:
            seen.add(np)
            out.append(np)
    return out


def _pick(cands, pronoun, have):
    """The first candidate agreeing with the pronoun ("they" prefers people); "" when none
    agrees, None when the question already names it ("Which of those suits action movies?")."""
    agreeing = [c for c in cands if agrees(c, pronoun)]
    if not agreeing and pronoun in PLURAL:                    # "Can I buy them online?" after a smartphone
        agreeing = list(cands)
    if pronoun in PLURAL:
        agreeing = [c for c in agreeing if c.split()[-1] in _PEOPLE] or agreeing
    if not agreeing:
        return ""
    return None if set(agreeing[0].split()) <= have else agreeing[0]


def _resolve_one(raw, prev, first):
    sents = asks.split_sentences(raw)
    qi = max((k for k, (s, q) in enumerate(sents) if q), default=-1)
    if qi < 0 or not all(q or _is_ack(s) for s, q in sents[:qi]):
        return ""                                             # "My budget is tight. Is it ...?"
    # An earlier question of the same message is the nearest antecedent ("What about molecules?
    # How are they different from atoms?"); acks name nothing.
    here = " ".join(s for s, q in sents[:qi] if q)
    toks = normalize(sents[qi][0]).split()
    i = _pronoun_at(toks)
    if i < 0:
        return ""
    pronoun = toks[i]
    if any(w in PLURAL for w in toks[i + 1:]) if pronoun in PLURAL else "it" in toks[i + 1:]:
        return ""                                             # "Do they need them?": two referents
    # A phrase of its own before the pronoun is what it refers to ("my cat ... when it ...").
    if any(agrees(np, pronoun) for np in phrases(" ".join(toks[:i]))):
        return ""
    have = set(toks)
    referent = ""
    if here:
        near = [np for np in _candidates(here) if agrees(np, pronoun)]
        referent = _pick(near, pronoun, have) if near else ""
    if referent == "" and prev:
        referent = _pick(_candidates(prev), pronoun, have)
    if referent == "" and first and first != prev:
        referent = _pick(_candidates(first), pronoun, have)
    if not referent:
        return ""
    return " ".join(toks[:i] + referent.split() + toks[i + 1:])


def resolve(raw, history):
    """The follow-up question with its pronoun replaced, or "" (see the module docstring)."""
    if not history or not raw:
        return ""
    users = [u for u, _ in history if u]
    if not users:
        return ""
    first = users[0]
    prev = first
    for u in users[1:]:
        prev = _resolve_one(u, prev, first) or u
    return _resolve_one(raw, prev, first)
