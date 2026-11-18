"""Trip choices and verdicts (task #606): "is it worth it?" and "which should I pick?" asks that the
place tables do not answer.

The Opus-written twins of the dev Travel prompts ask about a facet of a trip rather than the place:
is a guided tour or a sightseeing bus worth the money, a hotel or an Airbnb, what to give a host family or
the office, which souvenirs fit in a full carry-on, what to pack for a night on the trail. Each entry
answers that facet for any place. Entries that must beat a place cell (travel_destinations scores
0.80), the live booking pointer (0.85) or the day-hike list (0.82) carry a weight."""

import re

SOUVENIR = ["souvenir*", "bring back", "bringing back", "bring home", "bringing home", "take back", "taking back",
            "brought back", "keepsake*", "omiyage"]

# A treat that travels well, by the place the trip goes to: the coworker answer names one.
_TREATS = [
    (r"paris|france|french", "a box of macarons or French chocolates"),
    (r"japan|tokyo|kyoto|osaka|japanese", "regional KitKat flavors or a box of individually wrapped mochi"),
    (r"italy|rome|florence|venice|milan|naples|italian", "Baci chocolates, torrone or a bag of amaretti cookies"),
    (r"spain|madrid|barcelona|seville|spanish", "turrón or a tin of Spanish olive-oil biscuits"),
    (r"portugal|lisbon|porto|portuguese", "a tin of Portuguese sardines or pastéis de nata from the airport"),
    (r"mexico|cancun|mexican", "tamarind candies or a bag of Mexican coffee"),
    (r"hawaii|maui|oahu|honolulu|hawaiian", "macadamia nuts in chocolate or Kona coffee"),
    (r"london|england|uk|britain|scotland|british", "shortbread or a tin of British biscuits"),
    (r"belgium|brussels|bruges|belgian", "a box of Belgian chocolates"),
    (r"switzerland|swiss|zurich|geneva", "Swiss chocolate bars"),
    (r"germany|berlin|munich|german", "Lebkuchen or a bag of Haribo you can't get at home"),
    (r"korea|seoul|korean", "Choco Pies, honey butter chips or other Korean snacks"),
    (r"thailand|bangkok|thai", "dried mango or Thai snack packs"),
    (r"canada|toronto|vancouver|montreal|canadian", "maple cookies or maple candy"),
    (r"turkey|istanbul|turkish", "a box of Turkish delight"),
    (r"greece|athens|greek", "a jar of Greek honey or pasteli sesame bars"),
]
_TREATS = [(re.compile(r"\b(?:%s)\b" % rx), text) for rx, text in _TREATS]


def _coworker_gift(turn, ctx):
    treat = next((text for rx, text in _TREATS if rx.search(turn.text)), "a big box of local chocolates, cookies or candy")
    return ("For coworkers, one shareable treat beats separate gifts: %s, left in the break room with a note "
            "saying where it's from. Individually wrapped sweets pack flat and let everyone grab one. Save "
            "small personal gifts for the one or two people you're close to, like your manager or whoever "
            "covered for you." % treat)


ENTRIES = [
    # --- is it worth it -----------------------------------------------------------------------------------------
    {"id": "travel.tour.guided_or_own",
     "any": ["guided tour*", "guided visit*", "tour guide*", "private guide*", "a guide", "hire a guide",
             "hiring a guide", "with a guide", "group tour*", "skip the line tour*", "walking tour*"],
     "also": [["worth*", "on our own", "on my own", "by ourselves", "by myself", "ourselves", "myself",
               "independently", "self guided", "audio guide*", "or should", "or just", "better", "necessary",
               "need a guide", "do we need", "do i need"]],
     "not": ["4x4", "4wd", "rent a car", "renting a car", "rental car", "car rental", "drive", "driving",
             "become a", "job", "jobs", "career", "museum guide job", "how to be",
             # Outdoor and activity guides, guide dogs and guidebooks: the sightseeing answer does not fit.
             "fishing", "fish", "hunting", "hunt", "climb*", "mountaineering", "trek", "treks", "trekking", "rafting",
             "kayak*", "canoe*", "scuba", "diving", "snorkel*", "ski", "skiing", "backcountry", "safari*",
             "birding", "bird watching", "guide dog*", "guidebook*", "guide book*", "a guide to", "study guide*"],
     "answers": ["At big, crowded sites a guide usually earns the fee: at the Vatican Museums, the Colosseum and "
                 "Forum, the Alhambra or Angkor you skip the ticket lines and hear the stories that make sense of "
                 "rooms you would otherwise rush past. For neighborhoods, smaller museums and places where you "
                 "like to linger, go on your own with the site's audio guide or a free walking tour, and spend "
                 "the savings on a good lunch."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.tour.hop_on_hop_off",
     "any": ["hop on hop off", "hop on hop off bus*", "hop on bus*", "sightseeing bus*", "big bus",
             "double decker bus tour*", "open top bus*", "city bus tour*", "bus tour of the city"],
     "also": [["worth*", "good idea", "should i", "should we", "or", "better", "waste of money", "a rip off",
               "touristy"]],
     "answers": ["A hop-on hop-off bus is worth it for a first day in a spread-out city, for anyone who can't walk "
                 "far, or with tired kids: you see the main sights from the top deck and get your bearings. In "
                 "compact, walkable cities the metro and your own feet are cheaper and faster, since the buses "
                 "crawl through traffic and a day ticket costs about as much as a museum visit."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.chicago.architecture_cruise",
     "any": ["architecture boat tour*", "architecture tour*", "architecture cruise*", "architectural boat tour*",
             "architectural tour*", "architecture river cruise*", "river cruise*", "boat tour*", "river tour*",
             "boat ride*"],
     "also": [["chicago"]],
     "answers": ["Yes, the Chicago Architecture Center's river cruise is the city's most-loved tour: about 75 to 90 "
                 "minutes gliding past dozens of landmark towers while a guide tells the story behind each one. "
                 "Sit on the open upper deck and book a day ahead in summer. With time to spare, walk the "
                 "Riverwalk to Millennium Park and the Bean afterward."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.paris.navigo",
     "any": ["navigo", "navigo pass*", "navigo card*", "navigo easy", "navigo decouverte", "navigo découverte",
             "navigo week*"],
     "answers": ["The weekly Navigo pass (about €32 plus a €5 card and a passport photo) is worth it if you're in "
                 "Paris from early in the week and ride a lot: it runs Monday to Sunday only, covers every zone "
                 "including the airport trains and Versailles, and pays for itself in about a dozen rides. For a "
                 "shorter or later-week stay, load single tickets onto a Navigo Easy card instead."],
     "ask": "",
     "weight": 0.2},

    # --- where to stay ------------------------------------------------------------------------------------------
    {"id": "travel.stay.hotel_or_rental",
     "any": ["airbnb", "airbnbs", "vacation rental*", "holiday rental*", "apartment rental*", "rental apartment*",
             "short term rental*", "vrbo", "holiday let*", "an apartment", "a rental"],
     "also": [["hotel", "hotels"], ["or", "versus", "vs", "better", "compare*", "instead", "which"]],
     "not": ["cleaning fee*", "cancel*", "refund*", "scam*", "host", "hosting", "rent out", "renting out", "invest*",
             "list my", "listing my", "become a"],
     "answers": ["Both can work. A hotel is easier for a short city stay: daily cleaning, a front desk to hold bags "
                 "and help with plans, and no checkout chores. An Airbnb or apartment pays off for a week or more, "
                 "or for a family or group, with a kitchen, a washing machine and more space for less per person. "
                 "Either way, read recent reviews about noise and how central it really is."],
     "ask": "",
     "weight": 0.2},

    # --- gifts --------------------------------------------------------------------------------------------------
    {"id": "travel.gift.host_family",
     "any": ["host family", "host families", "homestay*", "home stay*", "host mom", "host mother", "host dad",
             "host father", "host parents", "staying with a family", "stay with a family", "staying with locals",
             "exchange family", "couchsurf*"],
     "also": [["gift*", "present*", "bring", "bringing", "thank you", "thank them", "souvenir*"]],
     "answers": ["Bring something small from your hometown that they can't get there: local sweets, coffee or tea, "
                 "a regional specialty like maple syrup or salt-water taffy, or a photo book or calendar of your "
                 "city. Something easy to share works best, and a handwritten thank-you note at the end of your "
                 "stay means a lot. In Japan and much of Asia, wrap it nicely and hand it over with both hands."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.gift.coworkers",
     "any": ["coworker*", "co worker*", "colleague*", "the office", "my office", "my team", "work friends",
             "officemates", "office mates", "people at work", "people at the office", "my staff", "for my coworkers",
             "for coworkers", "for my colleagues", "for colleagues", "for the office", "for my team", "for work"],
     "also": [SOUVENIR + ["from my trip", "from the trip", "from our trip", "from vacation", "from holiday",
                          "while i am away", "when i get back"]],
     "answers": [_coworker_gift],
     "ask": "",
     "weight": 0.2},

    # --- packing ------------------------------------------------------------------------------------------------
    {"id": "travel.souvenir.small_light",
     "any": ["small", "light", "lightweight", "compact", "packable", "flat", "tiny", "not too heavy",
             "will not break", "unbreakable", "easy to pack", "small and light", "light enough",
             "small enough", "fit in my suitcase", "fit in my carry on", "fit in my bag", "fit in a carry on"],
     "also": [SOUVENIR],
     "not": ["small business*", "small shop*", "small town*", "light up", "lights"],
     "answers": ["Go for flat, light things you'll use: a silk or wool scarf, a leather card holder or bookmark, "
                 "tea, spices or saffron in sealed packets, chocolate bars, prints or postcards, jewelry, or a tea "
                 "towel with a local design. Skip glass, ceramics and bottles, which are heavy and can break, and "
                 "if you fall for something bulky, ask the shop to ship it home."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.pack.overnight_hike",
     "any": ["overnight", "multi day", "multiday", "two day", "2 day", "three day", "3 day", "backpacking",
             "backcountry", "one night", "a night", "camp*", "thru hike*"],
     "also": [["hike", "hikes", "hiking", "trek", "treks", "trekking", "trail", "trails"],
              ["pack", "packing", "bring", "gear", "carry", "take", "essentials", "need"]],
     "not": ["europe", "asia", "hostel*", "interrail", "eurail", "city", "cities"],
     "answers": ["For one night out, carry the essentials plus a light shelter: a tent or hammock, a sleeping bag "
                 "rated for the night's low and a pad, a headlamp, a water filter instead of extra water, a small "
                 "stove or no-cook meals, a warm layer, a rain jacket and a little first-aid kit. Hike in your "
                 "trail clothes with one dry set to sleep in, and keep the loaded pack under about a fifth of your "
                 "body weight."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.pack.toiletries_less",
     "any": ["toiletries", "toiletry", "toiletry bag", "toiletries bag", "shampoo", "liquids", "bathroom stuff",
             "skincare", "skin care"],
     "also": [["cut down", "cut back", "less", "reduce", "minimi*", "too much room", "too much space", "take up",
               "takes up", "save space", "save room", "downsize", "fewer", "lighter", "pack light"],
              ["pack", "packing", "trip", "trips", "travel*", "bag", "suitcase", "carry on", "luggage", "backpack*",
               "vacation*", "holiday*", "flight*", "flying", "toiletry bag", "toiletries bag", "liquids bag"]],
     "not": ["hair loss", "dandruff", "recipe*", "greasy", "oily", "itchy", "frizz*"],
     "answers": ["Switch to solid versions: shampoo and conditioner bars, a deodorant stick, toothpaste tablets and "
                 "a bar of soap take little space and stay out of the liquids bag. Pour the rest into small "
                 "refillable bottles with just enough for the trip, pick 2-in-1 products such as sunscreen that "
                 "doubles as moisturizer, and leave behind whatever your lodging supplies."],
     "ask": "",
     "weight": 0.2},
]
