"""Vehicle types and parts: bikes, car body styles, trucks, aircraft, unusual rail and water craft,
car insurance coverages and the parts people ask about. Trip, booking and transit terms are in
travel_transport.py. Format in docs/glossary.md."""

_CAR = ["car", "cars", "vehicle", "vehicles", "drive", "driving", "buy", "buying", "sedan", "suv", "suvs",
        "hatchback", "dealer", "dealership", "model", "models", "seats", "trunk", "roof"]
_AIR = ["fly", "flying", "flight", "flights", "plane", "planes", "aircraft", "airplane", "airplanes", "pilot",
        "pilots", "soar", "soaring", "sky", "wings", "aviation", "air"]

TERMS = [
    # ---- bicycles
    {"term": "road bike", "aka": ["road bicycle", "racing bike"],
     "def": "A road bike is a light, fast bicycle built for pavement, with skinny tires, drop handlebars and a wide "
            "range of gears. It's the pick for long rides, group rides and racing, but it's harsher on rough roads "
            "and no fun on dirt."},
    {"term": "mountain bike", "aka": ["mtb", "mountain bicycle"],
     "def": "A mountain bike is a sturdy bicycle for off-road trails, with wide knobby tires, flat handlebars, low "
            "gears for climbing and suspension to soak up bumps. A hardtail has front suspension only; a "
            "full-suspension bike adds a rear shock for rough, rocky trails."},
    {"term": "hybrid bike", "aka": ["hybrid bicycle", "commuter bike"],
     "def": "A hybrid bike mixes road and mountain bike features: an upright riding position, flat handlebars, "
            "medium-width tires and a light frame with mounts for a rack and fenders. It's the most popular "
            "all-rounder for commuting, fitness rides and bike paths."},
    {"term": "gravel bike", "aka": ["gravel bicycle"],
     "def": "A gravel bike is a drop-handlebar bike built for mixed surfaces: like a road bike, but with wider, "
            "grippier tires (usually 35 to 50 mm), disc brakes, lower gears and a more relaxed fit. It rides "
            "pavement, dirt roads and easy trails, which makes it a great do-it-all bike."},
    {"term": "folding bike", "aka": ["folding bicycle", "foldable bike", "fold up bike"],
     "def": "A folding bike has small wheels, usually 16 to 20 inches, and hinges that let it fold in 10 to 30 "
            "seconds into a bundle you can carry onto a train or bus and keep under a desk. Brompton is the "
            "best-known brand, and they're ideal for commutes that mix cycling and transit."},
    {"term": "cargo bike", "aka": ["cargo bicycle", "bakfiets", "box bike", "longtail bike", "cargo e bike"],
     "def": "A cargo bike is a bicycle built to carry heavy loads or kids, either in a box in front of the rider or "
            "on a long rear rack. Many are electric, and families use them instead of the car for school runs and "
            "grocery trips; they're a common sight in Amsterdam and Copenhagen."},
    {"term": "recumbent bike", "aka": ["recumbent bicycle", "recumbent", "recumbent exercise bike"],
     "def": "A recumbent bike has a reclined, chair-like seat with the pedals out in front, which takes the strain "
            "off your back, wrists and seat. In gyms it's a popular low-impact stationary bike; on the road, "
            "recumbent bicycles are low, comfortable and very aerodynamic."},
    {"term": "tandem bike", "aka": ["tandem bicycle", "bicycle built for two", "tandem cycle"],
     "def": "A tandem is a bicycle built for two, with two seats and two sets of pedals one behind the other. The "
            "front rider, the captain, steers, brakes and shifts, while the stoker behind just pedals, so riders of "
            "different strengths can ride together."},
    {"term": "fixed gear bike", "aka": ["fixie", "fixed gear", "fixed gear bicycle", "fixed wheel bike"],
     "def": "A fixed-gear bike, or fixie, has a single gear and no freewheel, so the pedals turn whenever the wheel "
            "does and you can't coast; you slow down by resisting the pedals, and most riders add a front brake. "
            "They're light, simple and low-maintenance, popular in cities and on velodrome tracks."},
    {"term": "single speed bike", "aka": ["single speed", "single speed bicycle", "singlespeed"],
     "def": "A single-speed bike has one gear but, unlike a fixie, a freewheel, so you can coast. With no "
            "derailleurs to adjust it's cheap, light and almost maintenance-free, best for flat towns and short "
            "commutes."},
    {"term": "cruiser bike", "aka": ["beach cruiser", "cruiser bicycle", "beach cruiser bike"],
     "def": "A cruiser bike is a relaxed, upright bicycle with wide balloon tires, swept-back handlebars and a big, "
            "cushy seat, often with one to seven gears and a coaster brake. It's made for easy rides on flat "
            "ground, like beach paths and boardwalks, not for speed or hills."},
    {"term": "bmx", "aka": ["bmx bike", "bmx bicycle"],
     "def": "A BMX bike is a small, tough bike with 20-inch wheels and a single gear, built for racing on dirt tracks "
            "and doing tricks at skateparks. BMX racing has been an Olympic sport since 2008, and freestyle BMX "
            "joined at the Tokyo Games."},
    {"term": "fat bike", "aka": ["fat tire bike", "fat tyre bike", "fatbike"],
     "def": "A fat bike has extra-wide tires, about 4 to 5 inches (10 to 13 cm) across, run at low pressure so they "
            "float over snow, sand and mud. They're slow on pavement but great for winter riding and beaches."},
    {"term": "touring bike", "aka": ["touring bicycle", "bike touring", "bicycle touring"],
     "def": "A touring bike is a sturdy road bike built to carry luggage on long trips, with a strong steel or "
            "aluminum frame, mounts for racks, fenders and bottles, comfortable wider tires and low gears for "
            "climbing with a load."},
    {"term": "balance bike", "aka": ["strider bike", "run bike"],
     "def": "A balance bike is a small bike with no pedals that toddlers push along with their feet, usually from "
            "about 18 months to 5 years. It teaches balance and steering first, so most kids move straight to a "
            "pedal bike without training wheels."},
    {"term": "tricycle", "aka": ["adult tricycle", "adult trike", "three wheel bike", "three wheeled bike"],
     "def": "A tricycle has three wheels, so it stays upright on its own: toddlers use one to learn to pedal, and "
            "adult trikes, often with a big rear basket, give older riders and anyone with balance problems a "
            "stable ride."},
    {"term": "derailleur", "aka": ["rear derailleur", "front derailleur", "derailer"],
     "def": "A derailleur is the mechanism that shifts a bike's chain between gears: the rear one moves it across "
            "the sprockets on the back wheel, the front one between the chainrings. When gears skip or shift "
            "slowly, the cable tension usually needs a small turn of its barrel adjuster."},
    {"term": "presta valve", "aka": ["presta", "french valve"],
     "def": "A Presta valve is the thin bike-tire valve with a small locknut at its tip, used on most road bikes and "
            "many others; unscrew the tip before pumping. The wider, car-style one is a Schrader valve. Many pumps "
            "fit both, or a cheap adapter does."},
    {"term": "schrader valve", "aka": ["schrader", "american valve"],
     "def": "A Schrader valve is the wide tire valve used on car tires and many kids', hybrid and mountain bikes, "
            "with a spring-loaded pin in the middle; any gas-station air pump fits it. Thinner road-bike valves "
            "are Presta valves."},
    {"term": "disc brakes", "aka": ["disc brake", "disk brakes", "disk brake", "hydraulic disc brakes"],
     "def": "Disc brakes squeeze pads against a metal disc, the rotor, that turns with the wheel. They stop strongly "
            "even when wet and don't wear the wheel rim, so they're on the front wheels of nearly every car and on "
            "most new bikes, from mountain bikes to road bikes."},

    # ---- cars and trucks
    {"term": "sedan", "aka": ["saloon car", "four door car"],
     "def": "A sedan is a car with four doors and a separate, closed trunk behind the back seats, like the Toyota "
            "Camry or Honda Accord. It's comfortable, quiet and usually more fuel-efficient than an SUV, but it "
            "carries less bulky cargo."},
    {"term": "hatchback", "aka": ["hatch back"],
     "def": "A hatchback is a car whose rear door, window included, lifts up to open the cargo area to the cabin, "
            "like a Volkswagen Golf or Toyota Corolla hatchback. Fold the back seats and it swallows bulky things, "
            "which makes it a practical, easy-to-park city car."},
    {"term": "suv", "aka": ["sport utility vehicle", "sports utility vehicle"],
     "def": "An SUV (sport utility vehicle) is a tall car with a roomy cabin, raised seating, extra ground clearance "
            "and often all-wheel drive, like the Toyota RAV4 or Ford Explorer. It's versatile for families, gear "
            "and bad weather, but uses more fuel than a sedan."},
    {"term": "crossover", "aka": ["crossover suv", "cuv", "crossover vehicle"], "sense": _CAR,
     "def": "A crossover is an SUV built on a car's one-piece unibody platform rather than a truck frame, so it rides "
            "and handles like a car and uses less fuel, while giving you a high seat and a big cargo area. The "
            "Toyota RAV4, Honda CR-V and Mazda CX-5 are popular examples."},
    {"term": "minivan", "aka": ["mini van", "people carrier"],
     "def": "A minivan is a tall, boxy family vehicle with sliding rear doors, three rows of seats for seven or "
            "eight people and a low floor, like the Honda Odyssey, Toyota Sienna or Chrysler Pacifica. It fits "
            "more people and cargo, more comfortably, than most SUVs."},
    {"term": "station wagon", "aka": ["estate car", "wagon car"],
     "def": "A station wagon, an estate car in the UK, has a car's low body with the roof stretched back to a big "
            "rear hatch, giving near-SUV cargo space with car-like handling and fuel economy. The Subaru Outback "
            "and Volvo V60 are well-known examples."},
    {"term": "coupe", "aka": ["coupe car"], "sense": _CAR,
     "def": "A coupe is a car with two doors, a sleek, sloping roof and a small back seat or none, built for style "
            "and sporty driving, like the Ford Mustang or BMW 2 Series coupe. Some makers now call sloping-roof "
            "four-door models coupes too."},
    {"term": "convertible", "aka": ["convertible car", "cabriolet", "roadster"], "sense": _CAR,
     "def": "A convertible is a car whose roof folds away, a fabric soft top or a folding hard top, so you can drive "
            "in the open air, like the Mazda MX-5 Miata or Mini Convertible. The trade-offs are a smaller trunk, "
            "more road noise and a higher price."},
    {"term": "pickup truck", "aka": ["pick up truck"],
     "def": "A pickup truck has an enclosed cab and an open cargo bed, built on a strong frame for hauling and "
            "towing, like the Ford F-150, Ram 1500 or Toyota Tacoma; Ford's F-Series has been America's "
            "best-selling vehicle for over 40 years. Cabs come in regular, extended and four-door crew sizes."},
    {"term": "sports car", "aka": ["sport car", "supercar"],
     "def": "A sports car is a small, low, powerful car built for speed and handling rather than space, usually with "
            "two seats, like the Mazda MX-5 Miata, Porsche 911 or Chevrolet Corvette. They're fun to drive but "
            "cost more to insure and carry little luggage."},
    {"term": "semi truck", "aka": ["semi trailer truck", "18 wheeler", "eighteen wheeler", "tractor trailer", "big rig",
                                   "articulated lorry"],
     "def": "A semi truck, or 18-wheeler, is a tractor unit pulling a detachable trailer. In the US a loaded one can "
            "weigh up to 80,000 pounds (36 tonnes), and trucks like these haul about 70% of the country's freight. "
            "Drivers need a commercial driver's license (CDL)."},
    {"term": "hydrogen car", "aka": ["fuel cell car", "fuel cell vehicle", "hydrogen vehicle", "hydrogen fuel cell car",
                                     "fcev", "hydrogen powered car"],
     "def": "A hydrogen car is an electric car that makes its own electricity in a fuel cell, combining hydrogen from "
            "its tank with oxygen from the air, so the only exhaust is water vapor. It refuels in about 5 minutes, "
            "but filling stations are rare, so few are sold; the Toyota Mirai and Hyundai Nexo are the main ones."},
    {"term": "stick shift", "aka": ["manual transmission", "manual gearbox", "stick shift car", "manual car"],
     "def": "A stick shift, or manual transmission, is a gearbox you change yourself with a clutch pedal and a gear "
            "lever, usually with five or six gears. Fewer than 2% of new cars sold in the US have one, but they're "
            "still common in Europe and much of the world."},

    # ---- car parts and safety
    {"term": "internal combustion engine", "aka": ["car engine", "combustion engine", "gasoline engine", "gas engine",
                                                   "petrol engine", "four stroke engine", "ice engine"],
     "def": "A car engine is an internal combustion engine: in each cylinder a piston draws in air and fuel, squeezes "
            "it, a spark plug ignites it, and the burst of hot gas drives the piston down before it pushes the "
            "exhaust out, the four strokes. The pistons turn a crankshaft, which drives the wheels through the "
            "transmission."},
    {"term": "catalytic converter", "aka": ["catalytic convertor"],
     "def": "A catalytic converter is the part of a car's exhaust that turns harmful gases, carbon monoxide, unburned "
            "fuel and nitrogen oxides, into carbon dioxide, water and nitrogen using platinum, palladium and "
            "rhodium. Those precious metals are why converters get stolen."},
    {"term": "timing belt", "aka": ["cambelt", "cam belt"],
     "def": "A timing belt is a toothed rubber belt inside the engine that keeps the crankshaft and camshafts in "
            "step, so the valves open at the right moment. It usually needs replacing every 60,000 to 100,000 "
            "miles, and if it snaps many engines are badly damaged; some engines use a longer-lasting metal "
            "timing chain instead."},
    {"term": "spark plug", "aka": ["sparkplug"],
     "def": "A spark plug makes the electric spark that ignites the fuel and air in each cylinder of a gas engine. "
            "Modern iridium or platinum plugs last about 60,000 to 100,000 miles; worn ones cause rough idling, "
            "misfires and poor fuel economy."},
    {"term": "alternator", "aka": ["car alternator"],
     "def": "An alternator is the engine-driven generator that charges a car's battery and powers its electrics "
            "while the engine runs. When it fails the car runs on the battery until that goes flat; dim lights, a "
            "battery warning light and a whining noise are the warning signs."},
    {"term": "transmission", "aka": ["gearbox", "car transmission"],
     "sense": ["car", "cars", "vehicle", "gear", "gears", "engine", "driving", "automatic", "manual", "mechanic",
               "fluid", "shift", "shifting", "truck"],
     "def": "A car's transmission, or gearbox, passes power from the engine to the wheels and changes gears so the "
            "engine stays in its best speed range. Automatics shift by themselves, manuals use a clutch and gear "
            "lever, and many hybrids use a gearless CVT."},
    {"term": "airbag", "aka": ["air bag"],
     "def": "An airbag is a cushion that inflates in about 30 milliseconds when sensors detect a crash, so your head "
            "and chest hit it instead of the wheel or dashboard. Cars now have front, side and curtain airbags; "
            "they work with seatbelts, not instead of them, and kids under 13 should ride in the back."},
    {"term": "crumple zone", "aka": ["crush zone"],
     "def": "Crumple zones are the front and rear parts of a car built to crush in a controlled way in a crash, "
            "soaking up energy so less force reaches the people inside, while the rigid cabin around them stays "
            "intact."},
    {"term": "odometer", "aka": ["mileage counter"],
     "def": "An odometer is the dashboard gauge that shows the total distance a vehicle has traveled, in miles or "
            "kilometers; a resettable trip meter beside it tracks single journeys. Rolling one back to fake a lower "
            "mileage is illegal."},

    # ---- car insurance
    {"term": "comprehensive insurance", "aka": ["comprehensive coverage", "comprehensive car insurance",
                                                "comprehensive cover", "comprehensive auto insurance",
                                                "comprehensive policy"],
     "def": "Comprehensive insurance pays to repair or replace your car after damage that isn't a crash: theft, "
            "vandalism, fire, floods, hail, a falling tree or hitting a deer, minus your deductible. It's optional "
            "by law, but lenders require it on a financed or leased car."},
    {"term": "collision insurance", "aka": ["collision coverage", "collision cover", "collision policy"],
     "def": "Collision insurance pays to repair your own car after it hits another vehicle or an object, like a pole "
            "or guardrail, or rolls over, whoever is at fault, minus your deductible. It's optional by law but "
            "usually required on a car loan or lease."},
    {"term": "liability insurance", "aka": ["liability coverage", "third party insurance", "third party cover",
                                            "liability only insurance", "liability car insurance"],
     "def": "Liability insurance pays for injuries and damage you cause to other people and their property, not for "
            "your own car or injuries. Nearly every US state requires a minimum, but those limits are low, so many "
            "experts suggest at least 100/300/100: $100,000 per person and $300,000 per accident for injuries, "
            "$100,000 for property."},
    {"term": "uninsured motorist coverage", "aka": ["uninsured motorist", "uninsured motorist insurance",
                                                    "underinsured motorist coverage", "uninsured driver coverage",
                                                    "uninsured motorist protection"],
     "def": "Uninsured motorist coverage pays for your injuries, and in some states your car's damage, when a driver "
            "with no insurance or a hit-and-run driver hits you; underinsured cover steps in when their limits are "
            "too low. About one US driver in seven is uninsured, so it's worth having."},
    {"term": "gap insurance", "aka": ["gap coverage", "guaranteed asset protection", "gap cover"],
     "def": "Gap insurance pays the difference between what your car is worth and what you still owe on the loan or "
            "lease if it's totaled or stolen. It matters most for the first few years of a new car or with a small "
            "down payment, and it's usually cheaper from your insurer than from the dealer."},
    {"term": "full coverage", "aka": ["full coverage insurance", "full coverage car insurance",
                                      "full coverage auto insurance"],
     "def": "'Full coverage' isn't one official policy: it usually means liability plus collision and comprehensive, "
            "so your own car is covered as well as damage you cause others. Lenders require it on financed cars; on "
            "an old car worth only a few thousand dollars, dropping collision and comprehensive often saves more "
            "than they'd pay out."},
    {"term": "no fault insurance", "aka": ["no fault car insurance", "no fault auto insurance", "personal injury protection"],
     "def": "No-fault insurance means your own policy pays your medical bills after a crash, through personal injury "
            "protection (PIP), no matter who caused it. About a dozen US states, including Florida, New York and "
            "Michigan, require it, while damage to the cars is still settled by fault."},
    {"term": "usage based insurance", "aka": ["telematics insurance", "pay per mile insurance", "pay as you drive",
                                              "pay as you drive insurance", "black box insurance"],
     "def": "Usage-based (telematics) insurance sets your rate from how you actually drive, tracked by a phone app or "
            "plug-in device: mileage, hard braking, speeding and late-night trips. Careful drivers often save 10 "
            "to 30%, and pay-per-mile plans suit people who drive little."},

    # ---- aircraft
    {"term": "helicopter",
     "def": "A helicopter is an aircraft lifted by spinning rotor blades overhead instead of fixed wings, so it can "
            "take off straight up, hover and fly in any direction, while a small tail rotor stops the body from "
            "spinning. Tilting the rotor disc is what moves it forward, backward or sideways.",
     "use": "Helicopters are used wherever you need to take off, land or hover without a runway: search and rescue, "
            "air ambulances, firefighting, police and TV news, offshore oil rigs, sightseeing tours and military "
            "transport."},
    {"term": "airliner", "aka": ["commercial airliner", "passenger jet", "jetliner", "passenger plane"],
     "def": "An airliner is a large passenger plane flown by an airline. Narrow-bodies like the Boeing 737 and Airbus "
            "A320 have one aisle and seat about 150 to 230 people; wide-bodies like the Boeing 787 and Airbus A350 "
            "have two aisles and carry 250 to 400 on long flights."},
    {"term": "wide body", "aka": ["wide body plane", "wide body aircraft", "widebody", "wide body jet", "twin aisle"],
     "def": "A wide-body plane has a cabin with two aisles, wide enough for 7 to 10 seats per row, like the Boeing "
            "777 and 787 or the Airbus A350 and A380. They fly long-haul routes, carry more people and cargo and "
            "feel roomier than single-aisle jets."},
    {"term": "narrow body", "aka": ["narrow body plane", "narrow body aircraft", "narrowbody", "single aisle"],
     "def": "A narrow-body plane has one aisle and usually six seats per row, like the Boeing 737 and Airbus A320 "
            "family, the workhorses of short and medium flights. They seat about 150 to 230 people and can fly up "
            "to about 6 or 7 hours."},
    {"term": "turboprop", "aka": ["turboprop plane", "turboprop aircraft"],
     "def": "A turboprop is a plane whose jet-turbine engines spin propellers, like the ATR 72 or De Havilland Dash "
            "8. They fly lower and slower than jets, around 500 to 650 km/h, but burn less fuel on short regional "
            "routes and can use shorter runways."},
    {"term": "private jet", "aka": ["business jet", "bizjet"],
     "def": "A private or business jet is a small jet flown for one person, family or company, seating about 4 to 19, "
            "like the Cessna Citation, Embraer Phenom or Gulfstream G650. Chartering one costs roughly $3,000 to "
            "$12,000 per flight hour, and new ones sell for about $3 million to over $75 million."},
    {"term": "seaplane", "aka": ["floatplane", "float plane", "flying boat"],
     "def": "A seaplane takes off and lands on water, either on floats under the body (a floatplane) or on a "
            "boat-shaped hull (a flying boat). They serve lakes, islands and coasts without runways, like resort "
            "transfers in the Maldives and bush flights in Alaska and Canada."},
    {"term": "glider", "aka": ["sailplane"], "sense": _AIR,
     "def": "A glider is an engineless aircraft with long, slender wings that's towed or winched into the air, then "
            "stays up by circling in rising warm air called thermals. Skilled pilots soar for hours and cover "
            "hundreds of kilometers."},
    {"term": "hot air balloon", "aka": ["hot air ballooning"],
     "def": "A hot air balloon is a huge fabric envelope with a basket below, lifted by air heated with a propane "
            "burner, since hot air is lighter than the cool air around it. There's no steering: the pilot climbs "
            "or descends to catch winds blowing different ways, and flights usually go at dawn when the air is "
            "calm."},
    {"term": "airship", "aka": ["blimp", "zeppelin", "dirigible"],
     "def": "An airship is a lighter-than-air craft filled with helium, once hydrogen, and pushed along by engines "
            "and propellers. Blimps, like the Goodyear Blimp over stadiums, keep their shape from gas pressure, "
            "while zeppelins have a rigid frame; today they're used for advertising, filming and sightseeing."},
    {"term": "jet engine", "aka": ["turbofan", "turbofan engine"],
     "def": "A jet engine sucks air in at the front, squeezes it with spinning blades, burns fuel in it and blasts "
            "the hot gas out the back, and pushing that gas backward pushes the plane forward. Airliners use "
            "turbofans, where a big front fan pushes most of the air around the core, making them quieter and more "
            "efficient."},
    {"term": "autopilot", "aka": ["auto pilot"],
     "def": "Autopilot is the system that flies a plane on a set course, height and speed, so the pilots can monitor "
            "and manage the flight. On airliners it's on for most of the cruise, but pilots take off by hand, often "
            "land by hand, and stay in charge throughout. In cars, systems like Tesla's Autopilot still need a "
            "driver watching the road."},
    {"term": "contrail", "aka": ["vapor trail", "vapour trail", "condensation trail"],
     "def": "Contrails, short for condensation trails, are the white lines planes leave across the sky: water vapor "
            "in the hot engine exhaust freezes into ice crystals in the very cold air at cruising height, a bit like "
            "your breath on a frosty day. They linger longest when the upper air is humid."},
    {"term": "flight recorder", "aka": ["black box recorder", "black box flight recorder", "flight data recorder",
                                        "cockpit voice recorder"],
     "def": "A flight recorder, or black box, is a crash-proof recorder on a plane, actually painted bright orange so "
            "it's easy to find. There are two: one logs flight data like speed, height and controls, the other "
            "records cockpit sounds and voices, and both survive impacts, fire and deep water."},
    {"term": "air traffic control",
     "def": "Air traffic control is the team of controllers who keep planes safely apart and guide them by radio and "
            "radar, from the airport tower for takeoffs and landings to regional centers for planes at cruising "
            "height. Pilots follow their clearances for the whole flight."},

    # ---- rail, road and water oddities
    {"term": "monorail", "aka": ["monorail train"],
     "def": "A monorail is a train that runs along or hangs from a single rail, usually a raised concrete beam, so it "
            "takes up little ground. Well-known ones run at Walt Disney World, Seattle Center and Tokyo's Haneda "
            "Airport, and they often link airports, theme parks and city centers."},
    {"term": "funicular", "aka": ["funicular railway", "cliff railway", "incline railway"],
     "def": "A funicular is a cable railway up a steep slope with two cars tied to the same cable, so the one going "
            "down helps pull the one going up. You can ride them in Lisbon, Budapest, Hong Kong (the Peak Tram) "
            "and Pittsburgh."},
    {"term": "cable car", "aka": ["aerial tramway", "aerial cable car", "gondola lift"],
     "def": "A cable car is a cabin pulled by a moving cable: usually one hanging from an overhead cable that carries "
            "people up mountains, also called an aerial tramway or gondola lift, or a street tram that grips a cable "
            "under the road, like San Francisco's famous cable cars."},
    {"term": "trolleybus", "aka": ["trolley bus", "electric trolley bus"],
     "def": "A trolleybus is an electric bus that draws power from two overhead wires through poles on its roof, so "
            "it's quiet and has no exhaust, though it's tied to wired routes. San Francisco, Seattle, Vancouver and "
            "many Eastern European cities run them."},
    {"term": "tuk tuk", "aka": ["tuktuk", "auto rickshaw", "autorickshaw"],
     "def": "A tuk-tuk, or auto rickshaw, is a small three-wheeled motorized taxi with a canopy and open sides, common "
            "in Thailand, India, Sri Lanka and much of Southeast Asia. Agree on the fare before you get in, or use "
            "the meter or a ride app like Grab where there is one."},
    {"term": "rickshaw", "aka": ["cycle rickshaw", "pedicab"],
     "def": "A rickshaw began as a two-wheeled cart pulled by a runner; today it usually means a cycle rickshaw or "
            "pedicab, a tricycle taxi pedaled by a driver, or an auto rickshaw with a small engine. They're common "
            "across South and Southeast Asia, and pedicabs carry tourists in many big cities."},
    {"term": "hovercraft", "aka": ["air cushion vehicle"],
     "def": "A hovercraft rides on a cushion of air blown down by big fans and held in by a flexible rubber skirt, so "
            "it glides over water, mud, ice and flat land alike. They're used for rescues and ferries, like the "
            "passenger service between Portsmouth and the Isle of Wight."},
    {"term": "catamaran",
     "def": "A catamaran is a boat with two parallel hulls joined by a deck, which makes it wide, stable and fast, "
            "and it rolls far less than a single-hull boat. They're popular for sailing charters, fast ferries and "
            "snorkeling trips."},
    {"term": "jet ski", "aka": ["jetski", "personal watercraft", "waverunner", "sea doo"],
     "def": "A jet ski, or personal watercraft, is a small motorized craft you ride like a motorcycle across the "
            "water, pushed by a jet of water from a pump inside. Rentals usually start with a short lesson; you "
            "always wear a life jacket, and many places require a boating safety card."},
    {"term": "freight train", "aka": ["goods train", "cargo train"],
     "def": "A freight train carries goods instead of people: one or more locomotives pulling dozens to over a "
            "hundred cars of containers, coal, grain, cars or fuel, often more than a mile long in the US. One "
            "train can do the work of several hundred trucks on about a quarter of the fuel per ton."},
    {"term": "locomotive", "aka": ["train engine"],
     "def": "A locomotive is the engine that pulls or pushes a train. Most today are diesel-electric, where a diesel "
            "engine runs a generator that powers electric motors on the wheels, or fully electric, fed by overhead "
            "wires or a third rail; steam locomotives came first, in the early 1800s."},
    {"term": "steam locomotive", "aka": ["steam train"],
     "def": "A steam locomotive burns coal or wood to boil water, and the steam drives pistons that turn the wheels. "
            "George Stephenson's Rocket of 1829 set the pattern, steam ran the world's railways until diesel and "
            "electric engines replaced it in the mid-1900s, and heritage railways still run them for visitors."},
]
