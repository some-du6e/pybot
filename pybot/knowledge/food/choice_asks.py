"""Food asks that want a choice made or a doubt settled, which got a bare fallback or a neighbour: corn or
flour tortillas (and which is lighter), the wine for coq au vin or beef bourguignon, whether a juicer is
worth buying, juice without a juicer, whether meal planning saves money, and gazpacho at home.

Each entry needs its food word plus a word for the ask, so the general lists keep the plain asks.
"""

ENTRIES = [
    {"id": "food.tortillas.corn_or_flour",
     "any": ["corn or flour", "flour or corn", "corn vs flour", "corn versus flour", "flour vs corn",
             "flour versus corn", "corn tortillas or flour", "flour tortillas or corn", "corn instead of flour",
             "flour instead of corn"],
     "also": [["tortilla", "tortillas", "taco", "tacos", "burrito", "burritos", "quesadilla", "quesadillas",
               "enchilada", "enchiladas", "fajita", "fajitas", "wrap", "wraps"]],
     "not": ["healthier", "healthy", "calorie*", "carb*", "nutrition*", "diet", "weight", "gluten", "flour tortilla recipe",
             "masa", "starch", "cornstarch", "thicken*", "gravy", "batter", "dredg*"],
     "answers": ["For street-style tacos like carnitas, al pastor or fish, go with corn: they're the traditional "
                 "pick, with an earthy flavor, and taquerias warm them and double them up so they don't tear. Flour "
                 "tortillas are softer and sturdier, so they win for burritos, quesadillas, fajitas and Tex-Mex "
                 "tacos with lots of fillings."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.tortillas.lighter",
     "any": ["corn tortilla*", "flour tortilla*"],
     "also": [["healthier", "healthy", "better for you", "calorie*", "carb*", "lighter", "nutrition*", "fiber",
               "gluten free", "gluten-free", "for weight loss", "on a diet"]],
     "not": ["chip", "chips", "soup", "espanola", "spanish", "dog", "dogs", "cat", "cats", "baby", "toddler",
             "filling", "fillings", "topping*", "recipe*", "wrap ideas"],
     "answers": ["Corn tortillas are usually the lighter pick: two small ones have about 100 calories and a few grams "
                 "of fiber, while one large flour tortilla has 150 to 200 calories and more fat and sodium. Corn "
                 "is also a whole grain and naturally gluten-free; if you prefer flour, whole-wheat tortillas add "
                 "fiber."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.french.coq_au_vin_wine",
     "any": ["coq au vin"],
     "also": [["wine", "wines", "red", "pinot", "burgundy", "bottle", "drink", "pair*", "serve with"]],
     "not": ["without wine", "no wine", "non alcoholic", "substitut*", "instead of wine", "replace*", "kids"],
     "answers": ["Cook it and serve it with the same kind of dry red: a red Burgundy (Pinot Noir) is the classic, and "
                 "a Beaujolais or a Côtes du Rhône works just as well for less money. Use a wine you'd happily "
                 "drink, about a bottle for a whole chicken, and skip anything labeled 'cooking wine', which is "
                 "salty."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.french.bourguignon_wine",
     "any": ["bourguignon", "beef burgundy", "boeuf bourguignon", "beef bourguignon"],
     "also": [["wine", "wines", "red", "pinot", "burgundy", "bottle", "drink", "pair*", "serve with"]],
     "not": ["without wine", "no wine", "non alcoholic", "substitut*", "instead of wine", "replace*", "kids"],
     "answers": ["A red Burgundy (Pinot Noir) is the traditional wine for beef bourguignon, both in the pot and in the "
                 "glass. Any dry, medium-bodied red you'd drink, such as a Côtes du Rhône, Merlot or Chianti, works "
                 "too; you need about a bottle for 3 pounds (1.4 kg) of beef."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.juicing.which_juicer",
     "any": ["juicer", "juicers"],
     "also": [["expensive", "worth it", "worth buying", "worth the money", "do i need", "need a", "cheap",
               "budget", "which juicer", "what juicer", "what kind of juicer", "what type of juicer",
               "best juicer", "good juicer", "buy", "buying", "masticating", "centrifugal", "cold press*",
               "slow juicer"]],
     "not": ["clean*", "wash*", "dishwasher", "recipe*", "combo*", "pulp"],
     "answers": ["You don't need an expensive one. A centrifugal juicer for $50 to $100 is fast and fine for apples, "
                 "carrots and citrus. A masticating, or cold-press, juicer at $150 to $400 gets more juice out of "
                 "leafy greens and ginger and runs quieter, so it only pays off if you juice greens often. For "
                 "orange juice alone, a $20 citrus press does the job."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.juicing.no_juicer",
     "any": ["juice", "juices", "juicing"],
     "also": [["without a juicer", "no juicer", "do not have a juicer", "do not own a juicer", "without juicer",
               "in a blender", "with a blender", "using a blender", "in my blender", "with my blender",
               "by hand"]],
     "not": ["smoothie*", "lemon juice", "lime juice", "dog", "dogs"],
     "answers": ["Blend chopped fruit or vegetables with a splash of water until smooth, about a cup of water to 3 or "
                 "4 cups of produce, then pour it through a fine sieve, cheesecloth or a nut-milk bag and squeeze "
                 "out the juice. For citrus, just halve the fruit and squeeze it by hand or over a fork."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.grocery.meal_planning_saves",
     "any": ["meal plan", "meal plans", "meal planning", "planning meals", "planning my meals", "plan meals",
             "plan my meals", "plan our meals", "planning our meals", "plan out meals", "plan out my meals"],
     "also": [["save money", "saves money", "saving money", "save on groceries", "cheaper", "spend less",
               "spending less", "worth it", "really help", "really save", "actually save", "actually help",
               "does it help", "cut my grocery", "cut our grocery", "lower my grocery", "grocery bill",
               "food budget", "grocery budget"]],
     "not": ["app", "apps", "template*", "printable", "diabet*", "keto", "weight loss", "lose weight", "baby",
             "toddler", "dog", "dogs", "how do i", "how can i", "how should i", "how to", "how do you",
             "tips", "where do i start", "best way", "ways to", "help me", "on a budget", "on a tight"],
     "answers": ["Yes, for most people it does: a plan for the week means you buy only what you'll cook, which cuts "
                 "impulse buys, takeout on tired nights and food that spoils in the fridge. It works best if you "
                 "check what you already have first, build meals around what's on sale, and reuse ingredients, so "
                 "a roast chicken becomes tacos and then soup."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.grocery.meal_plan_budget",
     "any": ["meal plan", "meal plans", "meal planning", "planning meals", "planning my meals", "plan meals",
             "plan my meals", "plan our meals", "planning our meals", "plan out meals", "plan out my meals",
             "plan the week", "plan a week of meals", "weekly meal plan"],
     "also": [["save money", "saving money", "save on groceries", "budget", "cheap", "cheaply", "frugal",
               "spend less", "grocery bill", "on a budget", "tight budget", "affordable", "inexpensive"]],
     "not": ["app", "apps", "template*", "printable", "diabet*", "keto", "baby", "toddler", "dog", "dogs",
             "does meal planning", "does it", "is it worth", "is meal planning worth", "really", "actually"],
     "answers": ["Check what's already in your fridge and pantry, then pick 4 or 5 dinners for the week around what's "
                 "on sale in the store's flyer. Choose recipes that share ingredients, so one bag of spinach or a "
                 "family pack of chicken covers several meals, plan a leftovers night, and write the list by store "
                 "section so you buy only what the plan needs."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.spanish.gazpacho",
     "any": ["gazpacho"],
     "also": [["make", "making", "recipe", "prepare", "how do i", "how to", "how can i", "at home", "homemade"]],
     "not": ["restaurant", "near me", "calories", "dog", "dogs"],
     "answers": ["Blend 2 pounds (900 g) of ripe tomatoes with a cucumber, a red bell pepper, a small piece of onion, "
                 "a garlic clove, a slice of day-old bread, 3 tablespoons of olive oil, a tablespoon of sherry "
                 "vinegar and salt until smooth. Chill it for at least 2 hours and serve it cold with a drizzle "
                 "of olive oil and diced cucumber on top."],
     "ask": "",
     "weight": 0.15},
]
