"""Travel modes x aspects: "Is an e-scooter safe for commuting?", "Any tips for my first time
on the subway?", "Can I bring my dog on the train?", "What's the fastest train in the world?"

Finds the travel mode the message is about (bus, subway, train, sleeper train, e-scooter,
taxi, Uber, ferry, plane...) and the aspect the ask wants (safety, cost, first time,
etiquette, tipping, eco impact, kids, pets, luggage, rules, weather, records...), then answers
from a mode x aspect table. The tables are data: every file in pybot/knowledge/transport/
with a MODES list is loaded (format in pybot/knowledge/transport/__init__.py).

Answers only when the message has both a mode and an aspect that mode has a cell for: no
cell, no answer, so the topic fallback or a more specific module speaks. An aspect may borrow
a close one along FALLBACK (tips -> first_time). Live asks (fares, timetables, the next bus,
delays, which line to take) are left alone; a place word alone ("in my city") is not live here,
since these replies are general advice. Comparisons between two modes score low, so the compare
module's pair answer wins when it has one.

Scores: 0.76 when the ask clause names both the mode and the aspect, down to about 0.65 when
both come from the context, so a specific knowledge entry or a place-specific travel answer
(0.8) still wins.
"""

import re

from ..compose.text import cap, pick
from ..core import registry
from ..core.types import Candidate
from ..understanding.live import is_live

try:  # Place names for "I'm flying to Paris, any tips?" (a trip ask, not a flying ask).
    from .travel_destinations import find_places as _find_places
except ImportError:  # pragma: no cover - the travel module is optional here
    _find_places = None

# Aspect detectors, in priority order: when the ask names several, the first listed wins
# ("safety tips for kids on the bus" is a kids ask). Matched as whole words on normalized text.
ASPECTS = [
    ("motion_sickness", r"motion sick\w*|sea ?sick\w*|car ?sick\w*|air ?sick\w*|travel ?sick\w*|nause\w*|queasy"
                        r"|throw(ing)? up|vomit\w*|feel(ing)? sick"),
    ("ears", r"ears? (hurt|hurts|hurting|pain|pop|popping|popped|block\w*|clog\w*|pressure)|ear (pain|ache|popping|pressure)"
             r"|pop (my|your|their|his|her) ears|(my|your|their|his|her) ears|[a-z]+'s ears"),
    ("tipping", r"tipping|gratuit(y|ies)|(should|do|must) (i|we|you|people) (also )?tip|how much (should |do |to )?(i |we |you )?tip"
                r"|tip (the|my|your|a|an|our) (\w+ )?(driver|drivers|cabbie|captain|crew)|tip (taxi|cab|uber|lyft) drivers"
                r"|expected to tip|do (you|people) tip|(have|need|supposed|got) to tip"),
    ("pets", r"dogs?|cats?|pets?|pupp(y|ies)|kittens?|service animals?|emotional support animals?"),
    ("documents", r"passports?|visas?|documents?|paperwork|birth certificate|real id|(photo|government) id|what id"
                  r"|international (driving|drivers|driver s) (permit|license|licence)|\bidp\b"),
    # Bike sizing and which bike to buy: no cells, answered by pybot/knowledge/vehicles/bikes.py (NO_FALLTHROUGH).
    ("size", r"(what|which|right|correct|proper) size (of )?(\w+ )?(bike|bicycle|frame|e bike|ebike)s?|(bike|bicycle|frame) siz(e|es|ing)"
             r"|siz(e|ing) (a|my|the|your|his|her) (\w+ )?(bike|bicycle|frame)|(what|which) size (should|do|does|would|will) (i|he|she|we|they"
             r"|my \w+) (need|get|buy|ride|have)|inseam"),
    ("choose", r"(what|which) (kind|type|sort|style)s? of (\w+ )?(bike|bicycle|e bike|ebike)s? (should|would|do|to|is|are|for|suits?)"
               r"|(what|which) (\w+ )?(bike|bicycle|e bike|ebike)s? (should|would|do) (i|we) (get|buy|choose|pick)"
               r"|(best|good|great|decent|right) (\w+ )?(bike|bicycle|e bike|ebike)s? (for|to (buy|get|start))|(choos|pick)(e|ing) (a|an|the|my"
               r"|our|between) (\w+ )?(bike|bicycle|e bike|ebike)s?|(bike|bicycle) for (a |my )?"
               r"(\w+ )?(beginner|beginners|commut\w*|long rides|fitness)"),
    ("kids", r"kids?|child(ren)?|toddlers?|bab(y|ies)|infants?|newborns?|strollers?|prams?|pushchairs?|car seats?"
             r"|booster seats?|boosters?|my (son|daughter|little one|boy|girl)|teens?|teenagers?|minors?"
             r"|\d+ year olds?|(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve) year olds?"),
    # Bag fees: no cells, answered by pybot/knowledge/transport/flight_day.py (NO_FALLTHROUGH).
    ("fees", r"(baggage|bag|bags|luggage|checked bag|carry on|suitcase) fees?|fees? (for|to check) (a |my |checked )?"
             r"(bags?|baggage|luggage|suitcases?)|(pay|charge|charged) (for|to check) (a |my |checked )?(bags?|baggage|luggage)"),
    ("luggage", r"luggage|suitcases?|baggage|bags?|carry ons?|(take|bring|carry|taking|bringing|carrying|put|load) (my|a|our|the|an)"
                r" (\w+ )?(bike|bikes|bicycle|e bike|ebike|scooter|e scooter|surfboard|skis|wheelchair)"
                r"|(bike|bikes|bicycle|bicycles|scooter|scooters) (on|onto|aboard|in) (the|a|an)|bike racks?"),
    ("accessibility", r"wheelchairs?|accessib\w*|disab(led|ility|ilities)|mobility (aid|aids|issue|issues|problem|problems"
                      r"|device|devices)|walkers?|step free|ramps?|elderly|limited mobility|blind|deaf"),
    ("missed", r"miss(ed|ing)? (my|the|a|our|your) (\w+ )?(train|bus|flight|ferry|connection|stop|coach|tram|subway|metro)"
               r"|missed (it|the last one)|if i miss"),
    ("arrive", r"how early|how (long|much time) before|arrive (early|before)|get (to|there) early|in good time"
               r"|(what time|when) should (i|we) (get|be|arrive|show up)"),
    ("food", r"eat|eating|bring food|bring snacks|food|snacks?|alcohol|alcoholic|beer|wine|meals?|dining car|cafe car"
             r"|buffet car|(can|may) (i|we|you) drink|drinking on"),
    ("etiquette", r"etiquette|manners|rude|impolite|polite(ly|ness)?|courte(sy|ous)|considerate|unwritten rules?|dos and do not\w*"
                  r"|(give|offer|giving|offering) (up )?(my|your|a) seat|reclin\w*|armrests?"
                  r"|(is it|it is) (ok|okay|fine|acceptable|alright|weird|bad|rude) to (eat|drink|talk|call|sleep|play|listen|put|take)"
                  r"|ground rules|agree on|set (some |the )?rules"),
    ("eco", r"environment\w*|eco ?friendly|eco|green(er|est)|carbon|co2|emissions?|pollut\w*|sustainab\w*|climate|footprint"
            r"|greenhouse|good for the planet"),
    ("incentives", r"incentives?|subsid(y|ies|ized|ised)|rebates?|tax (credit|credits|break|breaks|benefit|benefits|deduction)"
                   r"|(commuter|employer|transit) benefits?|programs?|schemes?|discounts?|reduced fares?|concessions?"),
    ("insurance", r"insurance|insured|insure|coverage|collision damage|damage waiver|cdw"),
    ("rules", r"licen[cs]es?|licen[cs]ed|legal(ly)?|illegal|laws?|rules?|regulations?|allowed to ride|allowed (in|on)|permit(s|ted)?"
              r"|register (it|my|a|an)|registration|age (limit|requirement|restriction)s?|minimum age"
              r"|how old (do|does|must|should) (you|i|my \w+|kids|a child|someone|one) (be|have to be)"
              r"|sidewalks?|pavements?|speed limits?"),
    ("records", r"(fastest|quickest|busiest|biggest|largest|longest|oldest|deepest|best ?selling|most (popular|sold|crowded|stations))"
                r"(?! (way|ways|route|routes|option|options|means|time|times|thing|things|part|parts|mistake|mistakes|difference|differences"
                r"|problem|problems|wait|waits|delay|delays|commute|commutes|to|for|i|we)(?![a-z0-9]))"),
    ("history", r"invent\w*|who (made|built|created|designed|came up with)|history of|when (was|were|did) (\w+ ){0,3}(invented|introduced|built"
                r"|made|created|start|started|begin|began|appear|appeared)|the first (car|cars|train|trains|plane|planes|airplane|airplanes"
                r"|bicycle|bicycles|bike|bikes|subway|subways|metro|bus|buses|motorcycle|motorcycles|electric car|electric cars|steam train"
                r"|locomotive|railway|flight|airline|bullet train|high speed train)"),
    ("speed", r"how fast|top speeds?|speeds?|mph|km h|kilometers per hour|kilometres per hour|miles per hour"),
    ("range", r"range|how far (can|does|do|will|could|would) (\w+ ){1,3}(go|get|travel|ride|last)|(per|on a|on one) (single )?charge"),
    ("charging", r"charg(e|es|ing|er|ers)|plug (it )?in"),
    ("battery", r"batter(y|ies)"),
    ("maintenance", r"maint(ain|ains|ained|aining|enance)|tune ?ups?|upkeep|servicing|oil changes?|change (the|my|its|your) oil|(take|taking) care of (my|the|an?|it)"
                    r"|look(ing)? after (my|the|an?|it)|lubricat\w*|lube"),
    ("security", r"stolen|steal\w*|theft|thie(f|ves)|lock(s|ing)?|locked"),
    ("storage", r"(how|where|way|place|can i|should i|do i|to) stor(e|ing)|stor(e|ing) (my|a|an|the|our|your|it|them|bikes?|e bikes?"
                r"|ebikes?|scooters?)|storage|where (should|can|do|could) (i|we) (keep|put|park) (my|a|the|our|it|them|\w+ (bike|bikes"
                r"|bicycle|e bike|ebike|scooter)s?)"),
    ("weather", r"rain(y|ing)?|snow(y|ing)?|winter|cold (weather|days|mornings)|in the cold|freezing|ice|icy|wet|heat ?wave"
                r"|hot (weather|days)|in the heat|wind(y)?|bad weather|storms?|thunderstorms?|turbulence|weather"),
    ("gear", r"(?<!fixed )(?<!single )(?<!low )(?<!lower )(?<!high )(?<!higher )(?<!easy )(?<!easier )(?<!first )(?<!top )gear"
             r"(?! (ratio|ratios|shift\w*|chang\w*|lever|levers|stick|box|cable|cables))|helmets?|equipment|accessor(y|ies)|protective|what (should|do) i (need to )?wear|what to wear"
             r"|lights|reflective|reflectors?"),
    ("how_it_works", r"how (does|do) (an? |the )?(\w+ ){0,3}(work|fly|stay up|stay in the air|float)|how (it|they|this) works?"
                     r"|what makes (an? |the )?(\w+ ){0,2}(fly|float|go)|why (do|does|can) (an? |the )?(\w+ ){0,2}(fly|float|stay up)"),
    ("learn", r"learn(ing)? (to|how to) ride|teach(ing)? (my|a|our) (\w+ ){0,2}to ride|never learned to ride"),
    ("cabin", r"balcon(y|ies)|inside cabins?|interior cabins?|ocean ?view( cabins?| rooms?)?|staterooms?"
              r"|(which|what) (kind of |type of |sort of )?(cabin|room)s? (should|to|is|do)|(best|good) (cabin|room)s? (on|for)"),
    ("pros_cons", r"pros and cons|advantages and disadvantages|benefits and (drawbacks|downsides|disadvantages|risks)"
                  r"|upsides and downsides|good and bad"),
    ("alternatives", r"alternatives?|instead of (a |my |the )?(car|driving|flying|plane)|other than (driving|flying)"
                     r"|besides (driving|flying)|without a car|car ?free|(give|giving) up (my|the|a) car"),
    ("downsides", r"downsides?|disadvantages?|cons|drawbacks?|negatives?|bad (thing|things|side)|problems? with|worst (thing|part)s?"),
    ("worth", r"(is|are) (it|they|that|this|(\w+ ){0,2}\w+) (really |actually )?(practical|realistic|viable|sensible)|worth (it|buying|getting|the money|the cost|the price|the investment|the extra|taking|trying|considering|owning|having)"
              r"|good investment|is it worth"),
    ("safety", r"safe|safer|safest|safety|safely|unsafe|dangerous|danger|risky|risks?|accidents?|crash(es)?|injur(y|ies)|secure"
               r"|precautions?|pickpocket\w*|scams?|harass\w*|crime|(alone|late) at night|at night (alone|by myself)"
               r"|travel(l?ing)? alone|by myself|as a woman|rip(ped)? off|overcharg\w*|legit(imate)?|unlicensed"),
    ("cost", r"costs?|costing|expensive|cheap|cheaper|cheapest|cheaply|inexpensive|affordable|afford|prices?|pricey|pricing"
             r"|how much (?!(time|longer|faster|luggage|weight|stuff|can i (carry|bring|take)))|budget|save money|saving money|spend"
             r"|split(ting)? (the )?(gas|costs?|fuel|bill|money|fares?|tolls?)|gas money"),
    # "why do I feel pushed back when the car speeds up?" and "why do I fall asleep on the train?" are about the
    # rider, not a case for the mode, so a bare "why do i" is not a benefits ask ("why do i need" still is).
    ("benefits", r"benefits?|advantages?|pros|perks?|upsides?|good (idea|option|choice|way)|reasons? (to|for|why)"
                 r"|why (should|would) (i|we|people|you|anyone)|why do (we|people|you|anyone)|why do i need"
                 r"|what is (good|great|nice) about|plus side"),
    ("health", r"exercise|healthy|healthier|health|fitness|calories|lose weight|weight loss|good for you"),
    ("decide", r"^((so|then|and|but) )?should (i|we) (get|buy|take|use|try|ride|rent|book|switch to|consider|start|go with"
               r"|choose|own)|(would|do) you recommend|(is it|it is|is that|would it be|would that be|will it be) (a )?(good"
               r"|smart|wise|bad|great|sensible) (idea|choice|move|decision)|(is it|it is|would it be) (smart|wise|sensible) to"
               r"|(does|would|do) (it|that) (really )?make sense|do you think (i|we) should"),
    ("opinion", r"what do you think (of|about)|your (opinion|thoughts|take|view) on|how do you feel about|thoughts on"),
    # A parking or speeding ticket is a fine, not a fare (pybot/knowledge/transport/driving.py).
    ("tickets", r"(?<!parking )(?<!speeding )(?<!traffic )(?<!camera )tickets?|how (do|can|should|would) (i|we|you) pay"
                r"|pay(ing)? (for|with|by|on)|(bus|train|rail|metro|subway|transit"
                r"|monthly|weekly|day|travel|commuter) pass(es)?|book(ing)? (\w+ )?(in advance|ahead|early)|in advance|ahead of time"
                r"|reserv(e|ed|ation|ations)|contactless|tap (in|on|my|your|a)|travel cards?|transit cards?|validat\w*"
                r"|exact change|cash|credit cards?|debit cards?|apple pay|google pay"),
    ("sleep", r"sleep(ing)?|nap|napping|get some rest|comfortable|comfort"),
    ("packing", r"pack|packing|what (should|do) (i|we) (bring|take)|what to (bring|take)|essentials"),
    ("productive", r"productive|productivity|make use of|use (the|my|that) time|pass the time|kill time|bored|boredom"
                   r"|entertain(ed|ing)?|what (can|should|could) i do (on|during|while)"),
    ("first_time", r"first (time|trip|ride|flight|journey)|first ever|never (been on|taken|ridden|used|tried|flown|done|traveled|travelled|rode)"
                   r"|new to|beginners?|newbie|what (should|do) (i|we) (need to )?(know|expect)|what to expect|getting started|get started"
                   r"|how (do|does|can|should|would) (i|we|you|one|someone) (use|ride|take|catch|board|get on|navigate|start|begin|go about)"
                   r"|how to (use|ride|take|catch|board|navigate)|what is it like|(read|reading|understand) (a|the) (\w+ )?map"
                   r"|how (do|will|can) (i|we|you) know (when|where|which)|which (direction|platform)"
                   r"|(is it|it is) (hard|difficult|easy|tricky|scary) to (drive|ride|use|learn|get used to|handle|park)"
                   r"|how (hard|difficult|easy) is it to (drive|ride|use|learn|handle|park)"
                   r"|find(ing)? (people|someone|others|riders|coworkers|colleagues|neighbors|neighbours|partners?|a partner"
                   r"|buddies|a buddy|a group|a (carpool|car pool|vanpool|ride ?share))"),
    ("tips", r"tips|advice|hacks?|tricks|pointers|anything (i|we) should know|things to know"
             r"|keep in mind|make the most of|best practices"),
]

# An aspect a mode has no cell for may borrow these, in order. "Should I get an e-bike?" is best
# answered by a worth-it verdict, then by both sides, then by the upside alone.
FALLBACK = {"tips": ("first_time",), "first_time": ("tips",), "learn": ("first_time",), "how_it_works": ("first_time",),
            "worth": ("benefits",), "health": ("benefits",), "packing": ("tips",), "history": ("records",),
            "decide": ("worth", "pros_cons", "benefits"), "opinion": ("worth", "benefits")}

# Generic asks ("any tips?", "what should I know?") take a situational aspect from the context
# when there is one: "Flying with my dog next week, any advice?" is a pets ask.
GENERIC = frozenset(("tips", "first_time"))
SITUATIONAL = ("motion_sickness", "ears", "pets", "kids", "luggage", "weather", "safety", "first_time", "security", "eco",
               "sleep", "packing", "productive", "food")

# Aspects read only from the ask clause, never from the context. Not "alternatives": "I'm looking
# for an alternative to driving. What options do I have?" asks for them in the context (val -0.005
# when it was read from the ask alone).
ASK_ONLY = frozenset(("decide", "opinion"))

# Asks other modules answer when no mode has a cell: named in the ask clause with no cell, these
# end the search instead of falling through to a later aspect. "What size bike does my son need?"
# is not a kids-on-a-bike ask, and "Is it worth keeping full coverage on my car?" is not asking
# whether a car is worth owning (pybot/knowledge/vehicles/ answers both).
NO_FALLTHROUGH = frozenset(("size", "choose", "insurance", "fees"))

# Superlative -> key of a mode's "records" cell. History asks ("the first car") read "oldest".
RECORD_KEYS = [("fastest", r"fastest|quickest"), ("busiest", r"busiest|most crowded"),
               ("biggest", r"biggest|largest|most stations"), ("longest", r"longest"), ("oldest", r"oldest"),
               ("deepest", r"deepest"), ("popular", r"best ?selling|most (popular|sold)")]

# Health asks are not about travel safety: "Is it safe to fly while pregnant?"
_HEALTH = re.compile(r"\b(pregnan\w*|surgery|blood clots?|ear infection|covid|flu|a cold|heart condition|medical condition)\b")
# In a lane-rule ask, "by myself" or "alone" counts the people in the car: "Can I use the carpool lane by myself in
# an EV?" is answered by the HOV entries in knowledge/transport/road_rules.py, not by how safe EVs are or by the
# general traffic-law cell.
_LANE_RULE = re.compile(r"\b(carpool|car pool|hov|diamond|high occupancy) lanes?\b")
_SAFE_WORD = re.compile(r"\b(safe|safer|safest|safety|safely|unsafe|dangerous|danger)\b")
# A mode right after these is the one the user is moving away from: "instead of driving".
_ALT = re.compile(r"\b(instead of|rather than|than|compared (to|with)|versus|vs|switch(ing)? from|moving from|no longer|not"
                  r"|stop(ped)?|quit|without|over)( (just|taking|using|driving"
                  r"|riding|owning|having|buying|getting|renting|a|an|the|my|our|regular|normal|conventional|traditional|gas"
                  r"|standard|ordinary))*\s*$")
# Facts only a live feed knows: fares, timetables, delays, which line goes where.
_LIVE = re.compile(r"\b(fares?|timetables?|schedules?|(next|last) (bus|train|tram|ferry|flight|subway|metro|shuttle)"
                   r"|what time (does|is|do)|when (does|is|do) the (next|last|first)|running (late|on time|today|now)|on time"
                   r"|delay(s|ed)?|cancel(l)?ed|strikes? (today|tomorrow|this week)|traffic (like|today|right now|now|report)"
                   r"|current traffic|road closures?|which (bus|train|tram|line|subway|metro|route|ferry) (should|do|does|goes|go|to|can|will)"
                   r"|what (bus|train|line|route|ferry) (goes|should|do|to)|how (do|can|should) i get (to|from)|directions"
                   # fare hunting: "I want to find cheap flights. Any tips?" (knowledge/travel/booking.py)
                   r"|cheap(est|er)? (flights?|airfares?|plane tickets?|air tickets?)|airfares?|flight deals?"
                   r"|deals? on (a )?flights?|(find|finding|search(ing)? for|look(ing)? for) (a |the )?"
                   r"(cheap(est)? |good |best )?flights?)\b")
# Place words that make the shared live test fire ("in my city") but leave general advice useful.
_PLACE = re.compile(r"\b(near me|nearby|nearest|closest|around here|in town|downtown|city cent(er|re)s?|town cent(er|re)"
                    r"|in (my|our|the) (area|city|town|neighbou?rhood|region|state)|(my|our) (city|town|area|neighbou?rhood)|local)\b")
# "What makes a good rain jacket for walking to work?": choosing the garment, which fashion's shopping
# rows answer; the weather cell only says to wear one.
_GARMENT_BUY = re.compile(r"(?:^| )(?:what makes a good|good|best|recommend|which|look for in|choose|choosing|buy|buying"
                          r"|pick) (?:an? |some |the )?(?:\w+ ){0,2}(?:rain ?jackets?|rain ?coats?|jackets?|coats?|ponchos?"
                          r"|umbrellas?|rain boots|boots|shoes|sneakers|gloves|parkas?)(?= |$|\?)")
# A mode right after these is the one the user means to use: "thinking of taking the bus".
_INTENT = re.compile(r"\b(take|taking|took|ride|riding|rode|use|using|try|trying|catch|catching|board|boarding|hop on|book|booking"
                     r"|buy|buying|bought|get|getting|rent|renting|hire|hiring|considering|consider|thinking of|thinking about"
                     r"|planning to|switch to|switching to|start|starting|commute by|commuting by|travel by|traveling by"
                     r"|travelling by|go by|going by|fly|flying|order|ordering|call|calling|on|by)( (a|an|the|my|our|some|\w+))?\s*$")
# "Flying to Denver next week, any tips?" asks about the trip; "taking the bus to work" does not.
_DESTINATION = re.compile(r"^( (out|off|back|over|down|up))? to (?!(work|school|class|classes|the office|my office|the airport|the station|campus|college"
                          r"|uni|university|home|the first time|my first|first|a first|commut\w*)\b)[a-z]")
# Records answer world-level asks; "the oldest subway in the US" is about somewhere else.
# Brands, makers and airlines are not a record holder: "the most popular car brands" is not the best-selling car
# and "the biggest airlines" is not the biggest plane (pybot/knowledge/lists/transport_kinds.py lists them).
_NOT_RECORD = re.compile(r"\b(airlines?|brands?|makers?|manufacturers?|companies|company|carmakers?|automakers?)\b")
_WORLD = re.compile(r"\b(world|ever|earth|of all time|in history|globally|planet)\b")
_SCOPED = re.compile(r"\b(in|of|across|around) (the )?[a-z]+")
_CARRIED = re.compile(r"\b(take|bring|carry|taking|bringing|carrying|put|load|with) (my|a|our|the|an|his|her)( \w+)?\s*$")

SCORE = 0.70


def _rx(body):
    return re.compile(r"(?<![a-z0-9])(?:%s)(?![a-z0-9])" % body)


_ASPECT_RX = [(name, _rx(body)) for name, body in ASPECTS]
_RECORD_RX = [(key, _rx(body)) for key, body in RECORD_KEYS]

_MODES = None
_BY_ID = None


def _load():
    global _MODES, _BY_ID
    if _MODES is not None:
        return
    modes, by_id = [], {}
    for mod in registry.data_modules("pybot.knowledge.transport"):
        for raw in getattr(mod, "MODES", ()):
            m = dict(raw)
            # Longest fragment first: alternation takes the first that matches ("flying out" over "flying").
            m["_names"] = _rx("|".join(sorted(m["names"], key=len, reverse=True)))
            m["_not"] = _rx("|".join(m["not"])) if m.get("not") else None
            m["_need"] = _rx("|".join(m["need"])) if m.get("need") else None
            m["_unless"] = _rx("|".join(m["unless"])) if m.get("unless") else None
            m["_unless_ok"] = _rx("|".join(m["unless_ok"])) if m.get("unless_ok") else None
            modes.append(m)
            by_id[m["id"]] = m
    _BY_ID = by_id
    _MODES = modes


def _keywords():
    _load()
    out = set()
    for m in _MODES:
        out.update(m.get("keywords", ()))
    return frozenset(out)


def find_modes(text):
    """[(start, end, mode id)] for every mode named in `text`, overlaps resolved: the longer
    name wins ("electric bike" is an e-bike, not a bike), then the earlier one."""
    _load()
    spans = []
    for order, m in enumerate(_MODES):
        if m["_not"] is not None and m["_not"].search(text):
            continue
        if m["_need"] is not None and not m["_need"].search(text):
            continue
        if m["_unless"] is not None and m["_unless"].search(text) and not (m["_unless_ok"] and m["_unless_ok"].search(text)):
            continue
        for x in m["_names"].finditer(text):
            spans.append((x.start(), x.end(), order, m["id"]))
    spans.sort(key=lambda s: (-(s[1] - s[0]), s[0], s[2]))
    kept = []
    for s in spans:
        if all(s[1] <= k[0] or s[0] >= k[1] for k in kept):
            kept.append(s)
    kept.sort()
    return [(s[0], s[1], s[3]) for s in kept]


def find_aspects(text):
    """Aspect names found in `text`, in ASPECTS (priority) order."""
    return [name for name, rx in _ASPECT_RX if rx.search(text)]


def _record_key(text):
    for key, rx in _RECORD_RX:
        if rx.search(text):
            return key
    return None


def _cell(mode, aspect, text):
    """(reply, aspect used) for this aspect on this mode, or (None, None). Borrowed aspects are
    tried in FALLBACK order, then their own fallbacks."""
    queue, i = [aspect], 0
    while i < len(queue):
        a = queue[i]
        i += 1
        queue.extend(b for b in FALLBACK.get(a, ()) if b not in queue)
        if a == "records":
            records = mode.get("records") or {}
            key = "oldest" if aspect == "history" else _record_key(text)
            if key and records.get(key) and not _NOT_RECORD.search(text) and (_WORLD.search(text) or not _SCOPED.search(text)):
                return records[key], a
        elif a == "pros_cons" and not mode.get("pros_cons"):
            pros, cons = mode.get("benefits"), mode.get("downsides")
            if pros and cons:
                return "Pros: %s Cons: %s" % (_first(pros), _first(cons)), a
        elif mode.get(a):
            return mode[a], a
    return None, None


def _first(text):
    """The first sentence of a cell (its first wording when it has several)."""
    if not isinstance(text, str):
        text = text[0]
    i = text.find(". ")
    return text if i < 0 else text[:i + 1]


def _ranked(turn, found, focus_ids, aspect):
    """Modes the ask may be about, best first: not one being dropped ("instead of driving"), one
    named in the ask clause, one the user means to use ("taking the bus"), then the latest named.
    Only the first may be a dropped mode or, for luggage asks, a bike or scooter being carried
    ("my bike on the train" is luggage on the train); the rest are fallbacks when the first has
    no cell ("the ferry terminal with my car" asks about the ferry)."""
    text = turn.text
    keys = {}
    for start, end, mid in found:
        before = text[max(0, start - 40):start]
        carried = aspect == "luggage" and bool(_CARRIED.search(before)) and bool(_BY_ID[mid].get("carried"))
        key = (not carried, not _ALT.search(before), mid in focus_ids, bool(_INTENT.search(before)), start)
        if mid not in keys or key > keys[mid]:
            keys[mid] = key
    order = sorted(keys, key=lambda mid: keys[mid], reverse=True)
    return order[:1] + [mid for mid in order[1:] if keys[mid][0] and keys[mid][1]]


class TransportModes(object):
    name = "transport_modes"
    priority = 2

    def __init__(self):
        self.keywords = _keywords()

    def warm(self):
        _load()

    @staticmethod
    def _trip(turn, found, mid):
        """True when a generic ask is really about a destination: a known place in the message, or
        the mode followed by "to <somewhere>" that is not a commute ("flying to Denver")."""
        if _find_places is not None and any(not adj for _, _, adj, _ in _find_places(turn)):
            return True
        return any(m == mid and _DESTINATION.search(turn.text[end:end + 40]) for _, end, m in found)

    def propose(self, turn, ctx):
        text = turn.text
        if _LIVE.search(text) or (is_live(turn) and not _PLACE.search(text)):
            return []
        found = find_modes(text)
        if not found:
            return []
        focus = turn.focus or text
        focus_ids = set(mid for _, _, mid in find_modes(focus))
        focus_aspects = find_aspects(focus)
        if focus_aspects and all(a in GENERIC for a in focus_aspects):
            context = [a for a in find_aspects(text) if a in SITUATIONAL and a not in focus_aspects]
            order, from_focus = [(a, False) for a in context] + [(a, True) for a in focus_aspects], True
        elif focus_aspects:
            # A specific ask we have no cell for ("carpool safety tips") gets no answer, not a generic one.
            order, from_focus = [(a, True) for a in focus_aspects if a not in GENERIC], True
        else:
            # Verdict asks only count in the ask clause: "thinking of getting a bike, which kind?" is not one.
            order, from_focus = [(a, False) for a in find_aspects(text) if a not in ASK_ONLY], False
        if not order:
            return []
        modes = set(mid for _, _, mid in found)
        comparison = turn.qtype == "comparison" and len(modes) > 1
        lane_rule = bool(_LANE_RULE.search(text)) and not _SAFE_WORD.search(text)
        for aspect, direct in order:
            if aspect == "safety" and (_HEALTH.search(text) or lane_rule):
                return []
            if aspect == "weather" and _GARMENT_BUY.search(text):
                return []
            reply = None
            for mid in _ranked(turn, found, focus_ids, aspect):
                if aspect in GENERIC and mid not in focus_ids and self._trip(turn, found, mid):
                    return []
                if lane_rule and aspect == "rules" and mid != "carpool":
                    continue
                reply, used = _cell(_BY_ID[mid], aspect, focus if from_focus else text)
                if reply is not None:
                    break
            if reply is None:
                if direct and aspect in NO_FALLTHROUGH:
                    return []
                continue
            borrowed = used != aspect
            reply = pick(ctx.rng, reply)
            if turn.qtype != "yesno" and reply.startswith("Yes, "):
                reply = cap(reply[5:])
            score = SCORE + (0.04 if mid in focus_ids else 0.0) + (0.02 if direct else -0.02) - (0.03 if borrowed else 0.0)
            if comparison:
                score = 0.5
            return [Candidate(reply, round(score, 3), self.name, "%s.%s" % (mid, used))]
        return []


MODULE = TransportModes()
