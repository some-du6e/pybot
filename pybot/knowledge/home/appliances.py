"""Appliance basics people ask about at home: a slow dryer, dryer vents, loading a dishwasher, robot
vacuums, when to replace a mattress and installing a ceiling fan. Appliance depth (types, upkeep
schedules, odd noises) is task #80's; lists of models are pybot/knowledge/lists/home.py."""

ENTRIES = [
    {"id": "home.appliance.dryer_slow",
     "any": ["dryer", "dryers", "tumble dryer", "clothes dryer", "tumble drier"],
     "also": [["taking forever", "takes forever", "takes too long", "takes so long", "takes long", "taking long",
               "taking too long", "not drying", "will not dry", "does not dry", "still damp", "still wet", "two cycles",
               "not heating", "no heat", "not getting hot", "not hot", "slow", "cold air", "runs but"]],
     "not": ["hair dryer", "hand dryer", "blow dryer", "nail", "salad", "spin dryer"],
     "answers": ["The usual culprit is lint. Clean the lint screen before every load (wash it with dish soap if it looks "
                 "waxy), then pull the dryer out, check the vent hose isn't kinked or packed with lint, and clear the "
                 "flap outside. Don't overload it, and spin wet loads an extra cycle in the washer. If it tumbles but "
                 "stays cold, the heating element or gas igniter has likely failed."]},
    {"id": "home.appliance.dryer_vent",
     "any": ["dryer vent*", "dryer duct*", "dryer hose", "lint trap", "lint screen", "lint filter", "dryer lint",
             "lint build up", "lint buildup", "vent duct", "clean the vent", "dryer exhaust"],
     "not": ["hair dryer", "range hood", "bathroom fan", "car"],
     "answers": ["Clean the lint screen after every load and the whole vent duct at least once a year, more often for a "
                 "big family or pets: lint in the duct is a leading cause of house fires and makes drying slow. Unplug "
                 "the dryer, disconnect the duct, brush or vacuum it out with a dryer-vent kit, clear the outside flap, "
                 "and use a rigid or semi-rigid metal duct instead of plastic or foil."]},
    {"id": "home.appliance.dishwasher_loading",
     "any": ["load the dishwasher", "load a dishwasher", "load my dishwasher", "loading the dishwasher",
             "loading a dishwasher", "loading my dishwasher", "load dishwasher", "dishwasher loading", "how to load",
             "should i load", "how do i load", "right way to load", "best way to load", "stack the dishwasher",
             "stacking the dishwasher", "pack the dishwasher", "packing the dishwasher"],
     "also": [["dishwasher", "dish washer", "dishwashers"]],
     "not": ["truck", "car", "van", "moving"],
     "answers": ["Plates, bowls and pans go on the bottom rack facing the center, with big pots at the sides, and glasses, "
                 "mugs and small bowls go on the top rack between the tines, angled down. Cutlery goes in the basket "
                 "handles down, except sharp knives, which go point down. Scrape off food but skip rinsing, don't block "
                 "the spray arms, and keep wooden boards, cast iron and good knives out."]},
    {"id": "home.appliance.dishwasher_problems",
     "any": ["not cleaning", "dishes still dirty", "dishes come out dirty", "dishes are still dirty", "dishes dirty",
             "leaving dishes", "leaves dishes", "not getting dishes clean", "not getting the dishes clean",
             "not washing properly", "food left on", "cloudy glasses",
             "glasses are cloudy", "white film", "residue", "not draining", "will not drain", "does not drain",
             "standing water", "water at the bottom", "smells", "smell", "stinks", "not drying", "dishes are wet",
             "dishes still wet", "gritty"],
     "also": [["dishwasher", "dish washer", "dishwashers"]],
     "not": ["hand wash*", "by hand", "load*", "buy", "best", "which"],
     "answers": ["Start with the filter: twist it out from the bottom of the tub, rinse it under hot water and scrub it "
                 "with a soft brush, since a clogged filter causes dirty dishes, bad smells and standing water. Check "
                 "the spray arms' holes for blockages, run the hot tap before starting so it fills with hot water, and "
                 "use rinse aid. Once a month, run an empty hot cycle with a cup of white vinegar on the top rack."]},
    {"id": "home.appliance.robot_vacuum",
     "any": ["robot vacuum*", "roomba", "roombas", "robovac*", "robotic vacuum*", "robot mop*", "robot cleaner*"],
     "also": [["worth it", "any good", "good", "worth", "should i get", "should i buy", "do they work", "recommend",
               "pros and cons", "thinking about", "thinking of", "considering", "really work", "effective"]],
     "not": ["best", "which", "vs", "versus", "or a", "stick vacuum", "cordless"],
     "answers": ["Yes, for keeping floors tidy between proper cleans: run daily, a robot vacuum picks up crumbs, dust and "
                 "pet hair on hard floors and low carpet. It struggles with cords, socks, thick rugs and corners, and "
                 "you still empty the bin and clean the brushes. Models with lidar mapping, like Roborock or Roomba, "
                 "clean in neat rows and let you set no-go zones."]},
    {"id": "home.appliance.mattress_lifespan",
     "any": ["mattress", "mattresses"],
     "also": [["how often", "replace", "replacing", "how long", "last", "lasts", "lifespan", "life span", "old",
               "years old", "worn out", "sagging", "saggy", "sags", "when should", "time for a new", "need a new"]],
     "not": ["clean*", "stain*", "type*", "kinds", "flip", "rotate", "air mattress", "crib mattress", "camping",
             "which", "best", "firm or soft"],
     "answers": ["Most mattresses last about 7 to 10 years, innerspring at the low end and latex or good hybrids at the "
                 "high end. Replace yours sooner if it sags or has lumps, you wake up stiff or sore, you sleep better "
                 "in hotel beds, or your allergies flare up. A mattress protector and turning it head to foot every "
                 "few months help it last."]},
    {"id": "home.appliance.ceiling_fan_install",
     "any": ["install a ceiling fan", "install ceiling fan*", "installing a ceiling fan", "install the ceiling fan",
             "put up a ceiling fan", "replace a light with a ceiling fan", "hang a ceiling fan", "ceiling fan installation",
             "put in a ceiling fan", "replace a ceiling fan", "replacing a ceiling fan", "swap a light for a ceiling fan"],
     "answers": ["Yes, if there's already a light fixture there and you're comfortable with basic wiring. Turn off the "
                 "breaker and check with a voltage tester, make sure the ceiling box is rated for fans, since a regular "
                 "light box can't hold the weight, and connect matching wires: black to black, white to white and the "
                 "ground to green or bare copper. If you need a new circuit or wall switch, call an electrician."]},

    {"id": "home.appliance.fridge_not_cooling",
     "any": ["not cooling", "not cold", "is not cold", "not cold enough", "warm", "warmer", "not getting cold",
             "stopped cooling", "not working", "stopped working", "is not working", "too warm", "will not cool",
             "does not cool", "not keeping", "food is spoiling", "food spoiling", "milk goes bad"],
     "also": [["fridge", "refrigerator", "fridges", "refrigerators"]],
     "not": ["smell*", "clean*", "organiz*", "organis*", "noise", "noisy", "buzz*", "hum", "humming", "clicking",
             "frost*", "ice maker", "leak*", "water under", "what temperature", "temperature should", "camping",
             "car", "mini fridge in my car", "wine", "beer"],
     "answers": ["Check the simple things first: the dial (about 37 F or 3 C for the fridge), that the door seals close "
                 "tightly (a dollar bill shut in the door should be hard to pull out), and that food isn't blocking "
                 "the vents inside. Vacuum the condenser coils at the back or bottom, make sure the fan near them "
                 "spins, and leave a few inches of space behind it. If the freezer is cold but the fridge is warm, "
                 "the defrost system or a fan probably needs a technician."]},
    {"id": "home.appliance.fridge_temperature",
     "any": ["temperature", "how cold", "degrees", "temp"],
     "also": [["fridge", "refrigerator", "freezer"],
              ["should", "what", "ideal", "best", "right", "recommended", "set", "setting", "safe"]],
     "not": ["not cooling", "not cold", "warm", "broken", "not working", "wine fridge", "beer", "breast milk",
             "insulin", "room temperature", "car", "how long", "thaw*", "defrost*"],
     "answers": ["Keep the fridge at or below 40 F (4 C), ideally around 37 F (3 C), and the freezer at 0 F (-18 C). A "
                 "cheap appliance thermometer on the middle shelf is more reliable than the dial, which is often "
                 "just a 1-to-5 scale, and don't pack it so full that air can't circulate."]},
    {"id": "home.appliance.washer_not_draining",
     "any": ["will not drain", "not draining", "does not drain", "will not spin", "not spinning", "does not spin",
             "water left", "water in the drum", "standing water", "full of water", "still full of water",
             "clothes are soaking wet", "clothes are still wet", "clothes come out soaking"],
     "also": [["washing machine*", "washer", "front loader", "top loader", "drum"]],
     "not": ["dishwasher", "pressure washer", "dryer", "sink", "tub drain", "shower"],
     "answers": ["First check that the drain hose behind the machine isn't kinked or clogged, and that the lid or door "
                 "latch clicks shut, since many washers won't spin otherwise. On a front-loader, put down towels and a "
                 "shallow tray and open the drain pump filter behind the little panel at the bottom front; it often "
                 "catches socks, coins and lint. If it still won't drain or hums without pumping, the pump has "
                 "probably failed."]},
    {"id": "home.appliance.washer_shaking",
     "any": ["shake", "shakes", "shaking", "wobbles", "wobbling", "banging", "bangs", "thumping", "thumps", "walks",
             "walking across", "moves across", "jumps", "jumping", "loud", "very loud", "really loud", "noisy",
             "vibrat*", "rocking"],
     "also": [["washing machine*", "washer", "spin cycle", "front loader", "top loader"]],
     "not": ["dishwasher", "pressure washer", "dryer", "window washer"],
     "answers": ["Usually the load is unbalanced or the machine isn't level. Spread heavy things like towels and jeans "
                 "evenly and don't spin one bulky item alone, then check it with a spirit level and adjust the feet, "
                 "tightening their lock nuts. On a new machine, make sure the shipping bolts were removed from the "
                 "back, and anti-vibration pads help on wooden floors."]},
    {"id": "home.appliance.oven_not_heating",
     "any": ["not heating", "will not heat", "does not heat", "not heating up", "not getting hot", "will not get hot",
             "does not get hot", "not hot enough", "takes forever to heat", "takes forever to preheat",
             "will not preheat", "not working", "stopped working", "is not working", "temperature is off",
             "runs hot", "runs cold", "heats unevenly", "will not turn on", "does not turn on"],
     "also": [["oven", "ovens"]],
     "not": ["microwave", "air fryer", "recipe*", "cake", "bread", "dutch oven", "toaster", "pizza oven",
             "clean*", "self clean*", "smell*", "smok*"],
     "answers": ["On an electric oven, check the breaker, then look at the bake element on the bottom: if it doesn't glow "
                 "red or has a blister or break, it needs replacing, an easy part to swap. On a gas oven, the igniter "
                 "should glow and light the burner within a minute or two; a weak igniter that glows without lighting "
                 "is the usual fix. If it heats but runs hot or cold, an oven thermometer shows how far off it is."]},
    {"id": "home.appliance.freezer_frost",
     "any": ["frost", "frosting up", "frosted up", "frosty", "ice build up", "ice buildup", "iced up", "icing up",
             "ice crystals", "too much ice", "covered in ice", "full of ice", "defrost", "defrosting", "frost free"],
     "also": [["freezer", "freezers", "fridge", "refrigerator", "chest freezer", "ice box"]],
     "not": ["food", "meat", "chicken", "turkey", "bread", "how long to defrost", "thaw*", "cake", "buttercream",
             "icing for", "frosting for", "cupcake*", "cookies", "breast milk", "windshield", "car", "lawn", "plants"],
     "answers": ["Frost builds up when warm, damp air gets in, so check the door seal first: clean it with warm soapy "
                 "water and make sure it closes tightly, and don't leave the door open or put in hot food. To clear "
                 "thick ice, unplug it, move the food to a cooler and let it melt with towels down and a bowl of hot "
                 "water inside, never chipping at it with a knife. If a frost-free freezer keeps icing up, the "
                 "defrost heater or timer may have failed."]},
    {"id": "home.appliance.ice_maker",
     "any": ["ice maker*", "icemaker*", "ice dispenser*", "ice machine"],
     "also": [["not making", "stopped", "not working", "will not", "does not", "broken", "jammed", "stuck", "slow",
               "no ice", "fix", "small cubes", "hollow", "little ice", "problem*"]],
     "not": ["buy", "best", "countertop ice maker*", "portable ice maker*"],
     "answers": ["Check that the ice maker is switched on, often a wire arm that should be down, and that the freezer is "
                 "0 F (-18 C) or colder. Clear any jammed cube or clump in the tray or chute, and make sure the water "
                 "line behind the fridge isn't kinked and its valve is open. If you changed the water filter recently, "
                 "reseat it, since a clogged or loose filter is a common cause."]},
    {"id": "home.appliance.repair_or_replace",
     "any": ["worth fixing", "worth repairing", "worth it to fix", "worth it to repair", "repair or replace",
             "fix or replace", "replace or repair", "replace or fix", "cheaper to replace", "cheaper to fix",
             "cheaper to repair", "should i replace", "time to replace", "should i fix", "should i repair",
             "worth getting fixed", "worth getting repaired", "worth the repair"],
     "also": [["microwave", "fridge", "refrigerator", "washer", "washing machine", "dryer", "dishwasher", "oven",
               "stove", "range", "freezer", "water heater", "furnace", "appliance", "appliances", "air conditioner",
               "vacuum", "boiler", "ac"]],
     "not": ["car", "phone", "laptop", "computer", "tv", "roof", "windows", "mattress", "shoes"],
     "answers": ["A good rule of thumb is to replace it if the repair costs more than half the price of a new one, or the "
                 "appliance is past about two-thirds of its usual life. Rough lifespans are 8 to 10 years for "
                 "microwaves and dishwashers, 10 to 13 for washers, dryers and fridges, and 15 or more for ranges. A "
                 "microwave is rarely worth repairing; a newer fridge or washer needing a cheap part usually is."]},
    {"id": "home.appliance.clean_dishwasher",
     "any": ["dishwasher", "dish washer", "dishwashers"],
     "also": [["clean", "cleaning", "clean out", "dirty", "deep clean", "gunk", "grime", "filter", "maintain",
               "maintenance"]],
     "not": ["by hand", "hand wash*", "load*", "dishwasher safe", "in the dishwasher", "not cleaning", "still dirty",
             "come out dirty", "are still dirty", "cloudy", "smell*", "stink*", "not draining", "will not drain",
             "does not drain", "pod*", "tablet*", "detergent", "dishes dirty", "leaving dishes", "leaves dishes",
             "not getting", "food left on"],
     "answers": ["Twist out the filter at the bottom and scrub it under hot water with a soft brush, then wipe the door "
                 "seal and edges with a damp cloth. Put a cup of white vinegar upright on the top rack and run an empty "
                 "hot cycle, then sprinkle a cup of baking soda on the bottom and run a short hot cycle. Clean the "
                 "filter every month or so."]},
    {"id": "home.appliance.clean_washer",
     "any": ["washing machine*", "washer", "front loader", "top loader", "washers"],
     "also": [["clean", "cleaning", "clean out", "dirty", "deep clean", "gunk", "residue", "maintain",
               "maintenance", "black stuff", "black bits"]],
     "not": ["dishwasher", "pressure washer", "window washer", "smell*", "stink*", "odor*", "odour*", "mildew*",
             "mold*", "mould*", "clothes", "laundry", "detergent for", "how to use"],
     "answers": ["Run an empty hot cycle once a month with a washer-cleaning tablet like Affresh or two cups of white "
                 "vinegar. Wipe inside the rubber door seal, pull out and scrub the detergent drawer, and on a "
                 "front-loader clean the drain pump filter behind the small panel at the bottom front. Leave the door "
                 "and drawer open after each wash so it dries."]},
    {"id": "home.appliance.clean_fridge",
     "any": ["fridge", "refrigerator", "freezer", "fridges"],
     "also": [["clean", "cleaning", "clean out", "wipe", "wiping", "dirty", "deep clean", "wash", "sticky", "spill*",
               "sanitiz*", "disinfect*"]],
     "not": ["smell*", "stink*", "odor*", "odour*", "organiz*", "organis*", "stainless", "fingerprints", "magnets",
             "frost*", "defrost*", "food", "leftovers last", "how long", "what to keep"],
     "answers": ["Turn it off or unplug it, take everything out and toss anything expired, then pull out the shelves and "
                 "drawers and wash them in warm soapy water, letting glass shelves warm up first so they don't crack. "
                 "Wipe the inside with 2 tablespoons of baking soda in a liter (quart) of warm water, dry it, and "
                 "vacuum the condenser coils once or twice a year so it runs efficiently."]},
    {"id": "home.appliance.coffee_maker",
     "any": ["coffee maker*", "coffee machine*", "coffeemaker*", "drip coffee maker*", "keurig*", "espresso machine*",
             "nespresso", "coffee pot", "coffee brewer"],
     "also": [["clean", "cleaning", "descale", "descaling", "dirty", "gunk", "mold", "mould", "tastes bad",
               "bitter", "vinegar", "maintain", "maintenance", "calcium", "limescale", "scale"]],
     "not": ["buy", "best", "which", "recipe*", "how to make", "how do i make", "beans", "grind"],
     "answers": ["For a drip machine, fill the reservoir with equal parts white vinegar and water, run half a brew cycle, "
                 "let it sit 30 minutes, then finish the cycle and run two or three cycles of plain water. Wash the "
                 "carafe and basket in warm soapy water after each use. For a Keurig or espresso machine, use the "
                 "maker's descaling solution every 3 to 6 months."]},
    {"id": "home.appliance.kettle_descale",
     "any": ["descale*", "de scale*", "limescale", "lime scale", "scale", "chalky", "white flakes", "white bits",
             "mineral*", "calcium", "clean", "cleaning", "white stuff"],
     "also": [["kettle", "kettles", "electric kettle"]],
     "not": ["recipe*", "buy", "best", "fish", "pot of"],
     "answers": ["Fill the kettle halfway with equal parts white vinegar and water, or water with a couple of tablespoons "
                 "of citric acid, bring it to a boil and let it sit for an hour. Pour it out, scrub off any leftover "
                 "scale with a soft brush, and boil fresh water two or three times to rinse away the taste. In a "
                 "hard-water area, do it every month or so."]},
    {"id": "home.appliance.range_hood",
     "any": ["range hood*", "hood filter*", "extractor fan*", "extractor hood*", "cooker hood*", "vent hood*",
             "grease filter*", "exhaust fan filter*", "kitchen exhaust", "stove hood", "oven hood"],
     "also": [["clean", "cleaning", "grease", "greasy", "dirty", "sticky", "degrease", "filter", "filters", "gunk"]],
     "answers": ["Pop out the metal filter and soak it in a sink of very hot water with a quarter cup of baking soda and "
                 "a good squirt of degreasing dish soap for 15 minutes, then scrub with a soft brush and rinse. Many "
                 "mesh filters can also go in the dishwasher. Wipe the hood with the same soapy water, and do the "
                 "filter every month or two if you cook often."]},
]
