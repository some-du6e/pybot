"""Home safety: smoke and carbon monoxide alarms, emergency kits, childproofing, fire extinguishers, grease
fires, fire prevention, safety for older parents, mixing cleaners, a gas smell and an empty house while
away. Urgent ones (gas, grease fire) say what to do first."""

ENTRIES = [
    {"id": "home.safety.smoke_alarm",
     "any": ["smoke detector*", "smoke alarm*", "fire alarm*"],
     "also": [["batter*", "replace", "replacing", "change", "changing", "test", "testing", "how often", "beep*",
               "chirp*", "where", "how many", "install*", "put", "go off", "goes off", "going off", "check",
               "expire*", "old", "last", "placement", "every room"]],
     "not": ["cooking", "burnt toast", "shower", "steam", "school", "office", "work", "false alarm"],
     "answers": ["Test smoke alarms once a month with the test button and change the batteries once a year, or right "
                 "away if one starts chirping. Replace the whole alarm every 10 years; the date is on the back. You "
                 "need one inside each bedroom, one outside each sleeping area and one on every floor, basement "
                 "included."]},
    {"id": "home.safety.smoke_alarm_cooking",
     "any": ["smoke detector*", "smoke alarm*", "fire alarm*"],
     "also": [["cooking", "cook", "toast", "burnt toast", "shower", "steam", "false alarm*", "keeps going off",
               "goes off when", "for no reason", "randomly"]],
     "not": ["school", "office", "work"],
     "answers": ["Alarms near the kitchen or bathroom often go off from cooking smoke or shower steam: move one that's "
                 "within about 3 meters (10 feet) of the stove, switch it to a photoelectric alarm, which is less "
                 "fooled by cooking, and run the range hood when you cook. If it goes off for no reason or chirps, "
                 "replace the battery and vacuum the vents, and replace any alarm over 10 years old."]},
    {"id": "home.safety.co_alarm",
     "any": ["carbon monoxide", "co detector*", "co alarm*", "co2 detector*", "co2 alarm*", "co sensor*"],
     "also": [["detector*", "alarm*", "sensor*", "monitor*", "where", "how many", "install*", "put", "place",
               "placement", "need"]],
     "not": ["car", "garage door", "symptoms", "poisoning symptoms"],
     "answers": ["Put a carbon monoxide alarm on every level of the home, including the basement, and one outside each "
                 "sleeping area so you'll hear it from the bedrooms. Keep them about 4.5 meters (15 feet) from the "
                 "furnace, water heater and stove to avoid false alarms, test them monthly and replace them every 5 "
                 "to 7 years. If one sounds, get everyone outside and call 911."]},
    {"id": "home.safety.emergency_kit",
     "any": ["emergency kit*", "emergency supplies", "emergency supply", "survival kit*", "disaster kit*",
             "disaster supplies", "go bag*", "grab bag*", "bug out bag*", "emergency bag*", "preparedness kit*",
             "emergency box", "power outage kit", "storm kit", "hurricane kit", "earthquake kit", "72 hour kit*",
             "prepare for a power outage", "prepare for an emergency", "prepare for a storm",
             "prepare for a hurricane", "power outage supplies", "emergency preparedness kit"],
     "also": [["keep", "pack", "put", "include", "need", "should", "what", "contents", "items", "supplies",
               "essentials", "list", "build", "make", "assemble", "prepare", "ready", "home", "house"]],
     "not": ["car", "road trip", "hiking", "first aid kit", "camping", "backpacking", "office", "school", "baby"],
     "answers": ["Plan for at least three days: about 4 liters (1 gallon) of water per person per day, nonperishable "
                 "food and a manual can opener, a flashlight, a battery or crank radio, spare batteries and a charged "
                 "power bank, a first-aid kit with a week of medicines, copies of key documents and some cash. Add "
                 "pet food, baby supplies, a whistle and warm blankets if you need them."]},
    {"id": "home.safety.childproof",
     "any": ["baby proof*", "babyproof*", "child proof*", "childproof*", "toddler proof*", "kid proof*",
             "safe for my toddler", "safe for a toddler", "safe for toddlers", "safe for a baby", "safe for my baby",
             "safe for babies", "safe for my kids", "safe for kids", "safe for children", "safe for small children",
             "safer for my toddler", "safer for a toddler", "safer for toddlers", "safer for my baby", "safer for a baby",
             "safer for babies", "safer for my kids", "safer for kids", "safer for children", "safer for my children",
             "baby safety", "toddler safety", "crawling", "started crawling", "starting to crawl", "starts to crawl",
             "started walking", "into everything"],
     "also": [["house", "home", "apartment", "flat", "room", "rooms", "kitchen", "stairs", "living room",
               "nursery", "outlets", "cabinets", "furniture", "proof", "proofing", "safe", "safety", "hazards",
               "baby proof*", "babyproof*", "childproof*", "child proof*", "toddler proof*", "kid proof*"]],
     "not": ["car seat*", "car", "pool", "beach", "sunscreen", "food", "toys", "phone", "internet", "online",
             "tablet", "app", "apps", "youtube", "lock screen", "dog", "cat", "pet", "puppy", "kitten", "plants",
             "garden", "yard"],
     "answers": ["Get down to crawling height and look for hazards. Anchor dressers, bookcases and TVs to the wall, add "
                 "outlet covers and safety gates at the top and bottom of the stairs, and put latches on cabinets "
                 "with cleaners, medicines and knives. Tie up blind cords, cover sharp table corners, set the water "
                 "heater to 120 F (49 C), and keep coins, button batteries and magnets out of reach."]},
    {"id": "home.safety.fire_extinguisher",
     "any": ["fire extinguisher*", "extinguisher*"],
     "not": ["car", "boat", "kitchen fire", "grease fire", "pan fire", "oil fire"],
     "answers": ["Remember PASS: Pull the pin, Aim the nozzle at the base of the fire, Squeeze the handle and Sweep from "
                 "side to side. Stand about 2 meters (6 to 8 feet) back with an exit behind you, and only fight a "
                 "small fire that isn't spreading; otherwise get out and call 911. A multipurpose ABC extinguisher in "
                 "the kitchen, near an exit, covers most home fires."]},
    {"id": "home.safety.grease_fire",
     "any": ["grease fire*", "oil fire*", "pan fire*", "pan on fire", "pan caught fire", "pan catches fire",
             "pan catches on fire", "kitchen fire*", "stove fire*", "oil caught fire", "oil catches fire",
             "oil catches on fire", "fire on the stove", "fire in the kitchen", "pan caught on fire",
             "oil caught on fire", "stove caught fire", "stove caught on fire"],
     "not": ["restaurant", "insurance", "pizza", "bbq", "grill"],
     "answers": ["Turn off the burner and slide a lid or a baking sheet over the pan to smother it, then leave it covered "
                 "until it cools. Never pour water on burning oil, which makes it flare into a fireball, and never try "
                 "to carry the pan outside. A lot of baking soda or a Class K or ABC extinguisher works on a small "
                 "fire; if it spreads, get out and call 911."]},
    {"id": "home.safety.fire_prevention",
     "any": ["prevent fire*", "preventing fire*", "prevent a fire", "prevent house fire*", "fire safety",
             "fire safe", "fire hazard*", "fire risk*", "house fire*", "home fire*", "fires at home",
             "fires in the home", "fire prevention", "fire proof my", "fireproof my", "fire escape plan"],
     "also": [["home", "house", "apartment", "flat", "kitchen", "family", "kids", "tips", "prevent", "preventing",
               "avoid", "safe", "safer", "hazard*", "risk*", "how", "what"]],
     "not": ["forest", "wildfire*", "camp*", "fire pit*", "firepit*", "bonfire*", "fireworks", "school", "office",
             "work", "insurance", "safe box", "fire safe box", "document*", "grease", "pan", "pans"],
     "answers": ["Most home fires start in the kitchen, so stay with anything on the stove and keep towels and paper "
                 "away from burners. Have smoke alarms on every floor and in bedrooms, keep a fire extinguisher in "
                 "the kitchen, don't overload outlets or run cords under rugs, and keep space heaters and candles 1 "
                 "meter (3 feet) from anything that can burn. Clean the dryer lint screen every load, and plan two "
                 "ways out of each room."]},
    # The one thing to have or do leads with smoke alarms; the prevention list above buried it mid-paragraph.
    {"id": "home.safety.fire_most_important",
     "any": ["most important", "most important thing", "most important item", "single most important",
             "number one thing", "the one thing", "first thing", "must have", "must haves", "top priority",
             "need most", "most essential", "most crucial", "best thing to have", "most important tip",
             "most important rule"],
     "also": [["fire safety", "fire safe", "house fire*", "home fire*", "fires at home", "fire at home",
               "fire in my home", "fire in the house", "fire prevention", "fire hazard*", "fire protection",
               "a fire", "fires"]],
     "not": ["cause", "causes", "caused", "start", "starts", "started", "leading", "forest", "wildfire*", "camp*",
             "fire pit*", "firepit*", "bonfire*", "fireworks", "school", "office", "work", "insurance", "document*",
             "fireplace*", "escape", "evacuat*", "grab", "save first", "take with"],
     "weight": 0.05,
     "answers": ["A working smoke alarm is the most important thing to have: put one on every floor, inside each "
                 "bedroom and outside sleeping areas, test them monthly and replace them every 10 years. Next, keep "
                 "a fire extinguisher in the kitchen and plan two ways out of every room."]},
    {"id": "home.safety.fire_what_to_grab",
     "any": ["grab", "take with me", "take with you", "bring with me", "save first", "what to take", "what should i take",
             "what do i take", "go bag", "grab and go"],
     "also": [["fire", "house fire*", "home fire*", "a fire", "fire breaks out", "burning"]],
     "not": ["forest", "wildfire*", "evacuation zone", "hurricane*", "flood*", "camp*", "fire pit*", "bonfire*",
             "fireworks", "work", "office", "school", "fired", "fire someone", "fire an employee"],
     "answers": ["Just the people and pets: get out fast, close doors behind you to slow the fire, and call 911 from "
                 "outside. Never go back in for belongings. If you want to save documents, keep them in a fireproof box "
                 "or a go-bag by the door with copies of IDs, medicines, chargers and some cash."]},
    {"id": "home.safety.older_parents",
     "any": ["elderly", "aging parent*", "ageing parent*", "older parent*", "senior*", "grandparent*", "grandma",
             "grandpa", "aging in place", "ageing in place", "older adult*", "elderly parent*", "my parents",
             "my mom", "my mum", "my dad", "my mother", "my father", "older people", "older person", "my nan",
             "my grandmother", "my grandfather", "elderly relative*"],
     "also": [["safe", "safer", "safety", "falls", "falling", "fall down", "fall risk*", "fall prevention",
               "prevent a fall", "fall proof", "accessible", "accessibility", "proof", "tripping", "slipping",
               "slippery", "grab bar*", "hazards"],
              ["home", "house", "apartment", "flat", "bathroom", "stairs", "bedroom", "shower", "kitchen", "place",
               "condo"]],
     "not": ["car", "driving", "scam*", "phone", "internet", "online", "medication*", "travel", "trip to", "vacation",
             "dog", "cat", "pet"],
     "answers": ["Most injuries in older adults come from falls, so start there: grab bars by the toilet and in the "
                 "shower, a non-slip mat in the tub, bright lights with night-lights along the way to the bathroom, "
                 "and sturdy handrails on both sides of the stairs. Remove loose rugs and cords, keep everyday things "
                 "between waist and shoulder height, and consider a shower chair and a medical alert button."]},
    {"id": "home.safety.mixing_cleaners",
     "any": ["mix bleach", "mixing bleach", "bleach and vinegar", "bleach and ammonia", "vinegar and bleach",
             "ammonia and bleach", "bleach with", "bleach together", "mix cleaning products", "mixing cleaning products",
             "mix cleaners", "mixing cleaners", "cleaning products together", "combine cleaning products",
             "mix cleaning chemicals", "mixing cleaning chemicals", "chemicals together", "bleach and alcohol",
             "bleach and rubbing alcohol", "bleach and windex", "windex and bleach", "bleach and lysol",
             "mix chemicals", "mixing chemicals"],
     "not": ["hair", "laundry", "teeth", "pool", "experiment", "science", "chemistry class"],
     "answers": ["No, never mix bleach with vinegar or any acid: it releases chlorine gas, which burns the eyes, throat "
                 "and lungs even in small amounts. Bleach with ammonia, found in some glass cleaners, makes toxic "
                 "chloramine gas, and bleach with rubbing alcohol is dangerous too. Use one product at a time, rinse "
                 "between them and keep the room aired; if you breathe fumes, get to fresh air right away."]},
    {"id": "home.safety.gas_smell",
     "any": ["smell gas", "smells like gas", "smell of gas", "smelling gas", "gas smell*", "gas leak*", "leaking gas",
             "gas is leaking", "smell rotten eggs", "smells like rotten eggs", "smell like rotten eggs",
             "smell of rotten eggs", "rotten egg smell*", "smell natural gas", "smell propane", "smells like propane",
             "smell of propane", "propane smell*", "natural gas smell*"],
     "not": ["car", "gas station", "fart*", "stomach", "bloat*", "burp*", "pee", "urine", "breath", "poop", "baby",
             "pregnan*", "egg salad", "eggs go bad", "bad eggs", "well water", "hot water"],
     "answers": ["Leave right away and get everyone, pets included, outside. Don't switch lights on or off, unplug "
                 "anything, use a lighter or start a car near the house, since a spark can ignite it. Once you're "
                 "well away, call your gas company's emergency line or 911, and don't go back in until they say it's "
                 "safe."]},
    {"id": "home.safety.away",
     "any": ["on vacation", "on holiday", "away on", "while i am away", "while we are away", "while away",
             "when i am away", "when we are away", "going away", "out of town", "away from home", "while traveling",
             "while travelling", "house empty", "empty house", "house unattended", "home unattended", "while gone",
             "while i am gone", "while we are gone", "when i travel", "when we travel", "leave my house",
             "leaving my house", "leave the house empty", "leaving the house empty", "away for a week",
             "away for two weeks", "away for a month", "away for the weekend"],
     "also": [["house", "home", "apartment", "flat", "place", "property", "condo"],
              ["safe", "safer", "secure", "security", "burglar*", "break in*", "breakin*", "thief", "thieves",
               "protect", "prepare", "preparing", "ready", "lived in", "occupied", "robbed", "rob"]],
     "not": ["pet", "pets", "dog", "cat", "fish", "plants", "houseplant*", "water my plants", "kids", "teen*",
             "babysitter", "house sit*", "airbnb", "rent it out", "renting it out", "insurance"],
     "answers": ["Make it look lived in: put lights on timers or smart plugs, pause the mail and deliveries or ask a "
                 "neighbor to collect them, and have someone mow or shovel if you're gone long. Lock every door and "
                 "window, set any alarm or cameras, and save the vacation photos for social media until you're back. "
                 "Unplug electronics and turn off the main water valve so a leak can't flood the house."]},

    {"id": "home.safety.camera_placement",
     "any": ["security camera*", "home camera*", "doorbell camera*", "outdoor camera*", "indoor camera*", "cctv",
             "surveillance camera*", "home security camera*"],
     "also": [["where", "place", "placement", "put", "position", "mount", "mounting", "install*", "angle", "height",
               "high"]],
     "not": ["car", "dash cam*", "baby monitor", "nanny cam*", "privacy", "hack*", "legal", "neighbor*", "neighbour*"],
     "answers": ["Cover the front door first, since most break-ins start there, then the back door, the garage and any "
                 "ground-floor windows hidden from the street. Mount outdoor cameras about 2.5 to 3 meters (8 to 10 feet) "
                 "high, out of easy reach but low enough to see faces, and inside, point one at the main hallway or "
                 "stairs. Keep lenses out of direct sun and off your neighbors' windows."]},
    {"id": "home.safety.pet_safe_plants",
     "any": ["safe for cats", "safe for dogs", "safe for pets", "safe for my cat", "safe for my dog", "safe for my cats",
             "safe for my dogs", "pet safe", "pet friendly", "cat safe", "dog safe", "cat friendly", "dog friendly",
             "non toxic", "nontoxic", "toxic to cats", "toxic to dogs", "toxic to pets", "poisonous to cats",
             "poisonous to dogs", "poisonous to pets", "bad for cats", "bad for dogs"],
     "also": [["plant", "plants", "houseplant", "houseplants", "house plants", "flowers", "succulent*", "indoor plants"]],
     "not": ["food", "fertilizer", "pesticide*", "weed killer", "chocolate"],
     "answers": ["Safe picks include spider plants, Boston ferns, calatheas and prayer plants, parlor and areca palms, "
                 "peperomia, African violets, haworthia and herbs like basil and rosemary. Avoid lilies above all, "
                 "which can be deadly to cats, plus pothos, philodendron, snake plants, aloe, monstera, peace lilies, "
                 "sago palms and ZZ plants, which range from mouth irritation to serious poisoning."]},
    {"id": "home.safety.checklist",
     "any": ["home safety", "house safety", "safety check*", "safety inspection*", "check for safety",
             "safety checklist", "safety audit", "safety walk through", "make my home safer", "make my house safer",
             "make our home safer", "make our house safer", "make the house safer", "make the home safer", "safer home",
             "home is safe", "house is safe", "home safe", "house safe", "safety issues", "safety problems"],
     "also": [["check", "checking", "inspect", "inspection", "look for", "maintenance", "checklist", "what should i",
               "tips", "audit", "walk through", "go over", "go through", "things to", "make sure", "terms of",
               "basics", "start"]],
     "not": ["baby*", "toddler*", "child*", "kids", "elderly", "parents", "senior*", "grandparent*", "vacation", "away",
             "burglar*", "break in*", "security system*", "alarm system*", "camera*", "pool", "pets", "dog", "cat",
             "water safety", "fire extinguisher", "gas", "food safety", "online", "internet", "car", "covid", "flu",
             "neighborhood", "neighbourhood", "earthquake", "hurricane", "tornado", "storm"],
     "answers": ["Start with the alarms: test every smoke and carbon monoxide detector and replace dead batteries and any "
                 "unit over 10 years old. Then check electrical cords and outlets for fraying, scorch marks or "
                 "overloaded power strips, make sure the fire extinguisher's gauge is in the green, and look for trip "
                 "hazards like loose rugs, cluttered stairs or wobbly handrails. Clean the dryer lint trap and vent and "
                 "change the furnace filter while you're at it."]},
]
