"""Riding buses, subways and trains: aspects the mode rows leave out (task #564). Holiday service,
how far back to stand on a platform, flagging a bus down, express-bus and student fares, why track
work lands on weekends, and how long a new line takes to build.

modes_city.py and modes_rail.py answer safety, cost, first rides and etiquette for each mode;
live/transit_local.py answers the next bus and today's delays."""

_TRANSIT = ["bus", "buses", "train", "trains", "subway", "subways", "metro", "transit", "tube", "tram", "trams",
            "light rail", "streetcar", "ferry", "ferries", "public transport", "public transportation"]

ENTRIES = [
    {"id": "transport.transit.holiday_service",
     "any": ["public holiday", "public holidays", "bank holiday", "bank holidays", "holiday", "holidays",
             "christmas", "new year*", "thanksgiving", "memorial day", "labor day", "fourth of july", "4th of july",
             "july 4th", "easter", "boxing day", "independence day", "mlk day", "presidents day", "veterans day",
             "good friday"],
     "also": [_TRANSIT,
              ["run", "running", "runs", "schedule", "schedules", "service", "operate", "operating", "timetable",
               "timetables", "open", "closed"]],
     "not": ["on holiday", "holiday in", "holiday to", "go on holiday", "going on holiday", "holiday trip",
             "holiday travel", "travel for the holidays", "traveling for the holidays", "travelling for the holidays",
             "christmas market*", "christmas lights", "gift", "gifts", "present", "presents", "flight", "flights",
             "busy", "crowded", "fare", "fares", "price", "prices", "book", "booking", "tickets"],
     "answers": ["Most transit systems switch to a Sunday or reduced holiday schedule on public holidays, so buses and "
                 "trains may come less often, start later or skip some routes, and some, like most UK trains, don't "
                 "run at all on Christmas Day. Check your agency's website or app for the holiday service notice "
                 "before you head out."],
     "ask": ""},
    {"id": "transport.transit.platform_safety",
     "any": ["platform edge", "edge of the platform", "yellow line", "safety line", "white line", "tactile strip",
             "how far back", "stand back", "step back", "stand behind", "too close to the edge", "close to the edge",
             "near the edge", "fall onto the tracks", "fall on the tracks", "onto the tracks"],
     "also": [["platform", "platforms", "train", "trains", "subway", "metro", "tube", "station", "stations",
               "railway", "tracks"]],
     "not": ["model train*", "toy train*", "running track", "race track", "pool", "cliff", "balcony", "stage", "drop",
             "dropped", "car", "road", "crosswalk", "intersection"],
     "answers": ["Stay behind the yellow or white safety line, usually about 2 to 3 feet (a meter) from the edge, and "
                 "keep young kids holding your hand, or a stroller's brakes on, until the train has fully stopped and "
                 "the doors open. Express trains can pass very fast with a strong gust, so step well back when one is "
                 "announced."],
     "ask": ""},
    {"id": "transport.bus.flag_down",
     "any": ["wave", "waving", "wave down", "flag down", "flag the bus", "flag it down", "signal the driver",
             "signal the bus", "hail the bus", "hail a bus", "stop for me", "make the bus stop", "get the bus to stop",
             "will the bus stop", "signal", "request a stop", "request stop", "bus drove past", "bus drives past", "drove right past", "drove past me",
             "passed me by", "pull over for me", "pull up for me"],
     "also": [["bus", "buses", "bus driver", "the driver"]],
     "not": ["school bus", "taxi", "cab", "uber", "lyft", "goodbye", "hello", "thank", "thanks", "wifi", "wi fi",
             "cell", "reception", "phone signal", "turn signal", "traffic signal", "traffic signals"],
     "answers": ["Usually, yes: at many stops the bus only pulls over if someone looks ready to board, so stand at the "
                 "stop and step forward or wave as it approaches, especially at night or where several routes share a "
                 "stop. To get off, press the stop button or pull the cord about a block before your stop."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bus.express_fare",
     "any": ["express", "express bus", "express buses", "express route", "express routes", "express service",
             "commuter bus", "commuter buses", "limited stop", "rapid bus", "premium bus"],
     "also": [["cost", "costs", "price", "fare", "fares", "pass", "passes", "more expensive", "pay", "ticket",
               "tickets", "charge", "extra", "same price"],
              ["bus", "buses", "route", "routes", "service"]],
     "not": ["train", "trains", "amtrak", "acela", "rail", "subway", "metro", "flight", "airport", "shipping",
             "delivery", "mail", "checkout", "lane", "american express", "amex", "passport"],
     "answers": ["Express buses often cost a bit more than a local ride, typically a dollar or two extra, and commuter "
                 "express routes into big cities can run about $7. Many systems take your regular pass with a small "
                 "step-up fare, while others need an express pass, so check your agency's fare page for that route."],
     "ask": ""},
    {"id": "transport.transit.student_fares",
     "any": ["student", "students", "student discount", "student discounts", "student fare", "student fares",
             "student pass", "student passes", "student card", "u pass", "upass", "semester pass", "college student",
             "university student"],
     "also": [["bus", "buses", "transit", "train", "trains", "subway", "metro", "tube", "public transport",
               "public transportation", "fare", "fares", "bus pass", "travel card", "railcard"],
              ["discount*", "cheaper", "cheap", "reduced", "free", "deal", "deals", "save", "saving", "half price",
               "concession*", "lower"]],
     "not": ["flight", "flights", "plane", "airline", "airlines", "laptop", "software", "movie", "movies", "museum",
             "gym", "insurance", "amazon", "spotify", "apple", "car", "driving", "lessons", "tuition", "loan", "loans"],
     "answers": ["Often, yes: many transit agencies offer reduced student fares or discounted semester passes, and lots "
                 "of colleges build a free or cheap transit pass (often called a U-Pass) into student fees, so check "
                 "your school's transportation office first. You'll usually need your student ID, and for trains look "
                 "for youth railcards like the UK's 16-25 Railcard, which takes a third off."],
     "ask": ""},
    {"id": "transport.transit.weekend_work_why",
     "any": ["track work", "trackwork", "maintenance", "repairs", "repair work", "engineering work", "closures",
             "closure", "shut down", "shutdowns", "closed", "close", "closes", "closing", "construction"],
     "also": [["weekend", "weekends", "overnight", "at night", "nights", "late night", "sunday", "sundays",
               "saturday", "saturdays"],
              ["why", "how come", "reason"],
              ["subway", "metro", "train", "trains", "line", "station", "tube", "rail", "railway", "transit", "tram",
               "trams", "light rail"]],
     "answers": ["Because far fewer people ride on weekends and late at night than at weekday rush hours, so closing a "
                 "line then disrupts the fewest riders while giving crews long, uninterrupted hours to work safely. "
                 "Jobs like replacing track, switches or signals can't be done in the few minutes between trains, so "
                 "the line has to be shut."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.transit.project_timeline",
     "any": ["how long", "how many years", "years", "take so long", "taking so long", "so slow", "timeline"],
     "also": [["subway", "metro", "light rail", "rail line", "train line", "transit", "tram", "streetcar", "railway",
               "rail", "tube"],
              ["extension", "extensions", "expansion", "expansions", "new line", "new lines", "new station",
               "new stations", "project", "projects", "built", "build", "building", "being built"]],
     "not": ["ride", "trip", "journey", "commute", "get to", "get from", "closed", "closure", "shut", "delay",
             "delays", "detour", "detours", "model", "lego", "toy"],
     "answers": ["Usually 7 to 15 years from approval to opening day: planning, environmental review and lining up "
                 "funding take several years, then tunneling and building stations take five or more, and underground "
                 "lines in dense cities take longest. Above-ground light rail or bus rapid transit can open in 3 to 6 "
                 "years."],
     "ask": ""},
]
