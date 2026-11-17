"""Getting ready for a trip with no place named (task #296): what to know before a first trip abroad,
picking up some of the local language (and whether you need it), avoiding tourist traps, keeping
valuables safe, planning an itinerary, guidebooks and travel apps, what to pack or wear for the
mountains, things to do at the beach, and day-trip ideas.

These asks reached the travel.general tip ("Book flights and stays early...") or a wrong facet: a
mountain-trip packing ask got the world's mountain ranges, a beach-activities ask got a beach
packing list. A place cell in modules/travel_destinations.py (0.80) still wins when the message
names a place the tables know."""

TRIP = ["trip", "trips", "travel*", "vacation*", "holiday*", "abroad", "overseas", "international*",
        "foreign", "another country", "tourist*", "sightseeing", "visit*", "going to", "flying to", "cruise*",
        "getaway*", "backpacking"]

_FIRST_ABROAD = ["first trip abroad", "first time abroad", "first international trip*", "first overseas trip*",
                 "first time traveling abroad", "first time travelling abroad", "first time going abroad",
                 "first time traveling internationally", "first time travelling internationally",
                 "first time traveling overseas", "first time travelling overseas", "first time out of the country",
                 "first time leaving the country", "never been abroad", "never traveled abroad",
                 "never travelled abroad", "never been out of the country", "never left the country",
                 "abroad for the first time", "overseas for the first time", "internationally for the first time",
                 "out of the country for the first time", "leaving the country for the first time",
                 "first trip out of the country", "first trip overseas", "first time in another country",
                 "first time visiting another country"]

# Where-asks and destination lists belong to the travel.first_trip_abroad row in lists/travel_trips.py.
_WHERE = ["where should", "where to go", "where can i go", "where would you", "which country", "which countries",
          "what country", "what countries", "destination*", "where do you recommend", "good places", "best places",
          "easy places", "places to go"]

ENTRIES = [
    {"id": "travel.prep.first_trip_abroad",
     "any": _FIRST_ABROAD,
     "not": _WHERE,
     "answers": ["Check that your passport is valid for at least six months past your return date and whether you "
                 "need a visa or an online travel authorization, then buy travel insurance. Tell your bank, bring a "
                 "card with no foreign transaction fees, and set up an eSIM or an international phone plan. Keep "
                 "photos of your passport and bookings, and learn hello and thank you in the local language."],
     "ask": "Where are you headed?"},

    {"id": "travel.prep.learn_phrases",
     "any": ["learn the language", "learn some of the language", "learn the local language",
             "learn some of the local language", "learn a bit of the language", "learn a little of the language",
             "learn a few words", "learn a few phrases", "learn some phrases", "learn some basic phrases",
             "learn basic phrases", "learn some words", "learn some key phrases", "useful phrases", "basic phrases",
             "key phrases", "survival phrases", "phrases to know", "words to know", "phrases should i learn",
             "phrases should i know", "words should i learn", "pick up some of the language",
             "pick up the language", "pick up a few words", "brush up on my"],
     "also": [TRIP + ["locals", "local"]],
     "not": ["need to learn", "have to learn", "need to speak", "have to speak", "coworker*", "colleague*",
             "patient*", "student*", "my class", "classroom", "my child*", "my kids", "my son", "my daughter",
             "baby", "toddler", "moving to", "move to", "live in", "living in", "fluent*", "exam", "test"],
     "answers": ["Learn a handful of survival phrases before you go: hello, please, thank you, excuse me, sorry, "
                 "how much is this, where is the bathroom, and the numbers one to ten. Ten minutes a day on "
                 "Duolingo or with a phrasebook for a few weeks gets you there, and Google Translate's offline "
                 "pack and camera mode read menus and signs for you. Locals warm up quickly when you try."],
     "ask": ""},

    {"id": "travel.prep.need_the_language",
     "any": ["need to learn", "have to learn", "need to speak", "have to speak", "need to know the language",
             "should i learn", "do not speak the language", "dont speak the language", "do not know the language",
             "dont know the language", "do not speak the local language", "do not speak any",
             "language barrier", "get by with english", "get by in english", "get by speaking english",
             "speak english there", "speak english in", "manage with english", "only speak english"],
     "also": [TRIP + ["locals"],
              ["language", "english", "spanish", "french", "italian", "german", "portuguese", "japanese",
               "chinese", "mandarin", "korean", "thai", "greek", "dutch", "arabic", "turkish", "vietnamese",
               "russian", "hindi", "czech", "polish", "swedish", "norwegian", "danish", "icelandic"]],
     "not": ["coworker*", "colleague*", "patient*", "student*", "my class", "classroom", "my child*", "my kids",
             "job", "career", "moving to", "move to", "live in", "living in", "fluent*", "exam", "test",
             "programming", "coding", "python", "javascript"],
     "answers": ["You don't need to be fluent: staff at hotels, big sights and tourist restaurants usually speak "
                 "some English, and Google Translate's offline pack and camera mode cover menus and signs. Still, "
                 "learn a few words like hello, please, thank you, excuse me and how much, since locals are far "
                 "warmer when you try, especially in small towns where less English is spoken."],
     "ask": ""},

    {"id": "travel.prep.tourist_traps",
     "any": ["tourist trap*", "touristy restaurant*", "tourist restaurant*", "tourist menu*", "tourist price*",
             "getting ripped off", "get ripped off", "being ripped off", "ripped off", "rip off*", "overcharged",
             "being overcharged", "getting overcharged", "tourist tax", "tourist markup"],
     "also": [TRIP + ["city", "cities", "restaurant*", "taxi*", "market*", "locals", "abroad"]],
     "not": ["mechanic*", "contractor*", "landlord*", "car dealer*", "dealership*", "plumber*", "insurance",
             "electric bill", "phone bill", "gym membership"],
     "answers": ["Eat a few streets away from the big sights, skip places with photo menus or staff waving you in, "
                 "and pick spots full of locals or with good recent Google Maps reviews. Buy attraction tickets on "
                 "the official websites rather than from street sellers, use licensed taxis or ride apps, and agree "
                 "on the price before any tour, taxi or tuk-tuk ride."],
     "ask": ""},

    {"id": "travel.prep.valuables",
     "any": ["valuables", "keep my money safe", "keep my cash safe", "keep my passport safe", "keep my stuff safe",
             "keep my things safe", "keep my belongings safe", "keep my bags safe", "keep my wallet safe",
             "keep my phone safe", "protect my belongings", "protect my stuff", "protect my money",
             "protect my passport", "protect my things", "safe place for my passport", "where to keep my passport",
             "carry my money", "carry my cash", "carry my passport", "money belt*", "anti theft bag*",
             "anti theft backpack*"],
     "also": [TRIP + ["hotel*", "hostel*", "airport*", "beach*", "metro", "subway", "city", "cities",
                      "sightseeing", "on the go"]],
     "not": ["house", "my home", "car", "cars", "gym", "locker room", "school", "work", "office", "storage unit",
             "insurance"],
     "answers": ["Leave expensive jewelry and spare cards at home, lock your passport and backup card in the hotel "
                 "safe, and carry only the day's cash in a front pocket or a zipped cross-body bag. Split money and "
                 "cards between two places, keep a photo of your passport on your phone, and never leave a phone on "
                 "a café table or a bag hanging on the back of your chair."],
     "ask": ""},

    {"id": "travel.prep.itinerary",
     "any": ["itinerary", "itineraries", "help me plan", "help planning", "help with planning", "help to plan",
             "how do i plan", "how should i plan", "how can i plan", "how to plan", "tips for planning",
             "tips on planning", "plan out my", "plan out our", "plan everything", "organize my trip",
             "organize our trip", "schedule my days", "plan my days", "plan each day", "day by day plan",
             "day by day schedule"],
     "also": [["trip", "trips", "travel*", "vacation*", "holiday*", "getaway*", "itinerary", "itineraries",
               "sightseeing"]],
     "not": ["road trip", "budget", "save money", "saving money", "save for", "afford", "cost", "costs",
             "how much", "packing", "pack", "wedding", "party", "workout*", "meal*", "lesson*", "school trip",
             "field trip", "business trip", "retire*", "financ*"],
     "answers": ["Start with your dates, budget and three or four must-sees, then group sights by neighborhood so "
                 "each day stays in one area, with one or two big things a day and free time around them. Book "
                 "timed-entry sights and your first nights' stay early, leave a loose day near the end, and keep "
                 "it all on one map in Google My Maps or an app like Wanderlog."],
     "ask": "How many days do you have, and what do you most want to see?"},

    {"id": "travel.prep.guidebooks_apps",
     "any": ["guidebook*", "guide book*", "travel guide*", "travel app*", "apps for travel*", "app for travel*",
             "apps for my trip", "app for my trip", "apps for the trip", "apps for traveling", "apps for travelers",
             "apps should i download", "apps should i have", "apps to download", "travel website*", "travel blog*"],
     "also": [TRIP + ["guidebook*", "guide book*"]],
     "not": ["flight*", "hotel*", "book a", "booking", "cheap", "deal*", "job", "career", "tour guide*",
             "become a", "write", "writing", "start a"],
     "answers": ["Lonely Planet and Rick Steves (for Europe) are the classic guidebooks, and DK Eyewitness is best "
                 "for maps and photos. On your phone, Google Maps with offline maps downloaded, Google Translate, "
                 "Rome2Rio for getting between places, and Google or TripAdvisor reviews for food and sights cover "
                 "almost everything."],
     "ask": ""},

    {"id": "travel.prep.mountain_packing",
     "any": ["mountain*", "the alps", "the rockies", "the andes", "the himalayas", "the smokies"],
     "also": [["pack", "packing", "bring", "wear", "clothes", "clothing", "outfit*", "dress", "layers"],
              TRIP + ["cabin", "lodge", "go to", "going up", "heading to", "head to"]],
     "not": ["bike", "bikes", "biking", "mountain dew", "climb everest", "everest base", "summit", "mountaineering",
             "ski*", "snowboard*", "camping", "camp", "tent", "backpacking", "lunch"],
     "answers": ["Pack layers for the mountains: a moisture-wicking base layer, a fleece or light down jacket and a "
                 "waterproof shell, since it gets colder, windier and wetter as you climb, even in summer. Add sturdy "
                 "hiking shoes, a warm hat and gloves, sunglasses and strong sunscreen for the thin air, plus a "
                 "refillable water bottle and snacks for the trails."],
     "ask": ""},

    {"id": "travel.prep.beach_activities",
     "any": ["beach*", "seaside", "the shore", "the coast"],
     "also": [["activit*", "things to do", "what to do", "what can we do", "what can i do", "what should we do",
               "what should i do", "games", "keep the kids busy", "keep the kids entertained", "keep busy",
               "fun things", "ways to have fun", "have fun"]],
     "not": ["pack*", "bring", "wear", "outfit*", "read", "reading", "book*", "rain*", "boring", "cleanup",
             "clean up", "pollution", "erosion", "sand in", "sunburn*", "house", "wedding", "party", "parties",
             "decor*", "volunteer*"],
     "answers": ["Swim, snorkel, or try a surf or paddleboard lesson, play beach volleyball, frisbee or paddle ball, "
                 "build a sandcastle, and hunt for shells or peek into tide pools at low tide. Many beaches rent "
                 "kayaks and run boat, fishing or dolphin-watching tours, and a sunset walk followed by a seafood "
                 "dinner is a lovely way to end the day."],
     "ask": ""},

    {"id": "travel.prep.day_trip_ideas",
     "any": ["day trip*", "day out", "day outing*", "one day trip*", "a day away", "day excursion*"],
     "also": [["idea*", "suggest*", "recommend*", "where", "fun", "good", "best", "what can", "what should",
               "somewhere", "plan"]],
     "not": ["from rome", "from paris", "from london", "from tokyo", "pack*", "bring", "wear", "lunch", "school",
             "field trip", "budget", "cost", "how long", "long drive"],
     "answers": ["Good day trips are a nearby state or national park for a hike, a small historic town with a main "
                 "street to wander, a beach or lake, a winery, orchard or farm, or a bigger city's museums and food "
                 "scene. Keep the drive under about two hours each way, leave early to beat the crowds, and pack "
                 "snacks and water."],
     "ask": "What's within a couple of hours of you?"},

    # "I'm planning a weekend trip to the beach. What foods should I try there?" got the beach packing list.
    {"id": "travel.prep.beach_food",
     "any": ["beach*", "seaside", "boardwalk*", "the shore", "the coast", "coastal town*"],
     "also": [["food", "foods", "eat", "eating", "dish", "dishes", "snack*", "treat*", "cuisine", "must try",
               "restaurant*", "local specialt*"]],
     "not": ["pack*", "bring", "picnic*", "cooler", "lunch box*", "wear", "sand", "seagull*", "dog", "dogs",
             "birds", "pollution", "plastic", "food chain*", "food web*", "animals", "crab*", "turtle*",
             # a body goal, not a trip: "I want a beach body by summer. What foods should I eat?"
             "beach body", "beach bod", "beach ready", "bikini body", "summer body", "lose weight", "weight loss",
             "diet", "abs", "bloat*"],
     "answers": ["At the beach, go for fresh seafood: fish tacos, grilled shrimp, fried clams, a lobster roll or "
                 "fish and chips from a shack by the water, and raw oysters if they're local. For treats, get ice "
                 "cream, saltwater taffy, funnel cake or shaved ice from the boardwalk."],
     "ask": ""},

    {"id": "travel.prep.toiletries",
     "any": ["toiletries", "toiletry", "toiletry bag*", "toiletry kit*", "wash bag*", "dopp kit*"],
     "also": [["pack", "packing", "bring", "take", "need", "carry", "essentials", "list", "forget"]],
     "not": ["donate", "donating", "shelter*", "homeless", "care package*", "gift basket*"],
     "answers": ["Pack travel-size versions of the basics: toothbrush and toothpaste, deodorant, shampoo and "
                 "conditioner, face wash, moisturizer, sunscreen, a razor, a hairbrush and any medications. In a "
                 "carry-on, liquids must be 100 ml (3.4 oz) or less in one clear quart-size bag, so solid shampoo "
                 "bars help, and most hotels already supply soap, shampoo and a hair dryer."],
     "ask": ""},
]
