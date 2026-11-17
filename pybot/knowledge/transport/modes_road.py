"""Personal vehicles: cars (owning one, not driving skills or upkeep), electric cars, hybrids,
motorcycles, mopeds and RVs."""

_CAR_SICK = (
    "To prevent car sickness, sit in the front seat (or the middle of the back seat for kids) and look out at the road "
    "ahead, skip reading and screens, keep the car cool with fresh air, and eat a light snack beforehand. "
    "Over-the-counter tablets like Dramamine work best taken 30 to 60 minutes before the drive.")

MODES = [
    {"id": "car",
     "rules": "Traffic laws are set by each state or country, so take a quick look at the local DMV or transport website "
              "for where you're driving. The basics are much the same: obey posted speed limits, everyone buckles up, "
              "many places ban handheld phones while driving, and beach and tourist towns often add their own parking "
              "and permit rules. Where are you headed?",
     "documents": "To drive abroad, bring your valid license, and check whether the country also wants an International "
                  "Driving Permit, a translation of your license that many countries, including Japan, Italy and Spain, "
                  "require for US drivers; in the US you get one from AAA. Carry proof of insurance and the car's "
                  "registration or rental agreement too.",
     "alternatives": "The main alternatives to driving are public transit, a bike or e-bike for trips under about 5 to 10 "
                     "miles, walking for short ones, carpooling or a vanpool with coworkers, and car sharing or a rental "
                     "for the occasional big trip. Mixing them, like biking to the train, covers most needs.",
     "keywords": ["car", "cars", "automobile", "automobiles", "driving", "drive", "road", "carsick"],
     "names": [r"cars?", r"automobiles?", r"car ownership", r"driving", r"drive (to|there|across|home|long|for|in)",
               r"road trips?", r"car ?sick(ness)?"],
     "not": [r"car (seat|seats|wash|washes|insurance|loan|loans|payment|payments|dealer|dealers|dealership|dealerships|accident"
             r"|accidents|crash|crashes|maintenance|battery|batteries|alarm|key|keys|radio|stereo|audio|charger|chargers|mount|wax"
             r"|polish|detailing|registration|title|lease|leasing|repair|repairs|mechanic|parts|show|shows|meet|racing|race"
             r"|races|game|games|toy|toys|seat|booster)", r"booster seats?",
             r"(toy|race|racing|matchbox|rc|remote control|slot) cars?", r"(used|new|second hand) cars?", 
             # A kind of car is not cars in general: "Is a sports car a good idea?" is not about owning one.
             r"(sports|small|compact|city|classic|vintage|antique|collector|luxury|self driving|driverless|autonomous|safe"
             r"|safest|convertible) cars?", r"oil change",
             r"tires?|tyres?", r"check engine", r"brakes?", r"(driving|drivers|driver s) (test|lesson|lessons|license|licence|school"
             r"|instructor|exam)", r"learn(ing)? to drive", r"(hard|usb|flash|external|thumb|disk|network|google|test) drives?",
             r"drive (me|you|him|her|them|us) (crazy|nuts|mad)", r"drive (traffic|sales|growth|engagement|results|change)",
             r"drive ?(thru|through)", r"(sex|motivation|competitive) drive", r"driving range", r"(golf|tee) (drive|driving)",
             r"drunk driving", r"(cable|sleeper|sleeping|dining|rail|train|subway|street) cars?", r"car (pool|pooling|share|sharing)",
             r"(drive|driving) in (snow|the snow|rain|the rain|fog|ice|winter)",
             # Buying, selling, fueling and licensing one car are not owning cars in general: "Is an extended
             # warranty worth it?" is not "is a car worth it" (knowledge/transport/car_buying.py, fuel.py, driving.py).
             r"warrant(y|ies)|service contracts?", r"premium (gas|fuel|gasoline|unleaded)|octane|regular (gas|unleaded)",
             r"gas mileage|fuel (economy|efficient|efficiency|consumption)|mpg|miles per gallon|good on gas"
             r"|(save|saving) (\w+ )?(on )?(gas|fuel)|use less (gas|fuel)",
             r"how much (should|can|do|would) (i|we) (spend|afford|pay|budget|put down)|(my|a|her|his|their|our) first car"
             r"|how much car (can|should|could|do) (i|we)|afford (a|my|the|our|this) (\w+ )?car|down payment",
             r"airport parking|park(ing)? (my car )?at the (airport|station|mall|stadium)|parking (lots?|garages?|fees?|rates?"
             r"|costs?|spots?|spaces?)",
             r"(get|getting|got) (a|my|your|their|his|her) (\w+ )?licen[cs]e|learner s permit|learners permit|learner permit"
             r"|driving age|old enough to drive"],
     # Selling a car is not owning one (car_buying.py), unless the seller is going car-free.
     "unless": [r"sell(s|ing)? (my|our|the|this|his|her|a|an) (\w+ )?(car|cars|vehicle|truck|suv)|trade ?ins?"
                r"|trading (it |my car |our car )?in|trade it in|private sale"],
     "unless_ok": [r"public (transport|transportation|transit)|transit|car ?free|without a car|rely(ing)? on|give up"
                   r"|giving up|instead|bikes?|bus|train|subway"],
     "carried": False,
     "cost": "Owning a car costs far more than the gas: in the US the average is around $12,000 a year (about $1,000 a "
             "month) once you add depreciation, insurance, fuel, maintenance, registration and loan interest. A used, "
             "fuel-efficient car with cheap insurance can cut that roughly in half.",
     "benefits": "A car gives you door-to-door freedom on your own schedule, which matters most where transit is sparse, "
                 "and for families, big shopping trips, carrying gear and late-night travel. Outside city centers, it's "
                 "often the fastest way to get around.",
     "downsides": "Cars are expensive to own, around $12,000 a year all in for the average new car in the US, and in "
                  "cities you also deal with traffic, parking costs and tickets. They're the biggest source of transport "
                  "emissions, and driving is far riskier per mile than taking the train or bus.",
     "worth": "If you live in a dense city with good transit, going car-free with transit, a bike, car sharing and the "
              "occasional rental can save you thousands a year. Where transit is sparse, or with kids or a long commute, "
              "a car is usually worth it.",
     "eco": "Cars are the biggest source of transport emissions: a typical gas car emits about 400 g of CO2 per mile, "
            "around 4.6 tonnes a year in the US. Driving less, carpooling, keeping your tires inflated and switching to a "
            "hybrid or electric car make the biggest difference.",
     "kids": "For a long car ride with kids, plan a stop every two hours to run around, pack snacks, water and a bag of "
             "small new toys or audiobooks, and keep sick bags handy. Leaving at nap time or very early helps, and keep "
             "every child in the right car seat or booster for their age and size.",
     "pets": "For a car trip with a dog, use a crash-tested crate or a harness clipped to the seat belt, keep pets out of "
             "the front seat because of the airbags, and stop every two to three hours for water and a walk. Never leave "
             "a pet in a parked car: on a 70°F (21°C) day it can pass 100°F (38°C) inside within half an hour.",
     "motion_sickness": _CAR_SICK,
     "history": "The first true car was Karl Benz's three-wheeled Benz Patent-Motorwagen, patented in Germany in 1886. "
                "Henry Ford's Model T, built on a moving assembly line from 1913, made cars affordable for ordinary "
                "families.",
     "records": {
         "fastest": "The fastest production car run is about 490 km/h (304 mph), by a Bugatti Chiron Super Sport 300+ in "
                    "2019. The outright land speed record is 1,228 km/h (763 mph), set in 1997 by the jet-powered ThrustSSC, "
                    "the first car to break the sound barrier.",
         "popular": "The best-selling car of all time is the Toyota Corolla, with over 50 million sold since 1966. In the "
                    "US, Ford's F-Series pickup has been the best-selling vehicle for over 40 years."}},

    {"id": "ev",
     "incentives": "Incentives change often: in the US the federal EV tax credit ended in September 2025, but many states "
                   "and utilities still offer rebates on EVs or home chargers, plus cheaper overnight charging rates. "
                   "Check your state energy office and your utility's website before you buy.",
     "maintenance": "Electric cars need much less maintenance than gas cars: no oil changes, spark plugs or timing belts, "
                    "and regenerative braking makes the brake pads last far longer. You'll mainly rotate the tires, which "
                    "wear faster on a heavy EV, replace the cabin air filter and wipers, and check the brake fluid and "
                    "coolant every few years.",
     "battery": "EV batteries are built to last the life of the car: most keep 80 to 90% of their capacity after 150,000 "
                "to 200,000 miles, and makers usually warranty them for 8 years or 100,000 miles. Replacements are rare, "
                "and frequent fast charging and extreme heat wear them fastest.",
     "keywords": ["electric", "ev", "evs", "tesla", "teslas"],
     "names": [r"electric (car|cars|vehicle|vehicles|suv|suvs|truck|trucks|pickup|pickups|van|vans)", r"evs?",
               r"battery electric", r"teslas?"],
     "not": [r"(toy|ride on|kids) electric cars?"],
     "carried": False,
     "downsides": "The main downsides of electric cars are a higher purchase price (though they're cheaper to run), "
                  "longer stops to refuel, since fast charging takes 20 to 40 minutes to reach 80%, and public chargers "
                  "that can be patchy or busy. Range drops by up to 20 to 30% in freezing weather, and they work best if "
                  "you can charge at home.",
     "cost": "Electric cars cost more upfront but far less to run: charging at home typically costs a third to half as "
             "much per mile as gas, and there are no oil changes and less brake wear. A home Level 2 charger usually "
             "costs about $1,000 to $2,000 installed, and some states and countries offer rebates on the car.",
     "charging": "There are three ways to charge: a regular household outlet adds about 3 to 5 miles of range per hour, "
                 "enough for short daily drives; a 240-volt Level 2 home or public charger adds about 20 to 30 miles per "
                 "hour and fills the battery overnight; and DC fast chargers take most cars from 10 to 80% in 20 to 40 "
                 "minutes.",
     "range": "Most new electric cars go about 250 to 300 miles (400 to 480 km) on a full charge, budget models closer to "
              "150 to 250, and the longest-range ones, like the Lucid Air, over 400. Highway speeds, freezing weather and "
              "heavy heating or air conditioning can cut that by 20 to 30%.",
     "safety": "Yes, electric cars are as safe as gas cars or safer: the heavy battery sits low, which makes rollovers "
               "less likely, and popular models earn top marks in crash tests. EV fires are rare, less common per car "
               "than gas-car fires, though they're harder to put out.",
     "eco": "Yes, over its lifetime an electric car produces much less CO2 than a gas car, even counting battery "
            "production: the extra emissions from making the battery are usually paid back within one to two years of "
            "driving, and the gap grows as the power grid gets cleaner.",
     "weather": "Electric cars work fine in winter, but range drops about 20 to 30% in freezing weather because the "
                "battery and cabin need heating. Warm the car up while it's still plugged in, use the seat heaters, park "
                "in a garage if you can, and leave a bigger charging buffer on long trips.",
     "worth": "An electric car is usually worth it if you can charge at home and drive a fair amount: fuel and maintenance "
              "savings, often $1,000 or more a year, make up for the higher price over time. If you can't charge at home "
              "or often drive long rural distances, a hybrid may suit you better.",
     "first_time": "With your first EV, install a Level 2 charger at home if you can, charge overnight to about 80% for "
                   "daily driving, and download an app like PlugShare to find public chargers. Use regenerative braking "
                   "or one-pedal mode to stretch your range, and plan road trips around fast chargers.",
     "how_it_works": "An electric car runs on a big rechargeable battery that powers one or more electric motors, so there's "
                     "no engine, gearbox or exhaust. You plug it in to recharge, and when you slow down the motor works "
                     "as a generator, putting energy back into the battery.",
     "history": "Electric cars are older than you might think: inventors built electric carriages in the 1830s, and around "
                "1900 about a third of US cars were electric. Cheap gasoline and Ford's Model T pushed them aside until "
                "the Tesla Roadster (2008) and Nissan Leaf (2010) brought them back.",
     "records": {
         "popular": "The Tesla Model Y was the world's best-selling car of any kind in 2023, and Tesla and China's BYD are "
                    "the two biggest electric carmakers."}},

    {"id": "hybrid",
     "benefits": "A hybrid uses about 20 to 50% less fuel than a similar gas car, most of all in stop-and-go city "
                 "driving, because the electric motor handles low speeds and braking recharges the battery. You never "
                 "plug it in, it keeps the full range of a gas car, and models like the Toyota Prius get about 50 to "
                 "57 mpg.",
     "battery": "Hybrid batteries usually last 10 to 15 years or 150,000 to 200,000 miles, and makers typically warranty "
                "them for 8 years or 100,000 miles (10 years in some states). If one does fail, a new or rebuilt pack "
                "costs roughly $2,000 to $8,000.",
     "keywords": ["hybrid", "hybrids", "prius", "phev", "phevs"],
     "names": [r"hybrid (car|cars|vehicle|vehicles|suv|suvs)", r"plug in hybrids?", r"phevs?", r"prius", r"hybrids?"],
     "need": [r"cars?|vehicles?|suvs?|driv\w*|gas|fuel|mpg|prius|phevs?|toyota|honda|ford|hyundai|kia|lexus|plug in"],
     "not": [r"hybrid (work|working|job|jobs|schedule|class|classes|learning|course|courses|bike|bikes|model|tea|plant|plants)"],
     "carried": False,
     "downsides": "Hybrids cost a bit more than the gas version, still burn gas and emit CO2, and have more parts, though "
                  "Toyota and Honda hybrids are very reliable. The batteries usually last 10 to 15 years or more, but a "
                  "replacement can cost a few thousand dollars.",
     "cost": "A hybrid usually costs about $1,000 to $3,000 more than the gas version of the same car, and with fuel "
             "savings of 30 to 50%, mostly in city driving, it often pays for itself within a few years. Maintenance is "
             "similar or cheaper, since regenerative braking makes brake pads last longer.",
     "eco": "Hybrids cut fuel use and CO2 by roughly a third or more compared with a similar gas car, especially in "
            "stop-and-go city driving. Plug-in hybrids can do daily trips on electricity alone, and fully electric cars "
            "cut emissions the most.",
     "how_it_works": "A hybrid pairs a gas engine with an electric motor and a small battery that recharges from braking and "
                     "the engine, so you never plug it in. The car switches between them automatically and runs on "
                     "electricity at low speeds, which is why hybrids save the most fuel in city traffic."},

    {"id": "motorcycle",
     "maintenance": "Before each ride, check tire pressure and tread, the lights and both brakes. Clean and lube the chain "
                    "every 300 to 600 miles (500 to 1,000 km), change the oil every 3,000 to 5,000 miles or as your manual "
                    "says, and keep an eye on the brake pads, coolant and battery, especially after winter storage.",
     "insurance": "Yes, almost every US state requires at least liability insurance for a motorcycle, and it's often "
                  "cheaper than car insurance, from a few hundred dollars a year depending on your age, record, location "
                  "and the bike's engine size. A safety course and a smaller bike can lower your premium.",
     "keywords": ["motorcycle", "motorcycles", "motorcycling", "motorcyclist", "motorcyclists", "motorbike", "motorbikes",
                  "motor", "dirt", "sport", "sportbike", "harley", "harleys", "superbike", "superbikes"],
     "names": [r"motorcycl\w*", r"motor ?bik\w*", r"dirt bikes?", r"sport ?bikes?", r"harleys?", r"harley davidsons?",
               r"superbikes?"],
     "carried": False,
     "safety": "Motorcycles are much riskier than cars: per mile, riders are over 20 times more likely to die in a crash "
               "than car occupants. A rider safety course, a full-face helmet (which cuts the risk of death by about "
               "37%), protective gear, and riding as if drivers can't see you make a big difference.",
     "first_time": "Start with a motorcycle safety course like the MSF Basic RiderCourse, which provides a bike and in many "
                   "US states lets you skip the riding test. Get your permit and license endorsement, buy proper gear "
                   "before the bike, and start on a light, forgiving bike of about 300 to 650cc, practicing in an empty "
                   "parking lot first.",
     "rules": "In the US you need a motorcycle license or an M endorsement on your driver's license: pass a written test "
              "for a learner's permit, then a riding test, or complete an approved safety course that replaces it in many "
              "states. Helmets are required for all riders in 17 states and DC, and in the UK you need CBT training "
              "before riding on the road.",
     "gear": "The essentials are a DOT- or ECE-certified full-face helmet, an abrasion-resistant jacket with armor, riding "
             "gloves, sturdy over-the-ankle boots, and riding pants or armored jeans. Bright colors or reflective panels "
             "help drivers see you, and earplugs protect your hearing on the highway.",
     "cost": "A good beginner motorcycle costs about $4,000 to $8,000 new or $2,000 to $5,000 used, plus $500 to $1,500 "
             "for gear and a safety course. They're cheap to run, often 40 to 60 mpg, while insurance varies a lot with "
             "your age, where you live and the engine size.",
     "benefits": "Motorcycles are cheap to run (often 40 to 60 mpg), easy to park, and where lane splitting or filtering is "
                 "legal they get through traffic faster. They usually cost less to buy than a car, and many riders love "
                 "the freedom and focus of riding.",
     "downsides": "The big downside is safety: riders are over 20 times more likely than car occupants to die per mile "
                  "traveled. You're also exposed to rain, cold and heat, can carry very little, and good protective gear "
                  "adds to the cost.",
     "weather": "Riding in the rain is fine with care: slow down, brake and accelerate gently, double your following "
                "distance, and avoid painted lines, manhole covers and puddles, which get very slippery. The first half "
                "hour of rain is the slickest, as oil lifts off the road, and waterproof gear and an anti-fog visor help.",
     "history": "The first motorcycle was the Daimler Reitwagen, built by Gottlieb Daimler and Wilhelm Maybach in Germany "
                "in 1885, essentially a wooden bicycle with a small gas engine. Harley-Davidson was founded in 1903, and "
                "Honda's Super Cub (1958) became the best-selling motor vehicle ever.",
     "learn": "Start with a beginner course like the MSF Basic RiderCourse: in a weekend you learn clutch control, "
              "braking, turning and swerving on a provided bike in a parking lot, and passing it often counts as the "
              "license riding test. Then practice in empty lots and quiet streets before you take on traffic.",
     "records": {
         "popular": "The best-selling motor vehicle of all time is the Honda Super Cub, a small step-through motorcycle with "
                    "over 100 million built since 1958.",
         "fastest": "The fastest production motorcycle is the track-only Kawasaki Ninja H2R, which hit 400 km/h (249 mph) in "
                    "2016, while street superbikes are usually limited to 299 km/h (186 mph). The motorcycle land speed "
                    "record is about 605 km/h (376 mph), set in a streamliner in 2010."}},

    {"id": "moped",
     "keywords": ["moped", "mopeds", "vespa", "vespas", "scooter", "scooters", "50cc", "125cc"],
     "names": [r"mopeds?", r"vespas?", r"(gas|petrol|motor|50 ?cc|125 ?cc|150 ?cc) scooters?", r"motor scooters?"],
     "carried": False,
     "rules": "It depends on where you live: in many US states, a moped of 50cc or less that tops out around 30 mph needs "
              "only a regular driver's license or a moped permit, plus registration, while bigger scooters need a "
              "motorcycle license. In the EU, 50cc mopeds (limited to 45 km/h) need an AM license, available from age 14 "
              "to 16 depending on the country.",
     "safety": "Mopeds and scooters leave you as exposed as a motorcycle, so wear a helmet (required in many places), "
               "gloves and bright clothing, and keep your lights on day and night. Stay out of drivers' blind spots, keep "
               "right on roads that are too fast for you, and watch for car doors and potholes.",
     "cost": "A new 50cc moped or scooter costs about $1,000 to $3,000, with a Vespa or a bigger scooter $4,000 or more. "
             "They're very cheap to run, often 80 to 100 mpg or better, and insurance and registration usually cost much "
             "less than for a car.",
     "benefits": "Mopeds and scooters are cheap to buy and run (often 80 to 100 mpg or better), easy to park, and great for "
                 "short city trips. They're easier to learn than a motorcycle, and many need only a car license."},
    {"id": "rv",
     "keywords": ["rv", "rvs", "motorhome", "motorhomes", "camper", "campers", "campervan", "campervans", "trailer", "trailers",
                  "recreational"],
     "names": [r"rvs?", r"motor ?homes?", r"camper ?vans?", r"campers?(?= (trip|trips|van|vans|rental|rentals))",
               r"travel trailers?", r"recreational vehicles?", r"(fifth|5th) wheel( trailers?)?"],
     "carried": False,
     "first_time": "For a first RV trip, rent a smaller Class C motorhome or a camper van, practice turning, backing up and "
                   "parking in an empty lot, and plan short driving days of three to four hours. Book campgrounds with "
                   "hookups ahead, learn the water, power and waste tank routine at pickup, and know your RV's height for "
                   "bridges and drive-thrus.",
     "rules": "In the US you can drive most rental RVs with a regular driver's license, since only very heavy vehicles, "
              "over about 26,000 lb in most states, need a special license. Towing a trailer has its own weight and brake "
              "rules by state, and in Europe a standard car license usually covers camper vans up to 3.5 tonnes.",
     "cost": "Renting an RV usually costs about $100 to $300 a night for a camper van or Class C motorhome, more in summer, "
             "plus mileage, generator and cleaning fees. Add campground fees of about $30 to $80 a night with hookups, and "
             "fuel, since big motorhomes get only about 8 to 12 mpg.",
     "safety": "RVs are safe to drive if you take it slowly: they're tall, heavy and need much longer to stop, so leave "
               "extra following distance, take turns and ramps slowly, and pull over in high winds. Check tire pressure "
               "and that everything inside is latched before each drive, and never let anyone ride in a towed trailer.",
     "pets": "RVs are great for traveling with pets: bring their bed, food and a crate or harness for driving, and check "
             "that campgrounds are pet-friendly (most are, with leash rules). Never leave pets in the RV in hot weather "
             "unless the air conditioning is running reliably, and expect a pet fee from some rental companies.",
     "kids": "RV trips are great with kids, but everyone needs a seat belt while you drive, so check how many belted seats "
             "the RV has and whether your child's car seat fits one. Plan short driving days and campgrounds with pools "
             "or playgrounds.",
     "benefits": "An RV lets you bring your kitchen and bed along, change plans on the fly, and stay right in national "
                 "parks and campgrounds, which makes it great for families and pets and cheaper than hotels on long trips.",
     "downsides": "RVs are expensive to run, with big ones getting only 8 to 12 mpg, tiring to drive and park, and "
                  "campgrounds in popular parks book up months ahead. You also have to deal with the water, power and "
                  "waste tanks."},
]
