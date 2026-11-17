"""Airport, EV and family-walk asks (task #564): cheap ways to the airport at dawn, transit visas
on a layover, charging an electric car without a garage, EV range in the cold and EV upkeep,
what to pack for a child's first trail walk, and teaching a child to cross the street.

ride_aspects.py answers taxis and lost items; modes_road.py answers EV charging speeds."""

_EV = ["electric car", "electric cars", "electric vehicle", "electric vehicles", "ev", "evs", "tesla", "teslas",
       "plug in", "plug in hybrid", "electric suv"]
_KID = ["kid", "kids", "child", "children", "son", "daughter", "toddler", "toddlers", "little ones", "grandkids",
        "grandchildren", "boy", "girl", "family"]

_MAINT = ["maintenance", "maintain", "upkeep", "repairs", "repair costs", "servicing", "service costs", "oil change",
          "oil changes"]

ENTRIES = [
    {"id": "transport.airport.cheap_early_ride",
     "any": ["cheap", "cheaper", "cheapest", "budget", "affordable", "save money", "without paying", "not pay",
             "do not want to pay", "taxi prices", "alternatives", "alternative", "other ways", "options", "early",
             "5am", "4am", "6am", "5 am", "4 am", "6 am", "early morning", "early flight", "dawn"],
     "also": [["airport"],
              ["cheap", "cheaper", "cheapest", "budget", "affordable", "save money", "without paying", "not pay",
               "do not want to pay", "taxi prices", "alternatives", "alternative", "other ways", "options"],
              ["early", "5am", "4am", "6am", "5 am", "4 am", "6 am", "early morning", "early flight", "dawn",
               "morning", "tomorrow", "taxi", "taxis", "cab", "cabs"]],
     "not": ["jfk", "lax", "heathrow", "gatwick", "ohare", "o hare", "newark", "laguardia", "cdg", "parking at",
             "park at", "lounge", "food", "eat", "hotel near", "sleep at", "flights", "flight deals", "tickets"],
     "answers": ["Check first whether your airport's train or express bus runs that early, since many start around 4 "
                 "or 5 a.m. and cost a few dollars. Otherwise a shared shuttle van booked the day before, or an Uber "
                 "or Lyft scheduled the night before, is usually cheaper than a cab; a nearby hotel's airport "
                 "shuttle sometimes takes non-guests, and for a short trip the airport's economy parking can beat "
                 "two taxi fares."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.air.transit_visa",
     "any": ["transit visa", "transit visas", "airport transit visa", "airside", "layover", "layovers",
             "connecting flight", "connection", "stopover", "change planes", "changing planes", "stay in the airport",
             "visa"],
     "also": [["visa", "visas", "transit visa", "airside", "passport control", "immigration"],
              ["layover", "layovers", "transit", "connecting", "connection", "stopover", "change planes",
               "changing planes", "stay in the airport", "airside"]],
     "not": ["student visa", "work visa", "visa card", "credit card", "tourist visa for", "esta for a vacation"],
     "answers": ["It depends on your passport, not just the airport. If you stay airside, US, UK, Canadian, "
                 "Australian and EU passport holders need no visa in Europe or most other hubs, but some "
                 "nationalities need an airport transit visa even without leaving the terminal. You'll need a "
                 "regular visa if you must pass immigration, such as to change terminals or recheck bags; check the "
                 "country's foreign ministry site or your airline for your exact passport."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.ev.charge_without_garage",
     "any": ["no garage", "no driveway", "without a garage", "without a driveway", "apartment", "apartments",
             "condo", "renting", "rent", "street parking", "park on the street", "no home charger",
             "cannot charge at home", "can not charge at home", "no charger", "flat", "townhouse"],
     "also": [_EV, ["charge", "charging", "charger", "chargers", "plug", "plug it in"],
              ["no garage", "no driveway", "without a garage", "without a driveway", "apartment", "apartments",
               "condo", "renting", "rent", "street parking", "park on the street", "no home charger",
               "cannot charge at home", "can not charge at home", "no charger", "townhouse"]],
     "not": ["phone", "laptop", "scooter", "ebike", "e bike"],
     "answers": ["Lots of apartment dwellers manage fine: charge at work, or at public Level 2 chargers at "
                 "supermarkets, gyms and parking garages while you go about your day, and top up at a DC fast "
                 "charger in 20 to 40 minutes once a week. Ask your landlord or HOA about adding a charger, since "
                 "several states give renters a right to request one, and check PlugShare for chargers near home "
                 "before you buy."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.ev.cold_weather",
     "any": ["cold", "cold weather", "winter", "winters", "freezing", "below freezing", "snow", "snowy", "frigid"],
     "also": [_EV, ["range", "miles", "battery", "batteries", "charge", "charging", "lose", "loses", "drain",
                    "drains"]],
     "not": ["car battery dead", "jump", "jump start", "tires", "tyres", "phone"],
     "answers": ["Yes, expect roughly 20 to 30% less range in freezing weather, and more on short trips with the "
                 "heater on, because a cold battery is less efficient and heating the cabin uses its energy. "
                 "Warming the car up while it's still plugged in, using the seat and steering-wheel heaters, and "
                 "parking in a garage all help, and models with a heat pump lose less."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.ev.maintenance",
     "any": _MAINT + ["cheaper", "cost", "costs", "expensive", "how much"],
     "also": [_EV, _MAINT],
     "not": ["insurance", "battery replacement", "replace the battery", "charging station", "charger install"],
     "answers": ["Usually cheaper, often by a third to a half: an EV has no oil changes, spark plugs, timing belt or "
                 "exhaust, and regenerative braking makes the brake pads last far longer. You still pay for tires, "
                 "which wear a little faster because EVs are heavy, plus wipers, cabin filters, brake fluid and "
                 "coolant checks every few years."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walking.kids_trail_kit",
     "any": ["bring", "pack", "take", "need", "what to bring", "what should we bring", "what should i bring",
             "what to pack"],
     "also": [_KID, ["trail", "trails", "hike", "hikes", "hiking", "trail walk", "nature walk", "nature walks",
                     "woods", "forest walk"],
              ["bring", "pack", "take with", "need", "what to bring", "what should we bring", "what should i bring",
               "what to pack", "with us"]],
     "not": ["dog", "dogs", "stroller", "baby carrier", "camping", "overnight", "backpacking", "school"],
     "answers": ["Pack plenty of water and easy snacks like fruit, crackers or trail mix, sunscreen and bug spray, a "
                 "light jacket each, and a small first-aid kit with plasters and wipes; sneakers they've already "
                 "worn are better than new boots. Pick a short loop of a mile or two with something to look forward "
                 "to, like a stream or a lookout, and let the kids set the pace."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.walking.teach_kids_crossing",
     "any": ["cross the street", "cross streets", "cross the road", "crossing the street", "crossing streets",
             "crossing the road", "cross roads", "road safety", "street safety", "crosswalk", "crosswalks"],
     "also": [_KID, ["teach", "teaching", "learn", "show", "practice", "explain", "safely", "safe", "how can i",
                     "how do i"]],
     "not": ["dog", "puppy", "deer", "chicken", "joke", "driver", "drivers", "driving", "car seat"],
     "answers": ["Practice the route together first: stop at the curb, look left, right and left again while "
                 "listening, and keep looking while crossing. Cross at corners, crosswalks or lights, wait for the "
                 "walk signal, and make eye contact with drivers before stepping out; point out driveways and parked "
                 "cars that hide traffic. Let your child lead a few times while you watch before they go alone."],
     "ask": "",
     "weight": 0.1},
]
