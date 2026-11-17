"""Kinds of vehicles, roads and services that travel_transport.py lists lack (task #147): kinds of EV,
engine, transmission, ship, bus, road, fuel, tire, scooter, taxi service and bike lane, plus famous
trains, the biggest airlines, motorcycle brands and family SUVs.

Where travel_transport.py already lists models for the same noun (electric cars, scooters), the row
here needs a word that asks for kinds ("What are the main types of electric vehicles?"), so a
request for popular models still gets the models."""

KINDS = ["type", "types", "kind", "kinds", "sorts", "categories", "varieties", "classes"]

LISTS = [
    {"id": "transport.ev_types",
     "any": ["electric vehicle*", "electric car*", "evs", "ev"],
     "also": [KINDS],
     "not": ["charger*", "charging", "plug type*", "connector*", "brand*", "model*", "battery"],
     "answers": ["The main types of electric vehicles are battery electric cars (BEVs) like the Tesla Model 3, which run "
                 "only on a battery you plug in; plug-in hybrids (PHEVs), which go about 25 to 50 miles on electricity "
                 "before a gas engine takes over; regular hybrids like the Prius, which never plug in; and rare "
                 "hydrogen fuel-cell cars like the Toyota Mirai."]},
    {"id": "transport.engine_types",
     "any": ["engine", "engines"],
     "also": [KINDS, ["car", "cars", "vehicle", "vehicles", "truck", "trucks", "automobile*"]],
     "not": ["search engine*", "fire engine*", "jet engine*", "train*", "plane*", "boat*", "motorcycle*"],
     "answers": ["Most cars have a gasoline engine, usually a four-cylinder, with V6 and V8 engines in bigger and sportier "
                 "models and small turbocharged engines more and more common. Diesel engines are more efficient and "
                 "common in trucks, hybrids pair an engine with an electric motor, and fully electric cars use electric "
                 "motors alone."]},
    {"id": "transport.transmission_types",
     "any": ["transmission", "transmissions", "gearbox*"],
     "also": [KINDS],
     "not": ["disease*", "virus*", "covid", "germ*", "power line*", "radio", "signal*"],
     "answers": ["The main types of car transmission are automatics, which most US cars use; manuals with a clutch pedal "
                 "and stick shift, now mostly in sports and budget cars; continuously variable transmissions (CVTs), "
                 "with no fixed gears, common in many Toyotas, Hondas and Nissans; and dual-clutch automatics, which "
                 "shift very fast. Electric cars mostly need just a single gear."]},
    {"id": "transport.ship_types",
     "any": ["ship", "ships", "vessel", "vessels"],
     "also": [KINDS],
     "not": ["blood vessel*", "space*", "relationship*", "friendship*"],
     "answers": ["The main types of ships are cargo ships, such as container ships, bulk carriers and oil tankers, which "
                 "carry most of the world's trade; passenger ships like cruise ships and ferries; fishing vessels; naval "
                 "ships such as aircraft carriers, destroyers and submarines; and working ships like tugboats and "
                 "icebreakers."]},
    {"id": "transport.bus_types",
     "any": ["bus", "buses", "busses"],
     "also": [KINDS],
     "not": ["school bus driver*", "data bus", "usb"],
     "answers": ["Common types of buses are city transit buses, more and more of them hybrid or electric; double-deckers, "
                 "famous in London; articulated buses that bend in the middle; coaches for long-distance trips; yellow "
                 "school buses; minibuses and airport shuttles; and trolleybuses that run on overhead wires."]},
    {"id": "transport.road_types",
     "any": ["road", "roads", "highway*", "street*"],
     "also": [KINDS],
     "not": ["road trip*", "street food", "street style", "street art", "street wear", "streetwear", "cycling", "bike*",
             "biking", "run", "running", "walk*", "hike", "hiking"],
     "answers": ["Roads range from interstates and freeways, high-speed highways you join by ramps, and tolled turnpikes, "
                 "through highways and arterial roads linking towns, down to collector roads and local residential "
                 "streets. Rural areas add county roads and unpaved gravel or dirt roads, and many cities have "
                 "bus-only lanes and roundabouts."]},
    {"id": "transport.fuel_grades",
     "any": ["gasoline", "petrol", "octane", "gas grades", "grades of gas", "kinds of gas", "types of gas", "fuel",
             "fuels"],
     "also": [KINDS + ["grades", "regular", "premium", "diesel"]],
     "not": ["fossil", "body", "rocket", "renewable", "food", "energy", "nuclear", "jet fuel", "greenhouse", "gases",
             "noble", "atmosphere", "air", "chemistry", "element*", "cooking", "stove", "bill", "heating", "eat",
             "eating", "run", "running", "workout", "marathon", "breakfast", "meal*"],
     "answers": ["At the pump you'll usually see regular gasoline (87 octane in the US), midgrade (89) and premium (91 "
                 "to 93), plus diesel for diesel engines, and many stations also sell E85, a high-ethanol blend for "
                 "flex-fuel cars. Most cars run fine on regular, so check your manual before paying for premium."]},
    {"id": "transport.tire_types",
     "any": ["tire", "tires", "tyre", "tyres"],
     "also": [KINDS],
     "not": ["bike*", "bicycle*", "cycling", "tired", "tiring"],
     "answers": ["The main types of tires are all-season tires, which most cars come with; summer or performance tires "
                 "for better grip in warm weather; winter or snow tires with softer rubber and deep grooves for ice and "
                 "snow; all-terrain and mud-terrain tires for trucks and SUVs; and run-flat tires that keep going for "
                 "about 50 miles after a puncture."]},
    {"id": "transport.scooter_types",
     "any": ["scooter", "scooters"],
     "also": [KINDS],
     "not": ["brand*", "model*", "best"],
     "answers": ["Scooters come in a few kinds: kick scooters you push with your foot; electric scooters, standing "
                 "scooters with a battery and motor like the shared Lime and Bird ones; motor scooters or mopeds like "
                 "the Vespa, which you sit on and which need a license above 50 cc; and mobility scooters for people "
                 "who have trouble walking."]},
    {"id": "transport.taxi_kinds",
     "any": ["taxi", "taxis", "cab", "cabs", "taxi service*"],
     "also": [KINDS + ["services"]],
     "not": ["alternative*", "instead"],
     "answers": ["Taxi services include classic cabs you hail on the street or find at a taxi rank, like New York's "
                 "yellow cabs; cabs you book by phone or a local company's app; ride-hailing apps like Uber and Lyft, "
                 "with cheaper shared and bigger XL options; black-car and limo services for airports and events; and "
                 "wheelchair-accessible taxis you can book ahead."]},
    {"id": "transport.bike_lane_types",
     "any": ["bike lane*", "bicycle lane*", "cycle lane*", "bike path*", "cycle track*", "bikeway*"],
     "also": [KINDS],
     "answers": ["Bike lanes come in a few kinds: painted lanes beside traffic; buffered lanes with extra painted space; "
                 "protected lanes, or cycle tracks, separated from cars by curbs, posts or parked cars, which are the "
                 "safest; shared lanes marked with arrows called sharrows; and off-street paths and trails away from "
                 "roads entirely."]},
    {"id": "transport.famous_trains",
     "any": ["train", "trains", "railway", "railways", "locomotive*"],
     "also": [["famous", "iconic", "legendary", "best known", "well known", "most famous", "historic"]],
     "not": ["toy*", "model train*", "station*"],
     "answers": ["Famous trains include the Orient Express, the classic luxury train from Paris to Istanbul, now revived "
                 "as the Venice Simplon-Orient-Express; the Trans-Siberian Railway across Russia; Japan's Shinkansen "
                 "bullet trains; Switzerland's Glacier Express; Britain's Flying Scotsman steam locomotive; and Canada's "
                 "Rocky Mountaineer."]},
    {"id": "transport.biggest_airlines",
     "any": ["airline", "airlines", "air carrier*"],
     "also": [["biggest", "largest", "best", "top", "major", "main", "popular", "most popular", "famous", "well known"]],
     "not": ["ticket*", "fee*", "baggage", "luggage", "pet*", "lost", "cancel*", "delay*", "complain*", "miles", "points"],
     "answers": ["By passengers, the world's biggest airlines are the big three US carriers, American, Delta and United, "
                 "followed by Southwest, Ryanair and China Southern. For long-haul flying, Emirates, Qatar Airways, "
                 "Singapore Airlines and Turkish Airlines are among the biggest and best rated, and Turkish flies to "
                 "more countries than any other airline."]},
    {"id": "transport.motorcycle_brands",
     "any": ["motorcycle brand*", "motorbike brand*", "motorcycle maker*", "motorcycle manufacturer*",
             "motorcycle compan*", "brands of motorcycle*"],
     "weight": 0.05,
     "answers": ["The best-known motorcycle brands are Honda, the world's biggest maker, and Yamaha, Kawasaki and Suzuki "
                 "from Japan; Harley-Davidson and Indian for American cruisers; BMW and KTM for touring and adventure "
                 "bikes; Ducati for sport bikes; and Triumph and Royal Enfield for classic styles."]},
    {"id": "transport.family_suvs",
     "any": ["suv", "suvs", "crossover", "crossovers"],
     "also": [["family", "families", "kids", "children", "three row", "3 row", "third row", "seven seat*", "7 seat*"]],
     "not": ["insurance", "rental*", "games", "game*", "snack*", "trip*", "sick*"],
     "weight": 0.05,
     "answers": ["Popular family SUVs are three-row models like the Kia Telluride, Toyota Highlander (and Grand "
                 "Highlander), Honda Pilot and Hyundai Palisade, and two-row crossovers like the Toyota RAV4, Honda CR-V "
                 "and Mazda CX-5 for smaller families. The Telluride and Palisade are known for lots of space for the "
                 "price."]},
    {"id": "transport.flight_classes",
     "any": ["class", "classes", "cabin class*", "seat class*", "travel class*"],
     "also": [["plane", "planes", "flight", "flights", "flying", "fly", "airline", "airlines", "airplane*"]],
     "not": ["yoga", "dance", "gym", "school", "lesson*", "pilot", "flying lesson*", "fear"],
     "answers": ["Most airlines have up to four classes: economy, the standard cabin, sometimes with a cheaper basic "
                 "economy fare that has no seat choice or changes; premium economy, with wider seats and more legroom; "
                 "business class, with lie-flat seats on most long flights; and first class, the most private and "
                 "expensive, offered mainly by big international airlines."]},
    {"id": "transport.train_classes",
     "any": ["class", "classes", "first class", "second class", "standard class"],
     "also": [["train", "trains", "rail", "railway", "amtrak", "eurostar"]],
     "not": ["school", "lesson*", "toy*", "model train*"],
     "answers": ["Most trains have two classes: standard or second class, which is comfortable and much cheaper, and first "
                 "class, with wider seats, more legroom, quieter cars and sometimes a meal or lounge access. Amtrak calls "
                 "them coach and business class (plus first class on the Acela), and overnight trains add sleeper "
                 "cabins and couchettes."]},
    {"id": "transport.flight_types",
     "any": ["flight", "flights", "airline ticket*", "plane ticket*", "air ticket*", "fare", "fares", "ticket", "tickets"],
     "also": [KINDS, ["flight", "flights", "fly", "flying", "airline", "airlines", "plane", "planes", "air", "airfare*"]],
     "not": ["fear", "attendant*", "simulator*", "sick*", "pet*", "dog*", "cat*"],
     "answers": ["Flights come as nonstop, with no stops; direct, on the same plane but with a stop; and connecting, where "
                 "you change planes, and you can book one-way, round-trip or multi-city tickets. Fares range from basic "
                 "economy, the cheapest with the most restrictions, through standard economy and premium economy to "
                 "business and first class, and from non-refundable to fully flexible."]},
    {"id": "transport.license_types",
     "any": ["driver s license*", "drivers license*", "driver license*", "driving license*", "driving licence*",
             "licenses", "licences", "license", "licence"],
     "also": [KINDS + ["classes", "class"], ["drive", "driving", "driver", "drivers", "car", "cars", "truck", "motorcycle",
                                             "cdl", "permit"]],
     "not": ["business", "marriage", "fishing", "hunting", "software", "music", "real estate", "nursing", "teaching",
             "pilot", "boat", "liquor"],
     "answers": ["In the US the main kinds are a learner's permit, a provisional license for new teen drivers, and a full "
                 "Class D (Class C in some states) license for ordinary cars; a motorcycle license or M endorsement; and "
                 "commercial driver's licenses (CDL) in Classes A, B and C for trucks and buses. A REAL ID-compliant "
                 "license also works for boarding domestic flights."]},
    {"id": "transport.traffic_signs",
     "any": ["traffic sign*", "road sign*", "street sign*"],
     "also": [KINDS + ["colors", "colours", "shapes", "mean", "meaning", "meanings"]],
     "answers": ["Traffic signs come in three main groups: regulatory signs that give orders, like stop, yield and speed "
                 "limit signs; warning signs, usually yellow diamonds, for curves, crossings and other hazards; and guide "
                 "signs that show directions and exits, green on highways and blue for services. Orange signs mark "
                 "construction zones, and brown ones point to parks and attractions."]},
    {"id": "transport.ebike_classes",
     "any": ["e bike*", "ebike*", "electric bike*", "electric bicycle*"],
     "also": [KINDS + ["class", "classes", "class 1", "class 2", "class 3"]],
     "not": ["brand*", "best", "model*"],
     "answers": ["In the US, e-bikes come in three classes: Class 1 bikes help only while you pedal, up to 20 mph; Class 2 "
                 "add a throttle, also up to 20 mph; and Class 3 help while pedaling up to 28 mph and are often barred "
                 "from bike paths. In the EU and UK, e-bikes are limited to 15.5 mph (25 km/h) and 250 watts, with no "
                 "throttle. Styles include city, cargo, folding and mountain e-bikes."]},
    {"id": "transport.car_seat_types",
     "any": ["car seat*", "booster seat*", "child seat*", "baby seat*"],
     "also": [KINDS],
     "not": ["cover*", "leather", "clean*", "heated"],
     "answers": ["Car seats come in four main kinds: rear-facing infant seats that click into a carrier, for babies up to "
                 "about 22 to 35 lb; convertible seats that face backward and then forward; all-in-one seats that "
                 "convert all the way to a booster; and booster seats, high-back or backless, for kids who've outgrown a "
                 "harness, until the seat belt fits at about 4 ft 9 in."]},
    {"id": "transport.rv_types",
     "any": ["rv", "rvs", "motorhome*", "motor home*", "camper*", "camper van*", "campervan*", "trailer*"],
     "also": [KINDS + ["classes", "class"]],
     "not": ["movie", "movies", "film", "films", "game", "games", "video", "videos", "trailer park*", "boat trailer*",
             "show", "shows", "book"],
     "answers": ["The main types of RVs are Class A motorhomes, the big bus-like ones; Class B camper vans, the smallest and "
                 "easiest to drive; Class C motorhomes, built on a van or truck with a sleeping area over the cab; and "
                 "towables, including travel trailers, fifth-wheels that hitch into a pickup bed, pop-up campers and "
                 "teardrop trailers."]},
    {"id": "transport.famous_bridges",
     "any": ["bridge", "bridges"],
     "also": [["famous", "iconic", "best known", "well known", "most famous", "beautiful", "impressive", "longest",
               "biggest"]],
     "not": ["dental", "teeth", "tooth", "card*", "music", "song*", "nose", "guitar", "violin"],
     "answers": ["Famous bridges include San Francisco's Golden Gate Bridge, the Brooklyn Bridge in New York, London's Tower "
                 "Bridge, the Sydney Harbour Bridge, Venice's Rialto Bridge and Florence's Ponte Vecchio, the Millau "
                 "Viaduct in France, the tallest bridge in the world, and Turkey's 1915 Canakkale Bridge, the longest "
                 "suspension span."]},
    {"id": "transport.famous_roads",
     "any": ["road", "roads", "highway*", "routes"],
     "also": [["famous", "iconic", "best known", "well known", "most famous", "legendary", "historic"]],
     "not": ["street food", "trip ideas", "song*", "movie*", "book*"],
     "answers": ["Famous roads include Route 66 from Chicago to Los Angeles, California's Pacific Coast Highway, the Blue "
                 "Ridge Parkway, Germany's autobahns, Australia's Great Ocean Road, Iceland's Ring Road, Norway's "
                 "Atlantic Road with its bridges over the sea, and the Pan-American Highway, which runs from Alaska to "
                 "the tip of South America with one gap in Panama."]},
    {"id": "transport.car_parts",
     "any": ["parts of a car", "car parts", "parts of the car", "parts of my car", "parts of a vehicle", "car part"],
     "not": ["buy", "buying", "cheap", "store", "shop", "online", "used parts", "replacement", "fix", "fixing", "repair",
             "repairing", "broken", "replace", "seat", "seats"],
     "answers": ["The main parts of a car are the engine, or electric motor, which makes the power; the transmission, which "
                 "passes it to the wheels; the battery and alternator for electricity; the brakes, suspension and "
                 "steering; the fuel tank and exhaust, with its catalytic converter; and the radiator and cooling system "
                 "that keep the engine from overheating."]},
    {"id": "transport.bike_parts",
     "any": ["parts of a bike", "bike parts", "parts of a bicycle", "bicycle parts", "parts of my bike", "bike part"],
     "not": ["buy", "buying", "cheap", "store", "shop", "online", "replacement", "helmet", "helmets", "fix", "fixing",
             "repair", "broken"],
     "answers": ["The main parts of a bike are the frame and fork; the wheels, with tires, rims, spokes and hubs; the "
                 "drivetrain, meaning the pedals, crankset, chain, rear cassette and derailleurs that shift the gears; "
                 "the brakes and brake levers; the handlebars and stem; and the saddle on its seat post."]},
    {"id": "transport.plane_parts",
     "any": ["parts of an airplane", "parts of a plane", "parts of the plane", "airplane parts", "plane parts",
             "parts of an aircraft", "aircraft parts", "parts of an aeroplane"],
     "answers": ["The main parts of an airplane are the fuselage, the main body that holds passengers and cargo; the wings, "
                 "with flaps and ailerons for lift and turning; the tail, with a fin and rudder plus the horizontal "
                 "stabilizer and elevators; the engines, usually jets under the wings; the landing gear; and the cockpit "
                 "at the front."]},
    {"id": "transport.hybrid_types",
     "any": ["hybrid", "hybrids", "hybrid car*"],
     "also": [KINDS, ["car", "cars", "vehicle", "vehicles", "suv", "suvs", "engine", "gas", "electric", "prius", "drive",
                      "driving", "fuel", "mpg"]],
     "not": ["bike*", "bicycle*", "work", "working", "schedule", "plant*", "dog*", "cat*", "mattress*", "class*"],
     "answers": ["There are three main kinds of hybrid: full hybrids like the Toyota Prius, which can drive short stretches "
                 "on electricity alone and never need plugging in; mild hybrids, where a small electric motor only helps "
                 "the engine; and plug-in hybrids (PHEVs), with a bigger battery you charge from an outlet for about 25 "
                 "to 50 miles of electric driving before the gas engine takes over."]},
    {"id": "transport.best_selling_cars",
     "any": ["car", "cars", "vehicle", "vehicles", "trucks", "suvs"],
     "also": [["most popular", "best selling", "top selling", "bestselling", "most common", "most sold", "best sellers"]],
     "not": ["brand*", "maker*", "color*", "colour*", "name*", "rental*", "electric", "ev", "evs", "toy*", "of all time",
             "ever", "world"],
     "answers": ["The best-selling vehicle in the US for over 40 years has been the Ford F-Series pickup, followed by the "
                 "Chevrolet Silverado and Ram pickups. Among cars and SUVs, the Toyota RAV4, Honda CR-V, Toyota Camry "
                 "and Tesla Model Y top the sales charts."]},
    {"id": "transport.iconic_cars",
     "any": ["car", "cars"],
     "also": [["iconic", "legendary", "most famous", "famous", "historic", "greatest", "best cars of all time"]],
     "not": ["brand*", "maker*", "chase*", "movie car*", "race*", "racing", "toy*", "rental*", "song*"],
     "answers": ["Iconic cars include the Ford Model T, which put the world on wheels; the Volkswagen Beetle, sold for over "
                 "60 years; the Ford Mustang and Chevrolet Corvette; the original Mini; the Porsche 911; the Jeep; the "
                 "Toyota Corolla, the best-selling car ever; and the DeLorean from Back to the Future."]},
    {"id": "transport.luxury_car_brands",
     "any": ["luxury car*", "luxury brand*", "luxury vehicle*", "luxury car brand*", "luxury suv*", "premium car*"],
     "not": ["rental*", "insurance", "watch*", "fashion", "handbag*", "clothing"],
     "answers": ["Popular luxury car brands are Mercedes-Benz, BMW, Audi, Lexus, Porsche, Tesla, Genesis, Volvo, Cadillac "
                 "and Land Rover, with Rolls-Royce, Bentley, Ferrari and Lamborghini at the very top. Lexus and Genesis "
                 "regularly rank among the most reliable."]},
    {"id": "transport.sailboat_types",
     "any": ["sailboat*", "sail boat*", "sailing boat*", "yacht", "yachts"],
     "also": [KINDS],
     "answers": ["Common sailboats are dinghies, small boats like the Laser or Sunfish for learning; sloops, the most "
                 "popular cruising design, with one mast and two sails; cutters, ketches and yawls with extra sails or a "
                 "second mast for bigger boats; and catamarans and trimarans with two or three hulls, which are fast "
                 "and stable."]},
    {"id": "transport.truck_classes",
     "any": ["truck", "trucks", "lorry", "lorries"],
     "also": [["class", "classes", "weight class*", "weight classes", "duty"]],
     "not": ["food truck*", "truck stop*", "monster truck*", "toy*", "fire truck*"],
     "answers": ["In the US, trucks fall into eight weight classes: Classes 1 to 3 are light-duty, like pickups and cargo "
                 "vans up to 14,000 lb; Classes 4 to 6 are medium-duty, like box and delivery trucks; and Classes 7 and 8 "
                 "are heavy-duty, up to semi-trucks over 33,000 lb, which need a commercial license."]},
]
