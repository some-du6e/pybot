"""Answer first: lead a reply with the sentence that answers a single-fact ask.

A primer or topic text often holds the fact asked for, but not first: "What is the first stage
of a frog's life cycle?" gets a metamorphosis overview whose last sentence says the egg comes
first. answer_first(text, turn) splits the text into units (sentences, and clauses after ";"
or ", and" / ", but" / ", while"), scores each against the ask and, when a later unit clearly
wins, returns it first, made to stand alone, plus at most one supporting unit. Otherwise it
returns the text unchanged. Rules and examples: docs/compose.md.
"""

import re

from ..understanding.normalize import normalize

# Function words and words about the asking itself; they never pick a unit.
_STOP = frozenset("""
    a an the and or but so of to in on at by for from with into onto over under about as than
    then that this these those there here it its it's they them their theirs he him his she her
    we us our you your i me my mine is are was were be been being am do does did done doing
    has have had having can could will would shall should may might must what which who whom
    whose where when why how whats hows wheres there's not no yes very really just also too
    some any each every all most many much more less lot lots kind sort way thing things one
    learning learn learned studying study school class lesson homework teacher interested
    curious wondering wonder know tell explain please thanks help question questions trying
    try understand reading read heard hear like love want ? i'm im
""".split())
# Superlatives, ordinals and "main": the one word that names which fact is wanted.
_RANKS = frozenset("""
    first second third fourth fifth last final next main mainly chief primary primarily
    biggest largest greatest smallest tiniest tallest shortest longest highest lowest deepest
    fastest slowest quickest oldest youngest newest earliest latest hottest coldest warmest
    wettest driest sunniest rainiest windiest heaviest lightest brightest darkest strongest
    weakest richest poorest closest nearest farthest furthest loudest busiest rarest most
    least deadliest
""".split())
# Words that name the same rank: "largest" answers "biggest".
_SAME = {"largest": "biggest", "greatest": "biggest", "tiniest": "smallest",
         "highest": "tallest", "quickest": "fastest", "nearest": "closest",
         "furthest": "farthest", "mainly": "main", "chief": "main", "primary": "main",
         "primarily": "main", "final": "last", "warmest": "hottest"}
_MOST_STOP = frozenset(("most", "least", "next"))   # too common to name the fact alone

_NUMBER = re.compile(r"\d|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve"
                     r"|twenty|thirty|forty|fifty|hundred|hundreds|thousand|thousands|million"
                     r"|millions|billion|billions|dozen|half|quarter|percent)\b", re.I)
_YEAR = re.compile(r"\b(?:1\d{3}|20\d{2}|\d{1,4} ?(?:BC|BCE|AD|CE)|AD \d{1,4})\b|\bcentur(?:y|ies)\b"
                   r"|\b\d+(?:,\d{3})* (?:years|million years) ago\b")
_CAUSE = re.compile(r"\b(?:because|since|caused by|cause[sd]?|due to|so that|which is why"
                    r"|that is why|that's why|thanks to|comes from|come from|happens? when)\b", re.I)
_PLACE = re.compile(r"\b(?:in|on|at|along|near|across|around|from|of) (?:the )?[A-Z][a-z]")
_NAME = re.compile(r"(?<!^)(?<![.!?] )\b[A-Z][a-z]+")

_QUANTITY = re.compile(r"\bhow (?:many|much|long|far|old|big|tall|deep|fast|high|heavy|hot|"
                       r"cold|wide|often|large|small|thick|loud|bright)\b|\bwhat (?:percentage|"
                       r"percent|fraction|size|temperature|speed|age|number)\b")
_WHEN = re.compile(r"\bwhen\b|\bwhat (?:year|century|decade|date)\b|\bhow long ago\b")

# A unit that starts like this leans on the sentence before it, so it cannot lead.
_DEPENDENT = re.compile(r"^(?:then|later|together|both|others|ones|such|those|these|this|that|"
                        r"there|here|without (?:one|it|them)|in (?:this|that|these) (?:way|case)|"
                        r"each|either|neither|instead|otherwise|after that|before that|also)\b",
                        re.I)
# Openers to drop when a unit moves to the front.
_OPENER = re.compile(r"^(?:for example|for instance|in fact|also|however|plus|still|"
                     r"in addition|by contrast|meanwhile|and|but|so|while|whereas)\b,? ?", re.I)
_PRONOUN = re.compile(r"^(it|its|they|they're|their)\b ?", re.I)
# The first sentence's subject: what "it" / "they" in a later unit stand for.
_SUBJECT = re.compile(r"^((?:the |an? )?[A-Za-z][\w'-]*(?: [\w'-]+){0,3}?) "
                      r"(?:is|are|was|were|has|have|had|means|refers|happens|happen|grew|began)\b")
_SUBJECT_BAD = re.compile(r"\b(?:it|its|they|their|this|these|those|there|here|you|your|we|our|"
                          r"i|my|when|if|in|on|at|for|with|of|to|by|and|or|from|as|most|many|"
                          r"some|all|each|every)\b", re.I)

# Finite verbs: a clause after ", and" needs one to stand alone.
_FINITE = frozenset("""
    is are was were has have had does do did can could will would may might must should
    fell began became came went won led made built wrote grew ran saw took gave found held
    kept left lost met paid put said sent set stood told thought wore rose flew drew drove
    ate fought sank spread broke chose fled froze hid knew rode rang shook spoke stole swam
    means makes keeps helps holds covers lives grows moves carries brings gives takes uses
    needs lets pulls pushes turns stops starts ends lasts lies sits stands flows forms causes
    protects contains includes produces creates becomes comes goes runs eats drinks sleeps
    shows appears depends happens works travels reaches rises falls stays changes remains
    lays hatches feeds breathes absorbs releases reflects bends heats cools melts freezes
    boils sinks floats spins orbits circles shines glows passes reaches lead build make
""".split())

_SPLIT_SENT = re.compile(r"(?<=[.!?])[\"')\]]?\s+(?=[A-Z0-9\"'(])")
_ABBREV = re.compile(r"(?:\b(?:e\.g|i\.e|etc|vs|mr|mrs|ms|dr|st|mt|jr|sr|prof|approx|no|u\.s|u\.k"
                     r"|a\.m|p\.m)|\b[A-Z])\.$", re.I)
_SPLIT_CLAUSE = re.compile(r"; |, (?=(?:and|but|while|whereas|so) )")

MARGIN = 2.0      # the winner must beat the opening unit by this much
MINIMUM = 3.0     # and score at least this much


def _stem(w):
    w = _SAME.get(w, w)
    if w in _RANKS:
        return w
    if w.endswith("'s"):
        w = w[:-2]
    if len(w) > 4 and w.endswith("ies"):
        w = w[:-3] + "y"
    elif len(w) > 4 and w.endswith("es") and (w[-3] in "sxz" or w[-4:-2] in ("ch", "sh")):
        w = w[:-2]
    elif len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        w = w[:-1]
    if len(w) > 5 and w.endswith("ing"):
        w = w[:-3]
    elif len(w) > 4 and w.endswith("ed"):
        w = w[:-2]
    elif len(w) > 5 and w.endswith("ly"):
        w = w[:-2]
    return w


def _pairs(words):
    """"most people" -> "most_people": "most" and "least" name a fact only with their word."""
    return set(w + "_" + _stem(n) for w, n in zip(words, words[1:])
               if w in _MOST_STOP and n not in _STOP)


def _stems(text):
    words = normalize(text).split()
    return set(_stem(w) for w in words if w not in _STOP) | _pairs(words)


def sentences(text):
    """Split `text` into sentences, keeping abbreviations like "e.g." and "U.S." inside."""
    out, start = [], 0
    for m in _SPLIT_SENT.finditer(text):
        head = text[start:m.start()].rstrip("\"')]")
        if _ABBREV.search(head):
            continue
        out.append(text[start:m.start()].strip())
        start = m.end()
    out.append(text[start:].strip())
    return [s for s in out if s]


def _finite(words):
    return any(w.lower() in _FINITE or (len(w) > 4 and w.lower().endswith("ed")) for w in words)


def clauses(sentence):
    """Split one sentence at ";" and at ", and / but / while / whereas / so" when the part
    after has a finite verb and at least four words; otherwise keep it whole."""
    parts, start = [], 0
    for m in _SPLIT_CLAUSE.finditer(sentence):
        right = sentence[m.end():]
        stop = _SPLIT_CLAUSE.search(right)
        words = (right[:stop.start()] if stop else right).split()
        if m.group() != "; " and (len(words) < 5 or not _finite(words[1:7])):
            continue
        if len(sentence[start:m.start()].split()) < 3:
            continue
        parts.append(sentence[start:m.start()])
        start = m.end()
    parts.append(sentence[start:])
    return [p.strip() for p in parts if p.strip()]


class _Unit(object):
    __slots__ = ("text", "sent", "pos", "stems", "score", "focus")

    def __init__(self, text, sent, pos):
        self.text, self.sent, self.pos = text, sent, pos
        self.stems = _stems(text)
        self.score, self.focus = 0.0, False


class _Ask(object):
    """What the ask wants: its own words, the context's words, and the kind of fact."""

    def __init__(self, turn):
        focus = (turn.focus or turn.text or "").strip()
        words = focus.split()
        pairs = _pairs(words)
        self.focus = set(_stem(w) for w in words if w not in _STOP) | pairs
        rest = set(_stem(w) for w in (turn.text or "").split() if w not in _STOP)
        self.context = rest - self.focus
        self.ranks = set(_stem(w) for w in words if w in _RANKS and w not in _MOST_STOP) | pairs
        self.quantity = bool(_QUANTITY.search(focus))
        self.when = bool(_WHEN.search(focus))
        self.who = bool(re.search(r"\bwho\b", focus))
        self.where = bool(re.search(r"\bwhere\b", focus))
        self.why = bool(re.search(r"\bwhy\b|\bwhat causes\b|\bwhat makes\b|\bhow come\b", focus))
        # "the coldest continent": the noun to put back after "is the coldest" in a unit
        # ("which continent is the coldest" names the noun before the rank)
        self.rank_noun = {}
        which = re.match(r"(?:which|what) ([a-z]+) (?:is|was|are|were) the ([a-z]+)", focus)
        if which and which.group(2) in _RANKS and which.group(1) not in _STOP:
            self.rank_noun[_stem(which.group(2))] = which.group(1)
        for i, w in enumerate(words[:-1]):
            nxt = words[i + 1]
            if (w in _RANKS and w not in _MOST_STOP and nxt not in _STOP and nxt not in _RANKS
                    and nxt.isalpha()):
                self.rank_noun.setdefault(_stem(w), nxt)


def _score(unit, ask, shared):
    s, hit = 0.0, False
    for st in unit.stems:
        if st in shared:
            continue
        if st in ask.focus:
            s += 2.0
            hit = True
            if st in ask.ranks:
                s += 2.0
        elif st in ask.context:
            s += 1.0
    t = unit.text
    if ask.quantity and _NUMBER.search(t):
        s, hit = s + 1.5, True
    if ask.when and _YEAR.search(t):
        s, hit = s + 2.0, True
    if ask.why and _CAUSE.search(t):
        s, hit = s + 1.5, True
    if ask.who and _NAME.search(t):
        s, hit = s + 1.0, True
    if ask.where and _PLACE.search(t):
        s, hit = s + 1.0, True
    unit.score, unit.focus = s, hit


def _subject(first):
    """The noun phrase a first sentence opens with ("Light pollution is ..."), or None."""
    m = _SUBJECT.match(first)
    if not m or _SUBJECT_BAD.search(m.group(1)) or "," in m.group(1):
        return None
    return m.group(1)


def _plural(np):
    last = np.split()[-1].lower()
    return last.endswith("s") and not last.endswith(("ss", "us", "is"))


def _stand_alone(text, subject):
    """`text` made to open a reply, or None when it leans on what came before."""
    t = _OPENER.sub("", text.strip()).strip()
    if not t or _DEPENDENT.match(t):
        return None
    m = _PRONOUN.match(t)
    if m:
        if subject is None:
            return None
        p, rest = m.group(1).lower(), t[m.end():]
        plural = _plural(subject)
        if p == "its" and not plural:
            t = subject + ("'" if subject.endswith("s") else "'s") + " " + rest
        elif p == "it" and not plural:
            t = subject + " " + rest
        elif p == "they" and plural:
            t = subject + " " + rest
        elif p == "they're" and plural:
            t = subject + " are " + rest
        else:
            return None
        if subject.split()[0].lower() in ("the", "a", "an") or not subject[:1].isupper():
            t = t[:1].upper() + t[1:]
    t = t[:1].upper() + t[1:]
    if t[-1:] in ",;:":
        t = t[:-1]
    if t[-1:] not in ".!?":
        t += "."
    return t


def _name_rank(text, ask):
    """Put the asked noun back after a bare superlative: "Antarctica is the coldest," ->
    "Antarctica is the coldest continent,"."""
    for rank, noun in ask.rank_noun.items():
        for w in [rank] + [k for k, v in _SAME.items() if v == rank]:
            pat = re.compile(r"\b(the " + w + r")(?=[,.;:)]| and | of | in | on |$)")
            if pat.search(text) and not re.search(r"\b" + w + r" " + noun, text):
                return pat.sub(r"\1 " + noun, text, count=1)
    return text


def answer_first(text, turn, limit=300):
    """`text` reordered so the unit that answers the ask comes first, or `text` unchanged."""
    if not text or turn is None:
        return text
    sents = sentences(text)
    units = [_Unit(c, i, j) for i, s in enumerate(sents) for j, c in enumerate(clauses(s))]
    if len(units) < 2:
        return text
    ask = _Ask(turn)
    if not (ask.focus or ask.quantity or ask.when or ask.why):
        return text
    # Words found in every unit can't tell them apart.
    shared = set.intersection(*(u.stems for u in units))
    for u in units:
        _score(u, ask, shared)
    first = units[0]
    best = max(units, key=lambda u: (u.score, -u.sent, -u.pos))
    if best is first or not best.focus:
        return text
    if best.score < MINIMUM or best.score < first.score + MARGIN:
        return text
    subject = _subject(sents[0])
    lead = _stand_alone(best.text, subject)
    if lead is None:
        return text
    lead = _name_rank(lead, ask)
    # One supporting unit: the best-scoring one from another sentence, else the opening one.
    rest = [u for u in units if u.sent != best.sent and u.score > 0]
    support = max(rest, key=lambda u: (u.score, -u.sent, -u.pos)) if rest else first
    extra = _stand_alone(support.text, subject)
    if extra and len(lead) + 1 + len(extra) <= limit:
        return lead + " " + extra
    return lead
