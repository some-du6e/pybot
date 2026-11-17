"""Household things by aspect: "I just bought a new dryer. How do I maintain it?" (task #80)

Finds an appliance or fixture named in the message and the aspect the ask is about, then answers
from that thing's cell. Tables are THINGS lists in pybot/knowledge/home/things_*.py (data only):

    {"id": "dryer", "names": ["dryer", "clothes dryer"], "not": ["hair dryer"],
     "care": "...", "problems": "...", "lifespan": "...", "clean": "..."}

    names   whole words in the normalized text; a plural "s" or "es" is allowed
    not     phrases that mean another sense ("hair dryer", "roof of my mouth"): the row stays out
    cells   care (maintain, upkeep, make it last), problems (common issues, not working, will not
            start, broken), lifespan (how long it lasts, when to replace it), clean, leak, and buy
            (what to consider or look for when choosing one, before the purchase; never types, best or
            recommend asks, which the examples module's list rows answer better)

The thing has to be what the ask is about: the subject of "how long does X last" or "X is not
working" (nothing after it, so "a dishwasher cycle" and "food in the fridge" stay out) or the object
of "maintain X" with no preposition before it ("the temperature in my fridge" stays out). A pronoun
("How do I maintain it?") or an ask with no object ("What are the common problems?") takes the thing
named in the context. An ask about some other object stands the module down.

A missing cell keeps the module out, and SCORE sits under the knowledge entries (0.47 and up), so an
entry that answers a cell keeps it; fill only cells that entries leave to the fallback.
"""

import re

from ..core.types import Candidate
from ..knowledge.home import things_house, things_kitchen, things_systems

TABLES = (things_kitchen, things_systems, things_house)
CELLS = ("care", "problems", "lifespan", "clean", "leak", "buy")

SCORE = 0.46           # under the knowledge entries: an entry that answers the ask keeps it
SCORE_NAMED = 0.52     # care and buy asks that name the thing: "take care of my electrical system"
SCORE_LIFESPAN = 0.58  # "how long does a dryer last" is exact: above entries about other facets of the thing

_W = r"[\w'-]+"
# The object of a verb: an article or possessive, up to three modifiers, then a word.
_OBJ = r"(?P<s>(?:(?:an?|my|the|our|your|his|her|their|this|that|these|those) )?(?:%s ){0,3}%s)" % (_W, _W)
_HEAD = r"(?P<s>(?:%s ){0,4}?%s)" % (_W, _W)
_BUT = r"(?: (?:runs|turns on|comes on|works|lights up|hums|starts|is on|is running)(?: fine)? but)?"
_ADV = r"(?:usually |typically |normally |generally |really |actually |even |still |supposed to |expected to |meant to |going to |likely to |probably |tend to )*"
_FAIL = (r"(?:start|starting|turn on|turning on|switch on|power on|work|working|run|running|heat|heating|heat up|"
         r"cool|cooling|cool down|spin|spinning|ignite|igniting|light|lighting|flush|flushing|dry|drying|drain|"
         r"draining|close|closing|open|opening|lock|locking|unlock|blow|blowing|suck|sucking|charge|charging|dock|"
         r"docking|fill|filling|pump|pumping|shut off|collect|collecting|make ice|making ice|dispense|dispensing)")

# Guidance about choosing one. "types", "best" and "recommend" asks stay with the examples module's list rows.
_GUIDE = (r"\b(?:what (?:should|do|would|must|can) (?:i|we) (?:consider|look for|look out for|keep in mind|think about|"
          r"pay attention to|watch out for)|what (?:are|is) (?:the |some )?(?:things|factors|features|"
          r"considerations|key things|main things|most important things?|important things?|important features)"
          r"(?: (?:to|i should|we should|i need to|that matter))?(?: (?:consider|look for|keep in mind|"
          r"think about))?|what features (?:should|do|matter|are important|to look for)|what to look for|things to "
          r"(?:consider|look for|keep in mind)|factors to consider|how (?:do|should|can|would) (?:i|we|you) "
          r"(?:choose|pick|select|decide on)|how to (?:choose|pick|select)|(?:tips|advice) (?:for|on|about) "
          r"(?:buying|choosing|picking|selecting|shopping for)|buying (?:tips|advice|guide)|what matters (?:most )?"
          r"when (?:buying|choosing)|what should i know before (?:buying|getting|i buy|we buy))\b")
_GUIDE_RX = re.compile(_GUIDE)
# Already bought: "I just got a new fridge. What should I consider?" is not a buying ask.
_BOUGHT_RX = re.compile(r"\b(?:(?:just|recently|finally) (?:bought|got|purchased|installed|had)|(?:i|we) (?:bought|got|"
                        r"purchased|installed) (?:a|an|my|our|the)|(?:have|got) (?:a|an) new|(?:my|our) new)\b")
# A buying cue somewhere in the message: "What should I look for?" after "My dryer is making a noise" is not one.
_CUE_RX = re.compile(r"\b(?:buy|buying|purchase|purchasing|shopping|shop for|choose|choosing|pick|picking|select|"
                     r"selecting|new|replace|replacing|replacement|upgrade|upgrading|get a|getting a|looking for an?|"
                     r"in the market|thinking (?:of|about) (?:getting|buying))\b")
_NEW_HOME_RX = re.compile(r"\b(?:new home ?owners?|first time home ?owners?|first time (?:home )?buyers?|(?:my|our|a) "
                          r"(?:first|new) (?:home|house)\b(?! (?:theater|theatre|office|gym|bar|studio|network|"
                          r"security|printer|computer|decor))|just (?:bought|moved into|purchased|closed on) (?:a|an|our|"
                          r"my|the) (?:new )?(?:house|home|place|condo|townhouse))")

# (cell, mode, pattern). "head": the thing ends the s group; "object": the thing is the first noun of the
# s group; None: no s group, the thing may be anywhere in the message. The match that starts first wins.
ASPECTS = [
    ("lifespan", "head", r"\bhow (?:long|many years) (?:do|does|will|would|should|can|could|might|is|are) "
                         r"(?P<s>(?:%s ){0,4}?%s) %slast\b" % (_W, _W, _ADV)),
    ("lifespan", "object", r"\b(?:life ?span|life expectancy|service life|useful life|average life) (?:of|for|on) " + _OBJ),
    ("lifespan", "head", r"(?P<s>(?:%s ){0,3}%s)(?:'s)? (?:life ?span|life expectancy)\b" % (_W, _W)),
    ("lifespan", "object", r"\b(?:when|how often) (?:should|do|does|would|will|must|can) (?:i|we|you|one|people) "
                           r"(?:need to |have to |think about |consider )?(?:replace|replacing|get a new|buy a new|"
                           r"upgrade|upgrading) " + _OBJ),
    ("lifespan", "object", r"\bwhen (?:is it|it is) time to (?:replace|get a new|buy a new|upgrade) " + _OBJ),
    ("care", "object", r"\b(?:maintain|maintaining|service|servicing|winterize|winterizing|winterise|care for|"
                       r"caring for|look after|looking after|keep up with|tune up) " + _OBJ),
    ("care", "object", r"\btak(?:e|ing) (?:good |proper |better |the best )?care of " + _OBJ),
    ("care", "head", r"\b(?:make|help|get) %s last (?:longer|as long as possible|for years|a long time|forever)" % _HEAD),
    ("care", "object", r"\b(?:extend|prolong|lengthen) (?:the )?(?:life|lifespan|life span|life expectancy) of " + _OBJ),
    ("care", "head", r"(?P<s>(?:%s ){0,3}%s) (?:maintenance|upkeep|care) (?:tips|routine|schedule|checklist|plan|"
                     r"advice|basics|guide|tasks|needs|requirements)\b" % (_W, _W)),
    ("care", "object", r"\b(?:maintenance|upkeep) (?:on|for|of) " + _OBJ),
    ("care", "object", r"\b(?:maintenance|upkeep|care) (?:tips|advice|ideas|suggestions|basics|checklist|schedule|"
                       r"routine) (?:for|on) " + _OBJ),
    ("care", "object", r"\bwhat (?:maintenance|upkeep|care) (?:does|do|should|will) " + _OBJ),
    ("care", "head", r"\bkeep %s (?:running|working|in good (?:shape|condition|working order|order)|"
                     r"in (?:top |tip top )?(?:shape|condition)|going strong|in working order)\b" % _HEAD),
    ("problems", None, r"\b(?:common|usual|typical|frequent|biggest|main|known|most common) (?:problems?|issues?|"
                       r"faults?|failures?|repairs?|complaints?)\b"),
    ("problems", "object", r"\b(?:problems?|issues?|trouble|difficulties|difficulty) with " + _OBJ),
    ("problems", None, r"\b(?:having|have|had|got|getting|experiencing)(?: some| a few| a| an| any| lots of| a lot of|"
                       r" major| minor| constant| ongoing| persistent| serious| weird| strange| a bit of| real)? "
                       r"(?:problems?|issues?|trouble|difficulties)\b"),
    ("problems", "object", r"\btroubleshoot(?:ing)? " + _OBJ),
    ("problems", None, r"\btroubleshoot(?:ing)?\b"),
    ("problems", "head", r"%s%s (?:is |are |has |have |seems to be |seem to be |just )?(?:not working|stopped working|"
                         r"quit working|quit on me|broken|broke|broke down|died|acting up|playing up|on the fritz|"
                         r"malfunctioning|not (?:turning|switching|powering) on|not starting|not running|"
                         r"not heating(?: up)?|not cooling|not spinning|not igniting|not lighting|not flushing|"
                         r"not drying|not collecting(?: any)? water|not (?:getting|blowing) (?:cold|hot|warm)|"
                         r"not picking up|not charging|not responding|sticking|stuck|jammed|sticky|stiff|"
                         r"hard to (?:open|close|turn|slide|lock|start))\b" % (_HEAD, _BUT)),
    ("problems", "head", r"%s (?:keeps|keep|kept) (?:getting stuck|shutting off|turning off|tripping|stopping|"
                         r"cutting out|dying|breaking|breaking down|overheating|clogging|jamming|freezing up|icing up|"
                         r"losing (?:suction|power|pressure|prime)|going off|sticking)\b" % _HEAD),
    ("problems", "head", r"%s (?:lost|has lost|have lost|is losing|keeps losing|has no|has low|has weak|has poor) "
                         r"(?:suction|power|pressure|heat)\b" % _HEAD),
    ("problems", "head", r"%s%s (?:will not|would not|does not|do not|did not|cannot|can not|refuses to|fails to|"
                         r"has stopped|have stopped|stopped|stops|suddenly stopped) %s\b" % (_HEAD, _BUT, _FAIL)),
    ("problems", "head", r"\bwhy (?:will not|would not|does not|do not|did not|is not|are not) %s %s\b" % (_HEAD, _FAIL)),
    ("leak", "head", r"%s (?:is |are |keeps |has been |started |seems to be )?(?:leaking|leaks|has a leak|sprung a leak)"
                     r"\b" % _HEAD),
    ("leak", "object", r"\b(?:leak|leaks|leaking|water|puddle|puddles|pooling) (?:from|under|around|behind|beneath|"
                       r"underneath|coming from|at the base of|at the bottom of|in front of) " + _OBJ),
    ("buy", None, _GUIDE),
    ("buy", "object", r"\b(?:buying|choosing|picking|selecting|purchasing|shopping for|buy|choose|pick|select|"
                      r"purchase) " + _OBJ),
    ("clean", "object", r"\b(?:clean|cleaning|deep clean|deep cleaning|wash|disinfect|disinfecting|sanitize|"
                        r"sanitizing|degrease|degreasing|descale|descaling|scrub|scrubbing|freshen up|clean out|"
                        r"cleaning out) " + _OBJ),
    ("clean", "object", r"\b(?:clean|get|remove|scrub|wash|lift) (?:%s ){1,3}(?:off|from|out of) " % _W + _OBJ),
    ("clean", "object", r"\bcleaning (?:tips|advice|ideas|suggestions|routine|schedule) (?:for|on) " + _OBJ),
    ("clean", "head", r"(?P<s>(?:%s ){0,3}%s) cleaning (?:tips|routine|schedule|hacks|advice)\b" % (_W, _W)),
]

PRONOUNS = frozenset("it them they this that these those one ones mine".split())
# Words that end a modifier run: "the temperature in my fridge" is not about maintaining the fridge.
_BREAK = frozenset("""in on of for with at from inside around under near by about into onto than during without
while when so and or but if because since to after before behind next between""".split())
# A part or a thing that belongs to the named thing: "dryer vent", "dishwasher filter", "oven racks".
PARTS = frozenset("""filter filters vent vents hose hoses belt belts battery batteries bulb bulbs light lights
blade blades bag bags brush brushes roller rollers seal seals gasket gaskets element elements rack racks door doors
glass drum drawer drawers tray trays coil coils motor pump pumps valve valves cartridge cartridges pad pads cover
covers sheet sheets protector protectors topper toppers cushion cushions handle handles knob knobs seat seats lid
lids tank bowl trap screen screens frame frames sill sills track tracks blinds boxes shutters cord cords remote
remotes setting settings cycle cycles load loads warranty manual repairman technician repair repairs installer
installation brand brands model models part parts detergent pods tablets salt cleaner cleaners cleaning stain stains
sealer sealant paint finish mat mats liner liners curtain curtains head heads caddy grout drain drains spout aerator
dispenser burner burners grates timer clock plate turntable chute guards downspout downspouts boards stairs
railing railings posts joists opener openers spring springs magnet magnets mitt mitts temperature temperatures
noise noises smell smells odor odors smoke sound sounds bill bills cost costs price prices company companies
store stores app apps sensor sensors alarm thermostat igniter pilot line lines water ice maker""".split())


def _forms(name):
    out = {name}
    if not name.endswith("s"):
        out.add(name + "s")
        out.add(name + "es")
    return out


def _load():
    global _ROWS, _NAMES, _NAME_RX, KEYWORDS
    if _ROWS is not None:
        return _ROWS
    rows, names = [], {}
    for table in TABLES:
        for row in table.THINGS:
            rows.append(row)
            for n in row["names"]:
                for f in _forms(n):
                    names.setdefault(f, row)
    _NAMES = names
    _NAME_RX = re.compile(r"\b(%s)\b" % "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True)))
    _ROWS = rows
    return rows


_ROWS = None
_NAMES = {}
_NAME_RX = None
_ASPECT_RX = [(cell, mode, re.compile(p)) for cell, mode, p in ASPECTS]


def _keywords():
    words = set()
    for table in TABLES:
        for row in table.THINGS:
            for n in row["names"]:
                for f in _forms(n.split()[-1]):
                    words.add(f)
    return frozenset(words)


KEYWORDS = _keywords()


def _things(text, padded, start=0, end=None):
    """(row, match) for every thing named in text[start:end], skipping rows whose `not` phrase is there."""
    out = []
    for m in _NAME_RX.finditer(text, start, len(text) if end is None else end):
        row = _NAMES[m.group(1)]
        if any((" %s " % p) in padded for p in row.get("not", ())):
            continue
        out.append((row, m))
    return out


def _after(text, pos):
    """The word that follows position pos, or ""."""
    rest = text[pos:].split(None, 1)
    return rest[0] if rest else ""


def _subject(text, padded, mode, m, end):
    """The thing an s group names: a row, "pronoun", or None when it names something else."""
    s0, s1 = m.span("s")
    words = text[s0:s1].split()
    if words and words[0] in PRONOUNS:
        return "pronoun"
    if mode == "head":
        place = _PLACE_RX.search(text, s0, s1)  # "how long does the wiring in a house last"
        if place:
            s1 = place.start()
    for row, t in _things(text, padded, s0, s1):
        if mode == "head":
            if t.end() == s1:
                return row
            continue
        # object: only modifiers before the thing, and no part of it after ("dryer vent")
        if any(w in _BREAK for w in text[s0:t.start()].split()):
            continue
        if _after(text[:end], t.end()) in PARTS:
            continue
        return row
    return None


_PLACE_RX = re.compile(r" (?:in|of) (?:a|an|my|the|our|your|this) (?:house|home|kitchen|basement|garage|bathroom|"
                       r"apartment|laundry room|attic|flat|condo|bedroom|rental)$")


def _spans(turn):
    """(start, end) of each sentence in turn.text: normalize() joins them with no break between."""
    text, out, pos = turn.text, [], 0
    for sent in turn.sentences or (text,):
        sent = sent.strip().rstrip(" ?")
        i = text.find(sent, pos) if sent else -1
        if i < 0:
            continue
        out.append((i, i + len(sent)))
        pos = i + len(sent)
    return out or [(0, len(text))]


def _bare(focus):
    return bool(_BARE_RX.match(focus))


_BARE_RX = re.compile(r"^(?:so |and |but |ok |okay |please )?(?:what (?:should|can|do|could|would) (?:i|we) (?:do|check|"
                      r"try|look at|look for)(?: about (?:it|this|that)| first| now)?|any (?:tips|ideas|advice|suggestions|"
                      r"thoughts|help)(?: for me)?|(?:do you have |got )?any (?:tips|ideas|advice|suggestions)|(?:can|could) "
                      r"you help(?: me)?(?: with (?:it|this|that))?(?: please)?|how (?:do|can|should) (?:i|we) fix "
                      r"(?:it|this|that|them)|what (?:is|could be|might be) (?:wrong|the problem|going on|causing "
                      r"(?:it|this|that))(?: with (?:it|them))?|help(?: me)?|what now|where do i start|what are my "
                      r"options|is (?:it|this|that) (?:fixable|worth fixing))(?: please)? ?\??$")


# Cars, boats and campers have windows, locks, AC and toilets too: "My car's window is not working".
_VEHICLE_RX = re.compile(r"\b(?:cars?|car's|trucks?|truck's|vans?|van's|suvs?|rvs?|camper|campervan|motorhome|caravan|"
                         r"boats?|boat's|yacht|sailboat|bikes?|bicycles?|motorcycles?|vehicles?|vehicle's|jeep|minivan|"
                         r"sedan|pickup)\b")
_OUTAGE_RX = re.compile(r"\b(?:power (?:outage|cut|failure)|without (?:power|electricity)|blackout|power goes out|"
                        r"unplugged)\b")


class HomeThings(object):
    name = "home_things"
    priority = 2
    keywords = KEYWORDS

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        _load()
        found = self._find(turn)
        if found is None:
            return []
        row, cell, named = found
        reply = row.get(cell)
        if not reply:
            return []
        if cell == "lifespan":
            score = SCORE_LIFESPAN
        else:
            score = SCORE_NAMED if named and cell in ("care", "buy") else SCORE
        if cell == "care" and _NEW_HOME_RX.search(turn.text):
            reply = "Congratulations on your new home! " + reply
        return [Candidate(reply, score, self.name, "%s.%s" % (row["id"], cell))]

    def _find(self, turn):
        text, padded = turn.text, turn.padded
        if _VEHICLE_RX.search(text):
            return None
        focus = (turn.focus or text).strip()
        f = focus.rstrip(" ?")
        fstart = text.rfind(f) if f else -1
        if fstart < 0:
            fstart, f = 0, text
        fend = fstart + len(f)
        spans = _spans(turn)
        inside = [(max(a, fstart), min(b, fend)) for a, b in spans if a < fend and b > fstart] or [(fstart, fend)]
        hits = self._aspects(text, inside)
        if not hits and (_bare(focus) or not focus.endswith("?")):
            # "My dryer will not turn on. What should I do?", or a symptom after the problem: "I'm having trouble
            # with my fireplace. Smoke keeps coming into the room."
            hits = self._aspects(text, spans)
        if not hits:
            return None
        found, elsewhere = [], False
        for cell, mode, m, end in hits:
            row = _subject(text, padded, mode, m, end) if mode else "any"
            if row is None:
                # an object that is not a thing is an ask about something else ("maintain the temperature in my
                # fridge"); a head group may be filler ("what is the average lifespan of a dryer")
                elsewhere = elsewhere or mode == "object"
                continue
            found.append((cell, row))
        if any(c == "buy" for c, _ in found) and (not _GUIDE_RX.search(focus) or _BOUGHT_RX.search(text)
                                                   or not _CUE_RX.search(text)):
            found = [f for f in found if f[0] != "buy"]  # "buy" needs a guidance ask, before the purchase
        named = [f for f in found if f[1] not in ("pronoun", "any")]
        if named:
            cell, row = named[0]  # "clean an oil stain off my driveway": the pattern that names the thing decides
        elif not found or elsewhere:
            return None
        else:
            cell, row = found[0]
        if cell == "lifespan" and _OUTAGE_RX.search(text):
            return None  # "how long will my fridge last in a power outage" is food safety
        if row not in ("pronoun", "any"):
            return row, cell, True
        own = _things(text, padded, fstart, fend)
        if own:
            return own[0][0], cell, True
        context = _things(text, padded, 0, fstart)
        if context:
            return context[-1][0], cell, False
        return None

    def _aspects(self, text, spans):
        """(cell, mode, match, sentence end) for each pattern's first match in each span, first match first."""
        hits = []
        for start, end in spans:
            for cell, mode, rx in _ASPECT_RX:
                m = rx.search(text, start, end)
                if m:
                    hits.append((m.start(), cell, mode, m, end))
        hits.sort(key=lambda h: h[0])
        return [h[1:] for h in hits]


MODULE = HomeThings()
