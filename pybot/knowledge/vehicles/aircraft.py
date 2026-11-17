"""Aircraft facts: helicopters (how they fly, uses, types), Boeing vs Airbus, the 737 and 747,
cruising height, autopilot, contrails and the busiest airport. Flight days, fear of flying and
turbulence belong to the airports task (#104); plane x aspect asks ("Is flying safe?", "the
biggest plane") are transport_modes cells; "What is a turboprop?" is a glossary term."""

PLANE = ["plane", "planes", "airplane", "airplanes", "aeroplane*", "jet", "jets", "airliner*", "aircraft", "flight",
         "flights", "fly", "flying", "pilot", "pilots", "boeing", "airbus", "aviation"]

ENTRIES = [
    {"id": "vehicles.aircraft.helicopter_flight",
     "any": ["helicopter*"],
     "also": [["fly", "flies", "flying", "work", "works", "stay up", "stay in the air", "hover", "hovers", "hovering",
               "lift", "take off", "takes off", "steer", "move forward", "go forward"]],
     "not": ["ride*", "tour*", "price*", "cost*", "book*", "used for", "toy*", "drone*"],
     "answers": ["A helicopter's spinning rotor blades are long, thin wings: as they whirl around they push air down and "
                 "create lift, so it can rise straight up and hover. The pilot tilts the spinning rotor to move forward, "
                 "back or sideways, and the small tail rotor pushes sideways to stop the body from spinning the "
                 "opposite way."],
     "ask": ""},
    {"id": "vehicles.aircraft.helicopter_uses",
     "any": ["helicopter*"],
     "also": [["used for", "use them", "use helicopters", "uses", "what do they do", "what are they for", "jobs",
               "purpose", "why do we need", "what can they do", "good for", "useful"]],
     "not": ["toy*", "drone*", "parent*", "parenting"],
     "answers": ["Helicopters go where planes can't, since they take off, land and hover without a runway: search and "
                 "rescue, air ambulances, fighting wildfires with water buckets, police and TV news, ferrying crews to "
                 "offshore oil rigs, building work like lifting heavy loads, sightseeing tours and military transport."],
     "ask": ""},
    {"id": "vehicles.aircraft.helicopter_types",
     "any": ["helicopter*"],
     "also": [["types", "kinds", "type", "kind", "different", "sorts", "models", "biggest", "largest"]],
     "not": ["toy*", "drone*", "parent*", "parenting"],
     "answers": ["Helicopters range from small two- and four-seaters used for training and tours, like the Robinson R44, "
                 "to medium utility and air-ambulance models like the Airbus H145 and Bell 407, heavy lifters like the "
                 "twin-rotor Boeing CH-47 Chinook, and military attack helicopters like the Apache. The biggest in "
                 "service is Russia's Mil Mi-26."],
     "ask": ""},
    {"id": "vehicles.aircraft.boeing_airbus",
     "any": ["boeing", "boeings"],
     "also": [["airbus", "airbuses"]],
     "answers": ["Boeing is American, building its airliners near Seattle, and Airbus is European, with its main factory "
                 "in Toulouse, France; together they build almost all big passenger jets. Their best-sellers go head to "
                 "head: the Boeing 737 against the Airbus A320 family, and the 787 and 777 against the A350 and A330. "
                 "Airbus pilots fly with side-sticks and Boeing pilots with control yokes, and flying on either is very "
                 "safe."],
     "ask": ""},
    {"id": "vehicles.aircraft.boeing_737",
     "any": ["737", "737s", "boeing 737*", "737 max"],
     "also": [["passengers", "people", "seats", "seat", "carry", "carries", "hold", "holds", "capacity", "how big",
               "how many", "size", "long", "wingspan"]],
     "answers": ["A Boeing 737 seats about 130 to 230 passengers, depending on the model and layout: the common 737-800 "
                 "and 737 MAX 8 carry around 160 to 190, six seats to a row with one aisle. It's about 34 to 44 m (110 "
                 "to 144 ft) long and flies short and medium routes of up to about 6 or 7 hours."],
     "ask": ""},
    {"id": "vehicles.aircraft.boeing_747",
     "any": ["747", "747s", "boeing 747*", "jumbo jet*"],
     "also": [["big", "bigger", "biggest", "size", "long", "large", "passengers", "people", "seats", "carry", "carries",
               "hold", "holds", "wingspan", "how many", "capacity", "weigh*", "heavy"]],
     "answers": ["A Boeing 747, the original jumbo jet, is about 70 to 76 m (230 to 250 ft) long with a wingspan of about "
                 "64 to 68 m, and usually seats around 400 to 470 passengers, with its famous hump holding an upper "
                 "deck. Boeing built over 1,500 of them between 1968 and 2023, and it's now mostly used for cargo."],
     "ask": ""},
    {"id": "vehicles.aircraft.cruising_altitude",
     "any": ["altitude", "altitudes", "how high", "high up", "feet up", "cruising height", "cruise height"],
     "also": [PLANE],
     "not": ["altitude sickness", "mountain*", "hike*", "hiking", "climb*", "ski*", "baking", "bake*", "cook*", "kite*",
             "drone*", "bird*", "eagle*", "balloon*"],
     "answers": ["Airliners cruise at about 31,000 to 42,000 feet (9.5 to 12.8 km), most often around 35,000 to 38,000, "
                 "where the thin air means less drag and better fuel economy, and they fly above most weather. Small "
                 "propeller planes stay much lower, usually under 10,000 feet."],
     "ask": ""},
    {"id": "vehicles.aircraft.autopilot",
     "any": ["autopilot*", "auto pilot*"],
     "also": [PLANE],
     "not": ["tesla*", "car", "cars", "driving", "my life", "life on autopilot", "brain on autopilot"],
     "answers": ["Not the whole flight: pilots usually fly the takeoff by hand, then switch on the autopilot for most of "
                 "the climb, cruise and descent while they monitor the systems, talk to air traffic control and plan "
                 "ahead. Many landings are hand-flown too, though autopilots on airliners can land the plane by "
                 "themselves in thick fog."],
     "ask": ""},
    {"id": "vehicles.aircraft.contrails",
     "any": ["white trail*", "white line*", "white streak*", "white lines", "trails", "trail", "contrail*",
             "vapor trail*", "vapour trail*", "chemtrail*", "streaks", "lines in the sky", "smoke behind"],
     "also": [PLANE + ["sky"]],
     "not": ["hike*", "hiking", "trail run*", "walk*", "bike*", "mountain*", "park*"],
     "answers": ["Those white lines are contrails, short for condensation trails: the hot exhaust from jet engines is "
                 "full of water vapor, which freezes into ice crystals in the very cold air at cruising height, much "
                 "like your breath on a frosty day. They linger and spread when the upper air is humid, and fade "
                 "quickly when it's dry."],
     "ask": ""},
    {"id": "vehicles.aircraft.private_jet_cost",
     "any": ["private jet*", "business jet*", "charter a jet", "charter a plane", "charter flight*", "chartering",
             "jet charter*", "private plane*", "private flight*", "charter jet*", "semi private"],
     "also": [["cost", "costs", "how much", "price", "prices", "pricing", "expensive", "rent", "renting", "charter",
               "hire", "afford", "cheap", "cheaper"]],
     "not": ["pilot*", "license", "licence", "lessons", "fuel economy"],
     "answers": ["Chartering a private jet costs roughly $3,000 to $5,000 per flight hour for a light jet seating 4 to 7, "
                 "$5,000 to $8,000 for a midsize, and $8,000 to $15,000 or more for a large cabin jet, plus fees. "
                 "Empty-leg flights, when a jet repositions, can be far cheaper, and seats on shared semi-private "
                 "services start at a few hundred dollars."],
     "ask": ""},
    {"id": "vehicles.aircraft.busiest_airport",
     "any": ["busiest", "biggest", "largest", "most passengers", "most traffic", "most flights"],
     "also": [["airport", "airports"]],
     # Asks scoped to somewhere else want that region's airports, not the world's.
     "not": ["near me", "nearest", "closest", "in europe", "in asia", "in africa", "in australia", "in canada", "in the uk",
             "in england", "in london", "in japan", "in china", "in india", "in germany", "in france", "in mexico",
             "in brazil", "in south america", "in latin america", "in the middle east", "in my", "in this", "in our",
             "terminal*", "lounge*", "parking"],
     "answers": ["Hartsfield-Jackson Atlanta International is the world's busiest airport, with over 100 million "
                 "passengers a year, and Dubai International is the busiest for international travelers. Dallas/Fort "
                 "Worth, Tokyo Haneda and London Heathrow come next. By land area, the biggest is King Fahd "
                 "International near Dammam, Saudi Arabia."],
     "ask": ""},
]
