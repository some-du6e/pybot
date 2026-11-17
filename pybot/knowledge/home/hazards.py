"""Hazards around the house and what to do about them: water (bath time with small children,
water heater temperature, pools and hot tubs, hidden leaks, leak sensors), electrical (warning
signs, extension cords and power strips), fire (escape plans, candles), poisoning (carbon monoxide
symptoms, medicine storage), old-house materials (radon, lead paint, asbestos), furniture
tip-overs, ladders, first aid kits and power outages. Alarms, childproofing, gas smells and the
safety checklist are in safety.py, flooded basements in rooms.py, dryer vents in appliances.py,
space heaters in climate.py and mold in odors.py (all #141); these rows go deeper."""

KIDS = ["toddler*", "baby", "babies", "infant*", "kid", "kids", "child", "children", "little one*", "preschooler*",
        "grandkid*", "grandchild*"]
SAFETY = ["safe", "safety", "safer", "childproof*", "child proof*", "baby proof*", "babyproof*", "danger*",
          "hazard*", "drown*", "accident*", "scald*", "slip*"]
FURNITURE = ["furniture", "dresser*", "bookcase*", "bookshelf", "bookshelves", "shelf", "shelves", "tv", "tvs",
             "television*", "cabinet*", "wardrobe*", "chest of drawers", "drawers", "armoire*", "tv stand*"]

ENTRIES = [
    {"id": "home.hazard.bath_small_child",
     "any": ["bath", "baths", "bathtub*", "tub", "bathroom", "bath time", "bathtime", "toilet", "toilets"],
     "also": [KIDS, SAFETY],
     "not": ["potty", "toilet train*", "potty train*", "bath toy*", "bubble bath", "bath bomb*", "remodel*", "renovat*",
             "public", "school", "restaurant", "airplane", "plane", "travel*"],
     "answers": ["Never leave a young child in the bath, even for a second: drowning can happen silently in an inch or "
                 "two of water. Gather towels and soap first, drain the tub right after, and set the water heater to "
                 "49 C (120 F), testing the water with your elbow. Add a non-slip mat, a soft spout cover and a toilet "
                 "lid lock, and keep razors, medicines and cleaners locked up high."]},

    {"id": "home.hazard.water_heater_temperature",
     "any": ["water heater*", "hot water heater*", "boiler", "hot water tank*", "hot water cylinder*", "water tank*"],
     "also": [["temperature", "temp", "degrees", "set it", "set to", "set at", "setting", "how hot", "too hot",
               "thermostat", "scald*"]],
     "not": ["pool", "fish tank", "aquarium", "tea", "coffee", "bottle", "shower take", "noise*", "pop*", "leak*",
             "flush*", "tankless", "replace*", "no hot water", "run out", "runs out", "baby formula"],
     "answers": ["Set it to about 49 C (120 F): hot enough for showers and dishes, cool enough to cut the risk of "
                 "scalds, and it saves 4 to 22% on water heating compared with 60 C (140 F). Go back up to around 60 "
                 "C only if someone in the home has a weakened immune system, since higher heat limits Legionella "
                 "bacteria, and then fit anti-scald valves at the taps."]},

    {"id": "home.hazard.pool",
     "any": ["pool", "pools", "swimming pool*", "hot tub*", "spa pool*", "backyard pond*", "garden pond*"],
     "also": [["safe", "safety", "safer", "fence*", "fencing", "drown*", "alarm*", "safety cover*", "measures",
               "precaution*", "supervis*", "childproof*", "baby proof*", "gate*"]],
     "not": ["pool table", "car pool*", "carpool*", "gene pool", "after eating", "eat", "chlorine", "swim lesson*",
             "learn to swim", "public pool*", "hotel pool*", "community pool*", "ocean", "beach", "lake", "game*",
             "workout*", "exercise*", "laps", "clean*", "ph", "swim with", "swimming with", "cold", "flu", "sick",
             "infection", "ear", "ears", "pregnan*", "period", "contact lens*", "surgery", "sunburn", "rash",
             "swim safely", "when swimming", "while swimming", "go swimming", "going swimming", "swimming laps",
             "swim laps", "learning to swim", "swimming lessons", "swim class*", "swim team", "swimmer*", "diving",
             "dive", "after a game", "after playing", "recovery", "sore", "muscle*", "athlete*", "training"],
     "answers": ["Put a fence at least 1.2 meters (4 feet) high on all four sides, separating the pool from the house, "
                 "with a self-closing, self-latching gate; that one step prevents most child drownings. Add a door or "
                 "pool alarm and a rigid safety cover, take toys out of the water when you're done, and name one "
                 "adult as the 'water watcher' whenever kids swim. Swim lessons and CPR training round it out."]},

    {"id": "home.hazard.hidden_leak",
     "any": ["leak", "leaks", "leaking", "leaky", "water leak*"],
     "also": [["hidden", "detect*", "find", "know if", "tell if", "check for", "signs", "locate", "somewhere",
               "can not find", "behind the wall", "inside the wall", "in the wall", "under the floor", "water bill",
               "meter", "where it is coming from", "where is it coming from"]],
     "not": ["car", "car's", "tire*", "oil", "gas", "air leak*", "battery", "breast*", "bladder", "boat", "tent", "faucet",
             "tap", "roof", "tooth", "data", "memory", "news", "radiator", "ac", "air conditioner*", "fridge",
             "dishwasher", "washing machine", "detector*", "sensor*", "alarm*", "shut off valve*", "pool",
             "air mattress", "inflatable", "tube", "kayak", "raft"],
     "answers": ["Turn off every tap and water appliance, note the water meter reading, and check it again after an "
                 "hour or two: if it moved, there's a leak somewhere. Other signs are a jump in the water bill, stains "
                 "or bubbling paint on walls and ceilings, warped or soft floors, a musty smell and the sound of "
                 "running water. Put a few drops of food coloring in the toilet tank too; color in the bowl after 15 "
                 "minutes means a leaky flapper."]},

    {"id": "home.hazard.drowning_facts",
     "any": ["drown", "drowning", "drowned", "drowns"],
     "also": [["how much water", "how little water", "inch", "inches", "shallow", "bucket*", "how deep", "how fast",
               "how quickly", "how long does it take", "silent*", "quiet*", "seconds", "minute*", "signs",
               "look like", "happen"]],
     "not": ["swim lesson*", "beach", "ocean", "lake", "river", "rip current*", "boat*", "dog*", "cat*", "plant*",
             "overwater*", "sorrows", "drowning in", "work", "paperwork", "debt", "email*", "fish"],
     "answers": ["A small child can drown in as little as 2.5 cm (1 inch) of water, within a minute and usually "
                 "silently, with no splashing or shouting. That makes bathtubs, buckets, toilets, paddling pools, "
                 "coolers of melted ice and even pet water bowls risks for toddlers: empty containers right after "
                 "use, keep bathroom doors shut and toilet lids latched, and stay within arm's reach at bath time."]},

    {"id": "home.hazard.leak_sensor",
     "any": ["leak detector*", "water sensor*", "water leak sensor*", "leak sensor*", "flood sensor*", "water alarm*",
             "leak alarm*", "smart water valve*", "water shut off valve*", "automatic shut off valve*",
             "automatic water shut off", "flo by moen", "moen flo", "phyn"],
     "weight": 0.1,
     "answers": ["For $15 to $30 each, yes: put battery leak sensors on the floor by the water heater, washing "
                 "machine, dishwasher and fridge and under sinks, and they'll beep or alert your phone at the first "
                 "drop. Water damage is one of the most common and expensive home insurance claims, and some insurers "
                 "give a discount for sensors. A smart shut-off valve on the main line (Moen Flo, Phyn) costs a few "
                 "hundred dollars and can turn the water off for you."]},

    {"id": "home.hazard.electrical",
     "any": ["electrical hazard*", "electrical safety", "electric safety", "electrical problem*",
             "electrical danger*", "electrical fire*", "electrical issue*", "wiring", "outlets", "outlet",
             "electrical", "electrics"],
     "also": [["check", "inspect*", "safe", "safety", "hazard*", "danger*", "signs", "warning", "fire*", "problem*",
               "issue*", "risk*", "warm", "hot", "spark*", "burning smell", "scorch*", "buzz*", "flicker*"]],
     "not": ["car", "car's", "vehicle", "electric car*", "ev", "circuit breaker*", "tripping", "trips", "dead outlet",
             "not working", "stopped working", "kid*", "baby", "toddler*", "child*", "engineer*", "career", "course",
             "electrician job", "store", "shop", "media outlet*", "news outlet*", "creative outlet*", "outlet mall*",
             "outlet store*", "travel adapter*", "abroad"],
     "answers": ["Look for warm or discolored outlets and switch plates, scorch marks, buzzing or crackling, lights "
                 "that flicker or dim when appliances start, frayed or cracked cords, and breakers that trip often; "
                 "any of those needs an electrician. Don't run cords under rugs or plug power strips into each other, "
                 "keep GFCI outlets near water and press their test button monthly, and use bulbs no stronger than "
                 "each fixture's rated wattage."]},

    {"id": "home.hazard.extension_cords",
     "any": ["extension cord*", "extension lead*", "power strip*", "power bar*", "surge protector*", "multi plug*",
             "daisy chain*", "multiple plugs"],
     "also": [["safe", "safety", "all the time", "permanent*", "long term", "daisy chain*", "overload*", "fire*",
               "danger*", "hazard*", "how many", "space heater*", "ok to", "okay to", "bad"]],
     "answers": ["Not as a permanent fix: extension cords are meant for temporary use, and running them for months, "
                 "under rugs or through doorways is a common cause of house fires. Use a cord rated for the load "
                 "(check the wattage on its label), never plug one power strip into another, and plug space heaters "
                 "and other big appliances straight into a wall outlet. If you need cords everywhere, have an "
                 "electrician add outlets."]},

    {"id": "home.hazard.co_poisoning",
     "any": ["carbon monoxide poisoning", "co poisoning", "carbon monoxide"],
     "also": [["symptom*", "signs", "sign", "poison*", "feel", "feeling", "headache*", "dizzy", "nausea",
               "how do i know", "how would i know", "exposure", "exposed", "sick"]],
     "not": ["car exhaust", "detector*", "alarm*", "where", "install*"],
     "answers": ["Carbon monoxide poisoning feels like flu without a fever: a dull headache, dizziness, nausea, "
                 "weakness, sleepiness and confusion, often in several people or pets at once and easing when you "
                 "leave the house. If you suspect it, get everyone out into fresh air right away and call 911 or "
                 "your emergency number, and don't go back in until the fire service says it's clear. A CO alarm on "
                 "every floor warns you first."]},

    {"id": "home.hazard.co_alarm_sounding",
     "any": ["goes off", "went off", "going off", "is going off", "sounding", "sounded", "beeping", "keeps beeping",
             "triggered", "four beeps", "4 beeps"],
     "also": [["carbon monoxide", "co alarm*", "co detector*", "co2 alarm*", "co2 detector*"]],
     "not": ["where", "install*", "how many", "placement", "chirp*", "low battery", "battery", "batteries", "car",
             "car's"],
     "weight": 0.05,
     "answers": ["Treat it as real: get everyone, pets included, outside into fresh air right away and call 911 or the "
                 "fire department from there, without stopping to open windows or hunt for the source. Stay out until "
                 "responders say it's safe, even if nobody feels sick, since carbon monoxide has no smell, and have "
                 "the furnace, water heater and other fuel-burning appliances checked before you use them again."]},

    {"id": "home.hazard.falls",
     "any": ["falls", "fall", "falling", "slip", "slips", "slipping", "tripping", "trip hazard*"],
     "also": [["prevent*", "avoid*", "stop", "reduce", "safer", "safe", "hazard*", "risk*"],
              ["home", "house", "stairs", "staircase", "bathroom", "shower", "tub", "rugs", "floors", "apartment"]],
     "not": ["trip to", "road trip", "travel*", "vacation", "asleep", "fall in love", "autumn", "fall season",
             "this fall", "in the fall", "leaves", "fall break", "hair", "fall out", "falling out", "furniture", "tv",
             "dresser*", "bookcase*", "window*", "baby", "toddler*", "elderly", "senior*", "grandparent*", "parent*",
             "grandma", "grandpa", "mom", "dad", "ladder*", "roof", "skiing", "bike", "skat*", "climbing", "sports",
             "dog*", "cat*", "apart", "behind", "rain", "snow", "prices", "stock*"],
     "answers": ["Most home falls happen on stairs, in the bathroom and over clutter, so keep floors and stairs clear, "
                 "anchor rugs with non-slip pads or remove them, and fit handrails on both sides of the stairs. Add "
                 "grab bars and a non-slip mat in the tub and shower, bright lighting on stairs and night lights "
                 "from the bedroom to the bathroom, and wipe up spills right away."]},

    {"id": "home.hazard.common_accidents",
     "any": ["common accidents", "accidents at home", "home accidents", "household accidents", "accidents happen",
             "common injuries", "injuries at home", "home injuries", "household injuries", "most common accident*",
             "most common injur*", "biggest dangers", "dangers at home", "most dangerous room*", "dangerous rooms"],
     "not": ["water", "pet*", "dog*", "cat*", "car", "car's", "work", "workplace", "office", "school", "sports",
             "gym", "running", "kitchen knife", "road"],
     "answers": ["Falls are the most common home injury, mostly on stairs, in bathrooms and from ladders, followed by "
                 "poisoning from medicines and cleaners, burns and scalds in the kitchen, cuts, choking in small "
                 "children, drowning in tubs and pools, and fires. Most are preventable with handrails and grab bars, "
                 "locked-up medicines and chemicals, working smoke alarms, and close watch on small kids near water "
                 "and stoves."]},

    {"id": "home.hazard.fire_escape_plan",
     "any": ["fire escape plan*", "fire escape", "escape plan*", "fire plan*", "fire drill*", "escape route*",
             "get out in a fire", "fire evacuation", "house fire plan*", "if there is a fire"],
     "not": ["school", "office", "work", "game", "escape room*", "extinguisher*"],
     "weight": 0.1,
     "answers": ["Draw a floor plan and mark two ways out of every room, usually the door and a window, and pick a "
                 "meeting spot out front, like a mailbox or a neighbor's tree. Practice twice a year, once at night, "
                 "so everyone knows to crawl low under smoke, feel doors before opening them, and never go back "
                 "inside. Upstairs bedrooms need an escape ladder, and kids should know how to call 911 once they're "
                 "outside."]},

    {"id": "home.hazard.radon",
     "any": ["radon"],
     "also": [["test*", "home", "house", "basement", "level*", "mitigat*", "kit*", "check", "worried", "safe",
               "detector*", "dangerous"]],
     "answers": ["Radon is an invisible, odorless gas from the ground and the second leading cause of lung cancer, so "
                 "it's worth testing. Buy a short-term kit ($15 to $30 at hardware stores or from your state radon "
                 "program), leave it on the lowest lived-in floor for 2 to 7 days with windows shut, and mail it to "
                 "the lab. At 4 pCi/L (148 Bq/m3) or higher, a mitigation system, usually $800 to $1,500 installed, "
                 "brings it down."]},

    {"id": "home.hazard.lead_paint",
     "any": ["lead paint", "lead based paint", "lead based", "lead dust", "lead poisoning", "lead pipe*",
             "lead in the paint", "lead in my paint", "lead in the water", "lead in my water", "lead test*",
             "test for lead", "lead safe"],
     "answers": ["Homes built before 1978 often have lead paint, but it's mainly a danger when it peels, chips or gets "
                 "sanded into dust, especially for children under 6 and pregnant women. Test with an EPA-recognized "
                 "kit or a certified inspector, keep painted surfaces intact, and wet-wipe sills and floors; never "
                 "dry-sand or scrape it yourself. For repairs or renovation, hire an EPA RRP-certified contractor."]},

    {"id": "home.hazard.asbestos",
     "any": ["asbestos"],
     "answers": ["Homes built before the 1980s may have asbestos in popcorn ceilings, vinyl floor tiles, pipe and "
                 "boiler insulation, roof shingles and some textured paints. It's only dangerous when disturbed and "
                 "the fibers get into the air, so leave intact material alone and have a sample tested by an "
                 "accredited lab before any sanding, drilling or demolition. Removal is a job for a licensed "
                 "abatement contractor."]},

    {"id": "home.hazard.furniture_tip_over",
     "any": ["tip over", "tipping over", "tips over", "topple*", "fall over", "falling over", "fall on", "falls on",
             "anchor*", "anti tip", "wall strap*", "furniture strap*", "secure furniture", "secure the furniture",
             "secure a dresser", "secure the dresser", "secure the tv", "secure my tv", "bolt"],
     "also": [FURNITURE],
     "not": ["boat", "canoe", "kayak", "news anchor*", "anchor text", "vase*", "plant*", "christmas tree*",
             "ladder*", "bike", "bicycle", "toddler walking", "learning to walk"],
     "answers": ["Anchor every dresser, bookcase and TV to a wall stud with anti-tip straps or L-brackets; most new "
                 "furniture includes them, and kits cost a few dollars. Put heavy things in bottom drawers and on "
                 "low shelves, don't set a TV on top of a dresser, keep toys and remotes off high surfaces that tempt "
                 "climbing, and use drawer stops so kids can't pull several drawers out at once."]},

    {"id": "home.hazard.medicine_storage",
     "any": ["store medicine*", "store medication*", "storing medicine*", "storing medication*",
             "medicine cabinet*", "medication storage", "medicine storage", "keep medicine*", "keep medication*",
             "medicines", "medications", "pills", "prescriptions"],
     "also": [["store", "storing", "storage", "keep", "safe", "safely", "away from", "out of reach", "lock*",
               "where"]],
     "not": ["car", "car's", "remember", "forget", "travel*", "trip", "vacation", "plane", "luggage", "abroad", "side effect*",
             "interact*", "dose", "doses", "dog*", "cat*", "pet*", "organize*", "decorat*", "sleeping pill*",
             "fridge", "refrigerat*", "insulin", "dispose", "disposal", "get rid"],
     "answers": ["Keep medicines up high and out of sight, ideally in a locked box or cabinet, in their original "
                 "child-resistant containers, and put them away right after each dose. A cool, dry spot like a "
                 "bedroom closet shelf is better than a steamy bathroom. Clear out expired or unused pills through a "
                 "pharmacy take-back program, and save the Poison Control number, 1-800-222-1222 in the US."]},

    {"id": "home.hazard.first_aid_kit",
     "any": ["first aid kit*", "first aid box*", "first aid supplies", "medical kit*"],
     "not": ["car", "car's", "hiking", "hike", "camping", "backpack*", "trip", "travel*", "dog", "cat", "pet*", "boat"],
     "weight": 0.05,
     "answers": ["A good home kit has adhesive bandages in several sizes, sterile gauze pads and medical tape, an "
                 "elastic bandage, antiseptic wipes, antibiotic ointment, tweezers, small scissors, disposable "
                 "gloves, an instant cold pack and a thermometer, plus pain relievers, an antihistamine and "
                 "hydrocortisone cream. Keep it where everyone can find it, tape emergency numbers inside the lid, "
                 "and check expiry dates twice a year."]},

    {"id": "home.hazard.candles",
     "any": ["candle", "candles"],
     "also": [["safe", "safety", "unattended", "leave", "leaving", "fire*", "burning", "overnight", "asleep",
               "sleep*", "danger*", "hazard*"]],
     "not": ["make candle*", "making candle*", "candle making", "gift*", "birthday", "smell", "scent*", "wax melt*",
             "toxic", "health", "breathe", "breathing", "lung*", "chemical*", "paraffin", "soy", "best candle*",
             "light a candle", "church", "vigil", "prayer", "car", "car's", "melt*", "heat"],
     "answers": ["Never leave a candle burning in an empty room or while you sleep; candles start thousands of home "
                 "fires a year, many in bedrooms. Keep them at least 30 cm (12 inches) from anything that can burn, "
                 "on a sturdy heat-proof holder out of reach of kids and pets, trim the wick to about 6 mm (1/4 inch) "
                 "and stop when 5 cm (2 inches) of wax is left. Flameless LED candles give the glow with no risk."]},

    {"id": "home.hazard.ladder",
     "any": ["ladder", "ladders", "step ladder*", "stepladder*", "extension ladder*"],
     "also": [["safe", "safety", "safely", "safest", "fall*", "use", "using", "climb*", "angle", "set up", "position",
               "accident*"]],
     "not": ["career ladder", "corporate ladder", "property ladder", "housing ladder", "ladder ball",
             "chutes and ladders", "snakes and ladders", "ladder workout*", "agility ladder*", "speed ladder*",
             "ladder drill*", "rope ladder", "bunk bed", "escape ladder*", "pool ladder"],
     "answers": ["Set it on firm, level ground, and for an extension ladder use the 4-to-1 rule: the base 1 foot out "
                 "from the wall for every 4 feet of height, with the top reaching 1 meter (3 feet) past a roof edge. "
                 "Face the ladder, keep three points of contact and your belt buckle between the rails, and don't "
                 "stand on the top two steps of a stepladder. Have someone steady it, and keep metal ladders away "
                 "from power lines."]},

    {"id": "home.hazard.power_outage",
     "any": ["power outage*", "power cut*", "blackout", "blackouts", "power goes out", "power went out",
             "power is out", "lose power", "lost power", "losing power", "without power", "electricity goes out",
             "electricity went out", "electricity is out"],
     "also": [["prepare", "prep", "ready", "do", "safe", "safety", "food", "fridge", "freezer", "tips", "what should",
               "how long", "generator*", "keep", "supplies", "need"]],
     "not": ["types of generator*", "kinds of generator*", "which generator", "what generator", "generator should i",
             "blackout curtain*", "blackout blind*", "blackout shade*", "car", "car's", "laptop", "phone battery",
             "computer"],
     "answers": ["Keep flashlights, spare batteries, a charged power bank and a few days of water and shelf-stable "
                 "food on hand. When the power goes out, keep the fridge and freezer shut: food stays cold about 4 "
                 "hours in the fridge and 48 in a full freezer, and anything that sits above 4 C (40 F) for more than "
                 "2 hours should go. Unplug electronics against surges, and never run a generator or grill indoors "
                 "or in the garage."]},
]
