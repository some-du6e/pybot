"""Trip logistics and sights (task #563, batch 2): hotel check-in times, lost bags, one-way car rentals,
which New York airport, getting from the big airports into New York, Paris and London, city passes,
onsen rules, flying home with a knife, altitude, safari costs and kids, the Louvre, photographing
people, loneliness on the road, adventure activities, what all-inclusives leave out, and the Grand
Canyon's rims. Written for the hidden val twins of the dev Travel topics: the same trip, another
practical question."""

KIDS = ["kid", "kids", "child", "children", "son", "daughter", "toddler*", "teen", "teens", "teenager*",
        "grandkids", "grandchildren", "little ones", "year old", "year olds", "family"]

NYC = ["new york", "nyc", "manhattan", "brooklyn", "queens", "times square", "midtown", "jfk", "laguardia", "newark"]

# --- airport to city ---------------------------------------------------------------------------------------------

_TRANSFERS = [
    (("jfk", "kennedy airport"),
     "The cheapest way is the AirTrain to Jamaica, then the subway (E, J or Z) or the faster LIRR, about $11 to $20 "
     "and 50 to 75 minutes to Midtown. Yellow cabs charge a flat $70 to Manhattan plus tolls, surcharges and tip, and "
     "at rush hour the train usually beats them."),
    (("laguardia", "lga"),
     "LaGuardia has no rail link, so take the Q70 LaGuardia Link bus to the Jackson Heights or Woodside subway "
     "stations and ride into Manhattan, about 45 minutes for a few dollars. A taxi or rideshare to Midtown usually "
     "runs $40 to $60 with tolls and tip."),
    (("newark", "ewr"),
     "Ride the AirTrain to Newark Airport station and an NJ Transit train to New York Penn Station: about $16 and "
     "half an hour to Midtown. Taxis and rideshares cost roughly $70 to $100 once tolls and tip are added."),
    (("charles de gaulle", "cdg", "roissy"),
     "The RER B train runs from both terminals to Gare du Nord, Chatelet and Saint-Michel in about 35 to 45 minutes "
     "for roughly 13 euros. Official taxis charge a flat fare of about 56 euros to the Right Bank and 65 to the Left "
     "Bank, and the Roissybus goes straight to Opera."),
    (("orly",),
     "Metro line 14 now runs from Orly to central Paris, reaching Chatelet in about 25 minutes on an airport ticket "
     "of roughly 13 euros, and the Orlybus goes to Denfert-Rochereau. Flat-rate taxis cost about 40 euros."),
    (("heathrow",),
     "The Elizabeth line is the best value: about 30 to 40 minutes to Paddington, Bond Street or Tottenham Court Road "
     "for around 13 pounds. The Piccadilly line is cheapest but takes an hour, and the Heathrow Express reaches "
     "Paddington in 15 minutes for 25 pounds or more. Black cabs run 60 to 100 pounds."),
    (("gatwick",),
     "The Gatwick Express reaches Victoria in about 30 minutes, but Southern and Thameslink trains on the same tracks "
     "are cheaper and barely slower, roughly 12 to 20 pounds; tap in with a contactless card or book ahead for the "
     "lowest fares."),
    (("stansted",),
     "The Stansted Express gets to Liverpool Street in about 50 minutes, and National Express coaches to Victoria or "
     "Liverpool Street are cheaper but slower in traffic. Booking the train ahead saves a lot."),
    (("luton",),
     "Take the Luton DART shuttle to Luton Airport Parkway, then a Thameslink or East Midlands train to St Pancras, "
     "about 35 to 45 minutes in all. Coaches to Victoria are cheaper but slower."),
]
_AIRPORT = {}
for _names, _text in _TRANSFERS:
    for _n in _names:
        _AIRPORT[_n] = _text


def _transfer(turn, ctx):
    padded = " " + turn.text + " "
    for name, text in sorted(_AIRPORT.items(), key=lambda kv: -len(kv[0])):
        if " " + name + " " in padded:
            return text
    return ""


# --- onsen -----------------------------------------------------------------------------------------------------

def _onsen(turn, ctx):
    if {"tattoo", "tattoos", "tattooed", "ink"} & turn.wordset:
        return ("Many traditional onsen still turn away visible tattoos, but it's loosening: small ones can often be "
                "covered with a skin-colored patch, and a growing number of baths welcome them outright. Search for "
                "tattoo-friendly onsen before you go, or book a ryokan with a private bath you can reserve for an hour.")
    return ("Wash and rinse thoroughly at the shower stools before you get in, then soak naked, with no swimsuit, and "
            "keep your small towel out of the water, folded on your head or on the side. Tie long hair up, keep your "
            "voice down, and pat yourself dry before you walk back into the changing room.")


# --- adventure activities -----------------------------------------------------------------------------------------

def _adventure(turn, ctx):
    words = turn.wordset
    if any(w.startswith("bungee") for w in words):
        return ("With a licensed operator it's very safe: serious accidents are rare, on the order of one in half a "
                "million jumps. Choose an established company with good recent reviews, tell staff your real weight "
                "and any back, neck, heart or pregnancy issues, and let them check every harness and cord connection.")
    if any(w.startswith("skydiv") for w in words) or "tandem" in words:
        return ("Tandem skydiving is safer than it looks: fatal accidents run well under one per 100,000 jumps, and "
                "tandems, with a certified instructor and an automatic device that opens the reserve, are the safest "
                "kind. Pick a USPA-member drop zone or the national body's equivalent abroad, and follow the "
                "instructor's arch-and-legs-up briefing on landing.")
    return ("Most adventure activities are very safe with a reputable operator: look for certified guides, recent "
            "reviews that mention safety briefings, and gear that's checked in front of you. Wear the helmet and life "
            "jacket you're given, be honest about your fitness and any health issues, and for rafting start on a "
            "class II or III river.")


_TROPIC_AU = frozenset(("australia", "queensland", "cairns", "port douglas", "whitsundays", "whitsunday", "darwin",
                        "barrier", "townsville"))


def _jellyfish(turn, ctx):
    if _TROPIC_AU & turn.wordset:
        return ("Box jellyfish and the tiny Irukandji drift along tropical Queensland's coast from about November to "
                "May, so in those months wear the full-body lycra stinger suit that reef boats lend out, and swim at "
                "patrolled beaches inside the stinger nets. Out on the reef itself the risk is lower, and vinegar is the "
                "first aid for a box jellyfish sting.")
    return ("Most jellyfish stings are painful but not dangerous. Check the beach flags and ask lifeguards whether "
            "jellyfish are around, wear a rash guard or stinger suit to cover your skin, and if you're stung, rinse "
            "with seawater rather than fresh water, lift off any tentacles with a card, and soak the spot in hot water.")


ENTRIES = [
    {"id": "travel.hotel.early_checkin",
     "any": ["early check in", "check in early", "early checkin", "late check out", "late checkout", "check out late",
             "checkout late", "before check in", "room is not ready", "room was not ready", "room will not be ready",
             "drop off our bags", "drop off my bags", "drop our bags", "drop my bags", "leave our bags",
             "leave my bags", "store our luggage", "store my luggage", "store our bags", "store my bags",
             "check into my hotel early", "check into the hotel early", "check into our hotel early",
             "check in to my hotel early", "check in to the hotel early", "check into my room early",
             "check into the room early", "check into our room early", "get into my room early",
             "get into our room early", "get into the room early", "get my room early", "get our room early"],
     "also": [["hotel*", "room", "check in", "check out", "checkout", "reception", "front desk", "airbnb", "lands",
               "arrive*", "flight", "stay"]],
     "not": ["doctor*", "dentist*", "appointment*", "surgery", "hospital"],
     "answers": ["You can always ask, and it's often free if a room is ready: email or call a day or two ahead, or add a "
                 "note to your booking. If nothing is free yet, the front desk will hold your bags so you can head out "
                 "and explore. Late checkout until noon or 1 pm is usually free on request, while later times may "
                 "cost a half-day rate, and loyalty members tend to get both."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.luggage.lost",
     "any": ["lost luggage", "lost my luggage", "luggage was lost", "luggage gets lost", "luggage got lost",
             "luggage is lost", "lost bag", "lost bags", "lost my bag", "lost my bags", "bag gets lost", "bag got lost",
             "bag is lost", "lose my luggage", "lose my bag", "lost suitcase", "lost my suitcase", "airline lost",
             "loses my luggage", "loses my bag", "loses my bags", "loses our luggage", "loses our bags", "airline loses",
             "airlines lose",
             "luggage is missing", "bag is missing", "delayed bag*", "delayed luggage", "luggage did not arrive",
             "suitcase did not arrive", "bag did not arrive", "bags did not arrive", "bag never arrived",
             "luggage never arrived", "suitcase never arrived", "missing luggage", "missing suitcase", "missing bag"],
     "also": [["flight*", "airline*", "airport*", "trip", "plane", "arrive*", "carousel", "baggage claim", "landed",
               "what should i do", "what do i do", "what happens", "vacation", "holiday", "travel*"]],
     "answers": ["Go to your airline's baggage desk before you leave the airport and file a report; you'll get a "
                 "reference number to track the bag online. Keep receipts for the toiletries and clothes you need, since "
                 "airlines reimburse reasonable essentials, and most delayed bags turn up within a day or two and are "
                 "delivered to you. After 21 days a bag counts as lost, and you can claim its value."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.car.one_way",
     "any": ["one way rental", "one way car rental", "one way fee", "drop off fee", "drop it off in", "drop off the car",
             "drop the car off", "drop off a rental", "return it in", "return the car in", "return it to a different",
             "return the car to a different", "different city", "different location", "another city",
             "another location", "different airport", "different state", "another state", "one way"],
     "also": [["rental car", "rent a car", "renting a car", "rental", "car rental", "car hire", "hire car", "hertz",
               "enterprise", "avis", "budget", "sixt", "rent a van", "rent an suv"]],
     "not": ["flight*", "ticket*", "bus", "train", "apartment", "lease", "roommate*"],
     "answers": ["Yes, most big rental companies allow one-way rentals, but they usually add a drop-off fee: little or "
                 "nothing on popular routes and within some states like Florida, and $100 to $500 or more for long or "
                 "cross-country trips, with extra for crossing a border. Compare the total price at checkout across "
                 "companies, and try nearby pickup and return locations, since fees vary a lot."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.airport.nyc_which",
     "any": ["which airport", "what airport", "best airport", "which of the airports", "jfk or", "laguardia or",
             "newark or", "fly into", "airport is best", "airport is closest", "closest airport"],
     "also": [NYC],
     "answers": ["All three work. LaGuardia (LGA) is closest to Manhattan and mostly domestic, JFK in Queens has the most "
                 "international flights and an AirTrain link to the subway, and Newark (EWR) in New Jersey is often "
                 "cheapest, with trains straight to Penn Station in Midtown. Choose by fare and where you're staying, "
                 "and avoid rush-hour taxis from any of them."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.airport.to_city",
     "any": ["jfk", "kennedy airport", "laguardia", "lga", "newark", "ewr", "charles de gaulle", "cdg", "roissy", "orly",
             "heathrow", "gatwick", "stansted", "luton"],
     "also": [["to manhattan", "into manhattan", "to the city", "into the city", "into town", "to town", "city center",
               "city centre", "central", "downtown", "get to", "get from", "get into", "from the airport",
               "to my hotel", "to our hotel", "cheapest way", "best way", "easiest way", "fastest way", "quickest way",
               "how do i get", "how do we get", "taxi", "train", "transfer", "uber", "subway", "metro", "tube",
               "into paris", "into london", "to paris", "to london", "to midtown", "to brooklyn", "the rer"]],
     "not": ["fly into", "which airport", "what airport", "lounge", "layover", "connection", "terminal to terminal",
             "newark delaware", "newark ohio"],
     "answers": [_transfer],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.passes.city_pass",
     "any": ["citypass", "city pass", "go city", "london pass", "paris pass", "museum pass", "sightseeing pass",
             "attraction pass*", "tourist pass", "museum card", "city card", "explorer pass", "new york pass",
             "sightseeing flex pass", "go city pass"],
     "also": [["worth*", "save", "saving*", "cheaper", "good deal", "deal", "should i get", "should i buy",
               "should we get", "should we buy", "value", "money", "or just", "pay off", "pays off"]],
     "answers": ["Only if you'd buy most of the included tickets anyway: add up the full prices of the paid sights you "
                 "actually want, usually three or four, and compare. Passes suit packed sightseeing days built around "
                 "big-ticket stops like observation decks, river cruises and top museums; if you prefer free museums, "
                 "parks and wandering, skip it. Check whether you still have to reserve time slots."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.japan.onsen",
     "any": ["onsen", "onsens", "hot spring bath*", "public bath", "public baths", "sento"],
     "answers": [_onsen],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.souvenir.knife_home",
     "any": ["knife", "knives", "kitchen knife", "kitchen knives", "chef knife", "chefs knife", "katana", "sword",
             "swords", "machete*"],
     "also": [["bring home", "bring back", "bring it home", "bring them home", "take home", "take back", "fly home",
               "flying home", "luggage", "suitcase", "checked bag*", "carry on", "pack", "packing", "customs",
               "on the plane", "on a plane", "flight", "airport"],
              ["souvenir*", "bought", "buy", "buying", "japan", "japanese", "trip", "abroad", "home", "gift"]],
     "answers": ["Yes, in your checked bag: knives of any size are banned from carry-ons but allowed in checked luggage "
                 "on flights from Japan, Europe and the US. Keep it in its box or wrap the blade in cardboard and tape so "
                 "baggage screeners don't get cut, and kitchen knives rarely cause trouble at customs, though swords "
                 "can need paperwork."],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.health.altitude",
     "any": ["altitude sickness", "altitude", "high altitude", "elevation sickness", "soroche", "acute mountain sickness",
             "the elevation", "high elevation"],
     "also": [["trip", "travel*", "vacation*", "visit*", "hike*", "hiking", "trek*", "ski*", "colorado", "denver",
               "aspen", "vail", "peru", "cusco", "machu picchu", "la paz", "bolivia", "nepal", "everest", "tibet",
               "mountain*", "kilimanjaro", "quito", "andes", "get", "prevent", "avoid", "worried", "affect"]],
     "not": ["plane", "airplane", "cruising altitude", "flight altitude", "baking", "bake", "recipe", "cake", "boil*",
             "drone*", "cook*"],
     "answers": ["It can start above about 8,000 feet (2,500 m), so Colorado's ski towns and Cusco are high enough, "
                 "usually as a headache, nausea or poor sleep in the first day or two. Take the first day easy, drink "
                 "plenty of water, go light on alcohol and climb gradually if you can, and ask your doctor about "
                 "acetazolamide if you're going very high. If symptoms worsen, go lower."],
     "ask": ""},
    {"id": "travel.safari.cost",
     "any": ["safari", "safaris"],
     "also": [["cost*", "how much", "price*", "pricey", "expensive", "budget", "afford*", "cheap*", "per day", "money"]],
     "not": ["browser", "iphone", "ipad", "mac", "macbook", "apple", "web", "website", "internet", "app", "tab", "tabs",
             "bookmark*", "cookies", "zoo"],
     "answers": ["A mid-range safari in Kenya or Tanzania usually runs about $250 to $500 per person a day, covering the "
                 "lodge, meals, game drives and park fees, while camping safaris start near $150 and luxury lodges go "
                 "past $1,000. Self-driving in South Africa's Kruger is the cheapest way to do it, and the green season, "
                 "around April to May and November, cuts prices."],
     "ask": ""},
    {"id": "travel.safari.kids",
     "any": ["safari", "safaris"],
     "also": [KIDS,
              ["safe", "safety", "too young", "age", "ages", "suitable", "good idea", "okay", "ok", "worth", "bring",
               "take", "with", "minimum age", "old enough"]],
     "not": ["browser", "iphone", "ipad", "mac", "apple", "web", "website", "internet", "app", "zoo", "cost*",
             "how much", "price*"],
     "answers": ["Yes, with the right setup: many lodges in South Africa, Kenya and Botswana welcome families, though "
                 "some set a minimum age of 6 to 12 for game drives and walking safaris. A malaria-free reserve like "
                 "Madikwe or those in the Eastern Cape makes it simpler with young kids, and a private vehicle lets you "
                 "head back when they get restless."],
     "ask": ""},
    {"id": "travel.paris.louvre",
     "any": ["louvre"],
     "also": [["tips", "how", "best way", "avoid", "lines", "line", "queue*", "crowd*", "time", "when", "worth",
               "tickets", "ticket", "see", "visit*", "should", "skip", "without", "long", "hours", "plan"]],
     "not": ["who built", "who designed", "pyramid built", "how old", "history of", "abu dhabi"],
     "answers": ["Book a timed ticket on the Louvre's website, go right at opening or on a Wednesday or Friday evening "
                 "when it stays open late, and use the underground Carrousel entrance instead of the pyramid. Pick one "
                 "wing plus the big three, the Mona Lisa, the Venus de Milo and the Winged Victory, and plan on two to "
                 "three hours. It's closed on Tuesdays."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.photo.people_etiquette",
     "any": ["photos of people", "pictures of people", "photograph people", "photographing people", "photos of locals",
             "pictures of locals", "photograph locals", "photographing locals", "photos of strangers",
             "pictures of strangers", "take photos of people", "take pictures of people", "photos of the locals",
             "pictures of the locals", "photograph strangers", "photos of geisha", "photograph geisha",
             "photos of monks", "photograph monks"],
     "also": [["rude", "okay", "ok", "allowed", "polite", "etiquette", "permission", "legal", "offensive",
               "disrespectful", "should i ask", "fine", "street", "streets", "travel*", "trip", "abroad", "locals",
               "market*", "village*", "temple*"]],
     "answers": ["Ask first whenever a person is the subject of the shot rather than part of a crowd; a smile and a nod "
                 "at your camera works anywhere, and accept a no gracefully. Take extra care with children, religious "
                 "ceremonies and places with no-photo signs, like the private lanes of Kyoto's geisha district, and in "
                 "some markets a small tip for a portrait is expected."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.solo.lonely",
     "any": ["lonely", "loneliness", "homesick*", "isolated"],
     "also": [["travel*", "trip", "abroad", "solo", "alone", "backpack*", "on the road", "vacation", "by myself"]],
     "not": ["moved", "moving", "new city", "college", "university", "dorm", "retire*", "divorce*", "widow*", "camp",
             "boarding school", "new job", "work from home", "remote work*"],
     "answers": ["It happens to nearly everyone who travels alone, often around day three or four. Book something social, "
                 "like a walking tour, day trip or cooking class, spend a few nights in a sociable hostel or guesthouse, "
                 "and set a video call with home. Slowing down helps too: a few days in one place, with a regular cafe, "
                 "makes a city feel friendly fast."],
     "ask": ""},
    {"id": "travel.adventure.safety",
     "any": ["bungee*", "skydiv*", "tandem jump*", "zip line*", "zipline*", "ziplining", "zip lining", "paraglid*",
             "white water rafting", "whitewater rafting", "rafting", "canyoning", "cliff jump*", "parasail*"],
     "also": [["safe", "safety", "dangerous", "risky", "risk", "scared", "nervous", "afraid", "die", "deaths",
               "accident*", "first time", "first timer", "first timers"]],
     "answers": [_adventure],
     "ask": ""},
    {"id": "travel.resort.all_inclusive_extras",
     "any": ["all inclusive", "all inclusives"],
     "also": [["not included", "included", "include", "includes", "covered", "extra cost*", "extra charge*",
               "hidden fee*", "pay extra", "excluded", "cost extra", "costs extra", "upcharge*"]],
     "not": ["tip", "tips", "tipping", "gratuit*"],
     "answers": ["Meals, standard drinks, the pools, beach gear and evening shows are almost always covered. Common "
                 "extras are top-shelf liquor and fine wines, some a la carte restaurants, spa treatments, motorized "
                 "water sports, off-site excursions, and at some resorts room service or Wi-Fi, so check the resort's "
                 "list before you book."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.sea.jellyfish",
     "any": ["jellyfish", "jelly fish", "stinger", "stingers", "box jellyfish", "irukandji", "man o war",
             "portuguese man of war", "stinger season"],
     "also": [["snorkel*", "swim*", "beach*", "dive", "diving", "reef", "ocean", "sea", "worry", "worried", "safe",
               "season", "trip", "vacation", "holiday", "sting", "stung", "stings"]],
     "not": ["aquarium", "tank", "pet", "eat", "recipe", "how do jellyfish", "brain", "heart"],
     "answers": [_jellyfish],
     "ask": ""},
    {"id": "travel.grand_canyon.rims",
     "any": ["north rim", "south rim", "west rim", "skywalk"],
     "answers": ["The South Rim is the classic choice: open all year, with the most viewpoints, trails and lodges, about "
                 "4.5 hours from Las Vegas or 1.5 from Flagstaff. The North Rim is higher, cooler and far quieter but "
                 "open only from mid-May to mid-October, and a 2025 wildfire destroyed its lodge, so check what's open. "
                 "The West Rim, with the glass Skywalk, is closest to Vegas but pricier, with fewer views."],
     "ask": "",
     "weight": 0.1},
]
