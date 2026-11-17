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
    first second third fourth fifth last final main mainly chief primary primarily
    biggest largest greatest smallest tiniest tallest shortest longest highest lowest deepest
    fastest slowest quickest oldest youngest newest earliest latest hottest coldest warmest
    wettest driest sunniest rainiest windiest heaviest lightest brightest darkest strongest
    weakest richest poorest closest nearest farthest furthest loudest busiest rarest deadliest
""".split())
# Ordinals name a fact only after "the": "the last stage", not "how long did it last".
_ORDINALS = frozenset(("second", "third", "fourth", "fifth", "last", "final"))
# Words that name the same rank: "largest" answers "biggest".
_SAME = {"largest": "biggest", "greatest": "biggest", "tiniest": "smallest",
         "highest": "tallest", "quickest": "fastest", "nearest": "closest",
         "furthest": "farthest", "mainly": "main", "chief": "main", "primary": "main",
         "primarily": "main", "final": "last", "warmest": "hottest"}
# "most" and "least" name a fact only with the word after them: "the most people".
_PAIRED = frozenset(("most", "least"))
_IRREGULAR = {"fell": "fall", "fallen": "fall", "began": "begin", "begun": "begin",
              "won": "win", "built": "build", "grew": "grow", "grown": "grow", "led": "lead",
              "wrote": "write", "written": "write", "became": "become", "came": "come",
              "took": "take", "taken": "take", "made": "make", "found": "find", "ate": "eat",
              "eaten": "eat", "gave": "give", "given": "give", "flew": "fly", "flown": "fly",
              "ran": "run", "saw": "see", "seen": "see", "knew": "know", "known": "know",
              "rose": "rise", "risen": "rise", "sank": "sink", "sunk": "sink", "froze": "freeze",
              "frozen": "freeze", "fought": "fight", "held": "hold", "kept": "keep",
              "lost": "lose", "spoke": "speak", "spoken": "speak", "children": "child",
              "people": "person", "men": "man", "women": "woman", "teeth": "tooth",
              "feet": "foot", "mice": "mouse", "geese": "goose", "leaves": "leaf",
              "wolves": "wolf", "lives": "life", "halves": "half"}

# Number words count in lower case only: "the Hundred Years' War" names no number.
_NUMBER = re.compile(r"\d|\b(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve"
                     r"|twenty|thirty|forty|fifty|hundred|hundreds|thousand|thousands|million"
                     r"|millions|billion|billions|dozen|half|quarter|percent)\b")
_YEAR = re.compile(r"\b(?:1\d{3}|20\d{2}|\d{1,4} ?(?:BC|BCE|AD|CE)|AD \d{1,4})\b|\bcentur(?:y|ies)\b"
                   r"|\b\d+(?:,\d{3})* (?:years|million years) ago\b")
_CAUSE = re.compile(r"\b(?:because|caused by|causes?|due to|so that|which is why|that is why"
                    r"|that's why|thanks to|comes from|come from|happens? when|the reason)\b", re.I)
_PLACE = re.compile(r"\b(?:in|on|at|along|near|across|around|from) (?:the )?[A-Z][a-z]")
_NAME = re.compile(r"(?<!^)\b[A-Z][a-z]+")

_QUANTITY = re.compile(r"\bhow (?:many|much|long|far|old|big|tall|deep|fast|high|heavy|hot|"
                       r"cold|wide|often|large|small|thick|loud|bright)\b|\bwhat (?:percentage|"
                       r"percent|fraction|size|temperature|speed|age|number)\b")
_WHEN = re.compile(r"\bwhen\b|\bwhat (?:year|century|decade|date)\b|\bhow long ago\b")
_WHY = re.compile(r"\bwhy\b|\bwhat (?:causes|caused|makes|made)\b|\bhow come\b")

# A unit that starts like this leans on the sentence before it, so it cannot lead.
_DEPENDENT = re.compile(r"^(?:then|later|together|both|others|ones|such|those|these|this|that|"
                        r"there|here|ours|theirs|without (?:one|it|them)|in (?:this|that|these) "
                        r"(?:way|case)|(?:each|either|neither) (?:of|one|has|have|is|are|was|were)|instead|"
                        r"otherwise|after that|"
                        r"before that|also|too|even so)\b", re.I)
# Openers to drop when a unit moves to the front.
_OPENER = re.compile(r"^(?:for example|for instance|in fact|also|however|plus|still|"
                     r"in addition|by contrast|meanwhile|and|but|so|while|whereas)\b,? ?", re.I)
_PRONOUN = re.compile(r"^(it|its|they|they're|their)\b ?", re.I)
# The first sentence's subject: what "it" / "they" in a later unit stand for.
_SUBJECT = re.compile(r"^((?:the |an? )?[A-Za-z][\w'-]*(?: [\w'-]+){0,3}?) "
                      r"(?:is|are|was|were|has|have|had|means|refers|happens|happen|grew|began)\b")
_SUBJECT_BAD = re.compile(r"\b(?:it|its|they|their|this|these|those|there|here|you|we|"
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
    boils sinks floats spins orbits circles shines glows passes
    carry bring live make keep help hold cover include produce become come go run feed lay
    hatch reach rise stay remain show appear depend happen work travel flow turn last lie
    protect contain create pull push let absorb release reflect bend melt freeze boil sink
    float spin orbit shine pass mean get find play spend cost pay need use give take eat
""".split())

_SPLIT_SENT = re.compile(r"(?<=[.!?])[\"')\]]?\s+(?=[A-Z0-9\"'(])")
_ABBREV = re.compile(r"(?:\b(?:e\.g|i\.e|etc|vs|mr|mrs|ms|dr|st|mt|jr|sr|prof|approx|no|u\.s|u\.k"
                     r"|a\.m|p\.m)|\b[A-Z])\.$", re.I)
_SPLIT_CLAUSE = re.compile(r"; |, (?=(?:and|but) )")

MARGIN = 2.0      # with no kind of fact to go on, the winner must beat the opener by this much
MINIMUM = 2.0     # and score at least this much
SAME_KIND = 4.0   # when the opener gives the same kind of fact, by this much


def _stem(w):
    """A rough stem, so "stages", "lived" and "fell" meet "stage", "live" and "fall"."""
    w = _SAME.get(w, w)
    if w in _RANKS:
        return w
    w = _IRREGULAR.get(w, w)
    if w.endswith("'s"):
        w = w[:-2]
    elif w.endswith("'"):
        w = w[:-1]
    if len(w) > 4 and w.endswith("ies"):
        w = w[:-3] + "y"
    elif len(w) > 4 and w.endswith("es") and (w[-3] in "sxz" or w[-4:-2] in ("ch", "sh")):
        w = w[:-2]
    elif len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
        w = w[:-1]
    for suf in ("ing", "ed"):
        if len(w) > len(suf) + 2 and w.endswith(suf):
            w = w[:-len(suf)]
            if len(w) > 2 and w[-1] == w[-2] and w[-1] not in "aeiouls":
                w = w[:-1]
            break
    else:
        if len(w) > 5 and w.endswith("ly"):
            w = w[:-2]
    if len(w) > 3 and w.endswith("e"):
        w = w[:-1]
    return w


def _pairs(words):
    """"most people" -> "most_person": "most" and "least" name a fact only with their word."""
    return set(w + "_" + _stem(n) for w, n in zip(words, words[1:])
               if w in _PAIRED and n not in _STOP)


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


_PERSONAL = frozenset(("i", "we", "you", "they", "he", "she", "it", "people"))


def _finite(words):
    """A finite verb in `words`, or a personal pronoun opening them ("we forget ...")."""
    if words and words[0].lower() in _PERSONAL:
        return True
    return any(w.lower() in _FINITE or (len(w) > 4 and w.lower().endswith("ed")) for w in words)


def clauses(sentence):
    """Spans (start, end) of the clauses of one sentence: split at ";" and at ", and" /
    ", but" when the part after has a finite verb and at least five words."""
    spans, start = [], 0
    for m in _SPLIT_CLAUSE.finditer(sentence):
        right = sentence[m.end():]
        stop = _SPLIT_CLAUSE.search(right)
        words = (right[:stop.start()] if stop else right).split()
        if m.group() != "; " and (len(words) < 5 or not _finite(words[1:10])):
            continue
        if len(sentence[start:m.start()].split()) < 3:
            continue
        spans.append((start, m.start()))
        start = m.end()
    spans.append((start, len(sentence)))
    return [(a, b) for a, b in spans if sentence[a:b].strip()]


def _subject(first):
    """The noun phrase a first sentence opens with ("Light pollution is ..."), or None."""
    m = _SUBJECT.match(first)
    if not m or _SUBJECT_BAD.search(m.group(1)) or "," in m.group(1):
        return None
    return m.group(1)


def _plural(np):
    last = np.split()[-1].lower()
    return last.endswith("s") and not last.endswith(("ss", "us", "is"))


def stand_alone(text, subject=None):
    """`text` made to open a reply: openers like "For example," dropped, a leading "it" or
    "they" replaced by `subject`, capitalized and ended with a period. None when it leans on
    what came before ("Then ...", "Both ...", or a pronoun with no subject to replace it)."""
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
    t = t[:1].upper() + t[1:]
    if t[-1:] in ",;:":
        t = t[:-1]
    if t[-1:] not in ".!?":
        t += "."
    return t


class _Unit(object):
    __slots__ = ("text", "sent", "pos", "lead", "stems", "kind", "words", "raw")

    def __init__(self, text, sent, pos, lead):
        self.text, self.sent, self.pos, self.lead = text, sent, pos, lead
        self.stems = _stems(lead or text)
        self.kind, self.words, self.raw = 0, 0.0, 0


def _close_list(text):
    """A lead cut at ", and <clause>" may end a series that lost its "and": "Romans built roads,
    aqueducts and the Colosseum, spread Latin." -> "..., and spread Latin." Only a series of
    two commas or more whose short last item starts with a verb ("In 1969, Neil Armstrong
    walked on the Moon" is not one)."""
    body = text[:-1]
    i = body.rfind(", ")
    last = body[i + 2:].split()
    if (body.count(", ") < 2 or not last or len(last) > 6 or " and " in body[i:]
            or " or " in body[i:] or not _finite(last[:1])):
        return text
    return body[:i] + ", and " + body[i + 2:] + text[-1]


def _units(sents, subject):
    """Every clause of every sentence as a unit. Only a sentence's first clause may have its
    "it" / "they" replaced by the opening subject (later ones point at the clause before
    them), and a lead runs on through the clauses after it that lean back on it."""
    units = []
    for i, s in enumerate(sents):
        spans = clauses(s)
        alone = [stand_alone(s[a:b], subject if j == 0 else None) for j, (a, b) in enumerate(spans)]
        for j, (a, b) in enumerate(spans):
            end = j + 1
            while end < len(spans) and alone[end] is None:
                end += 1
            lead = alone[j] if end == j + 1 else stand_alone(s[a:spans[end - 1][1]],
                                                             subject if j == 0 else None)
            if lead and s[spans[end - 1][1]:spans[end - 1][1] + 2] == ", ":
                lead = _close_list(lead)
            units.append(_Unit(s[a:b], i, j, lead))
    return units


class _Ask(object):
    """What the ask wants: its own words, the context's words, and tests for the kind of fact
    it asks for (a number, a year, a name, a cause, the rank it names, the term it defines)."""

    def __init__(self, turn):
        focus = (turn.focus or turn.text or "").strip()
        if not any(w not in _STOP for w in focus.split()):
            focus = (turn.text or "").strip()     # "... which is longest? Do you know?"
        bare = _WHEN.sub(" ", _QUANTITY.sub(" ", focus))
        words = focus.split()
        pairs = _pairs(words)
        self.focus = set(_stem(w) for w in bare.split() if w not in _STOP) | pairs
        rest = _WHEN.sub(" ", _QUANTITY.sub(" ", turn.text or ""))
        rest = set(_stem(w) for w in rest.split() if w not in _STOP)
        self.context = rest - self.focus
        ranks = set(_stem(w) for i, w in enumerate(words) if w in _RANKS and (
            w not in _ORDINALS or (i and words[i - 1] in ("the", "its", "their"))))
        ranks |= pairs
        self.tests = []
        if ranks:
            self.tests.append(lambda u: bool(u.stems & ranks))
        self.why = bool(_WHY.search(focus))
        for pattern, fact in ((_QUANTITY, _NUMBER), (_WHEN, _YEAR), (_WHY, _CAUSE)):
            if pattern.search(focus):
                self.tests.append(lambda u, fact=fact: bool(fact.search(u.lead or u.text)))
        if re.search(r"\bwho\b", focus):
            self.tests.append(lambda u: bool(_NAME.search(u.lead or u.text)))
        if re.search(r"\bwhere\b", focus):
            self.tests.append(lambda u: bool(_PLACE.search(u.lead or u.text)))
        subject = getattr(turn, "subject", "") or ""
        qtype = getattr(turn, "qtype", "")
        if qtype in ("definition", "used_for") and subject:
            term = set(_stem(w) for w in subject.split() if w not in _STOP)
            if term:
                self.tests.append(lambda u: term <= u.stems)
        self.strict = qtype == "comparison"   # only a unit naming both sides may lead
        if self.strict and subject:
            sides = [set(_stem(w) for w in s.split() if w not in _STOP)
                     for s in re.split(r" (?:and|or|vs|versus) ", subject)]
            if len(sides) == 2 and all(sides):
                self.tests.append(lambda u: all(s & u.stems for s in sides))
        # The noun to put back after a bare superlative: "the coldest continent" ->
        # "Antarctica is the coldest," becomes "Antarctica is the coldest continent,".
        self.rank_noun = {}
        which = re.match(r"(?:which|what) ([a-z]+) (?:is|was|are|were) the ([a-z]+)", focus)
        if which and which.group(2) in _RANKS and which.group(1) not in _STOP:
            self.rank_noun[_stem(which.group(2))] = which.group(1)
        for i, w in enumerate(words[:-1]):
            nxt = words[i + 1]
            if w in _RANKS and nxt not in _STOP and nxt not in _RANKS and nxt.isalpha():
                self.rank_noun.setdefault(_stem(w), nxt)


def _score(units, ask, topic):
    """Each unit's kind (how many of the ask's tests it passes), words (ask words it holds
    that not every unit holds and that don't name the text's topic: 2 for the ask clause, 1
    for the context) and raw overlap."""
    shared = set.intersection(*(u.stems for u in units)) | topic
    for u in units:
        u.kind = sum(1 for test in ask.tests if test(u))
        u.raw = len(u.stems & (ask.focus | ask.context))
        u.words = sum(2.0 if s in ask.focus else 1.0
                      for s in u.stems - shared if s in ask.focus or s in ask.context)


def _name_rank(text, ask):
    for rank, noun in ask.rank_noun.items():
        for w in [rank] + [k for k, v in _SAME.items() if v == rank]:
            pat = re.compile(r"\b(the (?:[a-z]+est and )?" + w + r"(?: and [a-z]+est)?)"
                             r"(?=[,.;:)]| and | of | in | on |$)")
            if pat.search(text) and not re.search(r"\b" + w + r" " + noun, text):
                return pat.sub(r"\1 " + noun, text, count=1)
    return text


def _order(u):
    return (u.kind, u.words, -u.sent, -u.pos)


def answer_first(text, turn, limit=300):
    """`text` reordered so the unit that answers the ask comes first, or `text` unchanged."""
    if not text or turn is None:
        return text
    sents = sentences(text)
    subject = _subject(sents[0])
    units = _units(sents, subject)
    if len(units) < 2:
        return text
    ask = _Ask(turn)
    _score(units, ask, _stems(subject) if subject else set())
    first = units[0]
    leads = [u for u in units if u.lead is not None and u.raw > 0]
    # A cause often names the topic another way ("The distance comes from ..."), so for why
    # asks a unit that gives one may lead without an ask word.
    kinded = [u for u in units if u.kind > 0 and u.lead is not None and (u.raw > 0 or ask.why)]
    if kinded:
        best = max(kinded, key=_order)
        if best.kind < first.kind or (best.kind == first.kind and best.words < first.words + SAME_KIND):
            return text
    elif leads and not ask.strict:
        # On ask words alone, a later sentence may lead, not the opener's own second clause.
        best = max([u for u in leads if u.sent > 0] or [first], key=_order)
        if best.words < MINIMUM or best.words < first.words + MARGIN:
            return text
    else:
        return text
    if best is first:
        return text
    lead = _name_rank(best.lead, ask)
    # One supporting unit: the best other one from another sentence, else the opening one.
    rest = [u for u in units if u.sent != best.sent and u.lead is not None and u.raw > 0]
    support = max(rest, key=_order) if rest else first
    extra = support.lead
    if extra and subject and lead.startswith(subject + " ") and extra.startswith(subject + " "):
        # "Climate change is melting ... Climate change is the warming ..." -> "... It is the ..."
        extra = ("They" if _plural(subject) else "It") + extra[len(subject):]
    # (the reply may grow by what stand_alone put back, "It" -> "Climate change")
    if extra and support is not best and len(lead) + 1 + len(extra) <= max(limit, len(text) + 24):
        return lead + " " + extra
    return lead
