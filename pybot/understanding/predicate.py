"""Yes/no predicates: what a yes/no ask wants a verdict on.

parse(turn) reads the ask clause (turn.focus) and returns a Pred, or None when the clause is
not a yes/no ask about one of the families below:

    "Is coffee bad for you?"                -> Pred("healthy", neg=True, subject="coffee")
    "I'm into knitting. Is it hard to learn?" -> Pred("hard", subject="", pronoun=True)
    "Is it safe to swim after eating?"     -> Pred("safe", subject="swim after eating")
    "Do I need a visa for Canada?"         -> Pred("need", subject="visa for canada")
    "Am I too old to learn the violin?"    -> Pred("late", subject="learn violin")

Families: safe, healthy, okay, polite, normal, worry, popular, worth, idea, good, should,
need, can, hard, late, works, enough, cost, legal, eco. `neg` is True when the ask uses the
opposite word ("dangerous", "bad for you", "rude", "weird", "easy", "a waste of money"), so a
verdict written for the plain word ("Yes, it's safe") must flip ("No, it's safe").

cell(slot, turn, rng) picks the reply for a topic's `yesno` slot: a dict keyed by family
gives the cell for this family (or a close one along CHAIN) with its opening Yes/No flipped
for a negated ask; a plain string or tuple answers every yes/no ask on the topic as before.
Claim checks ("is it true that"), "is it normal" and classification asks ("is a whale a
fish") are left to their own handlers: they parse as None here.
"""

import re

from ..compose.text import pick

FAMILIES = ("safe", "healthy", "okay", "polite", "normal", "worry", "popular", "worth", "idea",
            "good", "should", "need", "can", "hard", "late", "works", "enough", "cost", "legal",
            "eco")

# A family with no cell may borrow a close one: (family, flip). "Is it a problem?" reads an
# okay cell with its verdict flipped.
CHAIN = {
    "safe": (("safe", 0), ("okay", 0), ("healthy", 0)),
    "healthy": (("healthy", 0), ("okay", 0), ("safe", 0)),
    "okay": (("okay", 0), ("safe", 0), ("healthy", 0), ("polite", 0), ("normal", 0)),
    "polite": (("polite", 0), ("okay", 0), ("normal", 0)),
    "normal": (("normal", 0), ("okay", 0), ("polite", 0)),
    "worry": (("worry", 0), ("okay", 1), ("safe", 1)),
    "popular": (("popular", 0),),
    "worth": (("worth", 0), ("idea", 0), ("good", 0)),
    "idea": (("idea", 0), ("worth", 0), ("should", 0), ("good", 0)),
    "good": (("good", 0), ("healthy", 0), ("worth", 0), ("idea", 0)),
    "should": (("should", 0), ("idea", 0), ("worth", 0), ("need", 0), ("okay", 0)),
    "need": (("need", 0), ("should", 0)),
    "can": (("can", 0), ("okay", 0), ("safe", 0)),
    "hard": (("hard", 0),),
    "late": (("late", 0),),
    "works": (("works", 0), ("healthy", 0)),
    "enough": (("enough", 0),),
    "cost": (("cost", 0),),
    "legal": (("legal", 0), ("okay", 0)),
    "eco": (("eco", 0),),
}

_BODY = (r"(?:health|body|heart|skin|teeth|stomach|gut|liver|kidneys|brain|eyes|back|joints|knees"
         r"|hair|lungs|bones|immune system|sleep|weight|blood pressure|digestion|mental health)")
_WHO = (r"(?:dogs?|cats?|pets?|pupp(?:y|ies)|kittens?|bab(?:y|ies)|kids?|children|toddlers?|infants?"
        r"|teens?|teenagers?|my (?:dog|cat|pet|puppy|kitten|baby|kids?|son|daughter|children|toddler))")

# (family, neg, phrase). The phrase that starts earliest in the clause wins; at the same
# position the one listed first does, so "bad for you" (healthy) beats "bad" (okay).
_PHRASES = [
    ("late", False, r"too (?:late|old)"),
    ("idea", True, r"(?:a )?(?:bad|terrible|dumb|stupid|silly|poor) (?:idea|move|choice|decision|plan)|a mistake|unwise"),
    ("idea", False, r"(?:a )?(?:good|great|smart|wise|sensible|clever) (?:idea|move|choice|decision|plan|thing to do)"
                    r"|advisable|recommended|(?:smart|wise|sensible|prudent)(?= (?:to|for) )|makes? sense"
                    r"|(?:a good|the right) (?:call|move|choice|decision)|the way to go"),
    ("worth", True, r"a (?:waste of|rip off|ripoff)(?: (?:money|time|effort))?|overrated|overpriced|over hyped|overhyped"),
    ("worth", False, r"worth (?:it|the|a|an|my|your|our|doing|\w+ing)|worthwhile|good value|value for money"
                     r"|a good investment|(?:a )?good deal"),
    ("eco", True, r"bad for the (?:environment|planet|earth|climate)"),
    ("eco", False, r"good for the (?:environment|planet|earth|climate)|eco friendly|environmentally friendly|sustainable"),
    ("safe", True, r"(?:bad|harmful|dangerous|toxic|poisonous) (?:for|to) " + _WHO),
    ("safe", False, r"safe (?:for|to give|to feed) " + _WHO),
    ("good", False, r"(?:good|great) for " + _WHO),
    ("healthy", True, r"(?:bad|harmful|unhealthy|terrible|awful|not good) for (?:you|me|us|people|your \w+|my \w+|"
                      + _BODY + r")|unhealthy|fattening|junk food"),
    ("healthy", False, r"(?:good|great|healthy|beneficial) for (?:you|me|us|people|your " + _BODY + r"|my " + _BODY
                       + r"|" + _BODY + r")|healthy|healthier|nutritious"),
    ("hard", True, r"(?:good|suitable|ok|okay|right) for (?:a )?beginners?|beginner friendly|easy|easier|simple|straightforward"),
    ("hard", False, r"hard|harder|difficult|tough|challenging|complicated|tricky|demanding"),
    ("safe", True, r"dangerous|unsafe|risky|harmful|hazardous|toxic|poisonous|deadly|a (?:health )?risk"),
    ("safe", False, r"safe|safer|harmless|secure"),
    ("polite", True, r"rude|impolite|disrespectful|inappropriate|tacky|bad manners|bad etiquette|offensive"
                     r"|frowned upon|a faux pas|unprofessional|selfish"),
    ("polite", False, r"polite|appropriate|good manners|proper etiquette|respectful"),
    ("normal", True, r"weird|strange|odd|unusual|abnormal|embarrassing|lame|childish"),
    ("normal", False, r"common (?:to|for)"),
    ("worry", False, r"(?:a )?(?:problem|concern|big deal|cause for concern|something to worry about)|serious|worrying"),
    ("popular", True, r"unpopular|dying|a niche"),
    ("popular", False, r"popular|famous|well known|widespread|trendy|in demand|a (?:big )?thing|big (?:in|here|there)"
                       r"|common(?= (?:in|among|nowadays|these days|today|now|here|there|everywhere)|$)"),
    ("legal", True, r"illegal|against the law|banned|prohibited|forbidden"),
    ("legal", False, r"legal|allowed|permitted|lawful"),
    ("cost", True, r"cheap|cheaper|affordable|inexpensive|budget friendly"),
    ("cost", False, r"expensive|costly|pricey|pricy|a lot of money"),
    ("need", False, r"necessary|required|needed|essential|mandatory|compulsory|a must|important|expected|customary"),
    ("works", True, r"useless|a scam|pointless"),
    ("works", False, r"effective|helpful|useful"),
    ("enough", False, r"enough"),
    ("good", False, r"(?:a |an )?(?:good|great|decent)(?= (?!for )[a-z])|any good|good$"),
    ("okay", True, r"bad|wrong|not ok|not okay|a bad thing"),
    ("okay", False, r"ok|okay|fine|alright|all right|acceptable|cool"),
]
_PHRASE_RX = [(f, n, re.compile(r"(?:^| )(?:" + p + r")(?= |$)")) for f, n, p in _PHRASES]

# Families whose cells a negated ask can reach, directly or along CHAIN: their cells must open
# with a verdict flip() understands, or with no yes or no at all.
_NEG = set(f for f, n, _ in _PHRASES if n)
FLIPPED = frozenset(fam for f, chain in CHAIN.items() for fam, rev in chain if f in _NEG or rev)

# Leading words that carry no meaning ("so", "honestly", "quick question") and frames that wrap
# the ask ("I was wondering if", "do you think").
_LEAD = re.compile(r"^(?:(?:so|and|but|also|then|well|ok|okay|honestly|seriously|just curious|quick question|anyway"
                   r"|in general|generally|basically|actually|now|hey|hi|hello|um|uh|oh|plus) )+")
_FRAME = re.compile(r"^(?:(?:i|we) (?:was|am|were|are) (?:just )?(?:wondering|curious|not sure)"
                    r"|(?:i|we) (?:wonder|want to know|would like to know|would love to know|need to know|do not know)"
                    r"|(?:do|does) (?:you|anyone|anybody) know|(?:can|could) you tell (?:me|us)|any idea|tell me"
                    r") (?:if|whether) ")
_THINK = re.compile(r"^(?:do|would|did) you (?:think|say|reckon|believe)(?: that)? ")
_RECOMMEND_I = re.compile(r"^(?:would|do|can|could) you (?:recommend|suggest|advise) (?:that )?(?=(?:i|we) )")
_DECL = re.compile(r"^(?P<np>it|that|this|they|there|i|we|you|[a-z0-9]+(?: [a-z0-9]+){0,3}?) (?P<aux>is|are|was|can|could"
                   r"|should|would|will|does|do|needs|need|has to|have to) (?P<rest>.+)")
# Requests shaped like yes/no asks: "Can you recommend...", "Do you have any tips?"
_REQUEST = re.compile(r"^(?:can|could|would|will) you (?:please )?(?:recommend|suggest|help|tell|give|share|explain|describe"
                      r"|show|teach|find|list|name|provide|offer|send|write|make|create|plan|check|look|remind|book"
                      r"|order|translate|think|come up|walk|point|guide|play|sing|draw|summarize|compare|calculate)\b"
                      r"|^(?:do|does|did|would) (?:you|anyone|anybody) (?:have|know|recommend|suggest|got)\b"
                      r"|^(?:is|are) there (?:any|some|a|an)\b")
_AUX = re.compile(r"^(?:is|are|was|were|am|do|does|did|can|could|will|would|should|shall|may|might|must)\b")
# Shapes other handlers own: claim checks ("is it true that"), "is it normal", and
# classification asks ("is a tomato a fruit").
_OWNED = re.compile(r"(?:^| )(?:true|a myth|a fact)(?= |$)|(?:^| )normal(?= |$)"
                    r"|^(?:is|are) (?:a|an) \w+(?: \w+)? (?:a|an) \w+$")
# Choices and comparisons are not yes/no verdicts on one subject: "should I fly or drive",
# "is fast food cheaper than cooking", "are frozen peas as good as fresh".
_CHOICE = re.compile(r" or (?!not(?: |$)|no(?: |$))| than | as \w+ as ")
_PRONOUN = frozenset(("it", "that", "this", "they", "these", "those", "them", "he", "she", "there"))
_FILLER = re.compile(r"(?: (?:really|actually|generally|usually|always|still|too|so|very|that|even|considered|getting"
                     r"|becoming|a|an|the|more|less|as|any))+$")

_WORRY = re.compile(r"^(?:be )?(?:worried|concerned|scared|afraid|nervous)|^(?:to )?worry")
_SHOULD = re.compile(r"^(?:should|shall|must|ought) (?:i|we)(?: not)?(?: really| still| also| even| definitely| just"
                     r"| first)? (?P<s>.+)")
_NEED = re.compile(r"^(?:do|does|will|would) (?:i|we|you|one|people|someone|[a-z]+(?: [a-z]+){0,2}?)(?: really| actually"
                   r"| even| still| always| definitely| also)? (?:need(?: to)?|have to) (?P<s>.+)"
                   r"|^(?:is|are) (?:it|there) (?:really |actually )?(?:necessary|required|essential|mandatory|important)"
                   r" (?:to |that |for (?:\w+ ){1,3}to )?(?P<s2>.+)")
_CAN = re.compile(r"^(?:can|could|may) (?:i|we|you|one|people|someone|[a-z]+(?: [a-z]+){0,2}?)(?: still| really"
                  r"| actually| even| ever| safely| also)? (?P<s>.+)"
                  r"|^(?:is|are) (?:it|there) (?:even |actually |really )?possible (?:to |for (?:\w+ ){1,3}to )?(?P<s2>.+)"
                  r"|^(?:am|are|is) (?:i|we|you|my \w+) (?:allowed|able|permitted) to (?P<s3>.+)")
_LATE = re.compile(r"^(?:is|am|are) (?:it|i|we|my \w+|\d+|\w+) (?:already |really |getting )?too (?:late|old)"
                   r"(?: (?:to|for) (?P<s>.+))?")
_WORKS = re.compile(r"^(?:does|do|will|would|can|could) (?P<s>.+?) (?:really |actually |even |ever |still )?"
                    r"(?:work|help|make a difference)(?: .*)?$")
_ENOUGH = re.compile(r"^(?:is|are|am|will|would) (?P<s>.+?) enough(?: |$)|^(?:am|are) (?:i|we) (?:getting|eating|drinking"
                     r"|doing) enough (?P<s2>.+)|^(?:can|could|will) (?:i|we|you) (?:get|have) enough (?P<s3>.+)")
_IT_TO = re.compile(r"^(?:is|was|would|will|are|does|do) (?:it|that|this) (?:\w+ ){0,4}?(?:to|for (?:\w+ ){1,3}to|if (?:i|you|we"
                    r"|my \w+)|when (?:i|you|we)) (?P<s>.+)")


class Pred(object):
    __slots__ = ("family", "neg", "subject", "pronoun")

    def __init__(self, family, neg=False, subject="", pronoun=False):
        self.family = family
        self.neg = neg
        self.subject = subject
        self.pronoun = pronoun

    def __repr__(self):
        return "Pred(%r, neg=%r, subject=%r, pronoun=%r)" % (self.family, self.neg, self.subject, self.pronoun)


def _declarative(s):
    """'it is safe to swim' -> 'is it safe to swim'; 'i should go' -> 'should i go'."""
    s = _LEAD.sub("", s)
    m = _DECL.match(s)
    if not m:
        return s
    np, aux, rest = m.group("np"), m.group("aux"), m.group("rest")
    if aux in ("needs", "need", "has to", "have to"):
        verb = "have to" if aux.endswith("to") else "need"
        return ("do " if np in ("i", "we", "you", "they") else "does ") + np + " " + verb + " " + rest
    return aux + " " + np + " " + rest


def _clause(turn):
    f = (turn.focus or turn.text or "").replace("?", " ")
    f = _LEAD.sub("", " ".join(f.split()))
    m = _FRAME.match(f) or _THINK.match(f)
    if m:
        f = _declarative(f[m.end():])
    m = _RECOMMEND_I.match(f)
    if m:
        f = "should " + f[m.end():]
    return f


def _strip(s):
    s = _FILLER.sub("", " " + s.strip()).strip()
    return re.sub(r"^(?:a|an|the|my|your|our|some) ", "", s)


# "Is it hard to learn?": a bare verb like this leaves the subject in the context.
_GENERIC_VP = frozenset(("learn", "use", "do", "make", "start", "begin", "maintain", "get", "keep", "try", "play", "pick",
                         "up", "into", "go", "own", "have", "care", "for", "take", "it", "them", "one", "this", "that",
                         "master", "find", "buy", "afford", "run", "manage", "set", "fix", "clean", "grow", "eat", "drink",
                         "wear", "visit", "watch", "join", "with", "a", "the", "at", "home", "again", "once", "every", "day"))


def _pred(family, neg, subject):
    subject = _strip(subject or "")
    pronoun = subject in _PRONOUN or subject == "" or set(subject.split()) <= _GENERIC_VP
    return Pred(family, neg, subject, pronoun=pronoun)


def parse(turn):
    """The yes/no predicate of this turn's ask clause, or None."""
    f = _clause(turn)
    if not f or not _AUX.match(f) or _REQUEST.match(f) or _OWNED.search(f) or _CHOICE.search(f):
        return None
    m = _LATE.match(f)
    if m:
        return _pred("late", False, m.group("s"))
    m = _SHOULD.match(f)
    if m:
        return Pred("worry") if _WORRY.match(m.group("s")) else _pred("should", False, m.group("s"))
    m = _NEED.match(f)
    if m:
        s = m.group("s") or m.group("s2") or ""
        return Pred("worry") if _WORRY.match(s) else _pred("need", False, s)
    m = _ENOUGH.match(f)
    if m:
        return _pred("enough", False, m.group("s") or m.group("s2") or m.group("s3"))
    m = _WORKS.match(f)
    if m and not re.match(r"(?:i|we|you)(?: |$)", m.group("s")):
        return _pred("works", False, m.group("s"))
    can = _CAN.match(f)
    rest = " " + f.split(" ", 1)[1] if " " in f else ""
    best = None
    for order, (family, neg, rx) in enumerate(_PHRASE_RX):
        hit = rx.search(rest)
        if hit and (best is None or hit.start() < best[0]):
            best = (hit.start(), family, neg)
    if best is not None and not (can and best[1] not in ("safe", "healthy", "okay", "legal", "polite")):
        start, family, neg = best
        head = rest[:start].strip()
        m = _IT_TO.match(f)
        if m and head.split(" ", 1)[0] in ("it", "that", "this"):
            return _pred(family, neg, m.group("s"))
        after = re.match(r" worth (\w+ing .+)", rest[start:]) if head in _PRONOUN else None
        if after:   # "is it worth buying an electric car": the subject follows the predicate
            return _pred(family, neg, after.group(1))
        return _pred(family, neg, head)
    if can:
        return _pred("can", False, can.group("s") or can.group("s2") or can.group("s3"))
    return None


# Leading verdict words a negated ask flips: "Is coffee bad for you?" reads the healthy cell
# "Yes, coffee is fine..." as "No, coffee is fine...".
_FLIP = (("Generally, yes", "Generally, no"), ("Generally, no", "Generally, yes"),
         ("Usually, yes", "Usually not"), ("Usually not", "Usually, yes"),
         ("Not really", "Yes"), ("Not at all", "Yes"), ("Yes", "No"), ("No", "Yes"))


def flip(text):
    """The same reply with its opening Yes/No reversed; other openings stay as they are."""
    for a, b in _FLIP:
        if text.startswith(a) and (len(text) == len(a) or not text[len(a)].isalpha()):
            return b + text[len(a):]
    return text


class Cells(object):
    """A topic's `yesno` slot, ready to answer. The slot is either one text (or tuple of
    wordings) for every yes/no ask, kept as it was, or a dict of cells:

        {"healthy": "Yes, ...",                 # family -> text or tuple of wordings
         "safe:after eating|ate": "Yes, ...",   # only when one of these triggers is in the message
         "can:freez*+rice|pasta": "Yes, ...",   # every + group must match
         "not": ["pregnan*", "kids"]}           # no cell at all when one of these is

    Keyed cells were written for that exact sub-question, so they win over plain ones. Every
    cell answers the plain word of its family ("Is it safe?"), opening with Yes or No."""

    __slots__ = ("plain", "rows", "not_")

    def __init__(self, slot, compile_triggers):
        self.plain, self.rows, self.not_ = None, [], None
        if not isinstance(slot, dict):
            self.plain = slot
            return
        for key in sorted(slot):
            if key == "not":
                self.not_ = compile_triggers(slot[key])
                continue
            family, _, when = key.partition(":")
            rx = tuple(compile_triggers([w.strip() for w in g.split("|")]) for g in when.split("+")) if when else None
            self.rows.append((family, rx, slot[key]))

    def find(self, pred, text):
        """(texts, flip, keyed) for this ask, or None when no cell answers it. `keyed` says the
        cell was written for this exact sub-question."""
        if self.plain is not None:
            return self.plain, False, False
        if pred is None or (self.not_ is not None and self.not_.search(text)):
            return None
        chain = CHAIN.get(pred.family, ((pred.family, 0),))
        for keyed in (True, False):
            for family, rev in chain:
                for fam, rx, texts in self.rows:
                    if fam == family and (rx is not None) == keyed and (rx is None or all(r.search(text) for r in rx)):
                        return texts, pred.neg != bool(rev), keyed
        return None


def fits(cells, turn, pred):
    """Whether this topic's yesno cells answer the ask."""
    return cells is not None and cells.find(pred, turn.text) is not None


def cell(cells, turn, rng, pred=None):
    """The reply a topic's yesno cells give this turn, or None when they have none for it."""
    if cells is None:
        return None
    found = cells.find(pred if pred is not None else parse(turn), turn.text)
    if found is None:
        return None
    text = pick(rng, found[0])
    return flip(text) if found[1] else text
