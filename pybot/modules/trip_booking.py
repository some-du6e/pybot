"""Help with booking a trip (task #241): "Can you help me book a hotel in Rome?", "I need to rent a car
for my trip to Denver. Can you help?", "Can you help me book a flight to London next month?".

The live module answers these with "I can't make bookings, but Booking.com...", and the fallback with a
generic fare or stay tip that never names the place. References in the pool offer to help and ask for
the missing details, and on dev that shape won ("Happy to help you find a flight to Paris..." went from
0.58 to 0.82, knowledge/travel/booking.py). So this module offers help, names the destination from the
message, gives one concrete tip (the place's own stay cell when the destinations tables have one) and
asks for the dates and details a booking needs. It never claims to make the booking itself.

Only explicit requests for help count ("can you help me...", "help me find...", "could you book..."):
"I need to book a hotel in London. Any recommendations?" keeps the destinations module's hotels cell.
"Find a flight" asks stay with travel.booking.find_flight."""

import re

from ..core.types import Candidate
from ..knowledge.travel.booking import _NOT_DEST, destination
from . import travel_destinations as td

SCORE = 0.86  # just above the live module's "I can't make bookings" pointer (0.85)

_REQUEST = re.compile(r"\b(?:(?:can|could|would|will) you(?: please)?(?: help(?: me| us)?)?(?: to)?"
                      r" (?:book|reserve|find|rent|get|arrange|look for|search for|plan|organize)"
                      r"|help (?:me|us)(?: to)? (?:book|reserve|find|rent|get|arrange|look for|search for|choose|pick)"
                      r"|(?:can|could|would|will) you help(?: me| us)?(?: out)?(?: with)?\b"
                      r"|(?:i|we) (?:need|would like|want|could use) (?:some )?help (?:with |to |finding |booking )?"
                      r"|(?:can|could|would|will) you(?: please)? (?:create|make|plan|put together|build|draw up|write)"
                      r"(?: me| us)? (?:a|an|my|our)(?: \w+)? itinerar)")

# (kind, pattern on the normalized text); the first kind that matches wins.
_KINDS = [
    ("itinerary", re.compile(r"\b(?:itinerar(?:y|ies)|plan (?:out )?(?:my|our|the) (?:trip|days|vacation|holiday|visit)"
                             r"|(?:day by day|daily) (?:plan|schedule))\b")),
    ("tour", re.compile(r"\b(?:book|reserve|find|get) (?:a |an |some |me a |us a )?(?:guided |walking |food |"
                        r"boat |bus |day |city |private )?(?:tours?|excursions?)\b")),
    ("cruise", re.compile(r"\bcruises?\b")),
    ("package", re.compile(r"\b(?:package deals?|vacation packages?|holiday packages?|travel packages?|"
                           r"(?:a |an )?all inclusive (?:package|deal)s?|packages?)\b")),
    ("car", re.compile(r"\b(?:rent(?:ing)? (?:a |an )?(?:car|suv|van|vehicle)|rental cars?|car rentals?|"
                       r"hire (?:a )?car|car hire)\b")),
    ("hotel", re.compile(r"\b(?:hotels?|motels?|hotel rooms?|accommodations?|lodging|(?:a )?place to stay|"
                         r"places to stay|somewhere to stay|airbnbs?)\b")),
    ("flight", re.compile(r"\b(?:book|booking|reserve|buy|purchase)(?: me| us)? (?:a |an |my |our |the |two |"
                          r"some )?(?:cheap |round trip |one way |return |direct )?(?:flights?|plane tickets?|"
                          r"airline tickets?|plane seats?)\b")),
]

# Not a trip booking: dinner tables, appointments, events, and complaints about a stay.
_SKIP = re.compile(r"\b(?:restaurants?|dinner|lunch|table for|appointments?|doctor|dentist|haircut|vet|"
                   r"concerts?|tickets? (?:for|to) (?:a |the )?(?:show|game|concert|match|movie|musical)|"
                   r"movie|wedding venue|party room|meeting room|conference room|escape room|"
                   r"cancel\w*|refund\w*|complain\w*|lost|dirty|noisy|bed ?bugs|check ?out time|"
                   r"room service|roommate\w*|my room|bedroom|living room|bathroom|chat ?room|classroom|"
                   r"room for (?:dessert|improvement|error)|insurance|points|miles|loyalty)\b")

_KIND_WORDS = frozenset("""hotel hotels motel motels room rooms accommodation accommodations lodging stay
    airbnb airbnbs resort resorts flight flights plane airline car cars suv van vehicle rental rent hire
    cruise cruises tour tours excursion excursions package packages itinerary itineraries plan schedule""".split())

_IN_PLACE = re.compile(r"\b(?:in|near|to|around|visit|visiting|explore|exploring)\s+(?:the\s+)?"
                       r"([A-Z][A-Za-z'-]+(?: [A-Z][A-Za-z'-]+){0,2})")

_HOLIDAY = re.compile(r"(?:New Year|Spring Break|Labor Day|Memorial Day|Valentine|Halloween|Mother|Father|"
                      r"Independence Day|Fourth|July|Easter|Christmas|Thanksgiving)")

# The message already says how long the trip is: "three days in Rome", "a week in Lisbon".
_DAYS = re.compile(r"\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|a|one|two) (?:days?|nights?|weeks?)\b"
                   r"|\bweekend\b")

_SITE_STAY = ("Google Hotels or Booking.com let you compare prices, ratings and locations on a map, and a "
              "free-cancellation rate keeps your plans flexible.")


def _place_name(turn):
    """The destination as the user wrote it ("Rome", "New York City"), or ""."""
    name = destination(turn)
    if name:
        return name
    for m in _IN_PLACE.finditer(turn.raw or ""):
        words = m.group(1).split()
        while words and words[-1].lower() in _NOT_DEST:
            words.pop()
        if words and words[0].lower() not in _NOT_DEST and not _HOLIDAY.match(" ".join(words)):
            return " ".join(words)
    return ""


def _stay_cell(turn):
    """First sentence of the destinations table's hotels or stay cell for the place named, or ""."""
    for _, pid, adj, _ in td.find_places(turn):
        if adj:
            continue
        for aspect in ("hotels", "stay"):
            text, _, direct = td._cell(pid, aspect)
            if text and direct:
                first = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text.strip(), 1)[0]
                # "Happy to help you find a hotel in Rome. In Rome, stay..." names the place twice.
                lead = re.match(r"In [A-Z][^,]{0,30}, (?=[a-z])", first)
                if lead:
                    first = first[lead.end()].upper() + first[lead.end() + 1:]
                return first if first.endswith((".", "!", "?")) else first + "."
    return ""


def _plan_cell(turn):
    """The destinations table's how-long cell for the place named (what fits in a first visit), or "".
    A city folded into its country ("Bangkok" in Thailand) gets its own plan when it has one."""
    places = td.find_places(turn)
    for _, pid, adj, _ in places:
        if not adj:
            _, text = td.city_cell(places, pid, "duration")
            if text:
                return text.strip()
            text, _, direct = td._cell(pid, "duration")
            if text and direct:
                return text.strip()
    return ""


def compose(kind, turn, where):
    at = " in " + where if where else ""
    to = " to " + where if where else ""
    if kind == "itinerary":
        plan = _plan_cell(turn) or ("Start with your dates and three or four must-sees, then group sights by "
                                    "neighborhood so each day stays in one area, with one or two big things a day and "
                                    "free time around them.")
        ask = "What do you most want to see?" if _DAYS.search(turn.text) else \
            "How many days do you have, and what do you most want to see?"
        return "Happy to help you plan your trip%s. %s %s" % (to, plan, ask)
    if kind == "hotel":
        tip = _stay_cell(turn) or _SITE_STAY
        return ("Happy to help you find a hotel%s. %s What dates are you going, what's your budget per night, "
                "and what would you like to be close to?" % (at, tip))
    if kind == "flight":
        return ("Happy to help you book a flight%s. Compare fares for your dates on Google Flights or Skyscanner, "
                "which show every airline and the cheapest days, then book directly with the airline, which makes "
                "changes and refunds easier. Which city are you flying from, and what dates do you have in mind?" % to)
    if kind == "car":
        return ("Happy to help you rent a car%s. Kayak or Expedia compare the big rental companies for your dates, "
                "and a city branch is often cheaper than the airport counter. Bring your driver's license and a "
                "credit card, and check whether your card already covers rental insurance. What dates do you need "
                "it, and what size of car?" % at)
    if kind == "tour":
        return ("Happy to help you book a tour%s. GetYourGuide, Viator or the attraction's official website list "
                "guided tours with reviews, start times and free cancellation, and booking a few days ahead gets "
                "you the best slots. What date are you going, and would you like a small group or a private "
                "guide?" % at)
    if kind == "cruise":
        return ("Happy to help you book a cruise. First pick the region and length, like 3 to 7 nights in the "
                "Caribbean, Alaska or the Mediterranean, then compare lines: Royal Caribbean and Carnival for "
                "families and fun, Celebrity and Princess for a calmer feel. Where would you like to sail, and "
                "when?")
    return ("Happy to help you find a vacation package%s. Expedia, Costco Travel and airline vacation sites like "
            "Delta Vacations bundle flights and hotels, often for less than booking them separately; compare the "
            "total with taxes and resort fees, and check the cancellation terms. When are you going, and how many "
            "of you are traveling?" % to)


class TripBooking(object):
    name = "trip_booking"
    priority = 4
    keywords = _KIND_WORDS

    def propose(self, turn, ctx):
        text = turn.text
        if not _REQUEST.search(text) or _SKIP.search(text):
            return []
        kind = next((k for k, rx in _KINDS if rx.search(text)), None)
        if kind is None:
            return []
        if kind == "package" and not re.search(r"\b(?:vacation|holiday|trip|travel|flights?|hotels?|all inclusive|"
                                               r"cruise|resort)\b", text):
            return []
        return [Candidate(compose(kind, turn, _place_name(turn)), SCORE, self.name, "trip_booking." + kind)]


MODULE = TripBooking()
