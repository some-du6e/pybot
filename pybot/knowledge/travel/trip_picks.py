"""Picks for one kind of trip (task #692, rebuilt from #645): where beginners can learn to dive, the
northern lights without a long trek, a quiet or lesser-known region, somewhere warm on a budget, who gets
which souvenir, and an outdoor day out with kids.

The general lists (lists/travel_trips.py, travel_transport.py) name a dozen places for any ask about a trip
kind. These entries answer a narrower ask with one or two picks, and with the place or region the message
names when it names one. Weights: the dive entry must beat the sports module's beginner cell (0.80), the
aurora entry the northern-lights list's where-twin (0.59), the souvenir entry the last-minute gift tip
(0.67)."""

import re


def _first(turn, table, default):
    """The answer of the first row whose words or phrases the message has, else the default."""
    words, padded = turn.wordset, turn.padded
    for keys, text in table:
        for k in keys:
            if (" " in k and " " + k + " " in padded) or k in words:
                return text
    return default


# --- learning to dive ---------------------------------------------------------------------------------------

_DIVE = [
    (("hawaii", "kona", "maui", "oahu", "kauai", "big island", "molokini"),
     "In Hawaii, Kona on the Big Island is the classic place to start: the west coast is calm and clear, shops "
     "run gentle shore and boat dives, and the manta ray night dive is a highlight once you're certified. On "
     "Maui, beginners dive inside the sheltered crater of Molokini by boat."),
    (("mexico", "cancun", "cozumel", "playa del carmen", "tulum", "riviera maya", "akumal", "yucatan"),
     "On Mexico's Caribbean coast, Playa del Carmen and Cozumel are great for a first course: warm, clear water, "
     "lazy drift dives along the reef and plenty of PADI shops. Akumal's calm bay is full of sea turtles, and "
     "the famous cenotes are best saved for after you're certified."),
    (("thailand", "koh tao", "phuket", "koh lanta", "krabi"),
     "Koh Tao in Thailand is one of the most popular places in the world to get certified: an Open Water course "
     "costs about $300 to $400, the bays are shallow and calm, and dozens of schools teach in small groups. "
     "Phuket and Koh Lanta also have good beginner reefs from November to April."),
    (("egypt", "red sea", "dahab", "sharm", "sharm el sheikh", "hurghada"),
     "Dahab on Egypt's Red Sea coast is made for beginners: you walk in from the shore onto coral reefs, the "
     "water is warm and clear all year, and courses are among the cheapest anywhere. Sharm el-Sheikh and "
     "Hurghada add easy boat dives."),
    (("belize", "ambergris", "ambergris caye", "caye caulker", "san pedro"),
     "In Belize, Ambergris Caye and Caye Caulker sit right by the barrier reef, so first dives are short boat "
     "rides into calm, shallow water; the Hol Chan reserve is full of rays, turtles and fish. Leave the Blue "
     "Hole for later, since it's a deep dive for experienced divers."),
    (("bonaire", "curacao", "aruba"),
     "Bonaire is a dream for new divers: the reef starts a few steps off the beach, the water is calm and "
     "clear, and you can shore dive from dozens of marked sites. Curacao next door is similar and a little "
     "cheaper."),
    (("honduras", "utila", "roatan"),
     "Utila and Roatan in Honduras are two of the cheapest places to get certified in the Caribbean, with calm "
     "reefs close to shore and a relaxed, diver-filled island scene. Utila is the budget pick, Roatan the more "
     "comfortable one."),
    (("australia", "great barrier reef", "cairns", "port douglas", "whitsunday", "whitsundays"),
     "From Cairns or Port Douglas, day boats take beginners to the outer Great Barrier Reef for intro dives with "
     "an instructor, and three- to five-day Open Water courses often end with a night or two on a liveaboard. "
     "June to October brings the calmest seas and clearest water."),
    (("bali", "indonesia", "gili", "gili islands", "lombok", "komodo", "philippines", "cebu", "moalboal"),
     "In Indonesia, the Gili Islands off Lombok and Amed in Bali have calm, shallow reefs and cheap courses, and "
     "Tulamben's shipwreck is an easy shore dive. In the Philippines, Moalboal and Malapascua near Cebu are "
     "friendly places to learn."),
    (("florida", "keys", "key largo", "florida keys"),
     "Key Largo in the Florida Keys is the easy US pick: shallow, calm reefs in John Pennekamp park, a shop on "
     "every corner and the underwater Christ of the Abyss statue. Courses can start online at home, so you "
     "only spend two days doing dives."),
    (("maldives",),
     "The Maldives are a gentle place to learn: most resorts have a dive center, the lagoons are calm and "
     "warm, and even first dives meet turtles and reef sharks. Courses cost more than in Thailand or Egypt."),
]

_DIVE_DEFAULT = ("Some of the friendliest places to learn are Koh Tao in Thailand, where Open Water courses are "
                 "among the cheapest anywhere, Utila and Roatan in Honduras, Bonaire, where the reef starts right "
                 "off the beach, and Dahab on Egypt's Red Sea. Look for warm, calm, clear water and a PADI or SSI "
                 "school with small groups, and try a one-day Discover Scuba session first if you're unsure.")


def _dive(turn, ctx):
    return _first(turn, _DIVE, _DIVE_DEFAULT)


# --- the northern lights without a long trek ----------------------------------------------------------------

_AURORA = [
    (("iceland", "reykjavik"),
     "Iceland is about as easy as it gets: Reykjavik is five or six hours from the US East Coast and three from "
     "much of Europe, and aurora tours leave on every clear night from September to March. On a strong night "
     "you can see the lights from the edge of town."),
    (("finland", "rovaniemi", "finnish", "lapland", "saariselka", "levi"),
     "Finnish Lapland is simple to reach: Rovaniemi and Levi have winter flights from Helsinki and many European "
     "cities, and you can sleep in a glass igloo or cabin far from city lights. Clear nights from September to "
     "March give good chances."),
    (("sweden", "swedish", "abisko", "kiruna"),
     "Abisko in Swedish Lapland is one of the most reliable spots, thanks to a patch of sky that often stays "
     "clear. Fly to Kiruna from Stockholm, then it's an hour by bus or train; the Aurora Sky Station sits above "
     "the village."),
    (("alaska", "fairbanks", "anchorage"),
     "Fairbanks is the easy US choice: direct flights from Seattle and Anchorage, aurora tours most nights from "
     "late August to April, and Chena Hot Springs nearby for watching from the water. Stay three nights or more "
     "to ride out cloudy spells."),
    (("canada", "yellowknife", "whitehorse", "yukon", "churchill"),
     "Yellowknife, in Canada's Northwest Territories, sits right under the aurora oval and has flights from "
     "Calgary, Edmonton and Vancouver; with three nights there, the odds of seeing the lights are very high. "
     "Whitehorse in the Yukon is the other easy pick."),
    (("scotland", "scottish", "uk", "britain", "england", "shetland", "orkney"),
     "From the UK you can catch the lights in the far north of Scotland, around Caithness, Orkney and Shetland, "
     "on strong nights, but sightings aren't reliable. For a much better chance, fly about three hours to "
     "Tromso in Norway or to Reykjavik."),
]

_AURORA_DEFAULT = ("Tromso in Arctic Norway is the easiest bet: there are direct flights from Oslo and several "
                   "European cities, it's a real town with hotels and restaurants, and aurora tours drive out to "
                   "find clear skies every night from late September to March. From North America, Fairbanks in "
                   "Alaska and Yellowknife in Canada are the simplest, and Iceland works from both sides of the "
                   "Atlantic.")


def _aurora(turn, ctx):
    return _first(turn, _AURORA, _AURORA_DEFAULT)


# --- quiet and lesser-known regions -------------------------------------------------------------------------

_CITY = frozenset(("city", "cities", "town", "towns", "city break", "urban"))
_COAST = frozenset(("coast", "coastal", "beach", "beaches", "seaside", "island", "islands", "sea"))

_EUROPE_CITY = ("Try Bologna instead of Florence, Ghent instead of Bruges, or Ljubljana, Slovenia's small, "
                "leafy capital. All three have great food, lovely old centers and far fewer tour groups than the "
                "famous names nearby.")
_EUROPE_COAST = ("Portugal's Alentejo coast has long, empty beaches and fishing villages, Croatia's island of "
                 "Vis is the Adriatic without the crowds, and the Albanian Riviera has clear water at low prices. "
                 "Go in June or September for warm seas and calm towns.")
_EUROPE = ("Friuli Venezia Giulia, in Italy's far northeast, is a lovely quiet pick: Trieste's grand cafes and "
           "seafront, white wines from the Collio hills, San Daniele ham and mountain walks, with a fraction of "
           "Tuscany's visitors. Slovenia next door and Portugal's Alentejo are good alternatives.")

_REGIONS = [
    (("asia", "asian", "southeast asia", "east asia"),
     "Try Laos's Luang Prabang for temples and the Mekong, Taiwan's east coast around Taroko Gorge, or Japan's "
     "Shikoku island and its pilgrim trail. They're rich in food and scenery and much calmer than Bangkok, Bali "
     "or Kyoto."),
    (("latin america", "south america", "central america", "latin american", "south american"),
     "Colombia's coffee region around Salento, Guatemala's Lake Atitlan ringed by volcanoes, and Mexico's "
     "Oaxaca for food and markets are wonderful and far less crowded than the big-name spots."),
    (("africa", "african"),
     "Namibia, with its red dunes and empty roads, Rwanda for gorillas and green hills, and Malawi's lakeside "
     "villages all feel far from the crowds. Botswana's Okavango Delta is the quiet safari pick."),
    (("caribbean",),
     "Dominica for rainforest, waterfalls and hot springs, Bequia in the Grenadines for a sleepy sailing-island "
     "feel, and Bonaire for reef snorkeling are lovely and uncrowded, with no big cruise crowds."),
    (("usa", "united states", "the states", "america", "american"),
     "In the US, try Wisconsin's Door County for lakeside villages, New Mexico's high desert around Taos, "
     "Michigan's Upper Peninsula for waterfalls and Lake Superior shores, or Great Basin National Park in "
     "Nevada, one of the least visited parks in the country."),
]


def _offbeat(turn, ctx):
    text = _first(turn, _REGIONS, None)
    if text:
        return text
    words = turn.wordset
    if words & _COAST:
        return _EUROPE_COAST
    if words & _CITY:
        return _EUROPE_CITY
    return _EUROPE


# --- somewhere warm on a budget -----------------------------------------------------------------------------

_FROM_EUROPE = re.compile(r"\b(?:from|live in|based in|we are in|i am in) (?:the uk|uk|britain|england|london|europe|ireland|"
                          r"germany|france|spain|italy|the netherlands|scotland)\b")
_FROM_AMERICA = re.compile(r"\b(?:from|live in|based in|we are in|i am in) (?:the us|the usa|us|usa|the states|america|canada|"
                           r"north america|new york|chicago|toronto|texas|california|florida|boston)\b")
_FROM_AU = re.compile(r"\b(?:from|live in|based in|we are in|i am in) (?:australia|new zealand|sydney|melbourne)\b")

_WARM_EUROPE = ("From Europe, the Canary Islands are the classic cheap winter sun, around 20 to 24 C even in "
                "January, with short, cheap flights. Morocco's Agadir and Marrakech and Egypt's Red Sea coast "
                "are warmer still and very good value.")
_WARM_AMERICA = ("From North America, Mexico's Yucatan (Merida, Bacalar and the Caribbean towns) and Colombia's "
                 "Cartagena and Medellin are warm, cheap once you land and only a few hours away. Puerto Rico "
                 "needs no passport for US travelers, and the Dominican Republic has some of the cheapest "
                 "all-inclusives.")
_WARM_AU = ("From Australia, Bali, Vietnam and Thailand are warm, close and cheap: flights are often on sale, "
            "and good guesthouses cost $20 to $50 a night. Fiji is pricier but easy to reach.")
_WARM = ("For sunshine without the cost, Mexico's Yucatan and Colombia's Cartagena are good from North America, "
         "the Canary Islands and Morocco from Europe, and Vietnam and Thailand from almost anywhere once you're "
         "there, with cheap food and rooms. Flying midweek and staying in guesthouses stretches the money "
         "furthest.")


def _warm(turn, ctx):
    text = turn.text
    if _FROM_EUROPE.search(text):
        return _WARM_EUROPE
    if _FROM_AMERICA.search(text):
        return _WARM_AMERICA
    if _FROM_AU.search(text):
        return _WARM_AU
    return _WARM


# --- shared wordlists ---------------------------------------------------------------------------------------

# The ask itself must be the where or which-place ask (a `focus` group): "We're beginners. Where can we
# dive?" is a pick, "We're beginners. What gear do we need for our dive trip?" is not.
WHERE = ["where", "destination*", "place*", "spot*", "location*", "countr*", "island*", "somewhere"]
BEGINNER = ["beginner*", "first time", "first dive", "never", "new to", "novice*", "learn*", "certif*",
            "try", "trying", "first ever", "starting out"]
TRIP = ["destination*", "place*", "spot*", "getaway*", "vacation*", "holiday*", "trip*", "region*", "area*",
        "somewhere", "where", "escape", "town*", "village*", "break"]
# Children only: "family" alone is every family trip, which these day-out picks do not answer.
KIDS = ["kid", "kids", "child", "children", "son", "daughter", "sons", "daughters", "toddler*", "little ones",
        "year old", "year olds", "preschooler*", "grandkids", "grandchildren"]
# Souvenirs from a trip, not gifts in general: "Which gift suits my boss?" is a shopping ask.
SOUVENIR = ["souvenir*", "brought back", "bring back", "bringing back", "brought home", "keepsake*",
            "from my trip", "from our trip"]

# Places that answer "warm" themselves: the destinations module has their cells.
WARM_PLACES = ["mexico", "thailand", "vietnam", "colombia", "bali", "florida", "hawaii", "caribbean", "spain",
               "portugal", "greece", "morocco", "egypt", "canary islands", "canaries", "costa rica", "cancun",
               "dubai", "philippines", "india", "brazil", "puerto rico", "jamaica", "cuba", "arizona",
               "california", "australia", "italy", "turkey", "cyprus", "malta", "croatia", "france", "texas",
               "sri lanka", "malaysia", "indonesia", "cambodia", "peru", "dominican republic", "bahamas"]

ENTRIES = [
    {"id": "travel.dive.beginner_spots",
     "any": ["scuba*", "learn to dive", "learning to dive", "dive", "diving", "dive trip*", "dive spot*",
             "dive site*", "open water course", "padi"],
     "also": [BEGINNER],
     "focus": [WHERE],
     "not": ["dive into", "deep dive", "dive in", "dive bar*", "nose dive", "pool", "pools", "springboard",
             "platform", "high dive", "cliff*", "sky dive*", "skydiv*", "dumpster", "near me", "nearby",
             "in my area", "free div*", "freediv*", "gear", "equipment", "wetsuit*", "mask*", "fins", "ear", "ears",
             "sinus*", "fly after", "flying after", "snorkel*", "safe", "safety", "scared", "afraid", "nervous",
             "cost*", "how much", "how long", "course", "lesson*", "instructor*"],
     "answers": [_dive],
     "ask": "",
     "weight": 0.15},
    {"id": "travel.aurora.easy_reach",
     "any": ["northern lights", "aurora*"],
     "also": [["easy to reach", "easy to get to", "easiest to reach", "easiest to get to", "hard to reach",
               "hard to get to", "too hard to reach", "too hard to get to", "too far", "not too far",
               "accessible", "direct flight*", "short flight*", "closest", "nearest", "long journey",
               "without a long", "without flying far"]],
     "not": ["cause*", "science", "made of", "color*", "colour*", "solar wind", "camera*", "photo*", "picture*",
             "settings", "forecast*", "why do", "why does", "what makes"],
     "answers": [_aurora],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.offbeat.region",
     "any": ["lesser known", "less known", "little known", "off the beaten path", "off the beaten track",
             "hidden gem*", "underrated", "without crowds", "without the crowds", "not crowded", "less crowded",
             "uncrowded", "fewer crowds", "away from the crowds", "undiscovered", "not touristy", "less touristy",
             "not too touristy", "overlooked", "under the radar"],
     "also": [["europe", "european", "asia", "asian", "southeast asia", "latin america", "south america",
               "central america", "africa", "african", "caribbean", "united states", "usa", "the us", "the states",
               "in america"]],
     "focus": [TRIP + ["lesser known", "less known", "hidden gem*", "underrated", "off the beaten path",
                       "off the beaten track", "less touristy", "less crowded"]],
     "not": ["hotel room", "neighbor*", "neighbour*", "restaurant*", "cafe*", "library", "study", "office",
             "apartment", "house", "flight*", "seat*", "train car*", "museum*", "time of year", "when is",
             "when to", "month*", "season", "dish*", "wine*"],
     "answers": [_offbeat],
     "ask": ""},
    {"id": "travel.warm.budget_escape",
     "any": ["warm", "warmer", "warmth", "sunny", "sunshine", "tropical", "winter sun", "escape the cold",
             "escape winter"],
     "also": [["budget", "cheap", "cheaper", "cheapest", "affordable", "inexpensive", "low cost", "low budget",
               "not expensive", "not too expensive", "without breaking the bank", "money is tight", "good value"]],
     "focus": [["destination*", "place*", "getaway*", "vacation*", "holiday*", "trip*", "where", "somewhere",
                "spot*", "escape", "go", "break", "warm", "sunny", "tropical"]],
     "not": WARM_PLACES + ["clothes", "wear", "pack*", "jacket*", "coat*", "home", "house", "heating", "heater*",
                           "drink*", "recipe*", "meal*", "tent*", "sleeping bag*", "pool", "cruise*", "wedding*",
                           "towel*", "umbrella*", "sunscreen", "sunglasses", "tan", "sunburn*", "in europe",
                           "in asia", "in the caribbean", "in south america", "in central america", "in africa",
                           "in the us", "in the usa", "in the states", "beach*", "hotel*", "resort*", "flight*",
                           "airline*", "all inclusive", "car", "rental"],
     "answers": [_warm],
     "ask": ""},
    {"id": "travel.souvenir.who_gets_what",
     "any": ["who gets what", "who gets which", "which gift suits", "which souvenir suits", "which souvenir for",
             "which souvenirs for", "for each person", "everyone on my list", "who should get which",
             "which one goes to", "which ones go to", "match the gifts", "match each gift", "forgot who",
             "who to give which"],
     "also": [SOUVENIR],
     "not": ["birthday", "christmas", "secret santa", "wedding", "budget", "how much", "spend", "pack*",
             "customs", "allowed"],
     "answers": ["Go person by person and match each gift to what they're into: edible treats for the snack "
                 "lovers and the office, something for the kitchen (a tea set, a bowl, chopsticks or a spice mix) "
                 "for whoever cooks, small fun things like stationery, keychains or a plush toy for kids, and "
                 "the most special piece for whoever you're closest to or who helped while you were away. Keep "
                 "a couple of the snacks as spares for anyone you forgot."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.kids.outdoor_day_out",
     "any": ["day trip*", "day out", "outing*", "family day", "outdoor day"],
     "also": [KIDS],
     "focus": [["spot*", "place*", "where", "kind of place", "somewhere", "destination*", "location*"]],
     "not": ["indoor*", "rain*", "rainy", "museum*", "mall", "screen*", "party", "parties", "game*", "toy*",
             "craft*", "backyard", "garden", "yard", "school", "homework", "playdate*", "chore*", "dog*",
             "car seat*", "sunscreen", "too cold", "snow", "beach", "theme park*", "zoo", "nature walk*",
             "from london", "from paris", "from rome", "from tokyo", "from new york", "city", "pack*", "bring",
             "snack*", "lunch*", "food", "eat", "car sick*", "carsick*", "bored", "long drive", "budget", "cost*"],
     "answers": ["For kids that age, a state or county park with an easy trail of a mile or two is hard to beat, "
                 "ideally one with a play area by the parking lot and a shady spot for a picnic. Water is the "
                 "real hit: a shallow creek, pond or lake beach where they can wade, skip stones and look for "
                 "frogs. Pack snacks, a change of clothes and a little scavenger hunt list, and go in the morning "
                 "before they tire."],
     "ask": ""},
]
