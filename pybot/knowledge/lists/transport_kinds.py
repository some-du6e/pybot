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
]
