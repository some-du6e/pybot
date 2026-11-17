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
     "answers": ["Expect a thinner timetable: on public holidays most buses and trains run a Sunday or holiday "
                 "schedule, with fewer trips, later first runs and some routes skipped, and in the UK almost nothing "
                 "runs on Christmas Day. Your transit agency posts the holiday timetable on its site and app a few "
                 "days ahead."],
     "ask": ""},
    {"id": "transport.transit.platform_safety",
     "any": ["platform edge", "edge of the platform", "yellow line", "safety line", "white line", "tactile strip",
             "how far back", "stand back", "step back", "stand behind", "too close to the edge", "close to the edge",
             "near the edge", "fall onto the tracks", "fall on the tracks", "onto the tracks"],
     "also": [["platform", "platforms", "train", "trains", "subway", "metro", "tube", "station", "stations",
               "railway", "tracks"]],
     "not": ["model train*", "toy train*", "running track", "race track", "pool", "cliff", "balcony", "stage", "drop",
             "dropped", "car", "road", "crosswalk", "intersection"],
     "answers": ["Keep everyone behind the painted or bumpy warning strip, which sits roughly a meter (3 feet) from "
                 "the edge, and have young children hold your hand, or keep them in a stroller with the brake on, "
                 "until the train has stopped and its doors are open. Trains that don't stop can rush past with a "
                 "strong gust, so step well back when one is announced."],
     "ask": ""},
    {"id": "transport.bus.flag_down",
     "any": ["wave", "waving", "wave down", "flag down", "flag the bus", "flag it down", "signal the driver",
             "signal the bus", "hail the bus", "hail a bus", "stop for me", "make the bus stop", "get the bus to stop",
             "will the bus stop", "signal", "request a stop", "request stop", "bus drove past", "bus drives past", "drove right past", "drove past me",
             "passed me by", "pull over for me", "pull up for me"],
     "also": [["bus", "buses", "bus driver", "the driver"]],
     "not": ["school bus", "taxi", "cab", "uber", "lyft", "goodbye", "hello", "thank", "thanks", "wifi", "wi fi",
             "cell", "reception", "phone signal", "turn signal", "traffic signal", "traffic signals"],
     "answers": ["Often you do: at a lot of stops the driver only pulls in if someone looks like they want that bus, "
                 "so stand where the driver can see you and raise a hand as it comes, above all after dark or at a "
                 "stop shared by several routes. To get off, press the stop button or pull the cord about a block "
                 "ahead."],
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
     "answers": ["Usually a little more: express and commuter routes often charge a dollar or two above the local "
                 "fare, and premium express buses into big cities can cost around $7. Some systems accept your "
                 "regular pass plus a small extra charge and others want a dedicated express pass, so look up that "
                 "route on your agency's fares page."],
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
     "answers": ["Often, yes: lots of transit agencies sell cheaper fares or term passes to students, and many "
                 "colleges fold a free or low-cost pass (often called a U-Pass) into their fees, so ask your school's "
                 "student services first. Bring your student ID; for trains, youth railcards such as the UK's 16-25 "
                 "Railcard take a third off."],
     "ask": ""},
    {"id": "transport.transit.weekend_work_why",
     "any": ["track work", "trackwork", "maintenance", "repairs", "repair work", "engineering work", "closures",
             "closure", "shut down", "shutdowns", "closed", "close", "closes", "closing", "construction"],
     "also": [["weekend", "weekends", "overnight", "at night", "nights", "late night", "sunday", "sundays",
               "saturday", "saturdays"],
              ["why", "how come", "reason"],
              ["subway", "metro", "train", "trains", "line", "station", "tube", "rail", "railway", "transit", "tram",
               "trams", "light rail"]],
     "answers": ["Ridership is at its lowest on weekends and late at night, so shutting a line then affects far fewer "
                 "people than on a weekday, and it gives crews a long unbroken stretch instead of a few minutes "
                 "between trains. Big jobs like swapping out track, switches or signals simply can't be done with "
                 "trains running."],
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
     "answers": ["Typically a decade or so, often 7 to 15 years from the go-ahead to the first train: design, "
                 "environmental studies and securing the money take years before digging starts, then tunnels and "
                 "stations take another five or more, longest under dense city centers. Street-level light rail or "
                 "bus rapid transit can be done in 3 to 6 years."],
     "ask": ""},
]
