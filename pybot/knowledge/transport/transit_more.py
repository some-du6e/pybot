"""More bus, subway and road asks the mode rows leave out (task #564): how often trains run at
night and on weekends, tracking a bus live, why buses bunch, asking for your stop, bikes on the
bus, paratransit, why new lines cost so much and how tunnels are dug, idling in traffic, the
Move Over law and how traffic lights sense a waiting car.

transit_aspects.py answers holidays, platforms, flagging a bus and fares; live/ answers the next
bus and today's delays."""

_SUBWAY = ["subway", "subways", "metro", "underground", "tube", "train", "trains", "el", "light rail", "u bahn"]
_BUS = ["bus", "buses", "city bus", "the bus"]
_LIGHT = ["traffic light", "traffic lights", "traffic signal", "traffic signals", "stoplight", "stoplights",
          "stop light", "stop lights", "red light", "red lights", "the lights"]

ENTRIES = [
    {"id": "transport.subway.frequency",
     "any": ["how often", "how frequent", "how frequently", "every how many", "frequency", "less often",
             "more often", "wait longer", "longer waits", "how long between", "time between"],
     "also": [_SUBWAY, ["night", "late", "late at night", "midnight", "weekend", "weekends", "saturday", "sunday",
                        "sundays", "rush hour", "off peak", "evening", "evenings", "early morning", "midday"]],
     "not": ["bus", "buses", "maintenance", "track work", "holiday", "delay", "delays", "dog", "puppy", "train my",
             "workout", "gym", "exercise", "train for", "should i train", "do i train", "marathon"],
     "answers": ["In most big cities, trains come every 2 to 5 minutes at rush hour, every 5 to 10 minutes midday, "
                 "and every 10 to 20 minutes late at night and on weekends, when crews do track work. New York's "
                 "subway runs all night, but many systems close from around midnight or 1 a.m. until 5 or 6 a.m.; "
                 "the transit app shows your line's schedule."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bus.live_tracking",
     "any": ["track my bus", "track the bus", "tracking my bus", "bus tracker", "live bus", "real time", "realtime",
             "live tracking", "live map", "where my bus is", "where the bus is", "gps"],
     "also": [_BUS],
     "not": ["school bus", "uber", "lyft", "package", "delivery", "flight"],
     "answers": ["Most transit agencies share live bus locations: Google Maps, Apple Maps, the Transit app and "
                 "Moovit show real-time arrivals (look for the live or pulsing icon), and your agency's own app or "
                 "website usually has a live map and alerts. Many stops also show a stop number you can text for the "
                 "next arrivals."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bus.bunching",
     "any": ["bunch", "bunches", "bunching", "bunched", "come together", "come in pairs", "come in threes",
             "two at once", "three at once", "two at a time", "all at once", "at the same time", "back to back",
             "right behind each other", "one after another"],
     "also": [_BUS + ["trains", "streetcars", "trams"]],
     "not": ["school"],
     "answers": ["It's called bus bunching: when one bus falls a little behind, more people are waiting at each "
                 "stop, so it takes longer to board and slips further behind, while the next bus finds empty stops "
                 "and catches up. Agencies fight it with bus lanes, faster tap-on boarding and holding buses at "
                 "timing stops."],
     "ask": ""},
    {"id": "transport.bus.request_stop",
     "any": ["get off", "my stop", "next stop", "stop button", "pull the cord", "request a stop", "request stop",
             "stop requested", "ring the bell", "let the driver know", "tell the driver", "signal the driver"],
     "also": [_BUS + ["driver", "streetcar", "tram"],
              ["how do i", "how do you", "what do i do", "how will i know", "how do i know", "let", "tell", "signal",
               "press", "pull", "ring", "button", "cord"]],
     "not": ["train", "trains", "subway", "metro", "school bus", "lost", "left my", "wave", "flag"],
     "answers": ["Press one of the stop buttons or pull the cord along the windows about a block before your stop; a "
                 "'stop requested' sign lights up at the front and the driver pulls over. Use the back door if you "
                 "can, and if you're not sure where to get off, ask the driver when you board or follow the live "
                 "map in a transit app."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bus.bike_on_bus",
     "any": ["bike", "bikes", "bicycle", "bicycles", "ebike", "e bike", "scooter", "bike rack", "bike racks"],
     "also": [_BUS, ["bring", "take", "put", "load", "carry", "allowed", "rack", "racks", "on the bus", "on a bus",
                     "on buses"]],
     "not": ["bike lane", "bike lanes", "bus lane", "school bus", "instead of", "or the bus", "or take the bus",
             "faster", "cheaper", "versus", "vs"],
     "answers": ["Usually yes: most US city buses have a fold-down rack on the front for two or three bikes, free "
                 "with your fare. Tell the driver, lower the rack, lift the bike in by its wheels and swing the "
                 "support arm over the front tire; folding bikes can usually ride inside. Racks are first come, first "
                 "served, so have a plan B at rush hour."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.transit.paratransit",
     "any": ["paratransit", "access a ride", "dial a ride", "ada ride", "ada rides", "sign up", "qualify",
             "apply", "eligible", "eligibility", "who can use", "how does", "what is"],
     "also": [["paratransit", "access a ride", "dial a ride", "ada ride", "ada rides"]],
     "not": ["wheelchair van rental", "parking permit", "placard"],
     "answers": ["Paratransit is a shared door-to-door ride service for people whose disability keeps them from "
                 "using regular buses and trains. In the US the ADA requires transit agencies to offer it within "
                 "about 3/4 mile of their routes, for no more than twice the regular fare; you apply to your local "
                 "agency, usually with a form from your doctor, then book rides a day ahead."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.transit.construction_cost",
     "any": ["cost so much", "costs so much", "so expensive", "expensive to build", "cost to build", "costs to build",
             "how much does it cost", "billion", "billions", "how are", "how do they", "dig", "digging", "dug",
             "tunnel", "tunnels", "tunneling", "tunnelling", "boring machine", "boring machines"],
     "also": [["subway", "subways", "metro", "underground", "rail line", "new line", "new lines", "light rail",
               "tube", "subway line", "subway extension", "metro line"],
              ["cost so much", "costs so much", "so expensive", "expensive", "cost to build", "costs to build",
               "billion", "billions", "dig", "digging", "dug", "tunnel", "tunnels", "tunneling", "tunnelling",
               "boring machine", "boring machines", "built", "build", "building"]],
     "not": ["fare", "fares", "ticket", "tickets", "ride cost", "pass", "minecraft", "game", "safe", "scared",
             "claustrophob*", "stuck", "stopped", "trapped", "delay", "delayed", "evacuate", "evacuated",
             "broke down", "breaks down"],
     "answers": ["Most new lines go deep under busy streets, so crews dig with giant tunnel boring machines that "
                 "grind through the ground and line the tunnel with concrete rings as they go, or open up the street "
                 "and roof it over (cut and cover). The stations are the costly part: moving pipes and cables, "
                 "propping up buildings overhead and digging huge caverns, which is why a mile can run from a few "
                 "hundred million to over a billion dollars."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.driving.idling",
     "any": ["idling", "idle", "idles", "idled", "stop and go", "stop go", "engine off", "turn off the engine",
             "turn off my engine", "turning off the engine", "turning off my engine", "shut off the engine",
             "switch off the engine", "turn off the car", "turning off the car", "start stop", "auto stop"],
     "also": [["fuel", "gas", "mileage", "mpg", "waste", "wastes", "wasting", "save", "saves", "saving", "burn",
               "burns", "economy", "efficient", "more fuel", "more gas"]],
     "not": ["warm up", "warming up", "winter", "cold morning", "battery", "starter", "generator", "lawn mower",
             "boat", "ac", "air conditioning"],
     "answers": ["Yes: an idling engine burns roughly a quarter to a half gallon of gas an hour while you go nowhere, "
                 "so stop-and-go traffic can cut your mileage by 10 to 40% on the same trip. Switching off pays if "
                 "you'll be stopped for more than about 10 seconds, which is what auto start-stop does, and gentle "
                 "acceleration with steady gaps saves the most."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.driving.move_over",
     "any": ["move over", "slow down and move over", "change lanes", "pass", "passing", "stopped on the shoulder",
             "on the shoulder", "side of the road", "flashing lights", "lights flashing"],
     "also": [["police car", "police cars", "cop car", "cop cars", "police", "cop", "trooper", "ambulance",
               "ambulances", "fire truck", "fire trucks", "tow truck", "tow trucks", "emergency vehicle",
               "emergency vehicles"],
              ["shoulder", "side of the road", "roadside", "stopped", "parked", "pulled over"]],
     "not": ["siren", "sirens", "behind me", "coming up behind", "pulled me over", "got pulled over", "ticket for"],
     "answers": ["Yes: every US state has a Move Over law. When you pass a police car, ambulance, fire truck or tow "
                 "truck stopped on the shoulder with its lights flashing, move over a lane if you can do it safely, "
                 "and if you can't, slow down well below the limit, often to 20 mph under. Fines run to hundreds of "
                 "dollars, and many states now include any stopped car with its hazards on."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.driving.light_sensors",
     "any": ["sensor", "sensors", "know when", "know that", "know a car", "know i am", "detect", "detects",
             "detecting", "notice", "notices", "never changes", "never change", "will not change",
             "does not change", "did not change", "would not change", "takes forever", "waiting forever",
             "for ages", "forever", "trip the light", "trigger the light", "triggers the light"],
     "also": [_LIGHT],
     "not": ["camera ticket", "red light camera", "red light cameras", "speed camera", "photo", "ticket", "tickets",
             "dashboard", "warning light", "check engine", "check engine light", "plant", "plants", "grow"],
     "answers": ["Most lights at quieter intersections use sensors: a loop of wire cut into the pavement just behind "
                 "the stop line that senses the metal of a car above it, or a small camera or radar on the signal "
                 "pole. Stop right at the line so you're over the loop (on a bike, line up over the cut marks); if a "
                 "light never changes, its sensor may be broken, which you can report to the city."],
     "ask": "",
     "weight": 0.1},
]
