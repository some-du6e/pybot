"""Asks where to look for more on a subject, mid-conversation: "Where could I read up on the
Vikings?", "Is there a good site with more info on black holes?", "Any websites to help me learn
about sign language?", "How would I go about finding more on them?" (task #709).

Main answered the subject itself, sometimes in the wrong sense (a product that shares the
subject's name), or gave a tip from whatever area one word of the ask pointed to. The user asked
where to look, so the reply names the sources that cover the subject's field: Britannica and
museum sites for history, NASA for space, the Mayo Clinic and the NHS for health, Edutopia and
ASCD for teaching (the rows of pybot/sources/areas.py), with the subject in its first words.

An ask is a sentence that asks where or how to look ("where could I", "how would I find", "can
we get") for information ("more info", "learn more", "read up on"), or one that wants resources,
websites or books to learn more. "I want to learn more about Saturn. How many rings does it
have?" asks about Saturn, and "Any sites for comparing hotel prices?" wants a shop: neither fires.

The field comes from the subject's own words ("the history of jazz" looks at jazz first), then
the rest of the message, then the earlier user messages, latest first. A subject that is only a
pronoun is read through coref ("about them" after a question on the Maya); when its words cannot
be found as the user wrote them, the reply names no subject. A name in no field ("the Silk Road")
gets the general sources (Wikipedia, Britannica, the library); anything else with no field, like
"the warranty" or "the event", gets nothing.
It fires only mid-conversation (ctx.history is not empty), so single replies do not change.
"""

import re

from ..core.types import Candidate
from ..sources.areas import AREAS, GENERAL
from ..understanding import coref
from ..understanding.normalize import normalize

NAME = "learn_more"
SCORE = 0.9      # the ask says exactly what it wants: where to look
EARLIER = 3      # earlier user messages the field may come from, latest first
MAX_WORDS = 7    # a longer "subject" is a clause, not a name

# On a normalized sentence: where or how to look...
_SEEK = re.compile(
    r"\bwhere (?:else )?(?:can|could|should|would|do|might|will) (?:i|we|one|you)\b"
    r"|\bwhere (?:i|we|one) (?:can|could|might|should) (?:\w+ )?(?:find|learn|read|get|look|go|see)\b"
    r"|\bwhere (?:is|are|would be) (?:a |the )?(?:good|best|great|right) (?:place|places|site|sites|spot)\b"
    r"|\bhow (?:can|could|do|would|should|might) (?:i|we|one) (?:go about )?(?:\w+ )?"
    r"(?:find|learn|read|research|look|dig|discover|get|access)(?:ing)?\b"
    r"|\bhow to (?:go about )?(?:find|learn|read|research|look|dig|discover)(?:ing)?\b"
    r"|\b(?:can|could) (?:i|we) (?:\w+ )?(?:find|get|read|look up|research|access)\b"
    r"|\b(?:is|are) there (?:a |an |any )?(?:good |easy )?(?:place|places|way|ways)\b")
# ... for information about something,
_INFO = re.compile(
    r"\bmore (?:information|info|details?|facts|about|on)\b"
    r"|\b(?:information|info|details|facts) (?:about|on|regarding)\b"
    r"|\b(?:find|get) (?:more |some |any |good |further )?(?:information|info)\b"
    r"|\blearn(?:ing)? (?:more|about|a lot about|everything about)\b|\bfind(?:ing)? out (?:more|about)\b"
    r"|\bread (?:up|more|about|further)\b|\bknow more\b|\bdig deeper\b"
    r"|\bresearch (?:it|them|this|that|more|about|on)\b")
# or resources to learn more from.
_RESOURCE = re.compile(
    r"\b(?:resources?|websites?|web sites?|sites|sources|books|documentar(?:y|ies)|podcasts?"
    r"|youtube channels?|reading materials?|articles)\b")
_LEARN = re.compile(
    r"\blearn(?:ing)? (?:more|about|a lot about)\b|\bmore (?:information|info|about|on)\b"
    r"|\b(?:information|info) (?:about|on)\b|\bfind out\b|\bread (?:up|more|about)\b|\bknow more\b"
    r"|\bdig deeper\b|\bunderstand (?:it|them|this|that) better\b")

# On the raw message: what the ask is about.
_ABOUT = re.compile(r"\b(?:about|regarding|concerning)\s+(?P<x>[^?.!;:,]+)", re.I)
_ON = re.compile(r"\b(?:up|information|info|details|resources?|sources?|books?|more|reading|"
                 r"materials?|websites?|sites?|articles?) on\s+(?P<x>[^?.!;:,]+)", re.I)
# Where the subject ends: "subway art online", "volcanoes for my class", "the game that you said".
_CUT = re.compile(r"\s+(?:online|on the (?:internet|web)|for free|some ?day|in my area|near me|nearby"
                  r"|in person|too|as well|or|so|because|if|that|which|since|while|when|before|after"
                  r"|for (?:my|a|an|the|kids|school|class|work)|from (?:home|you)|(?:by )?myself"
                  r"|in (?:more )?(?:depth|detail)|and (?:where|how|what|is|are|do|does|can|could)"
                  r"|(?:on|in) my own|anywhere|somewhere)\b.*$", re.I)
_LEADING = re.compile(r"^(?:more|some|all|any)\s+", re.I)
_PRONOUN = frozenset("""
    it them they this that these those him her he she both everything one
""".split()) | frozenset(("this topic", "that topic", "the topic", "the subject", "this subject",
                          "all this", "all that", "this stuff", "that stuff", "these things",
                          "those things", "it all", "all of this", "all of that", "this one",
                          "that one", "them both", "the idea", "this idea", "that idea"))
_YOURS = {"my": "your", "me": "you", "i": "you", "our": "your", "mine": "yours", "myself": "yourself",
          "us": "you", "we": "you"}
# Words of the ask itself, not of its subject: "Is there an app or website where I can read
# more about it?" names no field.
_ASK_WORDS = frozenset("""
    website websites site sites web online internet app apps resource resources source sources book
    books podcast podcasts documentary documentaries youtube channel channels video videos article
    articles link links reading material materials course courses class classes information info
    detail details fact facts more learn learning find read research tip tips idea ideas
""".split())
_SENTENCE = re.compile(r"(?<=[.!?])\s+")
_NAME = re.compile(r"\b[A-Z][a-z]")   # a capital inside the sentence: a name ("the Silk Road")


def _stem(w):
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith("ss") else w


def _compile(row):
    words, phrases = set(), []
    for part in row["words"].split(","):
        part = normalize(part.strip())
        if " " in part:
            phrases.append(" " + part + " ")
        elif part:
            words.add(_stem(part))
    return row, frozenset(words), tuple(phrases)


_ROWS = [_compile(r) for r in AREAS]


def asks(sentence):
    """Whether a normalized sentence asks where or how to find more about something."""
    if _SEEK.search(sentence) and _INFO.search(sentence):
        return True
    return bool(_RESOURCE.search(sentence) and _LEARN.search(sentence))


def field(text, drop=frozenset()):
    """The first row whose words the normalized text uses, or None."""
    words = [w for w in text.split() if w not in drop]
    if not words:
        return None
    stems = {_stem(w) for w in words}
    padded = " " + " ".join(words) + " "
    for row, singles, phrases in _ROWS:
        if stems & singles or any(p in padded for p in phrases):
            return row
    return None


def _clean(x):
    """The subject as the user wrote it, in the reply's voice, or "" for a pronoun or a clause."""
    x = _CUT.sub("", x.strip())
    x = _LEADING.sub("", x).strip(" '\"")
    if not x or x.lower() in _PRONOUN or len(x.split()) > MAX_WORDS:
        return ""
    return " ".join(_YOURS.get(w.lower(), w) for w in x.split())


def _last(sentence):
    """The last "about X" or "information on X" of a raw sentence, cleaned, or ""."""
    found = sorted([(m.start(), m.group("x")) for m in _ABOUT.finditer(sentence)]
                   + [(m.start(), m.group("x")) for m in _ON.finditer(sentence)])
    return _clean(found[-1][1]) if found else ""


def subject(raw):
    """What the ask is about, as written: from the asking sentence ("I'm worried about his grades.
    Where can I find information on tutoring?" -> tutoring), else from the others, last first."""
    raws = [s for s in _SENTENCE.split(raw.strip()) if s.strip()]
    first = [s for s in raws if asks(normalize(s))]
    for s in first + [s for s in reversed(raws) if s not in first]:
        x = _last(s)
        if x:
            return x
    return ""


def _named(raw, history):
    """The subject of an ask whose own subject is a pronoun, taken through coref, in the casing
    an earlier user message gave it; "" if it cannot be found as written."""
    fixed = coref.resolve(raw, history)
    if not fixed:
        return ""
    m = list(_ABOUT.finditer(fixed))
    x = _clean(m[-1].group("x")) if m else ""
    if not x or x.lower() in _PRONOUN:
        return ""
    pat = re.compile(r"\b" + re.escape(x).replace(r"\ ", r"\s+") + r"\b", re.I)
    for u, _ in reversed(history):
        hit = pat.search(u or "")
        if hit:
            return hit.group(0)
    return ""


def _core(x):
    """The part of a subject that names its field: "the history of jazz" -> "jazz"."""
    n = normalize(x)
    return n.split(" of ", 1)[1] if " of " in n else n


def reply(raw, history):
    """(text, note) for an ask where to find more, or None."""
    sentences = [normalize(s) for s in _SENTENCE.split(raw.strip()) if s.strip()]
    if not any(asks(s) for s in sentences):
        return None
    x = subject(raw)
    if not x and history and re.search(r"\b(?:it|them|they|this|that|these|those)\b", raw, re.I):
        x = _named(raw, history)
    row = None
    if x:
        row = field(_core(x)) or field(normalize(x))
    if row is None:
        row = field(normalize(raw), _ASK_WORDS)
    for u, _ in reversed(history[-EARLIER:]):
        if row is not None:
            break
        row = field(normalize(u or ""), _ASK_WORDS)
    if row is None and _NAME.search(x):
        row = GENERAL
    if row is None:
        return None
    text = row["text"]
    if x and row.get("lead", True):
        text = "For more on " + x + ", " + text[0].lower() + text[1:]
    return text, row["id"]


class LearnMore(object):
    name = NAME
    keywords = frozenset("""
        information info learn resources resource websites website sites site sources source read
        research details facts books documentaries documentary podcasts podcast find
    """.split())
    priority = 0

    def propose(self, turn, ctx):
        if not ctx.history:
            return []
        got = reply(turn.raw, ctx.history)
        if got is None:
            return []
        return [Candidate(got[0], SCORE, NAME, got[1])]


MODULE = LearnMore()
