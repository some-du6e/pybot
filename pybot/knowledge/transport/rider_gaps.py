"""Transport asks that landed in another area or on the ask-for-details reply (task #643): one-way
versus round-trip fares, tires that lose air between rides, getting a bike ready for winter in the
garage, keeping up with a walking group, crossing Canada by train, Grand Central versus Penn
Station, how early to book a taxi, landing late at night, who pays after a carpool crash, and a
taxi or parking at the airport for a trip.

The rows they used to lose to (concert tickets, how a bike works, airline booking, dog exercise)
now leave these asks alone through their `not` lists."""

_BIKE = ["bike", "bikes", "bicycle", "bicycles", "biking", "cycling", "ebike", "e bike", "road bike",
         "mountain bike"]
_TIRE = ["tire", "tires", "tyre", "tyres", "tube", "tubes", "wheel", "wheels"]
_RIDE_HIRE = ["taxi", "taxis", "cab", "cabs", "uber", "lyft", "rideshare", "ride share", "car service", "shuttle"]


def _stations(turn, ctx):
    if turn.has_any(("biggest", "largest", "busiest", "most platforms", "how many platforms", "how big")):
        return ("Grand Central Terminal is the world's largest train station by platforms, 44 of them, while Penn "
                "Station is the busiest in North America. They're different stations about a mile apart: Grand "
                "Central at 42nd Street and Park Avenue serves Metro-North and the LIRR, and Penn at 34th Street and "
                "Eighth Avenue serves Amtrak, NJ Transit and the LIRR.")
    return ("No, they're two different stations about a mile apart, a 20-minute walk. Grand Central, at 42nd Street "
            "and Park Avenue, is the grand old terminal for Metro-North trains to the northern suburbs and "
            "Connecticut, plus the LIRR at Grand Central Madison. Penn Station, under Madison Square Garden at 34th "
            "Street and Eighth Avenue, serves Amtrak, NJ Transit and the LIRR.")



def _taxi_ahead(turn, ctx):
    tip = ("book the evening before, or at least a few hours ahead, with a local taxi company, or schedule the ride "
           "in the Uber or Lyft app. At most other times a car turns up within 5 to 15 minutes, but book a day ahead "
           "on holidays or if you need a bigger car or a child seat.")
    if turn.qtype == "yesno":
        return "It's a good idea for an early-morning or airport ride: " + tip
    return "For an early-morning or airport ride, " + tip


ENTRIES = [
    {"id": "transport.air_tickets.one_way_round_trip",
     "any": ["one way", "one ways", "round trip", "round trips", "roundtrip", "roundtrips", "return ticket",
             "return tickets", "return flight", "return flights", "return fare", "return fares"],
     "also": [["ticket", "tickets", "flight", "flights", "fare", "fares", "fly", "flying", "airline", "airlines",
               "airfare", "book", "booking", "plane"],
              ["cost", "costs", "cheaper", "cheapest", "expensive", "price", "prices", "pricier", "more", "less",
               "save", "worth", "true", "better"]],
     "not": ["train", "trains", "bus", "buses", "ferry", "rental", "rent", "renting", "drive", "driving", "road trip",
             "uber", "taxi", "cruise"],
     "answers": ["Not usually anymore: on most domestic and short-haul routes, a round trip costs about the same as two "
                 "one-way tickets, so booking two one-ways, even on different airlines, is often cheapest and more "
                 "flexible. On many long-haul international routes, though, a one-way can cost nearly as much as the "
                 "return, so price both before you buy."],
     "ask": ""},
    {"id": "vehicles.bike.air_loss_pumping",
     "any": ["go flat", "goes flat", "going flat", "go soft", "goes soft", "get soft", "gets soft", "lose air",
             "loses air", "losing air", "pumping", "pump them", "pump it", "pump up", "top them up", "top up",
             "reinflate*", "re inflate*"],
     "also": [_BIKE + _TIRE,
              ["how often", "how frequently", "every", "week", "weeks", "few days", "normal", "seem", "always",
               "keep having to", "keep needing"]],
     "not": ["car", "cars", "truck", "suv", "pool", "ball", "air mattress", "basketball", "football"],
     "answers": ["Some air loss is normal: tubes slowly seep air through the rubber, so narrow road tires can lose a "
                 "few psi a day and need topping up before most rides, while wider hybrid and mountain bike tires "
                 "last about a week. Check them with a gauge pump weekly. If a tire goes soft overnight, it's a "
                 "slow puncture: look for a thorn or glass in the tire and patch or replace the tube."],
     "ask": ""},
    {"id": "vehicles.bike.winter_storage_prep",
     "any": ["before storing", "before i store", "before i put it away", "store it for the winter",
             "storing it for the winter", "store my bike for the winter", "winter storage", "over winter",
             "over the winter", "for the winter", "off season", "offseason", "put it away", "put away for", "putting it away",
             "putting away", "putting my bike away", "before winter", "ready for winter"],
     "also": [_BIKE,
              ["garage", "shed", "basement", "indoors", "inside", "storage room", "storing", "store", "prepare",
               "prep", "before", "anything i should do", "what should i do", "get it ready", "put it away"]],
     "not": ["outside", "outdoors", "patio", "balcony", "porch", "backyard", "yard", "ride in", "riding in",
             "commute", "commuting", "clothes", "wear", "stolen", "theft"],
     "answers": ["Clean and dry it, then lube the chain so it doesn't rust over the months. Pump the tires to full "
                 "pressure and hang the bike or lift it off the floor so they don't flatten in one spot, and keep it "
                 "away from the car's salty slush. For an e-bike, bring the battery inside, store it at about half "
                 "charge and top it up every month or two."],
     "ask": ""},
    {"id": "transport.walking.group_pace",
     "any": ["slower", "too slow", "slowest", "keep up", "keeping up", "fall behind", "falling behind",
             "left behind", "too fast", "faster than me", "faster than everyone", "pace", "pace is"],
     "also": [["walking group", "walking groups", "walking club", "walking clubs", "group walk", "group walks",
               "walk group", "walking buddies", "walking buddy", "walking partner", "hiking group", "hiking club",
               "rambling group", "ramblers"]],
     "answers": ["Tell the leader: most walking groups expect a mix of paces, keep someone at the back so nobody gets "
                 "left behind, and some split into faster and slower groups or regroup at junctions. To close the "
                 "gap, add two or three brisk 20 to 30 minute walks a week with short faster stretches, and wear "
                 "supportive shoes. Within a month or two most people keep up comfortably."],
     "ask": ""},
    {"id": "transport.rail.across_canada",
     "any": ["across canada", "cross canada", "the canadian", "toronto to vancouver", "vancouver to toronto",
             "via rail", "rocky mountaineer", "coast to coast in canada", "through the canadian rockies"],
     "also": [["train", "trains", "rail", "railway", "railroad", "via rail", "rocky mountaineer", "sleeper"]],
     "answers": ["VIA Rail's Canadian runs between Toronto and Vancouver in about four days and four nights, roughly "
                 "4,500 km past lakes, prairies and the Rockies, with sleeper cabins, a dining car and dome cars for "
                 "the views. For just the Rockies, the Rocky Mountaineer runs two-day daylight trips between "
                 "Vancouver and Banff or Jasper, with a hotel night in Kamloops."],
     "ask": ""},
    {"id": "transport.nyc.grand_central_penn",
     "any": ["grand central", "penn station"],
     "also": [["same", "difference", "different", "between", "get from", "walk", "how far", "far apart",
               "which", "biggest", "largest", "busiest", "most platforms", "how many platforms", "confuse",
               "mix up", "mixed up"]],
     "not": ["menu", "oyster bar", "restaurant", "eat", "food"],
     "answers": [_stations],
     "ask": ""},
    {"id": "transport.taxi.book_ahead",
     "any": ["book", "booking", "reserve", "reserving", "schedule", "scheduling", "pre book", "prebook", "call ahead"],
     "also": [["taxi", "taxis", "cab", "cabs", "uber", "lyft", "rideshare", "car service", "minicab"],
              ["how early", "how far ahead", "how far in advance", "how long before", "in advance", "ahead",
               "night before", "beforehand", "day before", "need to book", "should i book", "last minute",
               "early morning", "morning flight", "early flight"]],
     "not": ["hotel", "hotels", "tour", "tours", "restaurant", "rental car", "car rental"],
     "answers": [_taxi_ahead],
     "ask": ""},
    {"id": "transport.airport.late_night_arrival",
     "any": ["late at night", "late night", "after midnight", "middle of the night", "red eye", "redeye",
             "land late", "landing late", "lands late", "arrive late", "arriving late", "arrives late", "late flight",
             "flight lands at midnight", "land at midnight", "land after midnight"],
     "also": [["airport", "land", "landing", "lands", "arrive", "arriving", "arrival", "flight"],
              ["city center", "city centre", "downtown", "hotel", "into the city", "into town", "get to", "way to get",
               "how do i get", "how should i get", "getting to"]],
     "not": ["pick up", "pickup", "picking up", "parking"],
     "answers": ["Late at night, a taxi from the official rank or a rideshare from the marked pickup zone is usually "
                 "the simplest and safest way in. Many airport trains and express buses stop around midnight, so "
                 "check the last departure for your landing time, and some cities run night buses instead. If you "
                 "land after 1 a.m., booking a car or a hotel shuttle ahead saves a long wait."],
     "ask": ""},
    {"id": "transport.carpool.accident_cover",
     "any": ["accident", "accidents", "crash", "crashes", "crashed", "fender bender", "collision", "injured",
             "gets hurt", "get hurt"],
     "also": [["carpool", "carpools", "carpooling", "car pool", "vanpool", "drive my coworkers", "drive coworkers",
               "driving my coworkers", "driving coworkers", "giving rides", "give rides", "ride with me"],
              ["who pays", "who's responsible", "who is responsible", "responsible", "liable", "liability", "cover",
               "covers", "covered", "coverage", "insurance", "insured", "insure", "sue", "sued", "fault"]],
     "answers": ["Usually the driver's car insurance: if the driver is at fault, their liability coverage pays for "
                 "riders' injuries, and in many states medical payments or PIP coverage pays passengers' medical bills "
                 "whatever the fault. Sharing gas money doesn't count as commercial use, but charging riders for "
                 "profit can void a personal policy, so tell your insurer about a regular carpool."],
     "ask": ""},
    {"id": "transport.airport.ride_or_park",
     "any": ["airport parking", "park at the airport", "parking at the airport", "park my car at the airport",
             "leave my car at the airport", "leave the car at the airport", "long term parking", "park there"],
     "also": [_RIDE_HIRE + ["train", "drop off", "drop me off", "dropped off"],
              ["cheaper", "cheapest", "cost", "costs", "worth", "better", "or", "save", "expensive"]],
     "answers": ["For a trip of a few days or more, a ride often wins: economy airport lots usually cost about $10 to "
                 "$25 a day, so $70 to $175 for a week, while a taxi or rideshare each way is often $30 to $70 within "
                 "15 miles. If you live far out, travel as a family or can use a cheap off-site lot with a shuttle, "
                 "parking can come out ahead, so price both for your dates."],
     "ask": "",
     "weight": 0.05},
]
