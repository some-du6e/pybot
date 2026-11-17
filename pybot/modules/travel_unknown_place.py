"""A trip to a place the destination tables don't know (task #201): "I'm planning a trip to Vienna.
What are some popular attractions?", "I'm heading to Copenhagen for a long weekend. Where should I stay?"

Without this, such asks got the travel area default ("Book flights and stays early... Where are you
headed?", which asks where they're going right after they said it) or another area's tip (a fun-ideas
list for "the top things to do in Rio"). Here the reply names the place and gives the practical way to
answer that ask anywhere: what to look for, how locals do it, where to check. It is an honest general
answer, so it scores 0.25, below every specific module and entry, and above the fallback topics.

The place is the capitalized name after a trip word ("a trip to", "visiting", "a week in"), checked
against the destination tables (a known place is the destinations module's to answer or skip) and a
list of names that are not places. Asks it has no honest general answer for stand down: weather and
seasons, costs, safety, money, language and other facts that depend on the country."""

import re

from ..core.types import Candidate
from . import travel_destinations as td

SCORE = 0.25

# A bare ask ("Any tips?") is a trip ask only with one of these: "going to Harvard" is not a trip.
_TRIP_WORDS = frozenset("""trip trips vacation vacations holiday holidays travel traveling travelling visit visiting
    getaway honeymoon sightseeing tour touring""".split())

# Routing words: the place regex below needs one of them before the name.
_TRIP = frozenset("""trip trips vacation vacations holiday holidays travel traveling travelling visit visiting
    getaway honeymoon sightseeing tour touring weekend week days nights staying""".split())

# "a trip to Lisbon", "visiting New Orleans", "a week in Seville", "heading to Kyoto"
_NAME = r"([A-Z][a-zà-ÿ'-]+(?: (?:de |del |da |do |la |le |el )?[A-Z][a-zà-ÿ'-]+){0,2})"
_PLACE_RX = re.compile(r"\b(?:trip|vacation|holiday|getaway|honeymoon|travel(?:l?ing)?|flying|heading|going|go|"
                       r"visit(?:ing)?|tour(?:ing)?|stay(?:ing)?|days|week|weekend|nights|time)"
                       r"(?: \w+){0,2}? (?:to|in|around) " + _NAME
                       + r"|\bvisit(?:ing)? " + _NAME)

# Capitalized words after a trip word that are not places.
_NOT_PLACE = frozenset("""i i'm im my me we our you the a an it this that these those mom dad mum grandma grandpa
    granny nana aunt uncle family friends january february march april may june july august september october
    november december monday tuesday wednesday thursday friday saturday sunday christmas easter thanksgiving
    halloween google amazon target walmart costco ikea starbucks mcdonald's disney netflix uber airbnb
    expedia europe asia africa america americas""".split())

# Moving, studying or working there is not a trip; events have their own modules.
_NOT_TRIP = re.compile(r"\b(mov(e|ing) to|relocat\w*|live in|living in|study(ing)? (in|at|abroad)|college|"
                       r"university|school|job|work(ing)? (in|at|for)|interview|concert|festival|wedding|"
                       r"conference|game|match)\b")

_TEMPLATES = {
    "attractions": "{p} has plenty to see. Start with the landmark and the historic neighborhood it's best "
                   "known for, add its top-rated museum and a busy market or food hall, and save an evening for "
                   "a viewpoint at sunset or a show. A walking tour on your first day is the quickest way to "
                   "get your bearings and pick up a local guide's favorites.",
    "overview": "{p} sounds like a great trip! Plan one or two highlights a day with time to wander, book the "
                "sights that sell out ahead, and stay somewhere central near transit. A walking or food tour on "
                "day one helps you get your bearings, and the official tourism site lists events while you're "
                "there.",
    "food": "To eat well in {p}, ask what the local specialties are and try them at busy, casual spots and "
            "markets where locals line up, since a crowd means fresh food. A food tour early in the trip is a "
            "great shortcut, and set lunch menus are often much cheaper than dinner.",
    "transport": "To get around {p}, check whether the center is walkable and whether there's a metro, tram or bus "
                 "pass for visitors, which usually beats single tickets. Ride-hailing apps work in most cities, "
                 "and a rental car mainly pays off for day trips outside town.",
    "stay": "In {p}, staying central, close to the main sights or a metro or train stop, saves time and taxi "
            "fares. Compare well-reviewed hotels and apartments in the historic center or a lively neighborhood "
            "next to it, and read recent reviews for noise, cleanliness and location.",
    "culture": "To experience {p} like a local, take a walking or food tour with a local guide, browse a "
               "neighborhood market, catch a festival, game or live performance, and try a class in cooking or "
               "a local craft. Eating where locals eat and asking your hosts for tips helps too.",
    "souvenirs": "The best souvenirs from {p} are things made or grown there: a local food, sweet or drink, a craft "
                 "from a market or an artisan's shop, or something you'll use, like a scarf or ceramics. Skip the "
                 "airport shops and ask where an item was made.",
    "daytrips": "From {p}, the best day trips are usually the towns, parks or coast an hour or two away by train or "
                "bus. The tourist office, and day tours on GetYourGuide or Viator, show the most popular ones and "
                "handle the transport for you.",
    "nightlife": "For a night out in {p}, ask locals or your hotel which neighborhood has the best bars and live "
                 "music, check event listings for concerts and clubs, and start with a food or bar tour if you'd "
                 "like company. Late nights are safest with a ride-hailing app home.",
    "hiking": "For hiking near {p}, AllTrails shows trails with distance, difficulty and recent reviews, and the "
              "local park or tourist office knows conditions and closures. Start early, carry water and layers, and "
              "tell someone your route.",
}
_ALIASES = {"hotels": "stay", "crafts": "souvenirs", "shopping": "souvenirs", "etiquette": "culture",
            "hidden": "attractions", "romantic": "attractions", "kids": "attractions", "photo": "attractions",
            "wildlife": "attractions"}
_BARE = re.compile(r"^(any )?(tips|advice|ideas|suggestions|recommendations|thoughts)( for me)?( \?)?$"
                   r"|^what (should|do) (i|we) (know|keep in mind)\b|^what (should|can) (i|we) (do|see) there\b"
                   r"|^where should (i|we) (go|start)\b|^(can|could) you help( me)?( plan( it| my trip)?)?( \?)?$")


def place_name(turn):
    """The capitalized place after a trip word that the tables don't know, or ""."""
    raw = turn.raw or ""
    for m in _PLACE_RX.finditer(raw):
        name = (m.group(1) or m.group(2) or "").strip(" .'-")
        words = name.split()
        while words and words[-1].lower() in _NOT_PLACE:
            words.pop()
        if words and words[0].lower() not in _NOT_PLACE:
            return " ".join(words)
    return ""


class UnknownPlace(object):
    name = "travel_unknown_place"
    priority = 0
    keywords = _TRIP | frozenset(("going", "heading", "visit", "flying"))

    def propose(self, turn, ctx):
        if _NOT_TRIP.search(turn.text):
            return []
        name = place_name(turn)
        if not name:
            return []
        focus = turn.focus or turn.text
        if td._LIVE.search(focus) or td._SKIP_FOCUS.search(focus) or td._DEFINE_FOCUS.search(focus):
            return []
        aspect = td.find_aspect(focus)
        if aspect is None and _BARE.search(focus) and turn.wordset & _TRIP_WORDS:
            aspect = "overview"
        key = _ALIASES.get(aspect, aspect)
        text = _TEMPLATES.get(key)
        if not text:
            return []
        # A place the tables know ("Berlin" is Germany's) is the destinations module's whenever it has a
        # cell for the ask; only a missing cell leaves the ask here.
        known = [pid for _, pid, adj, key_ in td.find_places(turn) if not adj and key_ == name.lower()]
        if known and td._cell(known[0], aspect)[0]:
            return []
        return [Candidate(text.format(p=name), SCORE, self.name, "unknown_place." + key)]


MODULE = UnknownPlace()
