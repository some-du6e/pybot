"""Everyday questions about traffic, air traffic control, taxis, bikes and parking that the other
transport files leave out (task #597): why buses bunch, which weekday has the least traffic, rain
and traffic, how controllers track planes and whether pilots must obey them, transit and nearby
rents, taxi night rates, whether cyclists must use the bike lane, how safe a hatchback or sedan is,
dodging and contesting parking tickets, driving on the beach, crossing mid-block and hanging a bike by its wheel.

air_ops.py answers ATC delays and controller careers; driving.py answers parking in a rental and
reading parking signs; bike_walk_aspects.py answers storing a bike in a small space."""

_ATC = ["air traffic control", "air traffic controller", "air traffic controllers", "atc", "controller",
        "controllers", "control tower", "the tower"]
_BUS = ["bus", "buses", "streetcar", "streetcars", "tram", "trams"]

_STYLES = (("hatchback", "hatchback"), ("hatchbacks", "hatchback"), ("sedan", "sedan"), ("sedans", "sedan"),
           ("coupe", "coupe"), ("coupes", "coupe"), ("convertible", "convertible"), ("convertibles", "convertible"),
           ("subcompact", "subcompact"), ("subcompacts", "subcompact"))


def _body_style(turn, ctx):
    name = "small car"
    for word, label in _STYLES:
        if word in turn.wordset:
            name = label
            break
    return ("A modern %s can be very safe: crash ratings matter more than body style, so look up the exact "
            "model's IIHS and NHTSA scores, or Euro NCAP in Europe. Size still counts when you hit something "
            "bigger, so a small car protects a little less than a midsize SUV with the same rating, but most new "
            "ones have automatic emergency braking and six or more airbags." % name)


_LAW_WORDS = ("jaywalk", "jaywalking", "jaywalked", "legal", "illegal", "law", "laws", "ticket", "fine", "fined")


def _midblock(turn, ctx):
    if not turn.wordset.isdisjoint(_LAW_WORDS):
        return ("It depends where you are: many US cities can fine you for crossing between two signalized "
                "intersections, though California, Virginia, Nevada and New York City now allow it when it's "
                "safe, and the UK has no such law. Wherever you are, a corner or marked crosswalk is the safer "
                "spot, since drivers are watching for people there.")
    return ("A corner or a marked crosswalk is safer: drivers expect people there, and in the US about three in "
            "four pedestrian deaths happen away from intersections. If you do cross mid-block, pick a spot with a "
            "clear view both ways, away from parked cars and bends, and wait for a real gap instead of stepping "
            "out between cars.")


ENTRIES = [
    {"id": "transport.bus.bunching",
     "any": ["at once", "all at once", "at the same time", "in a row", "back to back", "bunch", "bunches", "bunched",
             "bunching", "convoy", "two buses", "three buses", "2 buses", "3 buses", "come in pairs", "in pairs"],
     "also": [_BUS, ["why", "how come", "what causes", "reason", "always", "keep", "keeps", "every time"]],
     "not": ["school bus", "tour bus", "party bus", "fare", "fares", "ticket", "tickets", "transfer"],
     "weight": 0.1,
     "answers": ["It's called bus bunching: once a bus falls a little behind, more people are waiting at each stop, "
                 "so it slows down even more, while the bus behind finds empty stops and catches up, until they run "
                 "as a pair or a convoy. Agencies fight it by holding buses at timing points and adding bus lanes, "
                 "and on those routes a live tracking app beats the printed schedule."],
     "ask": ""},
    {"id": "transport.traffic.day_of_week",
     "any": ["day of the week", "which day", "what day", "best day", "worst day", "least traffic", "lightest traffic",
             "worst traffic", "heaviest traffic", "busiest day", "quietest day", "friday", "fridays", "monday",
             "mondays"],
     "also": [["traffic", "commute", "commuting", "roads", "highway", "highways", "freeway", "rush hour",
               "congestion", "jams"],
              ["day", "days", "week", "weekday", "weekdays", "friday", "fridays", "monday", "mondays", "tuesday",
               "wednesday", "thursday", "weekend", "weekends"]],
     "not": ["flight", "flights", "fly", "flying", "airport", "shopping", "grocery", "groceries", "gym", "today",
             "right now", "tonight", "this morning", "this afternoon", "website", "internet"],
     "weight": 0.1,
     "answers": ["Midweek is now the busiest: with hybrid work, Tuesday to Thursday mornings carry the most "
                 "commuters, while Mondays and Friday mornings are lighter, though Friday afternoons fill up early "
                 "with weekend getaways. Weekends are lightest overall, especially early Sunday morning, and the "
                 "worst single stretch is usually the afternoon before a holiday weekend."],
     "ask": ""},
    {"id": "transport.traffic.rain",
     "any": ["rain", "rains", "raining", "rainy", "wet weather", "wet roads", "downpour", "storm", "storms",
             "snow", "snowy", "snowing", "bad weather"],
     "also": [["traffic", "commute", "rush hour", "congestion", "jam", "jams", "drive time", "drive times"],
              ["worse", "slower", "slow", "longer", "heavier", "bad", "affect", "affects", "why", "more"]],
     "not": ["today", "right now", "tonight", "forecast", "this morning", "bike", "biking", "cycling", "walk",
             "walking", "traffic light", "traffic lights"],
     "weight": 0.1,
     "answers": ["Yes, noticeably: even light rain slows traffic and cuts how many cars a road can move, because "
                 "drivers brake earlier and leave bigger gaps, and crashes jump, above all in the first rain after a "
                 "dry spell, when oil makes the road slick; snow is worse still. Leave 10 to 20 minutes earlier and "
                 "double your following distance."],
     "ask": ""},
    {"id": "transport.air.atc_tracking",
     "any": ["keep track", "keeps track", "keep tabs", "track of", "manage", "manages", "handle", "handles",
             "juggle", "so many planes", "all those planes", "all the planes", "how many planes", "radar", "sector",
             "sectors", "how do they", "how does it work"],
     "also": [_ATC],
     "not": ["become", "career", "salary", "pay", "paid", "training", "delay", "delays", "delayed", "hold",
             "holding", "strike", "remote control", "drone", "tv", "game", "stress", "stressful"],
     "weight": 0.1,
     "answers": ["They split the sky into sectors, each run by one or two controllers watching radar, where every "
                 "plane's transponder shows its flight number, height and speed. A controller typically handles a "
                 "dozen or so planes at a time and hands each one to the next sector by radio as it crosses the "
                 "boundary, from the tower to departure, the cruise-level centers and approach, while computers "
                 "flag any two planes getting too close."],
     "ask": ""},
    {"id": "transport.air.atc_authority",
     "any": ["have to do what", "have to follow", "have to listen", "have to obey", "must follow", "must obey",
             "obey", "ignore", "disobey", "refuse", "say no", "overrule", "in charge", "final say", "the boss"],
     "also": [_ATC, ["pilot", "pilots", "captain", "captains"]],
     "weight": 0.1,
     "answers": ["Yes, in controlled airspace pilots have to follow air traffic control's instructions, but the "
                 "captain has the final say on safety: if an instruction would be unsafe, the pilot replies "
                 "'unable' and asks for something else, and in an emergency can do whatever it takes and explain "
                 "afterward. In practice it's teamwork, and pilots ask for changes like a new altitude to dodge "
                 "turbulence all the time."],
     "ask": ""},
    {"id": "transport.transit.nearby_values",
     "any": ["rent", "rents", "property value*", "home value*", "house price*", "home price*", "housing price*",
             "real estate", "gentrif*", "property prices", "housing costs"],
     "also": [["subway", "subways", "metro", "light rail", "train station", "station", "stations", "transit",
               "new line", "rail line", "streetcar", "tram", "subway line", "subway extension"]],
     "not": ["rent a car", "rental car", "car rental", "bike rental", "rent a bike", "scooter", "parking",
             "rent bikes"],
     "weight": 0.1,
     "answers": ["Usually, yes: homes within walking distance of a new rail station tend to gain value, often "
                 "somewhere around 5 to 20%, and rents follow, with much of the jump priced in once the line is "
                 "approved, years before it opens. Noise and construction can weigh on the blocks right next to the "
                 "work while it's being built."],
     "ask": ""},
    {"id": "transport.taxi.night_rates",
     "any": ["at night", "night time", "nighttime", "after midnight", "late night", "late at night", "overnight",
             "night rate", "night rates", "night fare", "night fares", "night surcharge", "surcharge", "surcharges",
             "weekend rate", "holiday rate", "on holidays"],
     "also": [["taxi", "taxis", "cab", "cabs", "taxi fare", "cab fare", "minicab", "minicabs"],
              ["more", "extra", "higher", "expensive", "cost", "costs", "price", "prices", "charge", "charges",
               "rate", "rates", "fare", "fares", "surcharge", "surcharges"]],
     "not": ["uber", "lyft", "safe", "safety", "alone", "woman", "women", "scared"],
     "weight": 0.1,
     "answers": ["Often, yes: many cities add a night or holiday tariff, from a small flat surcharge (New York adds "
                 "$1 between 8 p.m. and 6 a.m.) to a higher rate per mile late at night, as with London's black "
                 "cabs after 10 p.m. Ride apps have no set night rate, but surge pricing around closing time can "
                 "cost even more, so compare both before you ride."],
     "ask": ""},
    {"id": "transport.cycling.must_use_lane",
     "any": ["have to use", "have to ride in", "have to stay in", "required to use", "required to ride",
             "must use", "must ride", "need to use", "need to ride in", "need to stay in", "ride in the road",
             "ride on the road", "use the bike lane", "stay in the bike lane", "leave the bike lane", "mandatory",
             "compulsory"],
     "also": [["bike lane", "bike lanes", "cycle lane", "cycle lanes", "bike path", "bike paths", "cycle path",
               "cycle paths", "cycle track", "bikeway"]],
     "not": ["car", "cars", "drive", "driving", "park", "parked", "parking", "scooter", "e scooter", "motorcycle"],
     "weight": 0.1,
     "answers": ["In many US states, yes: you're expected to use a bike lane where there is one, but the law lets "
                 "you leave it to pass, turn left, or get around glass, parked cars and other hazards. Some states "
                 "don't require it and UK cycle lanes are optional, while signed cycle paths are compulsory in "
                 "Germany and the Netherlands; riding outside the lane when it's unsafe is always allowed."],
     "ask": ""},
    {"id": "transport.cars.body_style_safety",
     "any": ["safe", "safer", "safest", "safety", "crash", "crashes", "dangerous", "protect"],
     "also": [["hatchback", "hatchbacks", "sedan", "sedans", "coupe", "coupes", "convertible", "convertibles",
               "subcompact", "subcompacts", "small car", "small cars", "compact car", "compact cars"]],
     "not": ["car seat", "car seats", "kids", "baby", "parking", "neighborhood", "leave", "alone", "lock", "steal",
             "stolen", "theft", "insurance", "dog", "dogs", "winter", "snow"],
     "answers": [_body_style],
     "ask": ""},
    {"id": "transport.parking.avoid_tickets",
     "any": ["parking ticket", "parking tickets", "parking fine", "parking fines", "parking citation",
             "parking citations", "parking violation", "parking violations", "ticketed", "towed"],
     "also": [["avoid", "avoiding", "stop getting", "keep getting", "keep from", "never get", "not get", "prevent",
               "tips", "so many", "how do i not"]],
     "not": ["rental", "rent a car", "rental car", "contest", "fight", "dispute", "appeal", "ignore", "out of state",
             "speeding"],
     "weight": 0.1,
     "answers": ["Read every sign on the block before you walk away, since street-cleaning days, rush-hour tow zones "
                 "and permit hours often hide on the second or third sign, and check the curb color and your "
                 "distance from hydrants (15 feet in most US cities). Pay through the city's parking app so it warns "
                 "you before time runs out, and photograph the signs and your car in case you need to contest a "
                 "ticket."],
     "ask": ""},
    {"id": "transport.parking.contest_ticket",
     "any": ["contest", "contesting", "fight", "fighting", "dispute", "disputing", "appeal", "appealing", "challenge",
             "get out of", "get it dismissed", "dismissed", "unfair", "wrongly", "by mistake"],
     "also": [["parking ticket", "parking tickets", "parking fine", "parking fines", "parking citation",
               "parking citations", "parking violation", "parking violations"]],
     "not": ["speeding", "speed camera", "red light", "rental", "rent a car", "rental car"],
     "weight": 0.1,
     "answers": ["Contest it before the deadline printed on the ticket, often 21 to 30 days, through the city's "
                 "online form or by asking for a hearing. The evidence that wins is photos of a missing or confusing "
                 "sign, a faded curb or a broken meter, a paid parking receipt, or a mistake on the ticket itself "
                 "such as the wrong plate, street or time."],
     "ask": ""},
    {"id": "transport.road.beach_driving",
     "any": ["drive on the beach", "driving on the beach", "drive on beaches", "driving on beaches",
             "drive onto the beach", "beach driving", "drive on the sand", "driving on sand", "drive on sand",
             "car on the beach", "truck on the beach", "jeep on the beach", "park on the beach",
             "parking on the beach"],
     "weight": 0.2,
     "answers": ["Only where it's allowed: most beaches ban cars, but some welcome them, like Daytona Beach and "
                 "other stretches of Florida's coast, the Outer Banks, Texas's Padre Island and much of Australia's "
                 "coast, usually with a permit, a speed limit around 10 mph and set areas or hours. You'll want "
                 "four-wheel drive and tires let down to about 20 psi so you don't sink, and keep off the dunes and "
                 "nesting areas."],
     "ask": ""},
    {"id": "transport.walking.midblock_crossing",
     "any": ["middle of the block", "middle of the road", "middle of the street", "mid block", "midblock",
             "jaywalk", "jaywalking", "jaywalked", "cross anywhere", "between intersections", "not at a crosswalk",
             "outside the crosswalk", "away from a crosswalk", "no crosswalk"],
     "also": [["cross", "crossing", "crosses", "walk", "walking", "pedestrian", "pedestrians", "safe", "safer",
               "legal", "illegal", "ticket", "jaywalk", "jaywalking", "jaywalked"]],
     "not": ["drive", "driving", "deer", "animal", "dog", "chicken", "joke", "bike", "cycling", "stopped",
             "broke down", "breakdown"],
     "weight": 0.1,
     "answers": [_midblock],
     "ask": ""},
    {"id": "transport.bike.hang_by_wheel",
     "any": ["hang", "hanging", "hung", "hook", "hooks", "vertical", "vertically", "upside down", "on the wall",
             "from the ceiling"],
     "also": [["wheel", "wheels", "rim", "rims", "spokes", "hydraulic", "disc brake", "disc brakes", "carbon"],
              ["bike", "bikes", "bicycle", "bicycles", "mountain bike", "road bike", "ebike", "e bike"]],
     "not": ["car", "truck", "hitch", "bike rack for my car"],
     "weight": 0.1,
     "answers": ["Yes, hanging a bike by a wheel is fine for nearly any bike, since the wheels carry far more than "
                 "its weight every time you ride. Use a rubber-coated hook screwed into a stud or joist, hang it by "
                 "the front wheel with a mat under the back tire for drips, and if hydraulic disc brakes feel soft "
                 "after a while, squeeze the lever a few times before you ride."],
     "ask": ""},
]
