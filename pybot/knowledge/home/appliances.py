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
     "any": ["not cleaning", "dishes still dirty", "dishes come out dirty", "dishes are still dirty", "cloudy glasses",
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
]
