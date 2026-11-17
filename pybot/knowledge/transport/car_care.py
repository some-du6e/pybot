"""Car upkeep: how often each part needs attention and what it does (task #147).

Asks name the part ("How often should I rotate my tires?", "When do brake pads need replacing?"),
so each entry matches the part, plus a car word where the part name has other senses. Bikes have
their own entries (knowledge/vehicles/bikes.py) and electric cars their own maintenance cell
(transport_modes, ev row), so both are excluded. Symptoms are in car_trouble.py."""

from ._words import CAR, NOT_CAR

EV = ["electric", "ev", "evs", "tesla", "teslas"]

ENTRIES = [
    {"id": "transport.car_care.oil_change",
     "any": ["oil change", "oil changes", "change the oil", "change my oil", "change your oil", "changing the oil",
             "changing my oil", "oil changed", "engine oil", "motor oil"],
     "not": ["fryer", "deep fry*", "frying", "cooking", "olive", "salad", "skin", "hair", "painting", "massage"]
            + EV + NOT_CAR,
     "answers": ["Most modern cars need an oil change every 5,000 to 7,500 miles (8,000 to 12,000 km), or up to "
                 "10,000 miles with full synthetic oil, and at least once a year if you drive little. The old "
                 "3,000-mile rule is out of date: your owner's manual or the car's oil-life monitor gives the "
                 "right interval for your engine."],
     "ask": ""},
    {"id": "transport.car_care.tire_rotation",
     "any": ["rotate*", "rotating", "rotation*"],
     "also": [["tire", "tires", "tyre", "tyres", "wheels"]],
     "not": NOT_CAR + ["crop", "crops", "earth", "planet", "moon", "chores", "shifts"],
     "answers": ["Rotate your tires about every 5,000 to 7,500 miles (8,000 to 12,000 km), which for most drivers "
                 "means at every oil change. Moving them between the front and back evens out the wear, so the "
                 "set lasts longer and the car grips and handles better; your manual gives the exact interval and "
                 "pattern."],
     "ask": ""},
    {"id": "transport.car_care.brake_pads",
     "any": ["brake pad", "brake pads", "brake shoes", "new brakes", "replace my brakes", "replace the brakes",
             "replacing the brakes", "brakes replaced", "brake job", "brakes last", "brake pads last"],
     "not": NOT_CAR,
     "answers": ["Brake pads usually last 30,000 to 70,000 miles (50,000 to 110,000 km), less with lots of city or "
                 "hilly driving. Replace them when they're down to about 3 mm (1/8 inch), when you hear the "
                 "high-pitched squeal of the wear indicator, or right away if you hear grinding, which means "
                 "metal on metal."],
     "ask": ""},
    {"id": "transport.car_care.battery_life",
     "any": ["car battery", "car batteries", "battery in my car", "battery in the car"],
     "also": [["last", "lasts", "life", "lifespan", "how long", "how often", "replace", "replaced", "replacing",
               "new battery", "old", "years", "getting old", "change"]],
     "not": EV + ["hybrid", "hybrids", "keeps dying", "keeps going dead", "drain", "drains", "draining", "jump"],
     "answers": ["A car battery usually lasts 3 to 5 years, less in very hot climates or with lots of short trips. "
                 "Slow cranking, dim headlights or a battery warning light mean it's on its way out, and most "
                 "auto parts stores will test it for free, so check it before winter if it's over three years "
                 "old."],
     "ask": ""},
    {"id": "transport.car_care.wipers",
     "any": ["wiper", "wipers", "wiper blade*", "windshield wiper*", "windscreen wiper*"],
     "answers": ["Replace windshield wiper blades every 6 to 12 months, or sooner once they streak, skip, chatter or "
                 "leave a haze. Sun and ice wear out the rubber, so many people swap them every fall before "
                 "winter. Wiping the blades with a damp cloth now and then helps them last longer."],
     "ask": ""},
    {"id": "transport.car_care.air_filter",
     "any": ["air filter", "air filters", "engine filter", "cabin filter", "cabin filters", "cabin air filter*"],
     "also": [CAR + ["cabin", "oil change"]],
     "not": ["furnace", "hvac", "house", "home", "purifier", "air purifier", "ac unit", "air conditioner",
             "vacuum", "fish tank", "aquarium"],
     "answers": ["The engine air filter needs changing about every 15,000 to 30,000 miles (25,000 to 50,000 km), "
                 "sooner on dusty roads, and the cabin filter, which cleans the air you breathe, about once a year. "
                 "Both are cheap and take a few minutes to swap yourself, so there's no need to pay for one at "
                 "every oil change."],
     "ask": ""},
    {"id": "transport.car_care.service_schedule",
     "any": ["car serviced", "service my car", "servicing my car", "car service", "car servicing", "service schedule",
             "maintenance schedule", "car maintenance", "maintain my car", "maintaining my car",
             "take care of my car", "taking care of my car", "take better care of my car", "tune up", "tune ups",
             "regular maintenance", "routine maintenance", "car checked", "car check up", "check up on my car"],
     "not": EV + NOT_CAR + ["cost", "costs", "how much", "expensive", "budget", "afford"],
     "answers": ["Follow the schedule in your owner's manual: most cars need an oil change and tire rotation every "
                 "5,000 to 7,500 miles, a check of the brakes, fluids, battery and filters about once a year, and "
                 "bigger services around 30,000, 60,000 and 90,000 miles. In between, check the tire pressure and "
                 "look under the hood about once a month."],
     "ask": "How many miles are on the car?"},
    {"id": "transport.car_care.new_tires",
     "any": ["new tires", "new tyres", "replace my tires", "replace the tires", "replace tires", "replacing tires",
             "tires worn", "worn tires", "tires are worn", "worn out tires", "tire tread", "tread depth", "penny test",
             "bald tires", "tires replaced", "tires last", "tyres last", "tread on my tires"],
     "not": NOT_CAR + ["winter tires", "snow tires", "all season"],
     "answers": ["Replace tires when the tread is down to 2/32 inch (1.6 mm), the legal minimum in most places, or at "
                 "4/32 if you often drive in rain or snow. Put a penny upside down in the groove: if you can see all "
                 "of Lincoln's head, it's time. Most tires also need replacing after about 6 to 10 years, whatever "
                 "the tread."],
     "ask": ""},
    {"id": "transport.car_care.coolant",
     "any": ["antifreeze", "anti freeze", "coolant"],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "poison*", "drink*", "swallow*", "laptop", "computer", "pc",
             "server", "fridge", "freezer"],
     "answers": ["Antifreeze, or coolant, carries heat away from the engine to the radiator and keeps the cooling "
                 "system from freezing in winter or boiling over in summer. Check the level in the see-through "
                 "reservoir when the engine is cold, top it up with the type your manual names, and have it "
                 "flushed when the manual says, often every 2 to 5 years."],
     "ask": ""},
    {"id": "transport.car_care.timing_belt",
     "any": ["timing belt", "timing belts", "timing chain"],
     "also": [["replace", "replaced", "replacing", "change", "changed", "when", "how often", "miles", "interval",
               "last", "lasts", "break", "breaks", "snap", "snaps"]],
     "not": EV,
     "answers": ["Timing belts usually need replacing every 60,000 to 100,000 miles (100,000 to 160,000 km) or about "
                 "every 7 to 10 years; your manual gives the exact interval. Don't put it off: if the belt snaps, "
                 "many engines are badly damaged, so the water pump is often replaced at the same time. Many "
                 "newer cars use a timing chain, which usually lasts the life of the engine."],
     "ask": ""},
    {"id": "transport.car_care.winter_prep",
     "any": ["ready for winter", "car for winter", "winterize", "winterizing", "winter prep*", "before winter",
             "prepare my car", "get my car ready", "getting my car ready"],
     "also": [CAR + ["winter", "cold", "snow"], ["winter", "cold", "snow", "freezing", "icy", "ice"]],
     "not": ["house", "home", "garden", "yard", "pipes", "pool", "boat", "rv", "camper"] + NOT_CAR,
     "answers": ["Before winter, have the battery tested, since cold kills weak ones, check the antifreeze and switch "
                 "to winter washer fluid, replace streaky wipers, and check tire tread and pressure, or fit winter "
                 "tires if you get regular snow. Keep an ice scraper, a blanket, a phone charger and a small shovel "
                 "in the car."],
     "ask": "Do you get much snow where you live?"},
    {"id": "transport.car_care.road_trip_check",
     "any": ["prepare my car", "prep my car", "get my car ready", "getting my car ready", "car ready", "check my car",
             "check on my car", "car checked", "inspect my car", "car inspected", "car inspection", "check before",
             "what should i check"],
     "also": [["road trip", "road trips", "long drive", "trip", "drive across", "mountains", "mountain", "cross country",
               "vacation", "holiday"], CAR + ["tires", "oil", "brakes"]],
     "not": ["winter", "snow", "freezing", "used car", "buying", "buy", "rental", "rent", "flight", "plane", "luggage"],
     "answers": ["Before a long drive, check the tire pressure and tread, including the spare, the oil and coolant levels, "
                 "the brakes, wipers and washer fluid, and all the lights. Mountain roads are hardest on brakes and "
                 "cooling, so have those looked at if they're due, and pack jumper cables, water, a flashlight and a "
                 "first-aid kit."],
     "ask": "Where are you headed?"},
]
