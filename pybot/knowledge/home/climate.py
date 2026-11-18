"""Heating and cooling at home: keeping cool without AC, hot upstairs rooms, filters, an AC that blows
warm, drafts, ceiling fan direction, dry winter air, space heaters, radiators and thermostat settings.
Heating bills live in bills.py."""

from .words import AC, HVAC, PLACE

_NOT_PETS = ["dog", "dogs", "puppy", "cat", "cats", "kitten", "pet", "pets", "chicken*", "rabbit*", "hamster*",
             "baby", "babies", "newborn", "toddler", "car", "cars", "tent", "camping", "plants", "garden", "greenhouse",
             "body", "drink*", "food", "pie", "cake", "dough", "outside", "outdoors", "at work", "office", "workout",
             "while running", "on a run", "hike", "hiking", "festival"]

ENTRIES = [
    {"id": "home.climate.keep_cool",
     "any": ["keep cool", "keep it cool", "keeping cool", "keep the house cool", "keep my house cool",
             "keep my home cool", "keep the home cool", "keep my apartment cool", "keep the apartment cool",
             "keep my room cool", "keep the room cool", "keep my bedroom cool", "keep the bedroom cool",
             "keeping the house cool", "keeping my house cool", "keeping my apartment cool", "keep cooler",
             "cool down my", "cool down the", "cool my house", "cool the house", "cool my apartment", "cool my room",
             "cool a room", "cool the room", "cool my bedroom", "stay cool", "staying cool", "beat the heat",
             "without ac", "without a c", "without air conditioning", "without an air conditioner", "no ac",
             "no air conditioning", "no air conditioner", "too hot", "so hot", "really hot", "very hot",
             "boiling hot", "stifling", "heat wave", "heatwave", "cooler"],
     "also": [PLACE + ["indoors", "inside", "upstairs", "ac", "air conditioning", "air conditioner"]],
     "not": _NOT_PETS + ["types of air conditioner*", "kinds of air conditioner*", "type of air conditioner",
                         "kind of air conditioner", "which air conditioner", "what air conditioner", "new air conditioner",
                         "buy an air conditioner", "air conditioners can i buy",
                         "upstairs is hotter", "hotter upstairs", "hotter than", "warmer than", "not blowing cold",
                         "not cooling", "blowing warm", "blowing hot", "sleep", "sleeping", "night sweats",
                         "laptop", "phone", "computer", "fridge", "cooler bag", "water cooler", "wine cooler"],
     "answers": ["Keep blinds and curtains shut on sunny windows during the day, then open windows at night and early "
                 "morning for a cross-breeze, with a box fan facing out of one window to push hot air out. Set "
                 "ceiling fans to spin counterclockwise, switch to LED bulbs and cook with the microwave or outside. "
                 "In a pinch, a bowl of ice in front of a fan cools a small room."]},
    {"id": "home.climate.uneven_rooms",
     "any": ["upstairs is hotter", "upstairs is always hot", "upstairs is too hot", "upstairs is so hot",
             "upstairs is warmer", "upstairs is colder", "hotter upstairs", "warmer upstairs", "hot upstairs",
             "colder upstairs", "second floor is hot", "second floor is hotter", "top floor is hot",
             "hotter than the rest", "colder than the rest", "warmer than the rest", "colder than other rooms",
             "hotter than other rooms", "one room is cold", "one room is colder", "one room is hot",
             "one room is hotter", "some rooms are colder", "some rooms are hotter", "uneven temperature*",
             "uneven heating", "uneven cooling", "rooms are always cold", "room is always cold",
             "rooms are always hot", "room is always hot", "bedroom is always cold", "bedroom is always hot"],
     "not": _NOT_PETS,
     "answers": ["Heat rises and attics bake in summer, so upper floors run warmer. Open the vents fully upstairs and "
                 "partly close some downstairs, keep return vents clear, change the filter, and run the HVAC fan on "
                 "'on' instead of 'auto' so the air mixes. More attic insulation and sealing the attic hatch help "
                 "most; a ceiling fan or a window unit covers what's left. For one cold room, check its vent and "
                 "seal drafts around the window."]},
    {"id": "home.climate.hvac_filter",
     "any": ["filter", "filters", "air filter*", "furnace filter*", "hvac filter*", "ac filter*"],
     "also": [HVAC + ["return vent", "air return"]],
     "not": ["water filter*", "coffee", "instagram", "photo*", "camera*", "vacuum*", "pool", "aquarium", "fish",
             "car", "cabin air filter", "range hood", "dryer", "dishwasher", "purifier"],
     "answers": ["Change a standard 1-inch furnace or AC filter every 1 to 3 months: monthly if you have pets, "
                 "allergies or run the system a lot, every 3 months otherwise, and thicker 4-inch filters last 6 to "
                 "12 months. The size is printed on the old filter's edge, and the arrow points toward the furnace. "
                 "A MERV 8 to 11 filter is a good balance for most homes."]},
    {"id": "home.climate.ac_not_cooling",
     "any": ["not blowing cold", "not blowing cool", "not cooling", "blowing warm", "blowing hot", "warm air",
             "hot air", "not cold", "is not cold", "will not cool", "does not cool", "not getting cold",
             "stopped cooling", "not working", "stopped working", "will not turn on", "does not turn on", "frozen",
             "ice on", "iced up", "freezing up", "froze up", "leak*", "dripping water", "not cool enough",
             "barely cools", "running constantly", "runs constantly", "keeps running", "short cycl*",
             "turning on and off", "never gets cool", "never cools", "does not get cool", "not getting cool",
             "still hot", "still warm", "runs all day", "running all day", "runs nonstop", "running nonstop",
             "runs non stop", "will not get cool", "can not keep up", "cannot keep up", "can not keep the house cool"],
     "also": [AC],
     "not": ["car", "car's", "vehicle", "truck", "van", "buy", "which", "best"],
     "answers": ["Check the easy things first: the thermostat is on cool and set below room temperature, the air "
                 "filter isn't clogged, and the breaker for the outdoor unit hasn't tripped. Make sure the outdoor "
                 "fan spins and its coils aren't caked with dirt or leaves; with the power off, hose them gently. If "
                 "you see ice on the lines or it still blows warm, switch it off and call a technician, since it may "
                 "be low on refrigerant."]},
    {"id": "home.climate.drafts",
     "any": ["draft", "drafts", "drafty", "draught", "draughts", "draughty", "cold air coming", "cold air comes",
             "air leak*", "air coming in", "cold coming in", "cold air getting in", "air getting in",
             "seal windows", "seal my windows", "seal the windows", "seal doors", "seal the door", "weatherstrip*",
             "weather strip*", "weatherproof*", "insulate windows", "insulate my windows", "insulate the windows",
             "winterize windows", "winterize my windows", "cold windows", "windows are cold", "window film",
             "door sweep*", "draft stopper*", "draught excluder*"],
     "also": [["window", "windows", "door", "doors", "house", "home", "room", "apartment", "flat", "air", "cold",
               "chilly", "drafty", "draughty", "weatherstrip*", "door sweep*", "draft stopper*",
               "draught excluder*", "window film"]],
     "not": ["nfl", "nba", "fantasy", "draft pick*", "draft beer", "on draft", "beer", "first draft", "rough draft",
             "final draft", "draft of", "drafting", "essay", "email", "letter", "novel", "write", "writing", "lottery",
             "military", "the draft", "car"],
     "answers": ["Find the leaks on a windy day by holding a lit incense stick or a damp hand near the frames. Seal "
                 "gaps around window and door frames with caulk, add foam or V-strip weatherstripping where the "
                 "window or door meets the frame, and fit a door sweep or draft stopper along the bottom of doors. "
                 "For old windows, a clear shrink-film insulation kit and heavy lined curtains make a big difference."]},
    {"id": "home.climate.ceiling_fan_direction",
     "any": ["ceiling fan*", "fan direction", "direction of the fan", "direction of my fan", "fan spin*",
             "fan rotat*", "fan turn", "fan go", "fan blades"],
     "also": [["winter", "summer", "direction", "clockwise", "counterclockwise", "counter clockwise",
               "anticlockwise", "anti clockwise", "cold", "warm", "warmer", "heat", "heating", "season", "seasons",
               "spin", "spinning", "rotate", "rotation", "which way", "reverse", "switch"]],
     "not": ["dust*", "clean*", "install*", "wobbl*", "noise", "noisy", "buy", "best", "light kit", "remote"],
     "answers": ["Yes. In winter, set it to spin clockwise (looking up at it) on low speed: it gently pushes the warm "
                 "air that collects at the ceiling back down without a chilly breeze. In summer, switch it to "
                 "counterclockwise so it blows air straight down and cools you. The direction switch is usually a "
                 "small slider on the motor housing."]},
    {"id": "home.climate.dry_air",
     "any": ["dry air", "air is dry", "air is so dry", "air is really dry", "air is very dry", "air is too dry",
             "too dry", "so dry", "really dry", "very dry", "dry in the winter", "dry in winter", "low humidity",
             "humidity is low", "humidity is too low", "add humidity", "add moisture", "more humid",
             "humidify", "humidifier", "humidifiers", "static shock*", "dry heat"],
     "also": [["house", "home", "apartment", "flat", "air", "room", "bedroom", "inside", "indoors", "winter",
               "heating", "heater", "radiator*", "humidity", "humidifier", "humidifiers"]],
     "not": ["skin", "hair", "eyes", "lips", "chapped", "cough", "nose", "nosebleed*", "throat", "mouth", "scalp",
             "hands", "dehumidifier*", "or a humidifier", "humidifier or", "basement", "mold", "mould", "damp",
             "cake", "chicken", "turkey", "bread", "meat", "dog", "cat", "plant", "plants", "laundry", "clothes"],
     "answers": ["Aim for indoor humidity of about 30 to 50%, which a cheap hygrometer will show you. A humidifier in "
                 "the bedroom helps most; clean it every few days and use distilled water to avoid white dust. You "
                 "can also air-dry laundry indoors, leave bath water to cool before draining it and keep houseplants, "
                 "and sealing drafts helps because cold outside air is very dry."]},
    {"id": "home.climate.space_heater_safety",
     "any": ["space heater*", "portable heater*", "electric heater*", "oil heater*", "oil filled heater*",
             "oil filled radiator*", "radiant heater*", "ceramic heater*", "fan heater*", "infrared heater*"],
     "also": [["safe", "safely", "safety", "dangerous", "danger", "overnight", "leave it on", "leave on",
               "leave them on", "fire", "fires", "risk", "risky", "sleep", "sleeping", "unattended", "extension cord*",
               "power strip*", "kids", "pets", "worry", "worried", "careful", "precautions", "tips"]],
     "answers": ["They're safe if you use them carefully. Pick one with automatic tip-over and overheat shut-off, keep "
                 "it at least 1 meter (3 feet) from beds, curtains and anything that can burn, and plug it straight "
                 "into a wall outlet, never an extension cord or power strip. Turn it off when you leave the room or "
                 "go to sleep, and keep a working smoke alarm nearby."]},
    {"id": "home.climate.space_heater_cost",
     "any": ["space heater*", "portable heater*", "electric heater*", "oil heater*", "oil filled heater*",
             "oil filled radiator*", "ceramic heater*", "fan heater*", "infrared heater*"],
     "also": [["cost*", "expensive", "cheap", "cheaper", "save money", "saving money", "efficient", "efficiency",
               "electricity", "bill", "bills", "worth it", "run", "running", "energy"]],
     "not": ["safe", "safety", "dangerous", "fire", "overnight"],
     "answers": ["A typical 1,500-watt space heater uses 1.5 kWh an hour, about 25 cents an hour at average US "
                 "electricity prices. It saves money only when you heat the one room you're in and turn the main "
                 "heating down; heating a whole house that way costs more than a furnace or heat pump. All electric "
                 "heaters turn power into heat equally well, but oil-filled radiators stay warm longer."]},
    {"id": "home.climate.radiator",
     "any": ["bleed*", "bleeding", "radiator key", "cold at the top", "cold on top", "cold spot*", "not heating up",
             "not getting hot", "not getting warm", "stays cold", "stay cold", "lukewarm", "not warm",
             "will not heat", "will not get hot", "not working", "not heating", "gurgl*", "banging", "clanking"],
     "also": [["radiator", "radiators", "rad", "rads"]],
     "not": ["car", "engine", "coolant", "antifreeze"],
     "answers": ["A radiator that's cold at the top has trapped air, so bleed it. With the heating off and the "
                 "radiators cool, fit a radiator key into the bleed valve at the top corner, hold a cloth under it "
                 "and turn it a quarter to half turn counterclockwise until the hissing stops and water dribbles "
                 "out, then close it. Check the boiler pressure afterward and top it up to about 1 to 1.5 bar if it "
                 "dropped."]},
    {"id": "home.climate.thermostat_setting",
     "any": ["thermostat", "thermostats", "temperature should i", "temperature to set", "temperature should my",
             "temperature should the", "temperature to keep", "temperature should we", "ideal temperature",
             "best temperature", "right temperature", "comfortable temperature", "ideal room temperature",
             "normal room temperature", "good room temperature", "how warm should", "how cool should",
             "how cold should"],
     "also": [["house", "home", "apartment", "flat", "thermostat", "thermostats", "winter", "summer", "heating",
               "heat", "ac", "air conditioning", "cooling", "room", "living room", "indoors", "inside"]],
     "not": ["smart thermostat*", "nest", "ecobee", "fridge", "freezer", "refrigerator", "oven", "water heater",
             "baby", "babies", "nursery", "newborn", "sleep", "sleeping", "wine", "steak", "chicken", "turkey",
             "meat", "pork", "fish", "pool", "aquarium", "tank", "body", "fever", "cook*", "bake", "baking",
             "roast*", "dog", "cat", "pet", "plant*", "reptile*", "bath", "shower", "laundry", "wash", "broken",
             "not working", "blank", "battery", "batteries", "install*", "wire", "wiring"],
     "answers": ["A good target is about 68 F (20 C) when you're home and awake in winter and 78 F (26 C) in summer, "
                 "adjusted for comfort. Turning it back 7 to 10 F (4 to 5 C) for 8 hours a day, like overnight or "
                 "while you're at work, saves up to 10% a year on heating and cooling, and most people sleep best a "
                 "little cooler, around 65 F (18 C)."]},
]
