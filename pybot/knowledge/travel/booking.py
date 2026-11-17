"""Travel booking (task #201): finding flights and which airlines fly a route, when to book, how
fares are set, flight status, hotels vs booking sites, room and seat upgrades, hostels, vacation
rental scams, pet-friendly stays, hotel valuables, and earning and spending points and miles.

None of these is a place x aspect cell: the destinations module stands down on booking asks, so
these entries answer with or without a place in the message. Where the user names a destination
("a trip to Lisbon. Can you help me find a flight?"), the flight answers repeat it."""

import re

FLY = ["flight", "flights", "fly", "flying", "airline", "airlines", "airfare*", "plane", "planes",
       "plane ticket*", "air ticket*", "airplane*"]

STAY = ["hotel", "hotels", "motel*", "resort*", "inn", "hostel*", "room", "rooms", "accommodation*", "lodging*"]

# Capitalized words after a trip word: "a trip to Lisbon", "flying to New York City", "visit Japan".
_DEST = re.compile(r"\b(?:trip|trips|flights?|fly|flying|travel\w*|going|go|head\w*|vacation|holiday|"
                   r"getaway|tickets?|move|moving|way)\s+(?:back\s+|over\s+|down\s+|out\s+)?to\s+"
                   r"([A-Z][A-Za-z'-]+(?: [A-Z][A-Za-z'-]+){0,2})"
                   r"|\bvisit(?:ing)?\s+([A-Z][A-Za-z'-]+(?: [A-Z][A-Za-z'-]+){0,2})")
_NOT_DEST = frozenset("""i i'm im my me we our you the a an it this that google skyscanner kayak expedia
    airbnb vrbo january february march april may june july august september october november december
    monday tuesday wednesday thursday friday saturday sunday christmas easter thanksgiving""".split())


def destination(turn):
    """The place the user is going ("Lisbon", "New York City"), or "" when none is named."""
    for m in _DEST.finditer(turn.raw or ""):
        name = (m.group(1) or m.group(2) or "").strip(" .'-")
        words = name.split()
        while words and words[-1].lower() in _NOT_DEST:
            words.pop()
        if words and words[0].lower() not in _NOT_DEST:
            return " ".join(words)
    return ""


def _find_flight(turn, ctx):
    dest = destination(turn)
    to = " to " + dest if dest else ""
    return ("Happy to help you find a flight%s. Google Flights or Skyscanner shows every airline on the route "
            "with prices by date, and their price graphs and alerts flag the cheapest days; fares are usually "
            "lowest about 1 to 3 months ahead for domestic trips and 2 to 6 months for international ones. "
            "Which city are you flying from, and when would you like to go?" % to)


def _which_airlines(turn, ctx):
    dest = destination(turn)
    route = "from your city to " + dest if dest else "on your route"
    return ("Google Flights shows every airline that flies %s: enter both airports to see nonstop and "
            "connecting options with prices by date. On most US routes the usual choices are American, Delta "
            "and United, plus Southwest, JetBlue and Alaska, with budget lines like Spirit and Frontier on many "
            "domestic ones. Which city are you flying from?" % route)


_SITES_FLY = ("For flights, Google Flights, Skyscanner and Kayak compare every airline and show the cheapest dates; "
              "then book with the airline itself, which makes changes easier.")
_SITES_STAY = ("For hotels, compare on Google Hotels, Booking.com or Expedia and check the hotel's own site, which "
               "often matches the price with perks like free cancellation.")


def _best_sites(turn, ctx):
    """Hotel asks hear about hotel sites first; flight and mixed asks hear about flights first."""
    if turn.wordset & set(STAY) and not turn.wordset & set(FLY):
        return _SITES_STAY + " Airbnb and Vrbo are the main sites for whole apartments and houses."
    return _SITES_FLY + " " + _SITES_STAY


ENTRIES = [
    {"id": "travel.booking.find_flight",
     "any": ["find a flight", "find flights", "find me a flight", "find a cheap flight", "find cheap flights",
             "find the cheapest flight*", "find a good flight", "find the best flight*", "find a good deal on a flight",
             "finding a flight", "finding flights", "finding cheap flights", "search for flights", "search for a flight",
             "look for flights", "look for a flight", "looking for a flight", "looking for flights",
             "looking for cheap flights", "get a cheap flight", "get cheap flights", "cheap flights",
             "cheapest flight*", "flight deal*", "deal on a flight", "deals on flights", "best deal on a flight",
             "help me with my flight", "help with my flight", "help me with a flight", "need a flight",
             "need flights"],
     "also": [["flight", "flights", "airfare*", "fly", "flying"]],
     "not": ["drone*", "kite*", "bird*", "insect*", "simulator*", "fear", "afraid", "scared", "nervous", "anxious",
             "flight attendant*", "flight school", "pilot*", "delayed", "cancel*", "status", "pack*", "jet lag",
             "seat*", "luggage", "bag", "bags", "layover*", "connecting flight", "connection"],
     "answers": [_find_flight],
     "ask": ""},
    {"id": "travel.booking.which_airlines",
     "any": ["airlines fly", "airlines that fly", "airlines go", "airlines that go", "airlines fly from",
             "airline flies", "airline that flies", "airlines have flights", "airlines have direct flights",
             "airlines offer flights", "airlines serve", "airlines fly direct", "airlines fly nonstop",
             "fly direct to", "fly nonstop to", "direct flights to", "direct flight to", "nonstop flights to",
             "nonstop flight to", "non stop flights to", "non stop flight to"],
     "also": [["airline", "airlines", "flight", "flights", "fly", "flies"]],
     "not": ["safest", "safety", "best airline*", "worst", "pilot*", "crash*", "bird*", "pets", "dog", "cat"],
     "answers": [_which_airlines],
     "ask": ""},
    {"id": "travel.booking.when_to_book",
     "any": ["cheapest time to book", "cheapest time to buy", "cheapest time to fly", "best time to book",
             "best time to buy", "when to book", "when should i book", "when should i buy", "how far in advance",
             "how far ahead", "how early should i book", "how early to book", "how early do i need to book",
             "cheapest day to fly", "cheapest days to fly", "cheapest day to book", "cheapest day to buy",
             "cheapest month to fly", "book in advance", "booking in advance", "book early", "book last minute",
             "last minute flight*", "wait to book", "wait to buy"],
     "also": [FLY],
     "not": ["hotel*", "concert*", "show", "shows", "train*", "bus", "buses", "cruise*", "taxi*", "uber", "lyft",
             "shuttle*", "rental car*", "car rental*", "restaurant*", "table*", "tour", "tours", "appointment*"],
     "answers": ["For the best fares, book domestic flights about 1 to 3 months ahead and international ones 2 to "
                 "6 months ahead, earlier for holidays and summer. The day you fly matters more than the day you "
                 "buy: Tuesdays, Wednesdays and Saturdays are usually cheapest, so set a Google Flights price "
                 "alert for your dates and book when it dips."],
     "ask": ""},
    {"id": "travel.booking.fare_pricing",
     "any": ["airlines decide", "airlines determine", "airlines set", "airlines price", "airline pricing",
             "airlines charge", "flight prices", "flight price", "airfare prices", "plane ticket prices",
             "ticket prices", "fares change", "prices change", "prices keep changing", "prices go up",
             "price go up", "price goes up", "prices went up", "dynamic pricing", "flights so expensive",
             "flights more expensive", "flights get more expensive", "airfares so expensive", "airfare so expensive"],
     "also": [FLY],
     "not": ["cheapest time", "best time to", "when should", "when to", "how far in advance", "concert*",
             "train*", "hotel*", "gas", "fuel prices"],
     "answers": ["Airlines use dynamic pricing: each flight's seats are split into fare classes at different "
                 "prices, and revenue-management software opens or closes the cheaper ones based on how fast "
                 "seats are selling, the time left before departure, the day and season, and competitors' fares. "
                 "That's why prices change daily and often jump in the last two or three weeks."],
     "ask": ""},
    {"id": "travel.booking.flight_status",
     "any": ["check if my flight", "check whether my flight", "check my flight", "check on my flight",
             "check a flight", "check flight status", "flight status", "track my flight", "track a flight",
             "track flights", "flight tracker*", "know if my flight", "find out if my flight", "tell if my flight",
             "see if my flight", "is my flight on time", "is my flight delayed", "flight is on time",
             "flight on time", "find out about delays", "flight might be delayed", "flight may be delayed",
             "flight could be delayed", "flight will be delayed"],
     "also": [["check*", "know", "find out", "tell", "see", "track*", "status", "on time", "look up", "app",
               "alert*", "notif*", "updates", "monitor*", "how do i", "how can i"]],
     # After a delay or cancellation the ask is what to do next (transport.flight_day.*), not the status.
     "not": ["compensation", "refund*", "rights", "owed", "entitled", "miss", "missed", "missing", "rebook*",
             "options", "voucher*", "hotel", "what should i do", "what do i do", "what happens", "what now",
             "was cancelled", "was canceled", "got cancelled", "got canceled"],
     "answers": ["Check the airline's app or website with your flight number: it shows delays, cancellations "
                 "and gate changes first, and you can turn on push or text alerts. FlightAware, Flighty or simply "
                 "typing the flight number into Google also show live status, including whether the plane "
                 "coming in for your flight is running late."],
     "ask": ""},
    {"id": "travel.booking.direct_or_site",
     "any": ["book directly", "book direct", "booking directly", "booking direct", "directly with the hotel",
             "directly with the airline", "directly from the hotel", "directly from the airline",
             "direct with the hotel", "direct with the airline", "through the hotel", "with the hotel directly",
             "book my hotel directly", "book the hotel directly", "book it directly", "directly or through",
             "or directly", "through a booking site", "through a travel site", "through a website",
             "through a site", "through a third party", "third party site*", "third party website*",
             "through an online travel agenc*", "through expedia", "through booking com", "or expedia",
             "or booking com"],
     "also": [STAY + FLY + ["trip", "travel*", "vacation*", "airbnb", "booking*", "expedia", "priceline"]],
     "not": ["restaurant*", "table*", "appointment*", "doctor*", "salon*", "concert*", "tour guide*"],
     "answers": ["Prices are usually the same, since many hotels match booking-site rates, but booking direct "
                 "often adds perks: a member rate a few percent lower, free cancellation, loyalty points and an "
                 "easier fix if something goes wrong. Compare on Google Hotels or Booking.com, then check the "
                 "hotel's own site or call. For flights, booking with the airline makes changes and refunds "
                 "much simpler."],
     "ask": ""},
    {"id": "travel.booking.best_sites",
     "any": ["best travel website*", "best travel site*", "best booking site*", "best booking website*",
             "best website* for booking", "best website* to book", "best site* to book", "best site* for booking",
             "best website* for cheap", "best site* for cheap", "good travel website*", "good travel site*",
             "good booking site*", "good website* to book", "good site* to book", "travel websites",
             "booking websites", "booking sites", "websites for booking", "sites for booking", "websites to book",
             "sites to book", "best app* for booking", "best app* to book", "where should i book",
             "where is the best place to book", "best place to book"],
     "also": [STAY + FLY + ["trip*", "travel*", "vacation*", "holiday*", "airbnb", "rental*", "stays"]],
     "not": ["restaurant*", "table*", "appointment*", "concert*", "show tickets", "theater", "theatre",
             "doctor*", "salon*"],
     "answers": [_best_sites],
     "ask": ""},
    {"id": "travel.booking.room_upgrade",
     "any": ["room upgrade*", "free upgrade*", "get an upgrade", "get upgraded", "upgrade my room",
             "upgrade our room", "upgraded room", "upgrade to a suite", "suite upgrade*", "upgrade at check in",
             "ask for an upgrade"],
     "also": [["hotel*", "resort*", "suite*", "check in", "front desk", "room", "stay", "staying"]],
     "not": ["flight*", "seat*", "plane", "airline*", "business class", "first class", "phone*", "computer*",
             "laptop*", "kitchen*", "bathroom*", "my house", "my home", "dorm*", "game*", "software", "car",
             "cars"],
     "answers": ["Book directly with the hotel and join its free loyalty program, then mention the occasion, like "
                 "a birthday or anniversary, in the booking notes and again, politely, at check-in. Upgrades go "
                 "to loyal guests first and are likelier midweek and when the hotel isn't full; if it is, ask "
                 "what a paid upgrade costs, since it's often cheap at check-in."],
     "ask": ""},
    {"id": "travel.booking.flight_upgrade",
     "any": ["upgrade to business", "upgrade to first", "upgraded to business", "upgraded to first",
             "business class upgrade*", "first class upgrade*", "flight upgrade*", "seat upgrade*",
             "upgrade my seat", "upgrade my flight", "free upgrade*", "get upgraded", "get an upgrade"],
     "also": [FLY + ["business class", "first class", "premium economy", "seat", "seats"]],
     "not": ["hotel*", "room", "rooms", "suite*", "phone*", "computer*", "software"],
     "answers": ["The surest routes are elite status with one airline, using miles or bidding on the upgrade "
                 "offer the airline emails before you fly, or paying for an upgrade at check-in, which is often "
                 "far cheaper than booking business class outright. Free upgrades for dressing well or asking "
                 "nicely are rare now: the airline's top members get them first."],
     "ask": ""},
    {"id": "travel.booking.hostels",
     "any": ["hostel*"],
     "also": [["expect", "what is it like", "what are they like", "first time", "never stayed", "never been",
               "safe", "safety", "tips", "advice", "what should i know", "how do they work", "worth it", "bring",
               "pack", "packing", "good idea", "scared", "nervous", "weird", "creepy", "dorm*", "share",
               "sharing"]],
     "not": ["hostile", "hospital*", "find a cheap", "cheap places to stay", "where to stay", "where should i stay"],
     "answers": ["A hostel rents you a bed in a shared dorm, usually 4 to 12 bunks with lockers, plus shared "
                 "bathrooms, a common room and often a kitchen; most also have private rooms. Bring a padlock, "
                 "earplugs, an eye mask, flip-flops for the showers and a quick-dry towel, and choose one with "
                 "strong recent reviews for cleanliness and location. They're safe and a great way to meet people."],
     "ask": ""},
    {"id": "travel.booking.rental_scams",
     "any": ["scam*", "scammed", "fake listing*", "fraud*", "fake host*", "fake rental*"],
     "also": [["airbnb", "vrbo", "vacation rental*", "holiday rental*", "rental listing*", "short term rental*",
               "vacation home*", "holiday home*", "holiday let*", "beach house*", "villa*", "cabin rental*",
               "condo rental*", "listing", "listings"]],
     "not": ["car rental*", "rental car*", "car hire", "tenant*", "landlord*", "lease", "roommate*",
             "apartment to rent", "long term", "craigslist"],
     "answers": ["Book and pay only through the platform, such as Airbnb, Vrbo or Booking.com, never by wire "
                 "transfer, Zelle, gift card or crypto, and walk away if the host asks to move the chat or payment "
                 "off the site. Choose listings with many recent reviews, reverse-image search the photos, check "
                 "the address on Google Street View, and be wary of prices far below similar places."],
     "ask": ""},
    {"id": "travel.booking.pet_friendly_stays",
     "any": ["pet friendly hotel*", "dog friendly hotel*", "cat friendly hotel*", "pet friendly accommodation*",
             "dog friendly accommodation*", "pet friendly place* to stay", "dog friendly place* to stay",
             "pet friendly rental*", "dog friendly rental*", "pet friendly airbnb*", "dog friendly airbnb*",
             "pet friendly stay*", "dog friendly stay*", "pet friendly lodging", "dog friendly lodging",
             "pet friendly motel*", "dog friendly motel*", "hotels that allow dogs", "hotels that allow pets",
             "hotels that take dogs", "hotels that take pets", "hotels that accept dogs", "hotels that accept pets",
             "hotel that allows dogs", "hotel that allows pets", "hotels allow dogs", "hotels allow pets",
             "stay with my dog", "stay with our dog", "stay with my pet", "stay with my cat"],
     "not": ["restaurant*", "cafe*", "beach*", "park", "parks", "trail*", "apartment to rent", "landlord*"],
     "answers": ["Search BringFido or use the pet-friendly filter on Booking.com, Expedia, Airbnb or Vrbo, then "
                 "call to confirm the pet fee (often $25 to $100 a stay), any size or breed limits and whether "
                 "pets can be left alone in the room. Kimpton hotels take pets of any size at no extra charge, "
                 "and La Quinta, Red Roof Inn and many Marriott and Hilton hotels welcome dogs too."],
     "ask": ""},
    {"id": "travel.booking.hotel_valuables",
     "any": ["valuables", "keep my stuff safe", "keep my things safe", "keep my belongings safe",
             "keep our things safe", "keep our stuff safe", "keep my passport safe", "keep my money safe",
             "keep my laptop safe", "hotel safe", "room safe", "in room safe", "safe in my room", "lock up my"],
     "also": [["hotel*", "motel*", "room", "hostel*", "airbnb", "resort*", "housekeeping", "cruise*", "cabin"]],
     "not": ["beach*", "gym*", "pool", "car", "cars", "office", "dorm room", "my room at home"],
     "answers": ["Lock your passport, spare cards and cash in the in-room safe, or ask the front desk to keep "
                 "anything very valuable in the hotel's main safe, and use the deadbolt or door latch whenever "
                 "you're in. Don't leave laptops, jewelry or cash out when housekeeping comes, and keep a photo "
                 "of your passport on your phone in case anything goes missing. In a hostel, use the locker "
                 "with your own padlock."],
     "ask": ""},
    {"id": "travel.booking.earn_points",
     "any": ["airline miles", "frequent flyer miles", "frequent flier miles", "frequent flyer points",
             "air miles", "earn miles", "earn more miles", "earning miles", "collect miles", "collecting miles",
             "rack up miles", "build up miles", "earn points", "earn more points", "collect points",
             "collecting points", "rack up points", "travel points", "travel rewards", "points and miles",
             "miles and points", "credit card points", "rewards points", "reward points", "hotel points",
             "loyalty points"],
     "also": [FLY + STAY + ["miles", "travel*", "trip*", "vacation*", "holiday*", "free flight*"]],
     "not": ["redeem*", "use my", "use them", "use our", "using my", "using them", "spend my", "spend them",
             "cash in", "what are my points worth", "game*", "video game*", "fitness", "steps", "running",
             "points on my license", "license points", "grocery"],
     "answers": ["Most miles come from credit cards rather than flying: a travel card's sign-up bonus can cover a "
                 "round-trip flight, and everyday spending keeps adding up. Join each airline's and hotel's free "
                 "loyalty program, stick to one airline or alliance, add your number to every booking and use the "
                 "airline's shopping portal, and pay the card off every month so interest doesn't cancel out the "
                 "rewards."],
     "ask": ""},
    {"id": "travel.booking.redeem_points",
     "any": ["use my points", "use our points", "use points", "using points", "using my points", "redeem*",
             "spend my points", "spend points", "cash in my points", "points for flights", "points for hotels",
             "points on flights", "points on hotels", "points for a flight", "points for a hotel",
             "miles for flights", "miles for a flight", "use my miles", "use our miles", "use miles",
             "using miles", "spend my miles", "points worth", "miles worth", "flights or hotels",
             "hotels or flights", "flight or a hotel", "hotel or a flight", "use them for", "use them on"],
     "also": [["point", "points", "miles", "reward", "rewards"]],
     "not": ["gift card*", "game*", "fitness", "license", "grocery", "coupon*"],
     "answers": ["Work out the value first: divide the cash price by the points needed. Airline miles and "
                 "transferable card points usually go furthest on flights, especially long-haul or business "
                 "class, where they're often worth 1.5 to 2 cents each, while most hotel points are worth under "
                 "a cent (Hyatt's are an exception), so save those for pricey nights. Gift cards and merchandise "
                 "give the worst value."],
     "ask": ""},
]
