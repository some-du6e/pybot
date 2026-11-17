"""One position in an ordered sequence: "What is the first stage of a frog's life cycle?", "What's
the last stage of a star's life?", "What comes after the pupa?", "What stage comes before the
adult butterfly?", "How many stages does a grasshopper have?", "What does a tadpole turn into?",
"What is the first stage of the water cycle?", "What is the second stage of grief?".

Sequences live in pybot/knowledge/stages/ (format in its __init__.py). The reply names the stage
asked first, then says one thing about it. A whole-cycle ask ("What are the stages of a frog's life
cycle?") scores low, so the glossary and list answers keep it; an unknown sequence, a duration or
reason ask ("How long is the pupa stage?") or a stage without a position ("What happens during the
pupa stage?") returns nothing.

A sequence needs a cue: "stage", "phase" or "cycle" for most rows, "life cycle" or "life stages"
for rows whose names have everyday senses (chicken, bee, plant, fish: `strict`). A row found by one
of its own stage words ("tadpole", "evaporation") also answers "What comes after X?" without one.
"""

import re

from ..core import registry
from ..core.types import Candidate
from ..understanding.normalize import normalize

SCORE = 0.88
LIST_SCORE = 0.5
GENERIC_SCORE = 0.7

_NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight"}
_ORD_WORD = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh"}
_ORDS = {"first": 1, "1st": 1, "initial": 1, "earliest": 1, "beginning": 1, "second": 2, "2nd": 2, "third": 3,
         "3rd": 3, "fourth": 4, "4th": 4, "fifth": 5, "5th": 5, "sixth": 6, "6th": 6, "seventh": 7, "7th": 7,
         "last": -1, "final": -1}
_ORD_ALT = "|".join(sorted(_ORDS, key=len, reverse=True))
_UNIT = r"(?:stages?|phases?|steps?|parts?)"

# "the first stage", "the last life stage", "the second step"
_POS = re.compile(r"\b(" + _ORD_ALT + r") (?:\w+ )?" + _UNIT + r"\b")
# "what happens first", "which stage comes last", "what comes first"
_POS_VERB = re.compile(r"\b(?:what|which)(?: [\w']+){0,6} (?:happens|comes|is|occurs|goes) (first|last)\b")
# "how does a frog's life begin", "what does a butterfly start as", "the start of a frog's life"
_BEGIN = re.compile(r"\b(?:how|where) (?:does|do) .{0,40}\b(?:begin|start)\b|\bwhat (?:does|do) .{0,40}\b"
                    r"(?:begin|start)(?: its| their)?(?: life)? as\b|\b(?:the )?(?:start|beginning) of (?:a |an |the )?"
                    r"\w+(?:'s)? (?:life|life cycle)\b")
_END = re.compile(r"\bhow (?:does|do) .{0,40}\bend\b|\b(?:the )?end of (?:a |an |the )?\w+(?:'s)? (?:life|life cycle)\b")
_COUNT = re.compile(r"\bhow many (?:\w+ ){0,2}(?:stages|phases|steps|parts)\b"
                    r"|\bnumber of (?:\w+ )?(?:stages|phases|steps)\b")
_LIST = re.compile(r"\b(?:what|which) are (?:the |its |their )?(?:\w+ ){0,3}(?:stages|phases|steps)\b"
                   r"|\b(?:name|list|explain|describe|tell me|walk me through|break down)\b.{0,40}"
                   r"\b(?:stages|phases|steps|life ?cycles?)\b"
                   r"|\b(?:what is|what's) (?:the |a |an )?(?:\w+(?:'s)? ){0,3}life ?cycle\b"
                   r"|\b(?:tell me about|explain|describe) (?:it|that|this|them)\b")
_AFTER = re.compile(r"\b(?:after|follows|following)\b")
_NEXT = re.compile(r"\bnext\b")
_BEFORE = re.compile(r"\b(?:before|precedes)\b")
# "what comes after X", "what happens before X": a sequence ask even without "stage"
_SEQ_Q = re.compile(r"\b(?:what|which)(?: \w+){0,2} (?:comes?|happens?|is|follows?|goes) "
                    r"(?:next |right |just |directly )?(?:after|before)\b")
_BECOME = re.compile(r"\b(?:turns? into|turn in to|becomes?|grows? into|grows? up to be|changes? into|"
                     r"develops? into|transforms? into|morphs? into)\b")
_HATCH = re.compile(r"\bhatch(?:es|ed|ing)?\b")
# Not ordinal asks: moon quarters, firsts in a person's life, first aid.
_POS_NOT = re.compile(r"\b(?:first|last) (?:quarter|time|day|aid|date|week|month|year)\b")
# Durations, reasons and yes/no checks: a position can't answer them.
_HARD_SKIP = re.compile(r"^(?:why|how come|how long|how big|how much|how often|how can|when|is it true)\b")
# "What stage is a tadpole?", "At what stage do frogs grow legs?": fine only with an explicit position.
_SOFT_SKIP = re.compile(r"^(?:how do|how does|where|at what|in which|during which|"
                        r"(?:which|what) (?:stage|phase|step) (?:is|are|do|does|has|have|lasts?))\b")

# "What stage is a chrysalis?", "Which stage of life is the sun in?"
_WHICH = re.compile(r"^(?:what|which) (?:stage|phase|step)(?: of (?:its |their |the |a |an )?(?:\w+(?:'s)? )?"
                    r"(?:life cycle|life))? (?:is|are) (?P<x>.+)$")

_STRICT_CUE = re.compile(r"\blife ?cycles?\b|\blife stages?\b|\bstages? of (?:a |an |the )?(?:\w+(?:'s)? )?life\b|"
                         r"\bmetamorphosis\b|\b\w+'s life\b|\b(?:its|their) life\b")
_CUE = re.compile(_STRICT_CUE.pattern + r"|\b(?:stages?|phases?|cycles?)\b")
_STEP = re.compile(r"\bsteps?\b")
# The general first-stage reply needs a school or living-things setting.
_GENERIC_SETTING = re.compile(r"\b(?:animals?|living things?|organisms?|plants?|school|science|biology|class|"
                              r"nature|creatures?)\b")

GENERIC_FIRST = ("For most animals the first stage of the life cycle is the egg, and for plants it's the seed. "
                 "Mammals are the main exception: most are born live, so their first stage is birth.")

_ROWS = None
_NAME_RX = None
_TOKEN = re.compile(r"[^ ?]+")
_BASE_KEYWORDS = frozenset("""stage stages phase phases step steps cycle cycles lifecycle lifecycles metamorphosis
    life into become becomes""".split())


def _rx(phrases):
    alts = sorted({p for p in phrases if p}, key=len, reverse=True)
    return re.compile(r"(?<![\w'])(?:" + "|".join(re.escape(p) for p in alts) + r")(?:'s)?(?![\w'])")


def _load():
    global _ROWS, _NAME_RX
    if _ROWS is not None:
        return
    rows = []
    for mod in registry.data_modules("pybot.knowledge.stages"):
        for row in getattr(mod, "SEQUENCES", ()):
            row = dict(row)
            row["unit"] = row.get("unit", "stage")
            row["names_n"] = tuple(normalize(n) for n in row["names"])
            row["implied_n"] = tuple(normalize(n) for n in row.get("implied", ()))
            row["not_rx"] = _rx([normalize(n) for n in row["not"]]) if row.get("not") else None
            stages = []
            for st in row["stages"]:
                st = dict(st)
                st["aka_n"] = frozenset(normalize(a) for a in st["aka"])
                st["aka_rx"] = _rx(st["aka_n"])
                stages.append(st)
            row["stages"] = stages
            rows.append(row)
    lookup = {}
    for i, row in enumerate(rows):
        for n in row["names_n"]:
            lookup.setdefault(n, (i, False))
        for n in row["implied_n"]:
            lookup.setdefault(n, (i, True))
    _NAME_RX = lookup
    _ROWS = rows


def _cap(s):
    return s[:1].upper() + s[1:]


def _join(names):
    if len(names) < 3:
        return " and ".join(names)
    return ", ".join(names[:-1]) + " and " + names[-1]


def _attached(text, start, end):
    """True when the name is what the life cycle belongs to: "life cycle of (a) X", "X's life"."""
    before = text[max(0, start - 40):start]
    after = text[end:end + 16]
    if re.search(r"\b(?:life ?cycles?|life|stages|phases) of (?:a |an |the )?(?:\w+ )?$", before):
        return True
    return bool(re.match(r"(?:'s)? (?:life|lifecycle)\b", after))


def _find_row(text, focus):
    """(row, implied) for the sequence the message is about, or (None, False). A name attached to
    "life cycle" wins, then one in the ask clause, then the longest."""
    lookup = _NAME_RX
    fstart = text.rfind(focus) if focus else -1
    toks = [(m.start(), m.end(), m.group()) for m in _TOKEN.finditer(text)]
    best = None
    i = 0
    while i < len(toks):
        for n in (3, 2, 1):
            if i + n > len(toks):
                continue
            words = [t[2] for t in toks[i:i + n]]
            if words[-1].endswith("'s"):
                words[-1] = words[-1][:-2]
            hit = lookup.get(" ".join(words))
            if hit is None:
                continue
            idx, implied = hit
            row = _ROWS[idx]
            if row["not_rx"] is not None and row["not_rx"].search(text):
                break
            start, end = toks[i][0], toks[i + n - 1][1]
            in_focus = fstart >= 0 and start >= fstart
            key = (not implied and _attached(text, start, end), in_focus, end - start, -start)
            if best is None or key > best[0]:
                best = (key, row, implied)
            break
        i += 1
    if best is None:
        return None, False
    return best[1], best[2]


def _singular(word, aka):
    """"caterpillars" -> "caterpillar", "larvae" -> "larva", when the stage knows the singular."""
    if word.endswith("'s"):
        word = word[:-2]
    for cut in (2, 1):
        if len(word) > cut + 2 and word[:-cut] in aka and word[-cut:] in ("es", "s", "e"):
            return word[:-cut]
    return word


def _stage_in(row, text, last=False):
    """(index, word) for the first (or last) stage named in text, or None."""
    found = None
    for i, st in enumerate(row["stages"]):
        for m in st["aka_rx"].finditer(text):
            if found is None or (m.start() > found[0] if last else m.start() < found[0]):
                found = (m.start(), i, _singular(m.group(), st["aka_n"]))
            if not last:
                break
    return None if found is None else found[1:]


def _a(word):
    return ("an " if word[:1] in "aeiou" else "a ") + word


def _summary(row):
    if row.get("summary"):
        return row["summary"]
    st = row["stages"]
    head = "%s has %s %ss: %s." % (_cap(row["of"]), _NUM.get(len(st), str(len(st))), row["unit"],
                                   _join([s["name"] for s in st]))
    return head + " " + st[0]["text"]


def _tail(row):
    return (" " + row["tail"]) if row.get("tail") else ""


def _position(row, n):
    st = row["stages"]
    if n == -1 or n == len(st):
        word = "last" if n == -1 else _ORD_WORD[n] + " and last"
        s = st[-1]
    elif 1 <= n < len(st):
        word = _ORD_WORD[n]
        s = st[n - 1]
    else:
        return _summary(row)
    return "The %s %s of %s is %s. %s%s" % (word, row["unit"], row["of"], s["label"], s["text"], _tail(row))


def _next(row, i, word):
    st = row["stages"]
    if i + 1 < len(st):
        nxt = st[i + 1]
        return "After the %s %s comes %s. %s%s" % (word, row["unit"], nxt["label"], nxt["text"], _tail(row))
    if row.get("cycle"):
        return "%s is the last %s of %s, and then the cycle starts again with %s. %s" % (
            _cap(st[-1]["label"]), row["unit"], row["of"], st[0]["label"], st[0]["text"])
    return "%s is the last %s of %s. %s%s" % (_cap(st[-1]["label"]), row["unit"], row["of"], st[-1]["text"],
                                              _tail(row))


def _prev(row, i, word):
    st = row["stages"]
    if i > 0:
        prv = st[i - 1]
        return "The %s before the %s is %s. %s%s" % (row["unit"], word, prv["label"], prv["text"], _tail(row))
    if row.get("cycle"):
        return "%s is the first %s of %s, so the %s before it is %s of the generation before. %s" % (
            _cap(st[0]["label"]), row["unit"], row["of"], row["unit"], st[-1]["label"], st[-1]["text"])
    return "%s is the first %s of %s. %s%s" % (_cap(st[0]["label"]), row["unit"], row["of"], st[0]["text"],
                                               _tail(row))


def _become(row, i, word):
    """"A tadpole turns into an adult frog, but first it becomes a froglet." Names the next stage, and
    the grown form too when that is further on."""
    st = row["stages"]
    verb = row.get("verb", "turns into")
    if i + 1 >= len(st):
        return None
    nxt = st[i + 1]
    adult = row.get("adult")
    if adult is not None and adult > i + 1:
        return "%s %s %s, but first it becomes %s. %s" % (_cap(_a(word)), verb, st[adult]["a"], nxt["a"],
                                                          nxt["text"])
    return "%s %s %s. %s" % (_cap(_a(word)), verb, nxt["a"], nxt["text"])


def _which(row, x):
    """"A chrysalis is the third stage of a butterfly's life cycle." A row's own name ("the sun")
    gets its `now` text when it has one."""
    hit = _stage_in(row, x)
    if hit is not None:
        i, word = hit
        st = row["stages"]
        n = "last" if i == len(st) - 1 else _ORD_WORD[i + 1]
        return (row["id"] + ".which", "%s is the %s %s of %s. %s" % (_cap(_a(word)), n, row["unit"], row["of"],
                                                                     st[i]["text"]), SCORE)
    if row.get("now"):
        return row["id"] + ".now", row["now"], SCORE
    return None


def _ordinal(focus):
    if _POS_NOT.search(focus):
        return None
    m = _POS.search(focus) or _POS_VERB.search(focus)
    if m:
        return _ORDS[m.group(1)]
    if _BEGIN.search(focus):
        return 1
    if _END.search(focus):
        return -1
    return None


def answer(turn):
    """(note, reply, score) for a stage ask, else None."""
    _load()
    text = turn.text
    focus = (turn.focus or text).strip()
    if _HARD_SKIP.match(focus) and not _COUNT.search(focus):
        return None
    explicit = (_COUNT.search(focus) or _BEGIN.search(focus) or _END.search(focus) or _POS_VERB.search(focus)
                or _AFTER.search(focus) or _BEFORE.search(focus) or _WHICH.match(focus))
    if _SOFT_SKIP.match(focus) and not explicit:
        return None
    row, implied = _find_row(text, focus)
    if row is None:
        if (_STRICT_CUE.search(text) and _GENERIC_SETTING.search(text) and _ordinal(focus) == 1):
            return "generic.first", GENERIC_FIRST, GENERIC_SCORE
        return None
    rid = row["id"]
    m = _WHICH.match(focus)
    if m and not (row.get("strict") and not implied and not _STRICT_CUE.search(text)):
        return _which(row, m.group("x"))
    m = _BECOME.search(focus)
    if m and not focus.startswith(("how", "why")):
        hit = _stage_in(row, focus[:m.start()], last=True)
        if hit is not None:
            reply = _become(row, hit[0], hit[1])
            if reply:
                return rid + ".become", reply, SCORE
    cue_ok = bool((_STRICT_CUE if row.get("strict") and not implied else _CUE).search(text)
                  or (row["unit"] == "step" and _STEP.search(text)))
    seq_ok = bool(_SEQ_Q.search(focus)) and (implied or not row.get("strict"))
    if not (cue_ok or seq_ok):
        return None
    m = _AFTER.search(focus)
    if m:
        hit = _stage_in(row, focus[m.end():])
        if hit is None and _HATCH.search(focus[m.end():]):
            hit = (0, row["stages"][0]["name"])
        return (rid + ".next", _next(row, *hit), SCORE) if hit else None
    m = _BEFORE.search(focus)
    if m:
        hit = _stage_in(row, focus[m.end():])
        return (rid + ".prev", _prev(row, *hit), SCORE) if hit else None
    if not cue_ok:
        return None
    m = _NEXT.search(focus)
    if m:
        start = text.rfind(focus)
        hit = _stage_in(row, text[:start] + focus[:m.start()], last=True) if start >= 0 else None
        return (rid + ".next", _next(row, *hit), SCORE) if hit else None
    if _COUNT.search(focus):
        return rid + ".count", _summary(row), SCORE
    n = _ordinal(focus)
    if n is not None:
        return rid + ".pos%d" % n, _position(row, n), SCORE
    if _LIST.search(focus):
        return rid + ".list", _summary(row), LIST_SCORE
    return None


class Stages(object):
    name = "stages"
    priority = 4

    def __init__(self):
        self._keywords = None

    @property
    def keywords(self):
        """The cue words, plus the stage words that name a sequence on their own ("tadpole")."""
        if self._keywords is None:
            _load()
            words = set(_BASE_KEYWORDS)
            for row in _ROWS:
                for n in row["names_n"] + row["implied_n"]:
                    words.add(n.split()[-1])
                    words.add(n.split()[-1] + "'s")
            self._keywords = frozenset(words)
        return self._keywords

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        found = answer(turn)
        if found is None:
            return []
        return [Candidate(found[1], found[2], self.name, found[0])]


MODULE = Stages()
