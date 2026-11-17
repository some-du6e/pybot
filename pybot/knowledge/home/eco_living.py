"""Energy and healthy-home asks in the pool's shape ("I'm thinking of <upgrade>. <ask>?", task #49): an
eco-friendly home, indoor air quality, attic insulation, home energy audits, whether a basement needs a
dehumidifier, what to look for in a dishwasher, and tankless water heaters. Bills and standby power are
bills.py's; "what types of X" lists are pybot/knowledge/lists/home_more.py rows."""

ENTRIES = [
    {"id": "home.eco.green_home",
     "any": ["eco friendly", "environmentally friendly", "greener", "more green", "go green", "going green",
             "sustainable", "more sustainable", "sustainably", "carbon footprint", "zero waste", "low waste",
             "earth friendly", "planet friendly", "better for the environment", "help the environment"],
     "also": [["home", "house", "household", "apartment", "at home", "family", "lifestyle", "daily life",
               "everyday", "live", "living"],
              ["make", "become", "be more", "more", "ways", "how", "tips", "what can i do", "ideas", "start", "reduce",
               "lower", "cut", "easy"]],
     "not": ["car", "travel*", "vacation", "flight*", "fashion", "clothes", "clothing", "wardrobe", "diet", "food",
             "eat*", "restaurant*", "wedding", "party", "business", "company", "office", "school", "class",
             "garden*", "lawn", "products", "packaging", "cleaning products", "cleaners", "gift*", "baby",
             "diaper*", "period", "recycl*", "plastic*", "bin", "bins", "compost*", "build*", "builder", "materials",
             "energy bill*", "electric bill*", "electricity bill*"],
     "answers": ["Start with energy, the biggest win: switch to LED bulbs, seal drafts and top up the insulation, "
                 "wash clothes in cold water, and set the thermostat a degree or two lower in winter and higher in "
                 "summer. Then cut water and waste: fit low-flow shower heads, fix drips, compost food scraps, and "
                 "use reusable bags, bottles and containers. Buying less, and choosing secondhand or long-lasting "
                 "things, helps more than any eco product."]},
    {"id": "home.eco.indoor_air",
     "any": ["indoor air", "air quality", "air in my home", "air in my house", "air in the house", "air at home",
             "stuffy", "fresher air", "fresh air", "cleaner air", "indoor pollution", "air pollution at home",
             "air pollution in my home", "healthier air"],
     "also": [["home", "house", "apartment", "room", "rooms", "bedroom", "indoor*", "inside", "improve", "better",
               "cleaner", "healthier"]],
     "not": ["car", "outdoor", "outside", "city", "cities", "smog", "wildfire*", "forecast", "aqi", "pollen count",
             "travel", "plane", "airplane", "flight", "school", "causes of air pollution", "what is air pollution",
             "air purifier*", "nose", "sinus*", "cold", "flu", "walk", "hike", "exercise", "go outside", "get outside"],
     "answers": ["Open the windows for 10 to 15 minutes a day, run the kitchen and bathroom fans while you cook and "
                 "shower, and change the furnace or AC filter every 1 to 3 months (MERV 11 to 13 if your system "
                 "allows). Keep humidity between 30 and 50 percent to stop mold and dust mites, vacuum weekly with a "
                 "HEPA vacuum, and skip indoor smoking, strong air fresheners and scented candles. A HEPA purifier "
                 "in the bedroom helps if you have allergies."]},
    {"id": "home.eco.insulation_worth",
     "any": ["insulat*"],
     "also": [["attic", "loft", "roof", "walls", "wall", "basement", "crawl space", "garage", "house", "home"],
              ["worth it", "worth", "should i", "do i need", "how much", "enough", "add", "adding", "more",
               "benefit*", "save", "savings", "pay off", "pay for itself", "good idea"]],
     "not": ["pipe*", "wire*", "wiring", "electrical", "cup", "mug", "bottle", "jacket", "coat", "clothes",
             "clothing", "sleeping bag*", "tent", "conductor*", "science", "experiment", "types of", "kinds of",
             "how much does", "how much will", "cost to", "dog house", "doghouse", "chicken coop", "shed"],
     "answers": ["Usually, yes: attic insulation is one of the best-value energy upgrades, since heat rises and a "
                 "poorly insulated attic loses a lot of it, and it often pays for itself within a few years. If the "
                 "insulation is level with or below the tops of the floor joists, add more; US guidance is R-38 to "
                 "R-60 for most climates, roughly 30 to 50 cm (12 to 20 inches) of blown fiberglass or cellulose. "
                 "Seal air leaks around lights, pipes and the hatch first."]},
    {"id": "home.eco.energy_audit",
     "any": ["energy audit*", "home energy audit*", "energy assessment*", "home energy assessment*",
             "energy inspection*", "blower door"],
     "answers": ["A home energy audit is a top-to-bottom check of where your house wastes energy. An auditor looks "
                 "at insulation levels and air leaks, often with a blower door test (a big fan that depressurizes "
                 "the house to show up drafts) and a thermal camera, inspects the heating, cooling and water heater, "
                 "and reviews your bills, then gives you a ranked list of fixes. It takes 2 to 4 hours, and many "
                 "utilities offer free or discounted audits."]},
    {"id": "home.eco.dehumidifier_need",
     "any": ["dehumidifier*"],
     "also": [["need", "do i need", "should i get", "worth it", "worth", "help", "should i buy", "necessary",
               "benefit*", "good idea", "would it"]],
     "not": ["types of", "kinds of", "clean*", "noise*", "noisy", "not working", "not collecting", "humidifier or",
             "or a humidifier", "car"],
     "answers": ["You probably need one if the basement smells musty, feels damp or clammy, or has condensation on "
                 "pipes and windows, mold or mildew spots, or peeling paint. A cheap hygrometer settles it: indoor "
                 "humidity should be 30 to 50 percent, and above 60 percent a dehumidifier helps. A 35 to 50-pint "
                 "Energy Star model set to about 45 to 50 percent, draining to a floor drain, works for most "
                 "basements."]},
    {"id": "home.eco.dishwasher_features",
     "any": ["dishwasher*"],
     "also": [["features", "feature", "look for", "consider", "should i buy", "buying", "buy", "choose", "choosing",
               "pick", "shopping", "best"]],
     "not": ["not draining", "not cleaning", "smell*", "clean the", "cleaning the", "load*", "detergent", "pods",
             "leak*", "noise*", "broken", "error", "repair", "fix", "or hand", "by hand", "hand wash*", "types of",
             "kinds of", "dishwasher safe", "in the dishwasher", "put in"],
     "answers": ["Look for a quiet model, 44 dB or lower if it's near your living space, a third rack for cutlery and "
                 "utensils, an adjustable upper rack and fold-down tines for big pots, a stainless steel tub that "
                 "dries better, a soil sensor or auto cycle, and the Energy Star label. Measure the opening (most "
                 "are 24 inches, 60 cm, wide) and check your tallest plates fit; Bosch, Miele and KitchenAid are "
                 "known for reliable machines."]},
    {"id": "home.eco.tankless",
     "any": ["tankless", "on demand water heater*", "on-demand water heater*", "instant water heater*"],
     "also": [["water heater*", "hot water", "heater", "one", "worth it", "should i", "get", "pros", "cons", "better",
               "good idea"]],
     "not": ["toilet*", "fish", "aquarium"],
     "answers": ["A tankless heater is worth it if you plan to stay a while and use a moderate amount of hot water: "
                 "it heats water on demand, never runs out, saves roughly 10 to 30 percent on water heating and "
                 "lasts about 20 years, against 10 to 12 for a tank. The catches are a higher upfront cost, often "
                 "$1,000 or more extra installed, a possible gas line or electrical upgrade, and a short wait for "
                 "hot water. For a big family running several showers at once, a heat pump tank can be the better "
                 "buy."]},
]
