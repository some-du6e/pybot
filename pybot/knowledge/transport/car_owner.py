"""Owning and driving a car: the asks car_care, car_trouble and driving leave open (task #84).

Car seats (which to buy, installing one), dashboard lights (tire pressure, battery, low fuel),
everyday upkeep (tire pressure, washing, warming up, a car that sits, roof and bike racks, dash
cams), symptoms (stalling, warm AC, a fogged windshield, bad smells), driving skills (stick shift,
teaching a teen, road signs, mountains, trucks, heavy traffic), money and law (speeding tickets,
gap insurance, scams when buying a car) and car picks (fuel-efficient cars, safety features),
plus taxi scams, hitchhiking and helicopter tours. Words with other senses (warm up, scams,
smells, stalls, teach) need a car word too; bikes and other vehicles have their own answers
(NOT_CAR)."""

from ._words import CAR, NOT_CAR

SEATS = ["car seat", "car seats", "infant seat", "infant seats", "baby seat", "baby seats", "child seat", "child seats",
         "convertible seat", "convertible seats", "booster seat", "booster seats", "infant car seat"]

AC = ["ac", "a c", "air conditioning", "air conditioner", "aircon", "air con"]

ENTRIES = [
    {"id": "transport.car_owner.choose_car_seat",
     "any": SEATS,
     "also": [["buy", "buying", "bought", "purchase", "purchasing", "choose", "choosing", "pick", "picking",
               "look for", "best", "recommend", "recommendation", "recommendations", "brand", "brands", "which one",
               "shopping", "registry", "newborn", "new baby", "expecting", "used", "secondhand", "second hand"]],
     "not": ["airplane", "plane", "flight", "flights", "fly", "flying", "cover", "covers", "leather", "heated",
             "massage", "uber", "lyft", "taxi", "install", "installing"],
     "answers": ["Pick the seat for your child's stage: a rear-facing infant seat or a convertible seat from birth, "
                 "kept rear-facing until at least age 2, then a forward-facing seat with a harness, then a booster. "
                 "Every seat sold in the US passes the same crash tests, so the best one is the one that fits your car "
                 "and that you can install tightly every time. Skip secondhand seats with an unknown crash history or "
                 "a passed expiry date, usually 6 to 10 years."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.install_car_seat",
     "any": SEATS,
     "also": [["install", "installing", "installed", "installation", "put in", "fit", "fitting", "tight", "tighten",
               "tightly", "latch", "isofix", "anchor", "anchors", "tether", "base", "secure", "strap in"]],
     "not": ["airplane", "plane", "flight", "flights", "uber", "lyft", "taxi", "cover", "covers"],
     "answers": ["Install it with either the LATCH anchors (ISOFIX outside the US) or the seat belt, not both unless "
                 "the manual allows it, and press down hard on the seat with your knee as you tighten. It's tight "
                 "enough when it moves less than an inch side to side at the belt path. Set a rear-facing seat to the "
                 "recline its angle indicator shows, always use the top tether on a forward-facing one, and have a "
                 "certified technician check it, often free at fire stations."],
     "ask": "",
     "weight": 0.12},
    {"id": "transport.car_owner.tire_pressure_light",
     "any": ["tire pressure light", "tyre pressure light", "tire pressure warning", "tyre pressure warning", "tpms",
             "tire light", "tyre light", "tire warning light", "tire pressure sensor", "tire pressure sensors",
             "low tire pressure", "low tyre pressure", "low tire pressure light"],
     "not": NOT_CAR,
     "answers": ["The tire pressure light means at least one tire is about 25% low, so drive gently to the nearest "
                 "gas station rather than ignoring it. Check all four tires with a gauge and fill them to the pressure "
                 "on the sticker in the driver's door frame, not the maximum printed on the tire. Cold mornings often "
                 "set it off; if one tire keeps losing air it may have a puncture, and a flashing light means a faulty "
                 "sensor."],
     "ask": "",
     "weight": 0.12},
    {"id": "transport.car_owner.check_tire_pressure",
     "any": ["tire pressure", "tyre pressure", "pressure", "psi", "inflate", "inflated", "inflating", "air in",
             "put air", "pump up", "fill my tires", "fill up my tires", "underinflated", "overinflated"],
     "also": [["tire", "tires", "tyre", "tyres"]],
     "not": NOT_CAR + ["inner tube", "tubeless", "light", "warning", "sensor", "sensors", "tpms", "blood pressure",
                       "pool", "air mattress", "ball", "football", "basketball"],
     "answers": ["Check it once a month and before long trips, with the tires cold, before driving or after a few hours "
                 "parked. The right pressure is on the sticker inside the driver's door frame, usually 30 to 35 psi "
                 "for cars, not the maximum printed on the tire. Unscrew the valve cap, press a tire gauge straight "
                 "onto the valve, read it, and add air at a gas station pump until it matches."],
     "ask": "",
     "weight": 0.05},
    {"id": "transport.car_owner.battery_light",
     "any": ["battery light", "battery warning light", "battery warning", "charging light", "charging system light",
             "battery symbol", "battery icon", "alternator light"],
     "also": [CAR + ["car's", "dashboard", "dash", "driving", "drive", "alternator"]],
     "not": NOT_CAR + ["phone", "phones", "iphone", "laptop", "tablet", "watch", "smoke detector", "remote"],
     "answers": ["A battery light while driving usually means the charging system has failed, most often the alternator "
                 "or the belt that drives it, not the battery itself. Switch off the radio, AC, heated seats and other "
                 "extras and drive straight to a mechanic or home, since the battery may only last 20 to 30 minutes on "
                 "its own. If the temperature gauge climbs too, pull over: a snapped belt can also stop the water "
                 "pump."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.low_fuel_light",
     "any": ["low fuel light", "fuel light", "gas light", "low gas light", "low fuel warning", "fuel warning light",
             "drive on empty", "driving on empty", "drive with the gas light", "drive with the fuel light",
             "low on gas", "low on fuel", "on the gas light", "gas light on", "fuel light on"],
     "not": NOT_CAR + ["ran out", "run out", "running out", "propane", "grill", "furnace", "lantern"],
     "answers": ["Most cars still have about 30 to 50 miles (50 to 80 km) of fuel when the light comes on, so you have "
                 "time to reach a gas station. Don't make a habit of it, though: the fuel pump is cooled by the fuel "
                 "around it, and running low often can wear it out and pull sediment into the filter, so fill up at "
                 "about a quarter tank, especially in winter or on long trips."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.out_of_gas",
     "any": ["ran out of gas", "run out of gas", "runs out of gas", "running out of gas", "out of gas", "ran out of fuel",
             "run out of fuel", "runs out of fuel", "running out of fuel", "out of fuel", "ran out of petrol",
             "run out of petrol", "out of petrol", "empty tank"],
     "also": [CAR + ["car's", "highway", "freeway", "motorway", "road", "gas station", "tank", "driving", "drive"]],
     "not": NOT_CAR + ["energy", "tired", "motivation", "steam", "ideas", "phone", "battery", "propane", "grill",
                       "generator", "lawnmower"],
     "answers": ["Turn on your hazards and coast as far onto the shoulder as you can, then call roadside assistance "
                 "(your insurer, AAA or the carmaker's service), which can bring a few gallons. If a gas station is "
                 "close and it's safe to walk, buy a small approved gas can there, but never walk along a highway in "
                 "the dark. Most cars still have 30 to 50 miles left when the fuel light comes on, so fill up then."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.stalling",
     "any": ["stall", "stalls", "stalled", "stalling", "cuts out", "cutting out", "keeps cutting out", "shuts off",
             "shutting off", "keeps shutting off", "shuts down while", "turns off while", "dies while driving",
             "died while driving", "dies at idle", "dies when i stop", "dies at stop", "dies at red lights"],
     "also": [CAR + ["car's", "idle", "idling", "while driving", "red light", "red lights", "stop sign"]],
     "not": NOT_CAR + ["battery", "phone", "screen", "radio", "music", "bluetooth", "headlights", "market", "farmers market", "booth",
                       "bathroom stall", "shower stall", "horse", "stallion"],
     "answers": ["A car that keeps stalling usually has a fuel, air or ignition problem: a clogged fuel filter or weak "
                 "fuel pump, a dirty throttle body or idle valve, a vacuum leak, worn spark plugs or a failing sensor. "
                 "If the check-engine light is on, a free code scan at an auto parts store points to the cause, and "
                 "stalling in traffic is a safety risk, so get it seen soon. In a manual, stalling as you pull away "
                 "just means the clutch came up too fast."],
     "ask": ""},
    {"id": "transport.car_owner.ac_warm",
     "any": ["blowing warm", "blowing hot", "blows warm", "blows hot", "warm air", "hot air", "not cold", "not blowing cold",
             "stopped blowing cold", "not cooling", "stopped cooling", "not working", "stopped working", "does not work",
             "is broken", "recharge", "recharging", "regas", "freon", "refrigerant", "not getting cold", "barely cold"],
     "also": [AC, CAR + ["car's", "driving"]],
     "not": NOT_CAR + ["house", "home", "apartment", "bedroom", "room", "window unit", "thermostat", "furnace",
                       "heat pump", "office", "building", "battery", "phone", "laptop"],
     "answers": ["The most common cause is low refrigerant from a slow leak, which a shop can find with UV dye, fix and "
                 "recharge, often for $150 to $300. Other culprits are a compressor that isn't engaging (you should "
                 "hear a click when you switch the AC on), a blown fuse or relay, or a radiator fan that isn't "
                 "running. A DIY recharge can from an auto parts store works if it's only a little low, but an empty "
                 "system has a leak to fix first."],
     "ask": ""},
    {"id": "transport.car_owner.windshield_fog",
     "any": ["fog up", "fogs up", "fogging up", "fogged up", "fogging", "steam up", "steams up", "steaming up",
             "steamed up", "mist up", "mists up", "misting up", "misted up", "condensation", "defog", "defogger",
             "demist", "demister", "foggy windshield", "foggy windows", "foggy windscreen"],
     "also": [["windshield", "windshields", "windscreen", "windscreens", "car windows", "car window", "windows", "window",
               "glass"],
              CAR + ["car's", "windshield", "windshields", "windscreen", "windscreens", "defroster", "drive", "driving"]],
     "not": ["glasses", "goggles", "mirror", "bathroom", "shower", "mask", "house", "home", "bedroom", "double glazed",
             "double glazing"],
     "answers": ["Turn on the AC along with the heat, point the vents at the windshield and switch off recirculation: "
                 "the AC dries the air and fresh outside air carries the moisture away, so the glass clears in a "
                 "minute or two. Keep the inside of the glass clean, since a greasy film gives fog something to cling "
                 "to, and in wet or cold weather crack a window and knock snow off your shoes before you get in."],
     "ask": ""},
    {"id": "transport.car_owner.car_odor",
     "any": ["smell*", "odor*", "odour*", "stink*", "musty", "mildew", "deodorize", "freshen up", "air freshener"],
     "also": [CAR + ["car's", "car interior", "upholstery"]],
     "not": NOT_CAR + ["burn*", "burnt", "gas", "gasoline", "fuel", "petrol", "exhaust", "sweet", "syrup", "maple",
                       "rotten egg", "rotten eggs", "sulfur", "sulphur", "antifreeze", "coolant", "oil", "new car smell"],
     "answers": ["Find the source first: spilled food or drink under the seats, a damp carpet or trunk, or an old cabin "
                 "air filter, which most cars need replaced every 12,000 to 15,000 miles. Vacuum well, clean fabric "
                 "with an enzyme cleaner, and leave an open box of baking soda or a bag of activated charcoal inside "
                 "overnight. A musty smell from the vents is usually mold in the AC, which an AC vent cleaner spray "
                 "clears."],
     "ask": ""},
    {"id": "transport.car_owner.washing",
     "any": ["wash my car", "wash the car", "wash your car", "wash a car", "washing my car", "washing the car",
             "washing a car", "washing your car", "car wash", "car washes", "car washing", "car washed",
             "wax my car", "wax the car", "waxing my car", "waxing the car"],
     "not": ["fundraiser", "fundraising", "charity", "business", "start a", "open a", "song", "movie", "seat", "seats"],
     "answers": ["Every two weeks is a good rule, and weekly in winter if your roads are salted, since salt eats at the "
                 "paint and underbody. Wash off bird droppings, tree sap and bug splatter within a day or two, before "
                 "they etch the paint. At home, use car shampoo rather than dish soap, a microfiber mitt and two "
                 "buckets, work from the top down in the shade, and wax two to four times a year."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.sitting_unused",
     "any": ["sit without", "sit unused", "sitting unused", "sits unused", "sit idle", "sitting idle",
             "without being driven", "without driving it", "not driving my car", "not been driven",
             "store my car", "storing my car", "store a car", "storing a car", "in storage", "leave my car parked",
             "leaving my car parked", "left my car parked", "car sitting", "car sit", "sit for", "sitting for"],
     "also": [CAR + ["car's", "battery"]],
     "not": NOT_CAR + ["car seat", "car seats", "sit for an exam", "seat", "seats"],
     "answers": ["A healthy battery usually survives two to four weeks of sitting before it's too flat to start the car, "
                 "so if you can, drive it for 20 minutes or more every week or two. For a month or longer, connect a "
                 "battery maintainer (trickle charger), fill the tank and add fuel stabilizer, pump the tires to the "
                 "door-sticker pressure to prevent flat spots, and park it somewhere dry and covered."],
     "ask": "",
     "weight": 0.05},
    {"id": "transport.car_owner.warm_up",
     "any": ["warm up my car", "warm up the car", "warm up your car", "warm up a car", "warm up an engine",
             "warm up the engine", "warm my car up", "warm the car up", "warm the engine up", "warming up my car",
             "warming up the car", "warming up a car", "warming up the engine", "warming up your car",
             "let my car idle", "let the car idle", "idle my car", "idling my car", "idle the car", "idling the car",
             "let it idle", "let it warm up", "warm it up"],
     "also": [CAR + ["car's", "drive", "driving", "drive off", "idle", "idling"]],
     "not": NOT_CAR + ["muscles", "muscle", "stretch", "stretching", "exercise", "workout", "voice", "singing",
                       "food", "microwave", "oven", "leftovers", "pool"],
     "answers": ["Not for long: modern fuel-injected cars need only about 30 seconds of idling, even in the cold, and "
                 "then warm up fastest if you drive gently for the first few miles. Longer idling just wastes fuel and "
                 "adds engine wear, and some places limit it to a few minutes. The one good reason to wait is ice or "
                 "frost on the glass: clear every window before you set off."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.car_owner.roof_rack",
     "any": ["roof rack", "roof racks", "roof box", "roof boxes", "rooftop box", "rooftop carrier", "roof carrier",
             "roof bag", "cargo box", "roof cargo", "crossbars", "roof bars"],
     "not": NOT_CAR + ["tent", "rooftop tent", "bike rack", "bike racks", "kayak", "kayaks", "canoe", "surfboard"],
     "answers": ["Buy a rack made for your car's roof type (bare roof, raised rails or flush rails) from a maker like "
                 "Thule or Yakima, and check its load limit, often 100 to 165 lb (45 to 75 kg) including the rack. "
                 "Tighten the clamps as the instructions say and recheck them after the first 50 miles, remember the "
                 "extra height at garages and drive-throughs, and take it off when you're not using it, since it can "
                 "cut highway mileage by 6 to 17%."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.bike_on_car",
     "any": ["bike rack", "bike racks", "bike carrier", "bike carriers", "hitch rack", "hitch bike rack",
             "transport my bike", "transport my bikes", "transport bikes", "transport a bike", "transport our bikes",
             "carry my bike", "carry my bikes", "carry bikes", "carry a bike", "carry our bikes", "bike on my car",
             "bikes on my car", "bike on the car", "bikes on the car", "bike in my car", "bikes in my car",
             "bike on a car", "bikes on a car"],
     "also": [CAR + ["car's", "hitch", "trunk", "roof"]],
     "not": ["train", "bus", "plane", "flight", "airline", "parking", "lock", "locking", "subway", "ferry"],
     "answers": ["There are three kinds of car bike rack: a hitch rack is the easiest to load and holds 2 to 4 bikes but "
                 "needs a tow hitch, a trunk-mounted strap rack is the cheapest and fits most cars, and a roof rack "
                 "keeps the trunk free but means lifting the bikes overhead. Without a hitch, a trunk rack is the "
                 "usual start, and one bike often fits inside a hatchback or SUV with the front wheel off."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.dash_cam",
     "any": ["dash cam", "dash cams", "dashcam", "dashcams", "dashboard camera", "dashboard cameras"],
     "answers": ["For most drivers it's worth it: a decent dash cam costs $50 to $200 and gives you video proof after a "
                 "crash or an insurance dispute, catches hit-and-runs and discourages staged-crash scams. Look for clear "
                 "night video (1440p or better), a wide view, loop recording and a G-sensor that locks clips after a "
                 "bump; a parking mode that guards the car while it's parked usually needs hardwiring."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.car_owner.stick_shift",
     "any": ["stick shift", "stick shifts", "drive stick", "driving stick", "drive a stick", "manual transmission",
             "manual transmissions", "manual car", "manual cars", "drive a manual", "driving a manual", "drive manual",
             "learn manual", "learning manual", "clutch pedal", "clutch control", "use the clutch", "using the clutch",
             "gearstick", "gear stick"],
     "also": [["learn", "learning", "learned", "teach", "teaching", "taught", "how do i", "how to", "how can i", "hard",
               "difficult", "easy", "tips", "practice", "practicing", "start", "stall", "stalling", "beginner",
               "first time"]],
     "not": NOT_CAR + ["bag", "purse", "handbag"],
     "answers": ["It's easier than it looks: most people get the basics in an afternoon in an empty parking lot and "
                 "feel at ease within a week or two. Let the clutch up slowly in first gear until the car starts to "
                 "creep, which is the bite point, then add a little gas as you lift off; shift up around 2,500 to "
                 "3,000 rpm and press the clutch all the way down whenever you stop. Expect a few stalls, and use the "
                 "handbrake to hold the car on hills at first."],
     "ask": ""},
    {"id": "transport.car_owner.teach_to_drive",
     "any": ["teach", "teaching", "teaches", "taught", "help my son learn", "help my daughter learn"],
     "also": [["to drive", "driving", "drive", "behind the wheel", "learner's permit", "permit"],
              ["teen", "teens", "teenager", "teenagers", "son", "daughter", "kid", "kids", "child", "children",
               "15 year old", "16 year old", "17 year old", "new driver", "learner", "grandson", "granddaughter",
               "nephew", "niece", "wife", "husband", "partner", "friend", "girlfriend", "boyfriend", "mom", "dad",
               "mother", "father", "someone", "brother", "sister"]],
     "not": NOT_CAR + ["hard drive", "drive to succeed", "motivation", "food drive", "book drive", "drive the bus",
                       "golf", "drive a golf", "boat"],
     "answers": ["Start in an empty parking lot with the basics (smooth braking, steering, mirrors and turns), then quiet "
                 "streets, and only later busy roads, highways, night and rain. Keep sessions to 30 to 60 minutes, "
                 "give directions early and calmly ('turn left at the next light'), and praise what they do well. "
                 "Most US states require 40 to 60 logged practice hours before the license test, so keep a log from "
                 "the first drive."],
     "ask": ""},
    {"id": "transport.car_owner.road_signs",
     "any": ["traffic signs", "road signs", "street signs", "traffic sign", "road sign", "street sign"],
     "also": [["learn", "learning", "study", "studying", "memorize", "memorise", "remember", "test", "quiz", "permit",
               "meaning", "mean", "means", "shape", "shapes", "color", "colors", "colour", "colours", "types",
               "kinds", "different"]],
     "answers": ["Learn them by shape and color first, since those tell you the kind of sign before you can read it: a "
                 "red octagon is stop, an upside-down triangle is yield, yellow diamonds warn of hazards ahead, white "
                 "rectangles give rules like speed limits, orange means road work and green gives directions. Then "
                 "read your state's driver handbook, free on the DMV website, and take a few online practice permit "
                 "tests."],
     "ask": ""},
    {"id": "transport.car_owner.mountain_driving",
     "any": ["mountain", "mountains", "mountain road", "mountain roads", "mountain pass", "mountain passes",
             "steep hill", "steep hills", "steep road", "steep roads", "steep grade", "steep grades", "steep downhill",
             "winding road", "winding roads", "switchback", "switchbacks", "hairpin", "hairpins"],
     "also": [["drive", "driving", "drives", "drove", "road trip", "downhill", "brakes", "braking", "uphill"]],
     "not": NOT_CAR + ["mountain bike", "mountain biking", "climb", "climbing", "hike", "hiking", "ski", "skiing",
                       "snowboard", "mountain dew", "pack", "packing", "altitude sickness", "cabin", "drive me", "scenic",
                       "best", "recommend", "prettiest", "most beautiful",
                       # "We're driving to the mountains. What fun things can we do there?" plans the stay
                       "things to do", "what to do", "what can we do", "what can i do", "fun", "activities",
                       "attractions", "places to stay", "where to stay"],
     "answers": ["On long downhills, shift into a lower gear (L, 2 or the paddle shifters) so the engine holds your "
                 "speed, and brake in firm bursts instead of riding the pedal, which can overheat the brakes. Slow down "
                 "before curves rather than in them, keep right and use pullouts to let faster traffic by, and on narrow "
                 "roads the uphill driver usually has the right of way. Fill up before you climb, since gas stations "
                 "are far apart."],
     "ask": ""},
    {"id": "transport.car_owner.around_trucks",
     "any": ["around trucks", "near trucks", "next to trucks", "beside trucks", "behind trucks", "passing trucks",
             "pass trucks", "pass a truck", "passing a truck", "semi trucks", "semi truck", "18 wheeler",
             "18 wheelers", "eighteen wheeler", "eighteen wheelers", "big rig", "big rigs", "tractor trailer",
             "tractor trailers", "lorry", "lorries", "large trucks", "big trucks"],
     "also": [["drive", "driving", "safe", "safely", "safety", "pass", "passing", "around", "near", "highway",
               "freeway", "motorway", "interstate", "nervous", "scared", "afraid", "blind spot", "blind spots"]],
     "not": ["career", "job", "truck driver", "truck drivers", "trucking", "license", "cdl", "buy", "buying", "toy",
             "toys", "food truck", "food trucks"],
     "answers": ["Stay out of their blind spots: if you can't see the driver in the truck's side mirror, they can't see "
                 "you, and the biggest blind spots are beside the cab, right behind the trailer and just in front. "
                 "Pass on the left without lingering, wait until you see the whole cab in your rearview mirror before "
                 "moving back in, and never cut in front, since a loaded truck needs far more room to stop. Give them "
                 "room on right turns, which they make wide."],
     "ask": ""},
    {"id": "transport.car_owner.heavy_traffic",
     "any": ["heavy traffic", "stuck in traffic", "traffic jam", "traffic jams", "bumper to bumper", "rush hour traffic",
             "gridlock", "sitting in traffic"],
     "also": [["calm", "stress", "stressed", "stressful", "frustrating", "frustrated", "patient", "patience", "anxious",
               "anxiety", "angry", "annoyed", "relax", "relaxed", "nervous", "cope", "deal with", "handle",
               "survive", "sane"]],
     "not": ["why", "cause", "causes", "avoid", "avoiding", "route", "best time", "what time", "current"],
     "answers": ["Leave early enough that being late isn't the worry, then settle in with a podcast, audiobook or music "
                 "you like. Keep a few seconds' gap ahead so you're not braking constantly, stay in one lane, since "
                 "weaving rarely saves more than a minute or two, and take a slow breath when someone cuts in: it "
                 "isn't personal. A live map like Waze or Google Maps can also route you around the worst of it."],
     "ask": ""},
    {"id": "transport.car_owner.hitchhiking",
     "any": ["hitchhike", "hitchhiking", "hitchhiker", "hitchhikers", "hitchhiked", "hitch hike", "hitch hiking",
             "hitch a ride", "hitching a ride", "thumb a ride", "thumbing a ride"],
     "not": ["guide to the galaxy", "hitchhiker's guide", "book", "movie"],
     "answers": ["It's riskier than other ways to get around and illegal on many highways, so a bus, a rideshare or a "
                 "carpool app is usually the better bet. If you do it, go with a friend and in daylight, ask for rides "
                 "at gas stations or rest stops rather than the roadside, text someone the car's plate before you get "
                 "in, and turn down any ride that feels off."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.car_owner.speeding_ticket",
     "any": ["speeding ticket", "speeding tickets", "speeding fine", "speeding fines", "traffic ticket",
             "traffic tickets", "traffic fine", "traffic fines", "traffic citation", "traffic citations",
             "caught speeding", "pulled over for speeding", "points on my license", "points on my licence",
             "red light ticket", "red light camera ticket", "speed camera ticket", "ticket for speeding"],
     "answers": ["You'll usually have two options by the date on the ticket: pay the fine, which counts as admitting it "
                 "and often adds points to your license and raises your insurance, or contest it in traffic court. Many "
                 "states let you take a defensive driving course to dismiss a minor ticket or keep the points off, so "
                 "check the court's website before you pay. Don't ignore it: a missed deadline can mean extra fines or "
                 "a suspended license."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.car_owner.gap_insurance",
     "any": ["gap insurance", "gap coverage", "gap cover", "gap policy"],
     "answers": ["It's worth it if you owe more on the car than it's worth: a down payment under 20%, a loan of five "
                 "years or more, or a car that loses value fast. If the car is totaled or stolen, gap insurance pays "
                 "the difference between its value and your loan balance. Buy it from your car insurer, often $20 to "
                 "$60 a year, rather than the dealer, who may charge $500 or more, and drop it once you owe less than "
                 "the car is worth."],
     "ask": "",
     "weight": 0.15},
    {"id": "transport.car_owner.car_sale_scams",
     "any": ["scam", "scams", "scammed", "scammer", "scammers", "fraud", "fraudster", "fraudsters", "ripped off",
             "rip off", "rip me off", "swindled"],
     "also": [["private seller", "private sellers", "private sale", "craigslist", "facebook marketplace",
               "marketplace", "used car", "used cars", "buying a car", "buy a car", "buying a used", "buy a used",
               "second hand car", "secondhand car", "car seller", "a car from"]],
     "not": ["sell my", "selling my", "sell our", "selling our", "sell a car", "selling a car", "rental", "rent",
             "warranty call", "warranty calls", "extended warranty"],
     "answers": ["Meet in daylight somewhere public, many police stations have safe exchange spots, and check that the "
                 "name on the title matches the seller's ID. Run the VIN through a history report and the free NICB "
                 "check for theft or flood damage, have a mechanic inspect the car, and never wire money or pay a "
                 "deposit for a car you haven't seen. Pay with a cashier's check at the seller's bank and get a signed "
                 "bill of sale."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.taxi_scams",
     "any": ["scam", "scams", "scammed", "scammer", "scammers", "ripped off", "rip off", "rip me off", "overcharge",
             "overcharged", "overcharging", "cheat", "cheated", "cheating", "fake taxi", "fake taxis"],
     "also": [["taxi", "taxis", "cab", "cabs", "taxi driver", "taxi drivers", "cab driver", "cab drivers", "tuk tuk",
               "tuk tuks", "rickshaw", "rickshaws"]],
     "answers": ["Use official taxi ranks or a ride-hailing app like Uber, Bolt or Grab, which set the price upfront, and "
                 "in a street taxi insist on the meter or agree on the fare before you get in. Ask your hotel what the "
                 "trip should cost, follow the route on your phone's map, carry small bills, and turn down drivers who "
                 "approach you inside the arrivals hall."],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.car_owner.fuel_efficient_cars",
     "any": ["most fuel efficient", "fuel efficient car", "fuel efficient cars", "fuel efficient vehicle",
             "fuel efficient vehicles", "best gas mileage", "good gas mileage", "great gas mileage", "best mpg",
             "highest mpg", "most economical car", "most economical cars", "best fuel economy", "good fuel economy",
             "economical car", "economical cars", "car with good mileage", "cars with good mileage"],
     "not": NOT_CAR + ["habits", "improve", "increase", "get better", "how do i", "how can i", "how to", "tips"],
     "answers": ["Hybrids get the best mileage of any gas cars: the Toyota Prius manages about 57 mpg, and the Hyundai "
                 "Elantra Hybrid, Kia Niro, Toyota Corolla Hybrid and Camry Hybrid all get around 50. Without a hybrid, "
                 "small cars like the Honda Civic and Toyota Corolla get about 35 mpg, and if you can charge at home, "
                 "an electric car such as a Tesla Model 3 or Hyundai Ioniq 6 costs even less per mile."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.safety_features",
     "any": ["safety features", "safety feature", "safety tech", "safety technology", "driver assistance",
             "driver assist", "driver aids", "adas"],
     "also": [CAR + ["car's", "new car", "buying", "driving"]],
     "not": NOT_CAR + ["car seat", "car seats", "child", "baby", "home", "house", "pool", "phone", "crib"],
     "answers": ["The ones that prevent the most crashes are automatic emergency braking with pedestrian detection, "
                 "blind-spot monitoring and rear cross-traffic alert, plus the backup camera every new US car has. "
                 "Lane-keeping assist and adaptive cruise control make long drives easier, and headlights rated good "
                 "by the IIHS help a lot at night. To compare models, check IIHS Top Safety Pick+ awards and NHTSA's "
                 "5-star ratings."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.truck_driver_career",
     "any": ["truck driver", "truck drivers", "truck driving", "trucker", "truckers", "trucking", "cdl",
             "commercial driver's license", "commercial drivers license", "commercial license"],
     "also": [["career", "job", "jobs", "become", "becoming", "start", "get into", "need", "requirements", "train",
               "training", "school", "license", "how do i", "how to"]],
     "not": ["toy", "toys", "movie", "song"],
     "answers": ["You'll need a commercial driver's license (CDL): in the US that means being 21 to drive across state "
                 "lines (18 within your state), passing a DOT medical exam and a written test for your learner's "
                 "permit, then finishing entry-level driver training, often a 3 to 7 week course, before the CDL "
                 "skills test. Courses cost about $3,000 to $10,000, but many trucking companies pay for yours if you "
                 "drive for them for a year."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.clean_interior",
     "any": ["clean the inside of my car", "clean the inside of the car", "clean inside my car", "clean my car's interior",
             "clean the car's interior", "clean my car interior", "clean the interior of my car", "clean car interior",
             "cleaning the inside of my car", "cleaning my car's interior", "cleaning the car interior",
             "clean my car seats", "clean the car seats", "clean cloth car seats", "clean leather car seats",
             "clean car upholstery", "clean the upholstery", "clean out my car", "cleaning out my car",
             "detail the inside", "detailing the inside", "clean my car's seats"],
     "not": NOT_CAR + ["car seat cover", "booster"],
     "answers": ["Work from the top down: clear out the trash, shake out the mats, and vacuum the seats, carpets and "
                 "crevices with a brush attachment. Wipe the dashboard, wheel and door panels with a damp microfiber "
                 "cloth and a little interior cleaner, spot-clean fabric seats with upholstery cleaner (leather needs "
                 "leather cleaner and conditioner), and finish the inside of the windows with glass cleaner."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.windshield_crack",
     "any": ["windshield", "windshields", "windscreen", "windscreens"],
     "also": [["crack", "cracks", "cracked", "chip", "chips", "chipped", "rock chip", "ding", "repair", "repaired",
               "replace", "replaced", "replacement", "fix", "fixed"]],
     "not": ["wiper", "wipers", "washer fluid", "fluid", "fog", "fogging", "foggy", "defrost", "ice", "frost", "scraper"],
     "answers": ["Usually, if it's small: a chip smaller than a quarter or a crack shorter than about 6 inches (15 cm) "
                 "can be filled with resin for about $50 to $150, and many insurers pay for repairs with no deductible. "
                 "Get it done soon, since bumps and temperature swings make cracks spread, and plan on a new windshield "
                 "if the crack is long, reaches the edge or sits in the driver's line of sight."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.when_to_buy_gas",
     "any": ["buy gas", "buying gas", "get gas", "getting gas", "fill up", "filling up", "pump gas", "pumping gas",
             "buy fuel", "buying fuel", "fill my tank", "fill the tank", "gas prices", "fuel prices", "gas is cheapest",
             "gas cheapest"],
     "also": [["morning", "mornings", "evening", "night", "time of day", "day of the week", "cheapest day", "best day",
               "best time", "cheapest time", "weekend", "weekends", "monday", "tuesday", "wednesday"]],
     "not": ["electric", "ev", "charging", "propane", "grill"],
     "answers": ["Time of day barely matters: gas sits in underground tanks that stay at nearly the same temperature, so "
                 "the cool-morning-fuel trick saves almost nothing. The day matters more, since US prices tend to be "
                 "lowest early in the week, on Monday or Tuesday, and rise before weekends and holidays, and an app "
                 "like GasBuddy shows the cheapest stations near you."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.car_owner.helicopter_tour_safety",
     "any": ["helicopter tour", "helicopter tours", "helicopter ride", "helicopter rides", "helicopter flight",
             "helicopter flights", "scenic flight", "scenic flights", "air tour", "air tours"],
     "also": [["safe", "safety", "dangerous", "risky", "risk", "scared", "nervous", "afraid", "accident",
               "accidents", "crash", "crashes"]],
     "answers": ["Generally yes, though tour helicopters crash more often than airliners, so the operator you pick "
                 "matters. Choose an established company with strong reviews and, in the US, one that flies under the "
                 "stricter FAA Part 135 rules, listen to the safety briefing, and don't push to fly in bad weather: "
                 "good operators cancel when low cloud or strong wind rolls in, which is when most accidents happen."],
     "ask": "",
     "weight": 0.1},
]
