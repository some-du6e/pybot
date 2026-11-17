"""Getting around: airport transfers, a new city, park and ride, kinds of transit, carpool
logistics, walking and cycling to work (task #147).

transport_modes answers mode x aspect asks ("Is the subway safe?"); these entries answer the asks
it has no cell for. Messages usually open with a context sentence ("I'm visiting a new city."),
so each entry needs the ask's own words, not just the topic. Carpool logistics (splitting costs,
ground rules, finding riders, how vanpools work) are cells of the carpool row in modes_hired.py.
Two entries carry a weight: bike-share prices are not the price of buying a bike (the bicycle
cost cell scores 0.72 to 0.76), and "safe for my kids to walk to school" is not childproofing."""

ENTRIES = [
    {"id": "transport.around.airport_transfer",
     "any": ["to the airport", "from the airport", "to and from the airport", "airport to", "airport transfer*",
             "airport shuttle*", "ground transport*", "airport express"],
     "also": [["cheap", "cheaper", "cheapest", "cheaply", "affordable", "budget", "way", "ways", "option", "options",
               "best", "how do i get", "how can i get", "how to get", "how should i get", "get from", "get to",
               "getting from", "getting to", "transfer", "transfers", "shuttle", "shuttles", "ground transport*"]],
     "not": ["taxi", "taxis", "cab", "cabs", "uber", "lyft", "how early", "arrive", "arrival", "parking", "park",
             "pick up", "pick me up", "pickup", "drop off", "dog", "pet", "kids", "toddler", "baby", "luggage", "bags"],
     "answers": ["An airport train or express bus is usually the cheapest way, often a few dollars, and the quickest "
                 "at rush hour, while a taxi or rideshare is fastest door to door when the roads are clear; many "
                 "airports have a flat taxi fare to downtown. The airport's ground transportation page lists every "
                 "option, its price and where to catch it."],
     "ask": "Which airport is it?"},
    {"id": "transport.around.new_city",
     "any": ["get around", "getting around", "travel around", "way around", "around the city", "around town"],
     # "get around" is also an idiom ("get around awkward questions", "get around the rules"): needs a
     # place or a way of traveling too (val -0.083 on one reply without it). The weight keeps it under
     # travel_destinations (0.80) when a known place is named: "a trip to Paris, how do I get around the
     # city?" matched two phrases and both groups (0.81) and took dev test-0108 from 0.92 to 0.15.
     "weight": -0.15,
     "also": [["new city", "a city", "the city", "big city", "visiting", "visit", "trip", "new to", "unfamiliar",
               "tourist", "tourists", "first time", "moved", "moving", "vacation", "holiday"],
              ["city", "cities", "town", "downtown", "transport", "transportation", "transit", "without a car", "car",
               "bus", "buses", "train", "trains", "subway", "metro", "taxi", "taxis", "uber", "on foot", "walk",
               "walking", "bike"]],
     "not": ["wheelchair", "wheelchairs", "disabled", "disability", "stroller", "toddler", "baby", "dog", "pet",
             "crutches", "cane", "senior", "elderly", "my mom", "my dad", "grandma", "grandpa", "conversation",
             "conversations", "awkward", "language barrier", "rules", "problem", "problems", "issue", "issues",
             "to it", "restrictions", "limit", "limits", "argument", "relatives", "in laws", "drama", "questions"],
     "answers": ["In most big cities, public transit plus walking is the cheapest and often the fastest way to get "
                 "around: buy a day or week pass, or just tap a contactless card, instead of paying per ride. Google "
                 "Maps or Citymapper plans each trip, and rideshare, bike share or e-scooters fill the gaps late at "
                 "night or for short hops. Staying near a metro line saves the most time."],
     "ask": "Which city are you visiting?"},
    {"id": "transport.around.park_and_ride",
     "any": ["park and ride", "park and rides", "park n ride", "park ride"],
     "answers": ["Park and ride lots let you drive to a transit station on the edge of town, leave the car there, "
                 "usually free or for a few dollars a day, and take a train or express bus the rest of the way. You "
                 "skip downtown traffic and parking fees. Your transit agency's website lists the lots, their hours "
                 "and how early they fill up on weekdays."],
     "ask": "Which city are you commuting into?"},
    {"id": "transport.around.light_rail",
     "any": ["light rail"],
     "also": [["subway", "subways", "metro", "metros", "differ*", "vs", "versus", "compare*", "what is", "how is",
               "tram", "trams", "streetcar", "streetcars", "heavy rail", "explain", "mean"]],
     "answers": ["Light rail runs smaller, lighter trains, mostly at street level on their own tracks or beside "
                 "traffic, with stops every few blocks. A subway or metro is heavy rail: longer, faster trains on "
                 "fully separate tracks, often underground, that carry far more people. Trams and streetcars are "
                 "the lightest kind and share the street with cars."]},
    {"id": "transport.around.electric_buses",
     "any": ["electric bus", "electric buses", "electric busses", "battery bus", "battery buses", "e bus", "e buses",
             "zero emission bus*", "electric school bus*"],
     "answers": ["Electric buses run on big batteries charged at the depot or at stops, so they have no exhaust, "
                 "run much quieter and cost less to fuel and maintain than diesel buses, though they cost more to "
                 "buy. A range of about 150 to 250 miles a charge covers most city routes, and Shenzhen in China "
                 "has run an all-electric fleet of about 16,000 buses since 2017."]},
    {"id": "transport.carpool.vanpool",
     "any": ["vanpool", "vanpools", "vanpooling", "van pool", "van pools", "van pooling"],
     "answers": ["A vanpool is a bigger carpool: about 5 to 15 commuters who live and work near each other share a "
                 "leased van, and one or two of them drive. The monthly fare covers the van, gas, insurance and "
                 "maintenance, and employers or transit agencies often subsidize it, so it usually costs far less "
                 "than driving alone."]},
    {"id": "transport.walking.mile_time",
     "any": ["walk a mile", "walk one mile", "walk 1 mile", "walk a kilometer", "walk a kilometre", "walk a km",
             "walk 1 km", "walking pace", "walking speed", "average walking", "walk 2 miles", "walk two miles",
             "walk 3 miles", "walk three miles", "walk 5 km", "how fast do people walk", "how fast does a person walk",
             "how fast can you walk", "how fast should i walk"],
     "not": ["dog", "dogs", "puppy", "treadmill"],
     "answers": ["At a normal pace of about 3 mph (5 km/h), a mile takes 15 to 20 minutes and a kilometer 10 to 12. "
                 "A brisk 4 mph walk gets a mile down to 15 minutes, so a 2-mile walk to work takes about 30 to 40 "
                 "minutes door to door, plus a few minutes for crossings."]},
    {"id": "transport.walking.kids_to_school",
     "any": ["walk to school", "walking to school", "walk home from school", "walk to the bus stop",
             "walk by themselves", "walk by himself", "walk by herself", "walk on their own", "walk alone"],
     "also": [["kid", "kids", "child", "children", "son", "daughter", "my boy", "my girl", "year old", "year olds"]],
     "weight": 0.1,
     "answers": ["Around age 10 is when most kids can judge traffic well enough to walk to school alone, depending "
                 "on the route and how mature they are. Walk it together first until they can show you the safe "
                 "crossings, let them start with a friend, and teach them to stop, look both ways and stay on the "
                 "sidewalk, never darting out between parked cars."],
     "ask": "How old are your kids?"},
    {"id": "transport.cycling.sweat",
     "any": ["sweaty", "sweating", "sweat", "sweats"],
     "also": [["bike", "bikes", "biking", "bicycle", "cycle", "cycling", "ride to work", "ride my bike", "e bike",
               "ebike", "commute", "commuting"]],
     "not": ["spin class", "gym", "workout", "workouts", "night sweats", "hot flash*", "fever", "stationary", "peloton"],
     "answers": ["Ride at an easy pace, especially the last mile, wear light breathable layers and change at work, "
                 "and carry things in a rack and panniers instead of a backpack, which traps heat. Keep a towel, "
                 "wipes, deodorant and a spare shirt at the office. An e-bike is the easiest fix: the motor does "
                 "the hard work, so you barely sweat."],
     "ask": "How long is your ride?"},
    {"id": "transport.cycling.bike_share_cost",
     "any": ["bike share*", "bike sharing", "bikeshare*", "citi bike*", "share bike*", "shared bike*", "divvy",
             "santander cycle*", "velib"],
     "also": [["cost", "costs", "price", "prices", "pricing", "how much", "expensive", "cheap", "fee", "fees",
               "membership", "memberships", "pay", "charge", "charges"]],
     "weight": 0.2,
     "answers": ["Bike share usually costs a few dollars a ride: about $1 to unlock plus 15 to 40 cents a minute, "
                 "or a flat $3 to $5 for a 30- or 45-minute ride, with e-bikes costing more. If you ride often, an "
                 "annual membership of roughly $100 to $220 covers most short trips. The system's app shows the "
                 "local prices."]},
    # The bicycle row answers "new to cycling" asks with its first-ride cell (0.68), which does not
    # cover hand signals or helmet fit, hence the weights.
    {"id": "transport.cycling.hand_signals",
     "any": ["signal a turn", "signal turns", "signal my turns", "signal a left", "signal a right", "hand signal",
             "hand signals", "signal left", "signal right", "signal when turning", "signal that i am turning",
             "signaling", "signalling", "arm signals"],
     "also": [["bike", "bikes", "bicycle", "cycling", "cyclist", "cyclists", "ride", "riding", "e bike", "scooter"]],
     "weight": 0.1,
     "answers": ["Stretch your left arm straight out to signal a left turn and your right arm straight out for a right "
                 "turn; in the US, a left arm bent up at the elbow also means right. To show you're stopping, hold your "
                 "left arm down with the palm facing back. Signal a few seconds before the turn, then put both hands "
                 "back on the bars to brake and steer."]},
    {"id": "transport.cycling.service_interval",
     "any": ["serviced", "service", "servicing", "tune up", "tune ups", "tuned up", "tuned", "check up", "checked"],
     "also": [["bike", "bikes", "bicycle", "bicycles", "e bike", "ebike"],
              ["how often", "often", "when", "every", "once a year", "how frequently", "how regularly"]],
     "not": ["bike share", "bike sharing", "delivery", "motorcycle", "motorbike", "car", "customer service"],
     "answers": ["Have a bike shop tune it up about once a year, or every 6 months if you ride daily or through wet "
                 "winters; a basic service costs about $75 to $150. In between, keep the tires pumped, clean and lube "
                 "the chain every couple of weeks or after wet rides, and check the brakes before you set off."]},
    {"id": "transport.cycling.helmet_fit",
     "any": ["helmet fit*", "helmet fits", "fit a helmet", "fitting a helmet", "helmet should fit", "helmet size",
             "helmet sizing", "right size helmet", "if one fits", "if it fits", "fits properly", "fit properly",
             "fits right", "fit right", "too big", "too loose", "too tight"],
     "also": [["helmet", "helmets"]],
     "not": ["shoes", "shoe", "jeans", "dress", "pants", "shirt", "ring", "bra", "football", "hockey", "lacrosse"],
     "weight": 0.1,
     "answers": ["A helmet fits when it sits level about two finger-widths above your eyebrows, the side straps form a V "
                 "just under each ear, and the buckled chin strap leaves room for only one finger underneath. It "
                 "shouldn't shift when you shake your head or push it side to side. Replace it after any crash, or "
                 "every five years or so."]},
    # weight: the high-speed row's speed cell (0.68) does not say what is being built in the US
    {"id": "transport.around.us_high_speed_rail",
     "any": ["high speed rail", "high speed train", "high speed trains", "bullet train", "bullet trains"],
     "also": [["in the us", "the us", "u s", "usa", "united states", "america", "american", "california", "texas",
               "las vegas", "projects", "project", "plans", "planned", "being built", "under construction"]],
     "not": ["japan", "china", "france", "spain", "europe", "germany", "italy", "korea", "uk", "britain"],
     "weight": 0.1,
     "answers": ["The US has one near-high-speed line, Amtrak's Acela between Boston, New York and Washington, which "
                 "reaches 150 mph, with new trains rated for 160. True high-speed lines are being built: California "
                 "High-Speed Rail, starting in the Central Valley and eventually linking San Francisco and Los Angeles, "
                 "and Brightline West between Las Vegas and Southern California, aimed at the late 2020s."]},
    {"id": "transport.around.travel_footprint",
     "any": ["carbon footprint", "emissions", "eco friendly", "greener", "more sustainably", "sustainable travel",
             "environmentally friendly", "green travel", "climate friendly", "lower carbon", "low carbon"],
     "also": [["travel", "traveling", "travelling", "trip", "trips", "vacation", "vacations", "commute", "commuting",
               "flying", "get around", "getting around", "transportation", "transport"]],
     "not": ["home", "house", "diet", "food", "fashion", "clothes", "clothing", "laundry", "garden", "school"],
     "answers": ["Flying is usually the biggest piece, so take the train or bus for trips under about 500 miles, and when "
                 "you do fly, go economy and nonstop. For everyday trips, walking, cycling, transit and carpooling cut "
                 "emissions the most, an EV or hybrid helps if you drive, and packing light helps too."],
     "ask": ""},
]
