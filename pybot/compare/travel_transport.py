"""Travel, transportation and pet pairs: places to stay, documents, flights and bags, trip
styles, car types and fuels, driving, getting around, and choosing and caring for pets."""

PAIRS = [
    {"id": "stay.hotel_hostel",
     "sides": [["hotel", "hotels"], ["hostel", "hostels"]],
     "answer": "A hostel is budget lodging where you usually rent a bed in a shared dorm, with shared "
               "bathrooms and a kitchen and a sociable atmosphere, great for solo travelers on a "
               "budget; many also have private rooms. A hotel gives you a private room and bathroom "
               "with more comfort, privacy and services like daily cleaning, at a higher price."},
    {"id": "stay.hotel_airbnb",
     "sides": [["hotel", "hotels", "resort", "resorts"],
               ["airbnb", "airbnbs", "vacation rental", "vacation rentals", "holiday rental", "holiday rentals",
                "vrbo", "holiday let", "rental apartment"]],
     "answer": "A vacation rental like Airbnb often gives you more space, a kitchen and a local "
               "neighborhood feel for less per person, which suits families, groups and longer "
               "stays, though cleaning fees and house rules vary. A hotel offers daily housekeeping, "
               "a front desk, consistent standards and often a pool or breakfast, and is easier for "
               "a night or two."},
    {"id": "stay.motel_hotel",
     "sides": [["motel", "motels"], ["hotel", "hotels"], ["inn", "inns", "bed and breakfast", "b and b", "b b"]],
     "answer": "Motels are usually low-rise roadside buildings where rooms open straight onto the "
               "parking lot, built for drivers wanting a cheap, simple overnight stop. Hotels have "
               "interior hallways, a lobby and more amenities like restaurants, pools and room "
               "service, at higher prices. An inn or B&B is small and homey, often with breakfast "
               "made by the owners."},
    {"id": "stay.all_inclusive",
     "sides": [["all inclusive", "all inclusives"], ["regular hotel", "a la carte", "half board", "bed and breakfast",
                                                     "room only", "regular resort"]],
     "answer": "All-inclusive means one upfront price covers your room, meals, snacks, drinks "
               "(usually alcohol too) and many activities, so it's relaxing and easy to budget, "
               "great for families and beach trips. A regular hotel or room-only rate is cheaper up "
               "front and frees you to eat at local restaurants and explore, but costs add up. "
               "All-inclusive pays off if you'll mostly stay at the resort."},
    {"id": "docs.passport_visa",
     "sides": [["passport", "passports"], ["visa", "visas"]],
     "not": ["card", "credit", "debit", "mastercard"],
     "answer": "A passport is your own country's travel document: it proves who you are and your "
               "citizenship and lets you travel abroad. A visa is permission from the country you're "
               "visiting to enter it, either stamped in your passport or issued online. You always "
               "need a passport for international trips; whether you also need a visa depends on "
               "your citizenship and destination."},
    {"id": "docs.esta_visa",
     "sides": [["esta", "etias", "eta"], ["visa", "visas"]],
     "answer": "An ESTA is an online travel authorization that lets citizens of Visa Waiver countries, "
               "like the UK, most of Europe, Japan and Australia, visit the US for up to 90 days for "
               "tourism or business. It's cheap, usually approved within minutes to 72 hours, and "
               "lasts two years. You need a full visa if you're not eligible, or to stay longer, "
               "study or work."},
    {"id": "flight.cabin_classes",
     "sides": [["economy", "coach", "economy class"], ["premium economy"], ["business class", "business"],
               ["first class", "first"]],
     "also": [["class", "flight", "flights", "seat", "seats", "fly", "flying", "ticket", "tickets", "plane",
               "airline", "airlines", "cabin"]],
     "answer": "Economy gets you a standard seat with limited legroom and basic meals. Premium "
               "economy adds a wider seat, several more inches of legroom and better food for a "
               "moderate price jump. Business class usually means a seat that lies flat on long-haul "
               "flights, lounge access, priority boarding and much better service. First class, "
               "where it still exists, is a private suite."},
    {"id": "flight.direct_nonstop",
     "sides": [["direct", "direct flight", "direct flights"], ["nonstop", "non stop", "nonstop flight",
                                                                "nonstop flights", "non stop flight"]],
     "answer": "A nonstop flight goes straight from departure to destination without landing. A "
               "direct flight keeps the same flight number and usually the same plane, but it may "
               "land on the way to drop off and pick up passengers, so it can take longer. "
               "Connecting flights mean changing planes."},
    {"id": "flight.layover_stopover",
     "sides": [["layover", "layovers"], ["stopover", "stopovers"]],
     "answer": "A layover is a short break between connecting flights, typically under 24 hours on "
               "international trips, usually spent in the airport. A stopover is a longer stay in "
               "the connecting city, more than 24 hours, and some airlines, like Icelandair or "
               "Turkish Airlines, let you add one for little or no extra cost, so you get to see a "
               "second place."},
    {"id": "bags.carry_on_checked",
     "sides": [["carry on", "carry ons", "carryon", "hand luggage", "cabin bag", "cabin bags", "personal item"],
               ["checked", "checked bag", "checked bags", "checked luggage", "hold luggage", "check in bag",
                "checking a bag"]],
     "answer": "A carry-on comes into the cabin with you and goes in the overhead bin, typically up to "
               "about 56 × 36 × 23 cm (22 × 14 × 9 inches), with liquids limited to 100 ml "
               "containers. A checked bag goes in the hold, can be bigger and heavier, usually up to "
               "23 kg (50 lb), and can carry full-size liquids, but it often costs extra and can get "
               "delayed."},
    {"id": "bags.backpack_suitcase",
     "sides": [["backpack", "backpacks", "rucksack", "rucksacks", "travel backpack"],
               ["suitcase", "suitcases", "roller bag", "rolling bag", "luggage", "wheeled bag", "rolling suitcase"]],
     "answer": "A backpack keeps your hands free and handles stairs, cobblestones, buses and hostels "
               "easily, so it suits backpacking and multi-city trips. A suitcase rolls smoothly "
               "through airports and hotels, keeps clothes neater and is easier to pack and unpack, "
               "so it suits city breaks, business trips and staying in one place."},
    {"id": "bags.hard_soft_suitcase",
     "sides": [["hard shell", "hardshell", "hard side", "hardside", "hard sided", "hard"],
               ["soft shell", "softshell", "soft side", "softside", "soft sided", "soft"]],
     "also": [["suitcase", "suitcases", "luggage", "case", "cases", "bag", "bags"]],
     "answer": "Hard-shell suitcases protect fragile things better, shrug off rain and wipe clean "
               "easily, but they scuff and don't flex, so they're harder to squeeze into tight "
               "spaces. Soft-sided cases are lighter, have handy outer pockets, often expand, and "
               "squash into overhead bins and car trunks, but give less protection from crushing "
               "and water."},
    {"id": "trip.tour_independent",
     "sides": [["tour", "tours", "guided tour", "group tour", "organized tour", "package tour", "package holiday",
                "guided tours", "group tours", "tour group"],
               ["independent", "on my own", "on our own", "self guided", "independently", "by myself"]],
     "also": [["travel", "traveling", "travelling", "trip", "vacation", "holiday", "tour", "tours"]],
     "answer": "A guided tour handles transport, hotels, tickets and planning, gives you expert "
               "context and company, and is great for a first trip to a tricky destination, but you "
               "follow a fixed schedule and pace. Traveling independently gives total freedom and is "
               "usually cheaper, but takes more research and problem-solving. Many people mix the "
               "two, booking day tours inside an independent trip."},
    {"id": "trip.cruise_land",
     "sides": [["cruise", "cruises", "cruising"], ["land vacation", "land trip", "road trip", "land tour",
                                                   "resort", "land based"]],
     "answer": "A cruise lets you see several places while unpacking once, with meals, entertainment "
               "and transport included, which is easy for families and older travelers, but you get "
               "only hours in each port. A land trip takes more planning, yet lets you go deeper, "
               "stay longer where you like it and eat local food. Cruises suit sampling; land trips "
               "suit exploring."},
    {"id": "trip.solo_group",
     "sides": [["solo", "alone", "solo travel", "by myself", "on my own"], ["group", "with friends", "group travel",
                                                                             "with a group", "group trip"]],
     "also": [["travel", "traveling", "travelling", "trip", "trips", "vacation", "holiday"]],
     "answer": "Solo travel gives total freedom over where you go and when, and makes it easier to "
               "meet locals and other travelers, but you pay single supplements and handle every "
               "problem yourself. Group travel is more fun for shared moments, cheaper on rooms and "
               "rides, and safer at night, but means compromising on plans. Many solo travelers "
               "join day tours for company."},
    {"id": "transport.train_plane",
     "sides": [["train", "trains", "rail", "by train"], ["plane", "planes", "fly", "flying", "flight", "flights",
                                                         "airplane", "by plane"]],
     "not": ["training", "dog", "puppy", "potty"],
     "answer": "For trips under about 4 to 5 hours by rail, the train is often just as fast door to "
               "door, since stations are central and there's no airport security, and it's comfier "
               "with room to work and far lower emissions. Flying wins for long distances and "
               "crossing oceans, and budget fares can be cheaper if booked early, but airport time "
               "adds a couple of hours."},
    {"id": "transport.drive_fly",
     "sides": [["drive", "driving", "road trip", "car", "by car"], ["fly", "flying", "flight", "plane", "by plane",
                                                                    "flights"]],
     "answer": "Driving is usually cheaper for families and groups, gives you a car at the other end, "
               "lets you stop where you like and pack as much as you want. Flying is faster over long "
               "distances, usually worth it beyond about 6 to 8 hours of driving once you count "
               "airport time, and less tiring. Add up gas, tolls, parking and hotels against fares, "
               "bags and a rental car."},
    {"id": "transport.bus_train",
     "sides": [["bus", "buses", "coach", "coaches"], ["train", "trains", "rail"]],
     "not": ["training", "dog", "puppy"],
     "answer": "Buses are usually the cheapest way between cities and reach more small towns, but "
               "they're slower, stuck in traffic and less comfortable on long rides. Trains cost a "
               "bit more but are faster, smoother and roomier, with space to walk around, work or "
               "eat, and they arrive right in city centers. For long journeys, the train is usually "
               "worth it."},
    {"id": "travel.precheck_global_entry",
     "sides": [["tsa precheck", "precheck", "pre check", "tsa pre"], ["global entry"], ["clear"]],
     "answer": "TSA PreCheck speeds you through US airport security: shoes, belts and light jackets "
               "stay on and laptops stay in the bag. Global Entry speeds you through US customs and "
               "immigration when coming home from abroad, and it includes PreCheck, for only a "
               "little more money, both lasting five years. If you fly internationally even once a "
               "year, get Global Entry."},
    {"id": "travel.peak_off_shoulder",
     "sides": [["peak", "peak season", "high season"], ["off peak", "off season", "low season", "offseason"],
               ["shoulder", "shoulder season"]],
     "answer": "Peak season, often summer and school holidays, brings the best weather and most "
               "events, but also the highest prices and biggest crowds. Off-season means low prices "
               "and empty sights, but some attractions close and the weather may be poor. Shoulder "
               "season, the weeks just before or after peak, like spring and early fall in Europe, "
               "often gives the best balance."},
    {"id": "travel.refundable_nonrefundable",
     "sides": [["refundable", "flexible", "free cancellation"], ["non refundable", "nonrefundable"]],
     "answer": "A refundable booking lets you cancel and get your money back, usually up to a "
               "deadline, so it costs more but protects you if plans change. Non-refundable rates "
               "are cheaper, often 10 to 30% less, but you lose the money if you cancel, though some "
               "let you change dates for a fee. Book non-refundable only when your dates are firm."},
    {"id": "travel.domestic_international",
     "sides": [["domestic"], ["international"]],
     "also": [["flight", "flights", "travel", "trip", "trips", "airport", "terminal", "fly", "flying"]],
     "answer": "Domestic flights stay within one country, so there's no passport control or customs, "
               "and arriving 1 to 2 hours early is usually enough. International flights cross "
               "borders, so you need a passport and sometimes a visa, go through immigration and "
               "customs, and should arrive 2 to 3 hours early. Bag allowances and meals are often "
               "more generous internationally."},
    {"id": "car.sedan_hatchback",
     "sides": [["sedan", "sedans", "saloon", "saloons"], ["hatchback", "hatchbacks", "hatch"]],
     "answer": "A sedan has a separate trunk closed off from the cabin, with the lid hinged below the "
               "rear window, so it looks sleeker, hides cargo and keeps road noise down. A "
               "hatchback's rear door includes the window and swings up into the cabin, and the back "
               "seats fold flat, so it's easier to load bulky things and usually more compact and "
               "practical for city life."},
    {"id": "car.suv_crossover",
     "sides": [["suv", "suvs", "sport utility", "sport utility vehicle"], ["crossover", "crossovers", "cuv", "cuvs"]],
     "answer": "A crossover is built on a car platform with a one-piece unibody frame, so it rides "
               "smoothly, handles like a car and gets better fuel economy, like a Toyota RAV4 or "
               "Honda CR-V. A traditional SUV is built body-on-frame like a truck, so it's tougher "
               "off-road and tows more, like a Toyota 4Runner or Chevy Tahoe. Many 'SUVs' sold today "
               "are really crossovers."},
    {"id": "car.suv_minivan",
     "sides": [["suv", "suvs"], ["minivan", "minivans", "people carrier", "mpv", "van"]],
     "answer": "A minivan is the more practical family car: sliding doors that won't ding parked cars, "
               "a low floor, easy access to the third row and far more cargo space behind it. An SUV "
               "looks sportier, often has all-wheel drive and more ground clearance for snow or rough "
               "roads, and can tow more, but its third row and trunk are usually tighter."},
    {"id": "car.sedan_suv",
     "sides": [["sedan", "sedans", "saloon", "car", "regular car"], ["suv", "suvs", "crossover", "crossovers"]],
     "answer": "A sedan sits lower, so it handles better, is usually cheaper and more fuel-efficient, "
               "and is easier to park. An SUV or crossover rides higher with a better view of the "
               "road, more cargo space through a big rear hatch, easier entry, and often all-wheel "
               "drive for snow, but it costs more to buy and to fuel."},
    {"id": "car.coupe_sedan",
     "sides": [["coupe", "coupes", "coupé"], ["sedan", "sedans", "saloon"], ["convertible", "convertibles"]],
     "answer": "A coupe traditionally has two doors and a sleek, sloping roofline, built for style and "
               "sportier driving, with tight back seats if any. A sedan has four doors, a full back "
               "seat and a separate trunk, so it's far more practical for passengers. A convertible "
               "has a folding roof. Some carmakers now call sleek four-door models 'coupes' too."},
    {"id": "car.truck_suv",
     "sides": [["truck", "trucks", "pickup", "pickups", "pickup truck", "pickup trucks"], ["suv", "suvs"]],
     "answer": "A pickup truck has an open cargo bed, so it's unbeatable for hauling dirty or bulky "
               "loads like lumber, dirt bikes or furniture, and usually tows more. An SUV keeps "
               "everything inside a closed, lockable cabin with more seats, which is better for "
               "families, luggage and weather. Choose a truck for work and towing, an SUV for "
               "people and everyday driving."},
    {"id": "car.powertrains",
     "sides": [["hybrid", "hybrids", "hybrid car", "hybrid cars", "hev"],
               ["electric", "ev", "evs", "electric car", "electric cars", "electric vehicle", "electric vehicles",
                "tesla", "bev", "all electric"],
               ["plug in hybrid", "phev", "plug in", "phevs", "plug in hybrids"],
               ["gas", "gasoline", "petrol", "gas car", "petrol car", "gas cars", "combustion", "ice car"]],
     "also": [["car", "cars", "vehicle", "vehicles", "drive", "driving", "suv", "suvs", "truck", "tesla", "prius",
               "mpg", "fuel", "charging", "charger", "ev", "evs", "hybrid", "hybrids", "phev"]],
     "not": ["mattress", "bike", "bikes", "bicycle", "stove", "stoves", "grill", "grills", "heater", "dryer",
             "dryers", "oven", "range", "work", "lawn", "mower", "furnace"],
     "answer": "An electric car runs only on a battery charged at home or at public chargers, with no "
               "tailpipe emissions, very low running costs and quick, quiet acceleration, but range "
               "and charger access matter. A regular hybrid pairs a gas engine with a small "
               "self-charging battery to cut fuel use, no plugging in. A plug-in hybrid has a bigger "
               "battery for roughly 30 to 50 miles of electric driving before the engine takes over."},
    {"id": "car.manual_automatic",
     "sides": [["manual", "stick shift", "stick", "manual transmission", "manuals", "clutch", "standard transmission"],
               ["automatic", "automatic transmission", "auto", "automatics", "cvt"]],
     "also": [["car", "cars", "transmission", "transmissions", "gearbox", "drive", "driving", "license", "licence",
               "gear", "gears", "vehicle", "stick shift"]],
     "answer": "A manual has a clutch pedal and gear stick, so you change gears yourself; it's more "
               "engaging, often a bit cheaper, and common in Europe, but harder to learn and tiring "
               "in traffic. An automatic shifts for you, so it's easier and smoother in stop-and-go "
               "driving, and now usually just as efficient. In many countries, passing your test in "
               "an automatic only licenses you for automatics."},
    {"id": "car.awd_4wd",
     "sides": [["awd", "all wheel drive"], ["4wd", "4x4", "four wheel drive", "4 wheel drive"],
               ["fwd", "front wheel drive"], ["rwd", "rear wheel drive"]],
     "answer": "All-wheel drive (AWD) is always on and automatically sends power to whichever wheels "
               "have grip, ideal for rain, snow and everyday roads, as in most crossovers. "
               "Four-wheel drive (4WD) is a heavier-duty system, often switched on by hand, with "
               "low-range gearing for serious off-roading, deep mud and towing, found on trucks and "
               "rugged SUVs. Front-wheel drive is cheapest and fine for most drivers; good tires "
               "matter as much as any of them."},
    {"id": "fuel.regular_premium",
     "sides": [["regular", "regular gas", "87", "regular unleaded", "regular fuel"],
               ["premium", "premium gas", "91", "93", "super", "premium fuel", "premium unleaded"]],
     "also": [["gas", "fuel", "gasoline", "petrol", "octane", "unleaded", "pump"]],
     "answer": "Premium gas has a higher octane rating, 91 to 93 in the US against 87 for regular, "
               "which resists 'knocking' in high-compression or turbocharged engines. If your "
               "owner's manual says premium is required, use it; if it says recommended or doesn't "
               "mention it, regular is fine and saves money. Premium won't clean your engine or "
               "boost mileage in a car built for regular."},
    {"id": "fuel.diesel_gasoline",
     "sides": [["diesel", "diesels", "diesel engine"], ["gas", "gasoline", "petrol", "unleaded", "gas engine",
                                                         "petrol engine"]],
     "answer": "Diesel engines burn fuel more efficiently and make more torque, so they get about 20 "
               "to 30% better mileage and excel at towing and long highway drives, which is why "
               "trucks use them. Gasoline engines are cheaper to buy, quieter, rev higher and suit "
               "short trips. Modern diesels also need extra emissions systems that can be costly to "
               "fix."},
    {"id": "car.lease_buy",
     "sides": [["lease", "leasing", "leased"], ["buy", "buying", "finance", "financing", "own", "purchase",
                                                 "bought", "buying outright"]],
     "not": ["house", "home", "apartment", "flat", "office", "land", "property"],
     "answer": "Leasing means renting a new car for two to four years, with lower monthly payments "
               "and always driving something under warranty, but you own nothing at the end and face "
               "mileage limits, often 10,000 to 15,000 miles a year, plus wear charges. Buying costs "
               "more per month at first, but once the loan is paid off the car is yours, which is "
               "cheaper in the long run if you keep it."},
    {"id": "car.new_used",
     "sides": [["new", "brand new", "new car", "new cars"],
               ["used", "second hand", "secondhand", "pre owned", "used car", "used cars", "certified pre owned",
                "cpo"]],
     "also": [["car", "cars", "vehicle", "vehicles", "truck", "suv", "trucks", "suvs"]],
     "answer": "A new car comes with a full warranty, the latest safety tech and no hidden history, "
               "but it loses around 20% of its value in the first year. A used car, ideally two or "
               "three years old, lets someone else take that hit, so you get more car for your "
               "money, but check its history report and have a mechanic inspect it. Certified "
               "pre-owned adds a warranty."},
    {"id": "ride.uber_lyft",
     "sides": [["uber"], ["lyft"], ["bolt"]],
     "answer": "They work almost the same way: you request a ride in an app and pay by card, with "
               "similar cars and prices. Uber runs in many more countries and adds food delivery "
               "(Uber Eats), while Lyft only covers the US and Canada. Prices change by the minute, "
               "so check both apps for the same trip."},
    {"id": "ride.rideshare_taxi",
     "sides": [["uber", "lyft", "rideshare", "ride share", "ride sharing", "ride hailing", "rideshares"],
               ["taxi", "taxis", "cab", "cabs", "black cab", "taxi cab"]],
     "answer": "Uber and other ride-hailing apps show the price upfront, let you track the car and pay "
               "in the app, and are often cheaper, though surge pricing can spike fares at busy "
               "times. Taxis can be hailed on the street or found at ranks, use metered fares, can "
               "use bus lanes in some cities, and have licensed drivers who know the area. At "
               "airports, see which line is shorter."},
    {"id": "transit.subway_metro",
     "sides": [["subway", "subways"], ["metro", "metros"], ["underground", "tube"], ["light rail", "tram", "trams",
                                                                                       "streetcar", "streetcars"]],
     "answer": "Subway, metro, underground and tube all mean the same thing: an urban rail system on "
               "its own tracks, mostly in tunnels, with frequent trains. The word depends on the "
               "city: subway in New York, metro in Paris and Washington, the Tube or Underground in "
               "London. Light rail and trams are smaller trains that often run on streets alongside "
               "traffic."},
    {"id": "two_wheel.scooter_moped_motorcycle",
     "sides": [["scooter", "scooters", "vespa"], ["moped", "mopeds"], ["motorcycle", "motorcycles", "motorbike",
                                                                       "motorbikes"]],
     "not": ["kick", "kids", "electric scooter", "e scooter", "e scooters"],
     "answer": "A moped is a small, low-powered bike with an engine of 50 cc or less and a top speed "
               "around 30 mph (50 km/h); in many places it needs only a basic license. A scooter has "
               "a step-through frame and a flat floorboard, with engines from 50 cc to over 300 cc. "
               "A motorcycle has a bigger engine you straddle, foot-operated gears, and needs a full "
               "motorcycle license."},
    {"id": "bike.ebike_regular",
     "sides": [["e bike", "ebike", "e bikes", "ebikes", "electric bike", "electric bikes", "electric bicycle",
                "electric bicycles"],
               ["regular bike", "bike", "bikes", "normal bike", "bicycle", "bicycles", "regular bicycle", "push bike",
                "pedal bike", "acoustic bike", "normal bicycle"]],
     "answer": "An e-bike has a battery motor that helps as you pedal, usually up to about 20 mph (25 "
               "km/h in Europe), so hills, headwinds and long commutes become easy and you arrive "
               "less sweaty. A regular bike is lighter, much cheaper, never needs charging, and gives "
               "you a harder workout. E-bikes still count as exercise, just at a gentler effort."},
    {"id": "insurance.liability_full",
     "sides": [["liability", "liability only", "third party", "third party only"],
               ["full coverage", "comprehensive", "fully comprehensive", "full"]],
     "also": [["insurance", "coverage", "cover", "policy", "insure"]],
     "answer": "Liability insurance pays for damage and injuries you cause to other people and their "
               "property, and it's the legal minimum in most places. 'Full coverage' adds collision "
               "cover, which pays to repair your own car after an accident, and comprehensive cover "
               "for theft, fire, hail or hitting a deer. Full coverage costs more and is usually "
               "required on a loan or lease."},
    {"id": "insurance.comprehensive_collision",
     "sides": [["comprehensive"], ["collision"]],
     "also": [["insurance", "coverage", "cover", "policy", "insure"]],
     "answer": "Collision coverage pays to fix your own car after you hit another vehicle or object, "
               "like a pole or guardrail, whoever is at fault. Comprehensive covers damage from "
               "things other than crashes: theft, vandalism, fire, floods, hail, falling trees and "
               "hitting an animal. Together they make up 'full coverage'."},
    {"id": "road.highway_freeway",
     "sides": [["highway", "highways"], ["freeway", "freeways"], ["expressway", "expressways", "motorway",
                                                                   "motorways", "interstate", "interstates"]],
     "answer": "In the US, 'highway' is any major public road, which may have traffic lights and "
               "crossings. A freeway is a highway with controlled access: no lights or cross streets, "
               "just on- and off-ramps, like the interstates. 'Expressway' is used for similar "
               "high-speed roads, and the UK equivalent of a freeway is a motorway."},
    {"id": "tires.all_season_winter",
     "sides": [["all season", "all seasons", "all season tires", "all season tyres", "all weather"],
               ["winter", "winter tires", "snow tires", "snow", "winter tyres", "snow tyres"]],
     "also": [["tire", "tires", "tyre", "tyres"]],
     "answer": "Winter tires use softer rubber that stays grippy below about 7°C (45°F) and deep, "
               "heavily siped treads that bite into snow and ice, often cutting stopping distances "
               "dramatically. All-season tires are a compromise that works well in mild weather and "
               "light snow but hardens in real cold. Where winters bring regular snow or ice, "
               "winter tires are well worth it."},
    {"id": "oil.synthetic_conventional",
     "sides": [["synthetic", "full synthetic", "synthetic oil", "synthetic blend"],
               ["conventional", "regular", "conventional oil", "regular oil", "mineral oil"]],
     "also": [["oil", "motor oil", "engine", "oil change"]],
     "answer": "Synthetic oil is engineered to resist breaking down, so it protects better in extreme "
               "heat and cold, keeps engines cleaner and lasts longer between changes, often 7,500 "
               "to 10,000 miles. Conventional oil is cheaper but needs changing more often, around "
               "every 3,000 to 5,000 miles. Many newer cars require synthetic; check your owner's "
               "manual."},
    {"id": "license.permit_license",
     "sides": [["permit", "learner's permit", "learners permit", "learner permit", "provisional", "learner's",
                "learners"],
               ["license", "licence", "driver's license", "drivers license", "full license", "driving licence"]],
     "also": [["drive", "driving", "driver", "car", "dmv", "road test"]],
     "answer": "A learner's permit lets you practice driving under supervision, usually with a "
               "licensed adult in the passenger seat, often with limits on night driving and "
               "passengers. A driver's license lets you drive on your own. In most US states, teens "
               "hold a permit for at least six months and log practice hours before taking the road "
               "test."},
    {"id": "pets.cat_dog",
     "sides": [["cat", "cats", "kitten", "kittens"], ["dog", "dogs", "puppy", "puppies"]],
     "tight": True,
     "not": ["eat", "eating", "food", "fed", "feed", "get along", "fight", "fighting", "together", "same house",
             "chocolate", "grapes", "allergic", "allergies", "flea", "fleas", "both"],
     "answer": "Dogs are social and need daily walks, training and company, so they suit people who "
               "are home often and want an active companion. Cats are more independent, use a litter "
               "box, are happy in small spaces and can be left alone for a workday, so they suit "
               "busier schedules and apartments. Both can live 10 to 15 years or more, so think "
               "long term."},
    {"id": "pets.puppy_adult_dog",
     "sides": [["puppy", "puppies"], ["adult dog", "adult dogs", "older dog", "older dogs", "senior dog", "grown dog",
                                      "adult", "older"]],
     "also": [["puppy", "puppies"]],
     "answer": "A puppy lets you shape training and socialization from the start, but needs constant "
               "supervision, house training, chewing management and months of hard work. An adult "
               "dog, often from a shelter, usually has a settled personality and may already be "
               "house-trained, and you can see its energy and temperament before committing, which "
               "makes it easier for busy owners and first-timers."},
    {"id": "pets.wet_dry_food",
     "sides": [["wet food", "wet", "canned food", "canned", "wet cat food", "wet dog food", "pouches"],
               ["dry food", "dry", "kibble", "dry cat food", "dry dog food", "biscuits"]],
     "also": [["cat", "cats", "kitten", "kittens", "dog", "dogs", "puppy", "puppies", "pet", "pets", "kibble"]],
     "answer": "Wet food is about 75 to 80% water, so it helps keep pets hydrated, especially cats "
               "prone to urinary problems, and tempts picky eaters, but it costs more and spoils "
               "once opened. Dry kibble is cheaper, convenient, can sit out and works in puzzle "
               "feeders. Many owners feed a mix; both are fine if the label says complete and "
               "balanced."},
    {"id": "pets.kibble_raw",
     "sides": [["kibble", "dry food", "commercial food", "regular food"], ["raw", "raw food", "raw diet", "barf",
                                                                           "raw feeding", "raw meat"]],
     "also": [["dog", "dogs", "cat", "cats", "puppy", "pet", "pets", "kibble", "feed", "feeding"]],
     "answer": "Commercial kibble is convenient, affordable and formulated to be complete and "
               "balanced, which is why most vets recommend it. Raw diets of uncooked meat, bones and "
               "organs have devoted fans who report shinier coats, but there's little solid evidence "
               "of benefits and real risks of salmonella and E. coli for pets and people, plus "
               "nutritional gaps if not carefully balanced."},
    {"id": "pets.spay_neuter",
     "sides": [["spay", "spaying", "spayed"], ["neuter", "neutering", "neutered", "castration", "castrate", "castrated"]],
     "answer": "Both are sterilization surgeries. Spaying is for females: the ovaries and usually the "
               "uterus are removed, ending heat cycles and pregnancy and greatly lowering the risk "
               "of mammary tumors and womb infections. Neutering usually means males: the testicles "
               "are removed, which reduces roaming, marking and some aggression. 'Neutering' is also "
               "used for both."},
    {"id": "pets.adopt_breeder",
     "sides": [["adopt", "adopting", "adoption", "shelter", "rescue", "rescuing", "shelters", "rescues", "rescue dog"],
               ["breeder", "breeders", "buy", "buying", "pet store", "pet shop", "purchase"]],
     "also": [["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets"]],
     "answer": "Adopting from a shelter or rescue costs much less, usually includes vaccinations, "
               "spaying or neutering and a microchip, and gives a home to a pet that needs one, and "
               "adults come with a known personality. A reputable breeder makes sense if you need a "
               "specific breed for allergies, size or temperament, but vet them carefully and avoid "
               "pet stores, which often source from puppy mills."},
    {"id": "pets.indoor_outdoor_cat",
     "sides": [["indoor", "inside", "house cat", "indoors", "indoor cat"], ["outdoor", "outside", "outdoors",
                                                                             "outdoor cat"]],
     "also": [["cat", "cats", "kitten", "kittens"]],
     "answer": "Indoor cats typically live much longer, often 12 to 18 years, because they avoid "
               "cars, predators, fights and diseases, and they don't hunt wildlife; outdoor cats get "
               "more exercise and stimulation but face far more dangers. You can get the best of both "
               "with play sessions, cat trees, window perches, a catio, or supervised time outside "
               "on a harness."},
    {"id": "pets.hamster_guinea_pig",
     "sides": [["hamster", "hamsters"], ["guinea pig", "guinea pigs", "cavy", "cavies"], ["gerbil", "gerbils"]],
     "answer": "Hamsters are small, solitary and nocturnal, so they're busy while kids sleep; they "
               "live about 2 to 3 years and need one roomy cage. Guinea pigs are bigger, social "
               "animals that should live in pairs, are awake by day, squeak and chatter, enjoy "
               "handling and live 5 to 7 years, but need more space, hay and vitamin C. Guinea pigs "
               "usually suit young children better."},
    {"id": "pets.rabbit_guinea_pig",
     "sides": [["rabbit", "rabbits", "bunny", "bunnies"], ["guinea pig", "guinea pigs"]],
     "answer": "Rabbits are bigger, live 8 to 12 years, can be litter-trained and roam the house, but "
               "they need lots of space, often dislike being picked up and do best in bonded pairs. "
               "Guinea pigs are smaller, live 5 to 7 years, are generally easier to handle, and are "
               "chatty and social, also best in pairs. Both need unlimited hay; guinea pigs also "
               "need extra vitamin C."},
    {"id": "pets.freshwater_saltwater",
     "sides": [["freshwater", "fresh water"], ["saltwater", "salt water", "marine", "reef"]],
     "also": [["aquarium", "aquariums", "tank", "tanks", "fish"]],
     "answer": "Freshwater tanks are cheaper, more forgiving and easier to maintain, with hardy fish "
               "like tetras, guppies and platies, so they're the best start for beginners. Saltwater "
               "tanks show off dazzling fish and corals, like clownfish and tangs, but cost more, "
               "need careful salinity and water testing, and punish mistakes."},
    {"id": "pets.harness_collar",
     "sides": [["harness", "harnesses"], ["collar", "collars"]],
     "answer": "A collar is handy for ID tags and wearing around the house. For walks, a harness "
               "spreads pressure across the chest instead of the throat, so it's safer for small "
               "dogs, flat-faced breeds, dogs with neck or breathing problems, and pullers, "
               "especially front-clip harnesses that discourage pulling. Many owners use a collar "
               "for tags and a harness for walks."},
    {"id": "pets.flea_tick",
     "sides": [["flea", "fleas"], ["tick", "ticks"]],
     "answer": "Fleas are tiny, wingless jumping insects that bite and breed fast, causing itching, and "
               "an infestation spreads into carpets and bedding. Ticks are slow-moving arachnids "
               "that latch on and feed for days, and they can carry serious diseases like Lyme "
               "disease. Monthly preventives from your vet can cover both."},
    {"id": "dogs.lab_golden",
     "sides": [["labrador", "labradors", "lab", "labs", "labrador retriever", "labrador retrievers"],
               ["golden retriever", "golden retrievers", "golden", "goldens"]],
     "answer": "Both are friendly, eager-to-please family dogs. Labradors have short, dense coats that "
               "shed but are easy to groom, and they tend to be a bit more energetic and stocky. "
               "Golden retrievers have longer, feathered coats that need more brushing and tend to "
               "be a little softer and more sensitive. Both need plenty of exercise and love water."},
    {"id": "birds.parrot_parakeet",
     "sides": [["parrot", "parrots"], ["parakeet", "parakeets", "budgie", "budgies", "budgerigar", "budgerigars"],
               ["cockatiel", "cockatiels"]],
     "answer": "A parakeet is a type of small parrot, usually meaning the budgie, about 18 cm long, "
               "cheerful, easy for beginners, living 5 to 10 years. Cockatiels are a step up, with "
               "crests and whistles, living 15 to 20 years. 'Parrot' covers all 350-plus species, "
               "including big birds like African greys and macaws, which are louder, far more "
               "demanding, better talkers and may live 40 to 80 years."},
    {"id": "transit.express_local",
     "sides": [["express", "express bus", "express buses", "express train", "express trains"],
               ["local", "local bus", "local buses", "local train", "local trains", "regular bus", "all stops"]],
     "also": [["bus", "buses", "train", "trains", "subway", "route", "routes", "service", "commute", "stop", "stops"]],
     "answer": "An express bus or train skips most stops, often using highways or dedicated lanes, so "
               "it's much faster for longer trips between major hubs, though the fare is sometimes "
               "higher and you may need to walk farther to a stop. A local service stops everywhere "
               "along the route, so it's slower but gets you closer to your exact destination."},
    {"id": "commute.transit_driving",
     "sides": [["public transport", "public transportation", "public transit", "transit", "bus", "the bus", "train",
                "subway", "metro"],
               ["driving", "drive", "car", "my car", "driving to work"]],
     "also": [["commute", "commuting", "work", "office", "get to work", "travel", "city", "daily", "school"]],
     "answer": "Public transport is usually cheaper once you add up gas, parking, insurance and wear, "
               "lets you read or relax instead of watching the road, and cuts emissions. Driving is "
               "more flexible and often faster for trips poorly served by routes, at night, or with "
               "kids and shopping. Many commuters mix them, like driving to a park-and-ride and "
               "taking the train in."},
    {"id": "commute.bike_walk_drive",
     "sides": [["biking", "cycling", "bike", "bicycle", "cycle"], ["walking", "walk", "on foot"],
               ["driving", "drive", "car"]],
     "also": [["commute", "commuting", "work", "office", "school", "get to work", "errands"]],
     "not": ["electric bike", "e bike", "ebike", "public transport", "bus", "train"],
     "answer": "Walking is free, healthy and stress-free for trips up to about 2 to 3 km (1 to 2 "
               "miles). Cycling covers three to four times the distance in the same time, great for "
               "commutes of 3 to 10 km with a safe route and somewhere to lock up. Driving wins for "
               "longer trips, bad weather or heavy loads, but costs the most in money, parking and "
               "fitness."},
    {"id": "stay.homestay_hotel",
     "sides": [["homestay", "homestays", "home stay", "staying with a family", "host family"],
               ["hotel", "hotels", "hostel", "hostels", "airbnb"]],
     "answer": "A homestay means living in a local family's home, often with shared meals, so you "
               "practice the language, learn everyday customs and usually pay less, but have less "
               "privacy and must follow house rules. A hotel gives privacy, flexibility and services "
               "like housekeeping, but you see less of local life. Homestays are especially popular "
               "for language trips and study abroad."},
    {"id": "flight.one_way_round_trip",
     "sides": [["one way", "one way ticket", "one way tickets", "one way flight"], ["round trip", "return",
                                                                                   "round trip ticket",
                                                                                   "return ticket", "round trip flight"]],
     "also": [["ticket", "tickets", "flight", "flights", "fare", "fares", "book", "booking", "trip", "fly"]],
     "answer": "A one-way ticket covers a single journey, while a round-trip (return) ticket includes "
               "the flight back. Round trips are often cheaper than two one-ways on full-service "
               "airlines, but budget airlines usually price each direction separately, so two "
               "one-ways can match or beat them and let you mix airlines and dates."},
    {"id": "aircraft.jet_propeller",
     "sides": [["jet", "jets", "jet plane", "jet engine", "jetliner"], ["propeller", "propellers", "prop", "prop plane",
                                                                        "turboprop", "turboprops"]],
     "also": [["plane", "planes", "aircraft", "airplane", "airplanes", "flight", "fly", "engine", "engines",
               "jet", "jets", "turboprop", "propeller"]],
     "answer": "Jet engines suck in air, burn fuel and blast hot exhaust out the back, so jets fly "
               "fast and high, around 900 km/h at 10 to 12 km up, ideal for long routes. Propeller "
               "planes, including turboprops, use spinning blades to pull through the air; they're "
               "slower and fly lower but use less fuel on short hops and can land on shorter "
               "runways, which suits regional routes."},
    {"id": "aircraft.airplane_helicopter",
     "sides": [["airplane", "airplanes", "plane", "planes", "aeroplane"], ["helicopter", "helicopters", "chopper"]],
     "answer": "An airplane gets lift from fixed wings as it moves forward, so it needs a runway but "
               "flies faster, farther and more efficiently. A helicopter gets lift from spinning "
               "rotor blades, so it can take off and land vertically, hover in place and fly "
               "sideways or backward, which is perfect for rescues and tight spots, but it's slower "
               "and burns more fuel."},
    {"id": "carpool.carpool_rideshare",
     "sides": [["carpool", "carpooling", "car pool", "car pooling"], ["rideshare", "ride share", "uber", "lyft",
                                                                      "ride sharing", "ride hailing"]],
     "answer": "Carpooling means people who travel the same way, like coworkers or neighbors, share "
               "one car and split costs, which cuts fuel, parking and emissions and often unlocks "
               "carpool (HOV) lanes. Ridesharing apps like Uber and Lyft are paid on-demand rides "
               "with a driver, more like a taxi; their pooled options let you share the car with "
               "strangers for a lower fare."},
    {"id": "travel.passport_card_book",
     "sides": [["passport card", "passport cards"], ["passport book", "passport books", "regular passport",
                                                     "passport booklet"]],
     "answer": "A US passport book works for all international travel, including flights. A passport "
               "card is a cheaper, wallet-sized ID valid only for land and sea crossings to Canada, "
               "Mexico, the Caribbean and Bermuda, not for international flights. If you might ever "
               "fly abroad, get the book."},
    {"id": "travel.travel_insurance_types",
     "sides": [["trip cancellation", "cancellation insurance", "cancellation"], ["travel medical", "medical insurance",
                                                                                 "travel health", "medical"]],
     "also": [["insurance", "travel insurance", "coverage", "policy"]],
     "answer": "Trip cancellation insurance refunds prepaid, non-refundable costs if you must cancel "
               "or cut a trip short for a covered reason, like illness or a family emergency. "
               "Travel medical insurance pays for doctors, hospitals and emergency evacuation "
               "abroad, which matters because most home health plans cover little outside your "
               "country. Comprehensive policies bundle both."},
]
