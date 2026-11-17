"""Vehicle types and choices: buying a pickup truck, kinds of trucks, minivan pros and cons, the
safest cars, checking a used EV, kinds of trains and how electric trains get power. Car body
style definitions ("What is a hatchback?") are glossary terms; X-vs-Y pairs ("SUV or minivan?")
are in compare; lists of popular models are examples rows (knowledge/lists/travel_transport.py)."""

TRUCK = ["truck", "trucks", "pickup", "pickups", "pickup truck*", "pick up truck*"]

NOT_TRUCK = ["food truck*", "fire truck*", "fire engine*", "toy truck*", "dump truck*", "tow truck*", "semi", "semis",
             "18 wheeler*", "truck driver*", "trucking", "truckers", "monster truck*", "garbage truck*",
             "moving truck*", "ice cream truck*", "rent a truck", "rental truck*", "u haul", "grocery pickup",
             "curbside pickup", "pickup line*"]

TRAIN = ["train", "trains", "rail", "railway", "railways", "railroad*", "locomotive*"]

# "train" the verb: workouts, pets and people.
NOT_TRAIN = ["exercise*", "workout*", "train my", "train your", "train for", "train a", "train the", "dog*", "puppy",
             "puppies", "muscle*", "legs", "arms", "strength", "employee*", "staff", "model", "models", "ai",
             "toy train*", "train set*", "model train*", "training"]

ENTRIES = [
    {"id": "vehicles.cars.pickup_buying",
     "any": TRUCK,
     "also": [["buy", "buying", "consider", "considering", "should i get", "which", "what kind", "what type", "look for",
               "choose", "choosing", "thinking of getting", "thinking about getting", "best", "good", "recommend*",
               "shopping for", "need to know"]],
     "not": NOT_TRUCK + ["types of trucks", "kinds of trucks", "different trucks", "different types", "main types",
                         "insurance", "lease*", "loan*"],
     "answers": ["Start with what you'll tow and haul: a midsize pickup like the Toyota Tacoma or Ford Ranger tows about "
                 "3,500 to 7,500 pounds and fits garages and parking spots, while a full-size Ford F-150, Ram 1500 or "
                 "Chevy Silverado tows 8,000 to 13,000. Then pick the cab (a crew cab for a real back seat), bed length, "
                 "and four-wheel drive if you see snow or dirt roads, and expect worse fuel economy than a car."],
     "ask": "What will you mostly use it for?"},
    {"id": "vehicles.cars.truck_types",
     "any": ["types of trucks", "kinds of trucks", "type of truck", "kind of truck", "different trucks",
             "types of truck", "main types", "different types", "different kinds", "sorts of trucks"],
     "also": [["truck", "trucks", "lorries", "lorry"]],
     "not": ["food truck*", "toy*", "kid*", "child*", "toddler*", "pickup line*"],
     "answers": ["Trucks run from pickups (compact, midsize like the Toyota Tacoma, full-size like the Ford F-150, and "
                 "heavy-duty) to box trucks and cargo vans for deliveries, dump trucks, cement mixers, tow trucks, fire "
                 "trucks, garbage trucks and the big semi trucks, or 18-wheelers, that haul freight on highways."],
     "ask": ""},
    {"id": "vehicles.cars.minivan",
     "any": ["minivan", "minivans", "mini van", "mini vans"],
     "also": [["pros and cons", "pros", "cons", "worth it", "worth getting", "good idea", "should i", "advantages",
               "disadvantages", "downsides", "benefits", "good choice", "thinking of buying", "thinking about buying",
               "considering", "good for"]],
     "not": ["suv", "suvs", "or an suv", "versus", "vs", "difference"],
     "answers": ["Minivans are the most practical family car: sliding doors that won't hit parked cars, easy access to a "
                 "roomy third row, a low floor for kids and car seats, and huge cargo space, and hybrids like the Toyota "
                 "Sienna get about 36 mpg. The trade-offs are the boxy image, less snow and rough-road ability than an "
                 "SUV (though some offer all-wheel drive), and a bigger car to park."],
     "ask": "How many people do you usually carry?"},
    {"id": "vehicles.cars.safest",
     "any": ["safest car*", "safest vehicle*", "safest suv*", "safest family car*", "safest minivan*",
             "safest truck*", "safest brand*", "safe car*", "safe family car*", "safe suv*", "crash test*",
             "crash rating*", "safety rating*", "top safety pick*", "safest new car*", "safest used car*", "safest one"],
     "also": [["car", "cars", "vehicle", "vehicles", "suv", "suvs", "minivan*", "truck*", "brand*", "buy", "buying",
               "model*", "safest", "safe", "crash", "rating*", "pick"]],
     "not": ["car seat*", "booster*", "parking lot*", "safe place*", "safe area*", "neighborhood*", "keep my car safe",
             "stolen", "theft"],
     "answers": ["The safest cars are the ones with top crash-test results, so check for an IIHS Top Safety Pick+ and a "
                 "5-star NHTSA rating, which many Volvo, Subaru, Toyota, Honda, Mazda, Hyundai and Genesis models earn. "
                 "Bigger, heavier vehicles protect better in a crash, and automatic emergency braking and blind-spot "
                 "warning help you avoid one."],
     "ask": ""},
    {"id": "vehicles.cars.used_ev",
     "any": ["used electric car*", "used ev", "used evs", "second hand electric*", "secondhand electric*", "used tesla*",
             "pre owned electric*", "used electric vehicle*", "used hybrid*", "older electric car*", "older ev"],
     "not": ["sell*", "trade in*", "value of my"],
     "answers": ["With a used EV the battery matters most: ask for a battery health report and aim for 80% or more of its "
                 "original capacity, check how much of the 8-year battery warranty is left, and test the real range on "
                 "a full charge. Make sure it can use the fast chargers near you, and have a mechanic check the brakes, "
                 "tires and suspension, which wear like any car's."],
     "ask": ""},
    {"id": "vehicles.cars.sports_car",
     "any": ["sports car*", "sport car*", "supercar*", "muscle car*"],
     "also": [["good idea", "worth it", "worth buying", "worth getting", "should i", "pros", "cons", "downsides",
               "practical", "everyday", "daily driver", "first car", "thinking of buying", "thinking about buying",
               "thinking of getting", "thinking about getting", "considering", "expensive", "insurance", "insure"]],
     "not": ["toy*", "racing game*", "video game*", "kid*", "child*"],
     "answers": ["A sports car is great fun if you love driving and have another way to haul people and stuff, but "
                 "expect insurance that's often 20 to 50% higher, premium fuel, a firm ride, little cargo space and poor "
                 "snow handling. Many drivers find a sporty hatchback or a used Mazda MX-5 Miata gives most of the fun "
                 "for far less money."],
     "ask": "Would it be your only car?"},
    {"id": "vehicles.cars.convertible",
     "any": ["convertible", "convertibles", "convertible car*", "cabriolet*", "soft top*", "drop top*"],
     "also": [["practical", "worth it", "good idea", "should i", "pros", "cons", "downsides", "everyday", "daily",
               "winter", "snow", "rain", "safe", "safety", "thinking of buying", "thinking about buying",
               "thinking of getting", "thinking about getting", "considering", "leak*", "noisy", "noise"]],
     "not": ["car seat*", "crib*", "sofa*", "couch*", "laptop*", "note*", "bond*", "stroller*", "backpack*", "bag*",
             "pants", "dress*", "jacket*", "bra", "bras"],
     "answers": ["A convertible works as an everyday car more than you'd think: modern soft tops are well insulated, "
                 "and most have roll bars or pop-up hoops for safety. The trade-offs are a smaller trunk, more road "
                 "noise, tighter back seats, higher insurance and a roof that needs care, so it suits sunny climates "
                 "and anyone who can live without much cargo space."],
     "ask": "Would it be your main car?"},
    {"id": "vehicles.cars.small_city_car",
     "any": ["small car*", "compact car*", "city car*", "little car*", "small cars for the city", "car for the city",
             "car for city driving", "car for a city", "easy to park", "subcompact*"],
     "also": [["recommend*", "suggest*", "good", "best", "which", "what", "looking for", "options", "buy", "buying", "get"]],
     "not": ["toy*", "rental*", "rent", "insurance", "parking ticket*", "parking spot*", "garage*"],
     "answers": ["Good small cars for the city include the Mini Cooper, Toyota Yaris or Corolla Hatchback, Honda Fit "
                 "(the Jazz outside the US), Hyundai i10 or Venue, Kia Picanto or Soul, Fiat 500 and Volkswagen Polo, "
                 "and small EVs like the Fiat 500e are ideal for short trips. A hatchback gives the most room for its "
                 "size and is the easiest to park."],
     "ask": "New or used, and what's your budget?"},
    {"id": "vehicles.cars.classic",
     "any": ["classic car*", "vintage car*", "antique car*", "collector car*", "count as a classic",
             "considered a classic", "become a classic", "becomes a classic", "classic status", "classic plate*"],
     "also": [["what makes", "what is", "what are", "what counts", "how old", "considered", "qualify", "qualifies",
               "definition", "define", "mean", "means", "count as"],
              ["car", "cars", "vehicle", "vehicles", "auto", "automobile*"]],
     "answers": ["A car usually counts as a classic once it's about 20 to 25 years old and kept or restored close to "
                 "original because it's admired, collectible or historically important, like a 1960s Ford Mustang or a "
                 "Volkswagen Beetle. Many US states and insurers use 25 years as the line for classic plates and "
                 "cheaper classic car insurance, and antique often means 45 years or more."],
     "ask": ""},
    {"id": "vehicles.cars.self_driving_safety",
     "any": ["self driving", "driverless", "autonomous car*", "autonomous vehicle*", "robotaxi*", "robo taxi*", "waymo",
             "full self driving", "autopilot"],
     "also": [["safe", "safety", "safer", "dangerous", "accident*", "crash*", "trust", "risk*", "reliable"]],
     "not": ["plane*", "airplane*", "pilot*", "flight*", "boat*", "ship*"],
     "answers": ["The best fully driverless services look safer than human drivers so far: Waymo's robotaxis, which have "
                 "driven tens of millions of miles in cities like Phoenix and San Francisco, report far fewer injury "
                 "crashes per mile than people. Driver-assist systems in ordinary cars, like Tesla's Autopilot and Full "
                 "Self-Driving, are different: they still need you watching the road, ready to take over."],
     "ask": ""},
    {"id": "vehicles.trains.types",
     "any": ["types of train*", "kinds of train*", "type of train*", "kind of train*", "main types", "different types",
             "different kinds", "sorts of train*", "types of rail", "types of railway*"],
     "also": [TRAIN],
     "not": NOT_TRAIN + ["ticket*", "pass", "passes", "fare*", "seat*", "class", "classes"],
     "answers": ["The main types of trains are high-speed trains like Japan's Shinkansen and France's TGV, running at 300 "
                 "km/h or more, intercity trains between cities, regional and commuter trains into big cities, subways "
                 "or metros underground, light rail and trams on city streets, sleeper trains overnight, and freight "
                 "trains carrying goods. Monorails and maglevs are rarer, often linking airports."],
     "ask": ""},
    {"id": "vehicles.trains.electric_power",
     "any": ["electric train*", "trains get their power", "trains get power", "train get its power", "train get power",
             "power the train*", "powers the train*", "trains powered", "train powered", "third rail", "overhead wire*",
             "overhead line*", "pantograph*", "electrified"],
     "also": [["power*", "electricity", "work", "works", "run", "runs", "energy", "how"]],
     "not": ["toy*", "model train*", "train set*"],
     "answers": ["Electric trains take power from the grid, either through overhead wires, touched by a folding arm on "
                 "the roof called a pantograph, or from a third rail beside the track, as on many subways. Electric "
                 "motors turn the wheels, and many trains feed power back when they brake. Diesel-electric trains make "
                 "their own electricity with an engine on board instead."],
     "ask": ""},
]
