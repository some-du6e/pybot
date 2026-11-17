"""Live and local asks: say where to check, plus one useful tip.

understanding/live.py decides whether a message asks for facts we can not know (the
weather today, the next bus, a store's hours, events near me, ticket availability). This
module picks what the user needs from the tables in pybot/live/ (NEEDS lists, format in
pybot/live/__init__.py) and answers with where to look it up and one concrete tip, without
inventing times, prices or local names. References for these asks usually make facts up,
so an honest, useful pointer beats them; a live ask with no matching need keeps the
fallback's ask-for-details reply.
"""

import re

from ..compose.text import pick
from ..core import registry
from ..core.types import Candidate
from ..understanding.live import is_live, live_shape, near_user
from ..understanding.live_sports import KEYWORDS as _TEAM_WORDS

SCORE = 0.85
# A general ask with a live shape ("Are banks usually open on Saturdays?", "What channel is the
# Super Bowl usually on?") wants the usual answer, so the pointer only backs it up: above the
# fallbacks, below any topical answer.
GENERAL_SCORE = 0.28

# Words that can start a live ask; the router runs this module only when one is present.
KEYWORDS = frozenset("""
    weather forecast forecasts forecasted temperature temperatures rain raining rainy snow snowing
    snowfall storm storms hurricane tornado wind windy sunny umbrella raincoat jacket coat wear uv
    pollen air sunset sunrise sun hot cold warm chilly humid outside
    traffic bus buses train trains tram subway metro ferry flight flights plane airline airlines
    airfare fare fares ticket tickets taxi uber lyft cab ride parking park gas petrol bike lanes
    carpool carpooling carpooling commute route downtown center centre airport delayed delays late
    running schedule timetable next last fastest quickest
    events event festival festivals concert concerts gig gigs show shows showing showtimes playing
    movie movies cinema theater theaters theatre musical musicals broadway game games match matches
    team tv channel netflix hulu disney prime hbo peacock paramount stream streaming watch
    play school adoption adopt market markets fair fairs parade fireworks happening upcoming
    sale sales deal deals discount discounts open opening close closing hours stock size medium
    small large return returns refund exchange policy shipping ship delivery deliver offer sell
    carry accept provide admission price prices cost costs book booking reservation sold available
    rate stocks bitcoin crypto news
    won winning score scores results standings release released season out lineup headlining performing
    track tracking order package parcel refund hotel hotels reserve reservation appointment schedule
    busy wait waits line queue crowded closed visiting
    surf waves swell tide tides water sea ocean lake ski slopes resort resorts lifts fishing roads road icy
    closures parade parades fair fairs job career tryouts tryout auditions audition registration signups
    lessons lesson teacher teachers tutor tutors instructor studio studios shot shots flu vaccine vaccines
    booster emergency er urgent hospital touring tour yet ballet dance pottery piano
    near nearby nearest closest around local town city area neighborhood neighbourhood restaurant
    restaurants bar bars pub cafe cafes coffee pizza food hike hiking trail trails gym gyms class
    classes yoga groups group club clubs volunteer volunteering doctor doctors dentist vet
    recycling plumber electrician amusement theme lines projects
    station stations stop stops shuttle shuttles rent rental rentals hire bikes scooter scooters driving
    highway highways freeway interstate construction
    today tonight tomorrow weekend week now currently soon yesterday night
""".split()) | frozenset("""
    high low highs lows humidity humid muggy dew heat heatwave frost frosty freeze cloudy cloud clouds overcast
    sky skies clear stargazing stars meteor aurora northern southern lights dark dusk sundown nightfall supposed
    strike strikes walkout bridge bridges tunnel tunnels long
    court courts tennis basketball pickleball volleyball badminton squash field fields pitch skate skatepark
    pickup pick drop pool pools swim swimming lap aquatic golf driving range ranges tee topgolf league leagues
    race races 5k 10k marathon marathons triathlon runs trot escape room rooms bowling bowl arcade arcades
    minigolf putt laser kart karts karting trampoline rink rinks skating axe paintball batting climbing bouldering
    karaoke jazz blues piano nightlife nightclub nightclubs club pub pubs brewery breweries taproom taprooms wine
    cocktail rooftop dive speakeasy dancing happy
    dog dogs puppy puppies pet pets cat cats kitten groomer groomers grooming sitter sitters sitting walker walkers
    kennel kennels boarding daycare shelter shelters rescue rescues humane spca friendly leash training trainer
    childcare babysitter babysitters babysitting nanny nannies preschool preschools nursery camp camps prek
    library libraries storytime story garden gardens allotment allotments plots
    repair repairs fix fixed cracked broken screen cobbler tailor tailors alterations hemmed cleaners
    passport photo photos dmv license post office ups fedex usps atm atms cash bank banks charger chargers charging
    supercharger thrift thrifting consignment vintage goodwill garage yard estate antique motel motels hostel
    hostels inn stay accommodation accommodations lodging vacancy vacancies
    job jobs hiring openings internship internships coworking co working desk desks urgent walk clinic clinics
    comedy standup stand comedian comedians improv mic mics mike poetry slam trivia quiz bingo networking mixer
    mixers museum museums gallery galleries exhibit exhibits exhibition exhibitions planetarium zoo zoos aquarium
    aquariums wildlife safari workshop workshops
    outage outages power blackout blackouts electricity internet wifi wi fi down schools closings closures delay
    price eggs milk groceries grocery expensive here distance
    youtube instagram facebook whatsapp discord gmail google tiktok snapchat spotify twitter reddit amazon steam
    roblox chatgpt outlook zoom slack icloud verizon comcast xfinity spectrum starlink paypal venmo lyft doordash
    site website app server servers
    bistro bistros steakhouse steakhouses buffet buffets deli delis gastropub tapas noodle sushi tea juice smoothie ice
    cream gelato dessert donut doughnut bagel crepe dumpling taco ramen pho curry kebab falafel bbq barbecue seafood
    wing wings chicken creperie patisserie taqueria trattoria brasserie eateries eatery dining fast drive thru vegan
    vegetarian halal kosher thai indian chinese mexican italian japanese korean vietnamese greek french mediterranean
    organizer organizers organiser maid maids pest exterminator painter painters lawn landscaping gardener gardeners
    tree hvac appliance junk inspector designer plowing chimney roofing handyman
    picnic scenic waterfall waterfalls botanical viewpoint lookout nature bird birdwatching bookstore bookstores
    bookshop florist florists flower rent hire car van truck enterprise hertz avis zipcar turo haul wheelchair
    accessible accessibility paratransit mobility commuter
    salon salons barber barbers barbershop hairdresser stylist nail nails spa spas massage waxing lash brow haircut
    manicure pedicure facial laundromat laundromats laundry wash detailing blood plasma donate church churches mosque
    synagogue temple temples worship mass parish congregation gurdwara district community social senior housing legal
    financial pantry bills utilities apartment apartments homes houses condo flat townhouse roommate live home house
    property real estate coach coaches counselor counselors counseling therapist therapists support grief aa na crisis
    psychiatrist psychologist mental kayak kayaking canoe canoeing paddleboard paddleboarding paddle rafting jet ski
    snorkel snorkeling scuba fishing fish guide guides sightseeing walking
""".split()) | _TEAM_WORDS


# A live place search that no table names ("Is there a laundromat near me?", "Any good bistros in my
# area?") still gets a where-to-look pointer rather than the fallback's ask for details; a place cue
# alone ("What's the crime rate in my area?") is not a place search.
NEARBY_SCORE = 0.8
NEARBY_ID = "places.nearby.general"
NEARBY = [
    "I can't see where you are, but a quick Google Maps search shows the ones near you with reviews, hours and "
    "directions, and your city's website or local Facebook and Nextdoor groups are good for anything run by the "
    "community. A quick call confirms the details before you go.",
]
_PLACE_ASK = re.compile(r"(?:^| )(?:(?:is|are) there (?:a|an|any|some)|where (?:is|are|can (?:i|we) (?:find|get|go|buy|take)"
                        r"|should (?:i|we) go)|nearest|closest|do you know (?:of )?(?:a|an|any|some)"
                        r"|(?:can|could) you (?:recommend|suggest) (?:a|an|any|some)|recommend (?:a|an|any|some)"
                        r"|any (?:good |nice |decent |cheap |great |affordable )?\w+(?: \w+)? (?:near|nearby|around|close|in)"
                        r"|looking for (?:a|an|some) (?:good )?\w+(?: \w+)? (?:near|nearby|around|close|in))(?= |$|\?)")

# An ask clause that names its subject only by pronoun: "get it fixed", "any good ones".
_POINTS_BACK = re.compile(r"(?:^| )(?:it|them|one|ones|this|that|these|those)(?= |$|\?)")


def _rx(patterns):
    if not patterns:
        return None
    return re.compile(r"(?:^| )(?:" + "|".join(patterns) + r")(?= |$|\?)")


class _Need(object):
    __slots__ = ("id", "any", "also", "not_", "score", "answers", "general", "order")

    def __init__(self, raw, order):
        self.id = raw["id"]
        self.any = _rx(raw["any"])
        self.also = [_rx(g) for g in raw.get("also", ()) if g]
        self.not_ = _rx(raw.get("not", ()))
        self.score = float(raw.get("score", SCORE))
        self.answers = raw["answers"]
        self.general = self.id.endswith(".general")
        self.order = order

    def match(self, ask, text):
        """(also groups, longest match) when this need fits, else None."""
        if self.not_ is not None and self.not_.search(text):
            return None
        best = 0
        for m in self.any.finditer(ask):
            best = max(best, len(m.group().strip()))
        if not best:
            return None
        for g in self.also:
            if g.search(text) is None:
                return None
        return (len(self.also), best)


class Live(object):
    name = "live"
    keywords = KEYWORDS
    priority = 5

    def __init__(self):
        self._needs = None

    def warm(self):
        if self._needs is None:
            self._load()

    def _load(self):
        needs = []
        for mod in registry.data_modules("pybot.live"):
            for raw in getattr(mod, "NEEDS", ()):
                needs.append(_Need(raw, len(needs)))
        self._needs = needs

    def need(self, turn):
        """The best matching need for a live ask, or None."""
        return self._need(turn) if is_live(turn) else None

    def _need(self, turn):
        if self._needs is None:
            self._load()
        # The ask clause decides first ("...this weekend. Do you know any sports bars near me?"
        # wants bars, not where the game is on); the rest of the message only fills in an ask
        # that names no need ("I want to see a play. What's showing at the local theater?").
        focus = turn.focus or turn.text
        best = self._best(focus, turn.text)
        if turn.text == focus or (best is not None and not (best.general and _POINTS_BACK.search(focus))):
            return best
        # An ask that points back ("My phone screen cracked. Where can I get it fixed today?") takes
        # its need from the context when the ask alone only matches an area default.
        context = self._best(turn.text, turn.text)
        if best is None or (context is not None and not context.general):
            return context or best
        return best

    def _best(self, ask, text):
        best, best_key = None, None
        for n in self._needs:
            k = n.match(ask, text)
            if k is not None:
                # An area default (id ending ".general") loses to any specific need.
                key = (not n.general, k[0], k[1], -n.order)
                if best is None or key > best_key:
                    best, best_key = n, key
        return best

    def propose(self, turn, ctx):
        live = is_live(turn)
        n = self._need(turn) if live or live_shape(turn) else None
        if n is None:
            if live and self._nearby(turn):
                return [Candidate(pick(ctx.rng, NEARBY), NEARBY_SCORE, self.name, NEARBY_ID)]
            return []
        score = n.score if live else min(n.score, GENERAL_SCORE)
        return [Candidate(pick(ctx.rng, n.answers), score, self.name, n.id)]

    @staticmethod
    def _nearby(turn):
        """A search for a place near the user, in the ask clause."""
        focus = turn.focus or turn.text
        return near_user(focus) and bool(_PLACE_ASK.search(focus))


MODULE = Live()
