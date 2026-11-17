"""Kitchen basics that had no entry and fell to a fallback or to a nearby entry's answer: telling
when frying oil is ready, homemade breadcrumbs, adding heat to a dish,
creaming butter and sugar, folding, blanching, glass dishes in the oven, common cooking and baking
mistakes, first bakes for a beginner, kinds of sugar and salt (and swapping table for kosher salt),
starting to meal prep, foil or wax paper in place of parchment, baking without the right pan,
soaking dried beans, the healthiest way to cook chicken, the secret to a good burger, cooking for
one, how much a pinch or a dash is, and homemade vegetable stock.

Each entry names its food or tool in `any` and the ask in `also`, and keeps out the other senses
of its words (car oil, folding laundry, spicing up a relationship, feeding ducks).
"""

from ._shared import NOT_FOOD_FOR, is_yesno

_SWAP = ["instead", "substitute", "substituting", "sub", "swap", "replace", "replacement", "alternative",
         "do not have", "did not have", "only have", "out of", "ran out", "run out", "without", "no"]
_BAKE = ["bake", "baking", "baker", "bakers", "baked"]
_GRILL = ["grill", "grilled", "grilling", "griller", "bbq", "barbecue", "barbecuing", "charcoal", "smoker"]
_NOT_PLACES = ["restaurant", "restaurants", "near me", "in town", "where can i", "where to get", "place", "places",
               "spot", "spots", "chain", "fast food", "drive through", "delivery", "order"]


def _salt(turn, ctx):
    if turn.has_any(("instead", "substitute", "swap", "replace", "only have", "do not have", "out of", "use table",
                     "use kosher", "same as", "same thing", "interchangeable")):
        return ("Yes, just use less: table salt is much finer, so a teaspoon of it is about twice as salty as a "
                "teaspoon of Diamond Crystal kosher salt and a bit saltier than Morton kosher. Use about half the amount "
                "(three-quarters for Morton), then taste at the end and add more if it needs it. By weight they're the "
                "same, so a recipe in grams needs no change.")
    return ("The main cooking salts are table salt, fine and often iodized, good for baking; kosher salt, with coarse "
            "flakes that are easy to pinch, the favorite for seasoning while you cook; sea salt, fine or coarse, made "
            "from evaporated seawater; and flaky finishing salts like Maldon for sprinkling on at the end. Pink "
            "Himalayan salt is a rock salt tinted by minerals and is used the same way.")


def _parchment(turn, ctx):
    if turn.has_any(("wax paper", "waxed paper", "wax")):
        return ("Not in the oven: wax paper's coating melts and can smoke, and the paper can catch fire. Use foil, "
                "lightly greased, a silicone baking mat, or just grease and flour the pan instead. Wax paper is fine "
                "for no-bake jobs like lining a counter, rolling out dough or wrapping sandwiches.")
    return ("Yes, for most baking: lightly grease the foil, or use a silicone baking mat or a well-greased pan instead. "
            "Foil conducts heat well, so cookie bottoms brown a little faster; check them a couple of minutes early. "
            "Skip wax paper in the oven, since its coating melts and smokes. Parchment is the only one that's both "
            "non-stick and oven-safe on its own.")


def _pan_swap(turn, ctx):
    text = ("Any oven-safe dish of about the same size works: a 9 inch round holds about the same as an 8 inch "
            "square, a 9 by 13 inch recipe fills two 9 inch rounds, and a cast-iron skillet or glass baking dish "
            "does fine too. Grease it well, fill it only half to two-thirds full, and adjust the time: shallower "
            "batter bakes faster and deeper batter slower, so start checking with a toothpick 10 minutes early.")
    return ("Yes, it should work. " + text) if is_yesno(turn) else text


ENTRIES = [
    {"id": "cooking.basics.oil_ready",
     "any": ["hot enough", "how hot", "is ready", "oil ready", "be ready", "right temperature", "the right temp",
             "too hot", "smoking hot", "shimmer", "shimmers", "shimmering", "ready to fry", "ready for frying"],
     "also": [["oil", "oils", "the oil", "frying oil", "cooking oil"]],
     "not": NOT_FOOD_FOR + ["car", "engine", "motor", "oil change", "essential oil", "essential oils", "massage",
                            "skin", "hair", "smoke point", "smoking point", "which oil", "what oil", "best oil",
                            "type of oil", "kind of oil", "air fryer", "heater", "furnace", "radiator", "lamp"],
     "answers": ["Frying oil is ready at 350 to 375 F (175 to 190 C), and a clip-on thermometer is the surest check. "
                 "Without one, dip the end of a wooden spoon in: a steady stream of small bubbles around it means it's "
                 "ready, and a cube of bread should turn golden in about 60 seconds. If the oil smokes, it's too hot. "
                 "For sauteing, the oil is ready when it shimmers and flows easily across the pan."]},

    {"id": "cooking.basics.breadcrumbs",
     "any": ["breadcrumbs", "bread crumbs", "breadcrumb", "bread crumb", "panko"],
     "also": [["make", "making", "homemade", "my own", "own", "how do i", "how to", "from scratch", "stale bread",
               "old bread", "leftover bread", "day old"]],
     "not": NOT_FOOD_FOR + ["instead of", "substitute", "replace", "do not have", "out of", "no breadcrumbs",
                            "website", "navigation", "menu", "trail", "duck", "ducks", "bird", "birds", "gluten"],
     "answers": ["Tear day-old or stale bread into pieces and pulse it in a food processor or blender into crumbs; for "
                 "soft, fresh crumbs, that's all. For dry crumbs, spread them on a baking sheet and bake at 300 F "
                 "(150 C) for 10 to 15 minutes, stirring once, until dry and lightly golden. Season them with salt, "
                 "garlic powder and dried Italian herbs if you like, and freeze extra for up to 3 months."]},

    {"id": "cooking.basics.add_heat",
     "any": ["spicier", "more spicy", "more heat", "add heat", "some heat", "a kick", "more kick", "extra heat",
             "spice it up", "spice up", "spicy enough", "more of a kick", "hotter and spicier"],
     "also": [["food", "dish", "dishes", "meal", "meals", "cooking", "chili", "curry", "sauce", "soup", "recipe",
               "recipes", "salsa", "stew", "pasta", "tacos", "wings", "eggs", "dinner", "marinade", "stir fry",
               "beans", "rice", "noodles"]],
     "not": NOT_FOOD_FOR + ["relationship", "marriage", "love life", "bedroom", "sex", "romance", "date night",
                            "room", "wardrobe", "outfit", "outfits", "weather", "too spicy", "less spicy", "make it milder",
                            "more mild", "tone down", "cool down", "calm down"],
     "answers": ["Add heat in layers: cook fresh chilies like jalapeno or serrano, or a pinch of red pepper flakes or "
                 "cayenne, in the oil at the start so the heat spreads through the dish, then finish with hot sauce, "
                 "chili oil or sriracha to taste. Black pepper, fresh ginger, mustard and horseradish add a different "
                 "kind of kick. Go a little at a time: you can always add heat, but you can't take it out."]},

    {"id": "cooking.basics.creaming",
     "any": ["cream", "creaming", "creamed"],
     "also": [["butter"], ["sugar", "sugars"]],
     "not": NOT_FOOD_FOR + ["heavy cream", "sour cream", "ice cream", "whipped cream", "cream cheese", "buttercream",
                            "cream of", "cream sauce", "creamer", "whipping cream", "double cream", "single cream",
                            "cream instead", "instead of cream", "skin", "face", "lotion", "creamed corn",
                            "creamed spinach", "clotted cream", "sunscreen"],
     "answers": ["Creaming means beating softened butter and sugar together until the mix turns pale, light and "
                 "fluffy, about 3 to 5 minutes with a mixer on medium speed. The sugar crystals cut tiny air pockets "
                 "into the butter, and those expand in the oven to help cakes and cookies rise and stay tender. Use "
                 "butter that's soft but still cool, around 65 F (18 C): it should dent when pressed but not look "
                 "greasy."]},

    {"id": "cooking.basics.folding",
     "any": ["fold", "folding", "fold in", "folded in", "fold together", "folding in"],
     "also": [["batter", "ingredients", "flour", "whipped cream", "chocolate chips", "blueberries", "berries",
               "mixture", "recipe", "cake", "mousse", "souffle", "spatula", "gently", "dry ingredients",
               "wet ingredients", "cheese", "baking", "bake", "cookie dough", "nuts"]],
     "not": NOT_FOOD_FOR + ["laundry", "clothes", "shirt", "shirts", "towel", "towels", "sheet", "sheets",
                            "fitted sheet", "paper", "origami", "napkin", "napkins", "chair", "chairs", "table",
                            "stroller", "poker", "bike", "phone", "map", "business", "company", "egg white",
                            "egg whites", "meringue", "puff pastry", "croissant", "croissants", "dumpling",
                            "dumplings", "wonton", "wontons", "burrito", "burritos", "tortilla", "omelet", "omelette",
                            "crepe", "crepes"],
     "answers": ["Folding is gently combining a light, airy mixture, like whipped cream or beaten egg whites, with a "
                 "heavier one so it keeps its air. Use a rubber spatula: cut down through the middle, sweep along the "
                 "bottom of the bowl and up the side, turn the bowl a quarter and repeat, stopping as soon as no "
                 "streaks remain. Stirring or whisking instead knocks the air out and leaves a cake or mousse flat."]},

    {"id": "cooking.basics.blanching",
     "any": ["blanch", "blanched", "blanching"],
     "also": [["vegetable", "vegetables", "veggie", "veggies", "green beans", "broccoli", "almonds", "tomatoes",
               "tomato", "peaches", "asparagus", "peas", "carrots", "spinach", "kale", "cauliflower",
               "brussels sprouts", "potatoes", "fries", "corn", "greens", "freeze", "freezing", "mean", "means",
               "what is", "how do i", "how to", "why", "cooking", "recipe"]],
     "not": NOT_FOOD_FOR + ["hair", "skin", "face", "teeth", "fear", "shock"],
     "answers": ["Blanching means boiling food briefly, usually 1 to 3 minutes, then plunging it straight into ice "
                 "water to stop the cooking. It keeps vegetables like green beans, broccoli and asparagus bright green "
                 "and crisp-tender, and it's the step to do before freezing them so they keep their color and "
                 "texture. It also loosens the skins of tomatoes and peaches, which then slip right off."]},

    {"id": "cooking.basics.glass_in_oven",
     "any": ["glass", "pyrex", "glass dish", "glass baking dish", "glass pan", "glass casserole", "glass bowl",
             "glass dishes", "glassware", "glass container", "glass containers"],
     "also": [["oven", "ovens", "bake", "baking", "oven safe", "oven proof", "ovenproof", "broiler"]],
     "not": NOT_FOOD_FOR + ["glasses", "eyeglasses", "wine glass", "wine glasses", "window", "windows",
                            "oven door", "glass door", "glass top", "glass stove", "glass cooktop", "cooktop",
                            "clean", "cleaning", "scratch", "scratches", "stain", "stains", "recycle", "recycling",
                            "microwave"],
     "answers": ["Yes, if it's oven-safe glass like Pyrex, which is marked on the bottom. What breaks glass is a sudden "
                 "temperature change, so put it into a preheated oven at room temperature, not straight from the fridge "
                 "or freezer, never add cold liquid to a hot dish, and keep it off the stovetop and away from the "
                 "broiler. Glass holds heat longer than metal, so many bakers lower the oven by 25 F (about 15 C)."]},

    {"id": "cooking.basics.cooking_mistakes",
     "any": ["mistakes", "errors", "pitfalls", "common mistake", "biggest mistake", "worst mistake"],
     "also": [["cooking", "cook", "cooks", "kitchen", "chef", "chefs", "home cooks", "new cooks", "beginner cooks",
               "learning to cook", "in the kitchen"]],
     "not": NOT_FOOD_FOR + _BAKE + ["cake", "cakes", "cookies", "bread", "steak", "rice", "pasta", "eggs",
                                    "career", "job", "interview", "resume", "business", "money", "driving"],
     "answers": ["The big ones are not reading the whole recipe before you start, adding food to a pan that isn't hot "
                 "yet, and crowding the pan, which steams food instead of browning it. Beginners also under-season, "
                 "so taste as you go and add salt a little at a time; work with a dull knife, which slips more than a "
                 "sharp one; and cut into meat straight away instead of letting it rest for 5 to 10 minutes."]},

    {"id": "cooking.basics.baking_mistakes",
     "any": ["mistakes", "errors", "pitfalls", "common mistake", "biggest mistake"],
     "also": [_BAKE + ["cake", "cakes", "cookies", "muffins", "pastry"]],
     "not": NOT_FOOD_FOR + ["bread machine", "sourdough", "career", "job", "business"],
     "answers": ["The most common is measuring flour by scooping it, which packs in up to a quarter too much: spoon it "
                 "into the cup and level it, or weigh it. Others are using cold butter and eggs when the recipe wants "
                 "room temperature, overmixing once the flour goes in, which makes cakes tough, and opening the oven "
                 "door too early. An oven thermometer helps too, since many ovens run 25 F (15 C) off."]},

    {"id": "cooking.basics.beginner_baking",
     "any": ["beginner baker", "beginner bakers", "new baker", "novice baker", "first time baking", "never baked",
             "start baking", "started baking", "learn to bake", "learning to bake", "learn how to bake",
             "getting into baking", "baking for beginners", "beginner baking", "new to baking", "easy to bake",
             "easiest thing to bake", "easiest things to bake", "simple to bake", "easy things to bake",
             "easy baking recipe", "easy baking recipes", "simple baking recipe", "simple baking recipes"],
     "also": [["recipe", "recipes", "try", "make", "first", "start with", "what should i", "ideas", "idea", "suggest",
               "suggestion", "suggestions", "good", "easy", "simple", "things", "something", "what to bake",
               "what can i"]],
     "not": NOT_FOOD_FOR + ["tools", "tool", "equipment", "utensils", "supplies", "gear", "need to buy", "pans",
                            "mixer", "essentials", "gadgets", "bread", "sourdough", "decorate", "decorating", "pie crust", "macarons", "cheesecake",
                            "temperature", "how long", "chicken", "fish", "salmon", "potato", "potatoes",
                            "vegetables", "class", "classes", "course", "courses", "show", "shows"],
     "answers": ["Start with forgiving recipes that need no special skills: chocolate chip cookies, brownies, banana "
                 "bread, blueberry muffins and a simple loaf cake. Quick breads like banana bread are just stirred "
                 "together, and they teach the basics: measuring carefully, preheating the oven and testing doneness "
                 "with a toothpick. Once those feel easy, try scones or a sheet cake, then a yeast bread."]},

    {"id": "cooking.basics.sugar_types",
     "any": ["types of sugar", "kinds of sugar", "type of sugar", "kind of sugar", "different sugars", "sugars",
             "sugar types", "which sugar", "what sugar"],
     "also": [_BAKE + ["cooking", "cook", "recipe", "recipes", "cake", "cakes", "cookies", "dessert", "desserts",
                       "pantry", "kitchen", "frosting"]],
     "not": NOT_FOOD_FOR + ["blood sugar", "diabetes", "diabetic", "glucose", "fructose", "sugar free", "artificial",
                            "sweetener", "sweeteners", "less sugar", "reduce", "cut down", "cut back", "health",
                            "healthy", "healthier", "healthiest", "calories", "added sugars"],
     "answers": ["The main baking sugars are granulated white sugar, the all-rounder for cakes and cookies; brown sugar, "
                 "white sugar with molasses, which adds moisture, chew and a caramel taste (dark brown has more); "
                 "powdered or confectioners' sugar, ground fine with a little cornstarch, for frosting and glazes; and "
                 "caster or superfine sugar, which dissolves fast in meringues. Coarse turbinado or demerara is for "
                 "sprinkling on top."]},

    {"id": "cooking.basics.salt_types",
     "any": ["types of salt", "kinds of salt", "type of salt", "kind of salt", "different salts", "salts",
             "kosher salt", "sea salt", "table salt", "flaky salt", "iodized salt", "himalayan salt", "pink salt",
             "which salt", "what salt"],
     "also": [["types", "kinds", "type", "kind", "different", "difference", "instead", "substitute", "swap",
               "replace", "only have", "do not have", "out of", "which", "what", "best", "same", "use"]],
     "not": NOT_FOOD_FOR + ["bath", "epsom", "road", "roads", "driveway", "sidewalk", "ice", "snow", "pool",
                            "water softener", "gargle", "nasal", "lamp", "blood pressure", "sodium intake",
                            "too much salt", "too salty", "less salt", "salt water", "saltwater", "aquarium",
                            "fish tank", "brine", "brining", "scrub", "spray", "how much salt"],
     "answers": [_salt]},

    {"id": "cooking.basics.meal_prep_start",
     "any": ["meal prep", "meal prepping", "prep meals", "prepping meals", "prep my meals", "meal preparation"],
     "also": [["start", "starting", "started", "begin", "beginning", "beginner", "beginners", "get started",
               "new to", "how do i", "how to", "tips", "where", "first time", "basics", "how does", "never"]],
     "not": NOT_FOOD_FOR + ["container", "containers", "freezer", "freeze", "how long", "last", "fridge", "keto",
                            "service", "services", "delivery", "kit", "kits", "app", "apps", "vegan", "vegetarian",
                            "weight loss", "lose weight", "muscle", "bulk", "bulking"],
     "answers": ["Start small: pick one prep day, like Sunday, and two or three recipes that reheat well, such as chili, "
                 "a curry or chicken with roasted vegetables. Cook a batch of a protein, a grain like rice or quinoa "
                 "and a tray of roasted vegetables, then portion them into containers for 3 to 4 days of lunches or "
                 "dinners, since cooked food keeps about 4 days in the fridge. Freeze anything meant for later in the "
                 "week."]},

    {"id": "cooking.basics.parchment_swap",
     "any": ["parchment", "parchment paper", "baking paper"],
     "also": [_SWAP + ["foil", "aluminum foil", "tin foil", "wax paper", "waxed paper"]],
     "not": NOT_FOOD_FOR + ["craft", "crafts", "art", "printer", "printing", "writing", "calligraphy", "scroll",
                            "difference", "vs", "versus"],
     "answers": [_parchment]},

    {"id": "cooking.basics.pan_swap",
     "any": ["cake pan", "cake pans", "cake tin", "cake tins", "loaf pan", "loaf tin", "springform",
             "springform pan", "bundt pan", "round pan", "square pan", "9x13", "9 x 13", "baking pan", "baking tin",
             "right pan", "right size pan", "the right size"],
     "also": [_SWAP, ["use", "bake", "baking", "make", "what else", "what can i", "cake", "bread", "brownies",
                      "cornbread", "cheesecake", "pie", "work", "in"]],
     "not": NOT_FOOD_FOR + ["muffin", "muffins", "cupcake", "cupcakes", "lasagna", "stick", "sticking", "stuck",
                            "grease", "greasing", "clean", "cleaning"],
     "answers": [_pan_swap]},

    {"id": "cooking.basics.soak_beans",
     "any": ["soak", "soaking", "soaked", "presoak", "pre soak", "soak them", "soak it"],
     "also": [["beans", "bean", "chickpeas", "garbanzo", "garbanzos", "black beans", "pinto beans", "kidney beans",
               "navy beans", "cannellini", "legumes"]],
     "not": NOT_FOOD_FOR + ["canned", "nuts", "almonds", "cashews", "rice", "oats", "chia", "seeds", "feet", "bath",
                            "tub", "dishes", "the pan", "a pan", "pans", "burnt pot", "burned pot", "the pot",
                            "a pot", "clothes", "laundry", "stain", "coffee",
                            "green beans", "lentils", "lentil"],
     "answers": ["Soaking helps but isn't essential: soak dried beans overnight in plenty of cold water, or cover them "
                 "with boiling water for an hour as a quick soak, and they cook more evenly in about 1 to 1 1/2 hours "
                 "and are a little easier to digest. Unsoaked beans just take 30 to 60 minutes longer. Lentils and "
                 "split peas never need soaking, and always boil red kidney beans hard for 10 minutes to destroy a "
                 "natural toxin."]},

    {"id": "cooking.basics.healthy_chicken",
     "any": ["chicken", "chicken breast", "chicken breasts", "chicken thighs"],
     "also": [["healthiest", "healthy", "healthier", "low fat", "low calorie", "lean", "lighter"],
              ["cook", "cooking", "cooked", "make", "making", "prepare", "preparing", "way", "ways", "method",
               "methods"]],
     "not": NOT_FOOD_FOR + ["fried chicken", "fry", "frying", "nuggets", "wings", "eat chicken", "protein",
                            "calories in", "how many calories", "salad", "soup", "recipe ideas", "dinner ideas",
                            "meal ideas", "ideas", "chickens", "backyard", "coop", "eggs"],
     "answers": ["Bake, grill, poach or air-fry it, since those need little or no added fat. Skinless breast is the "
                 "leanest cut, while thighs stay juicier for only a little more fat. For flavor without extra "
                 "calories, marinate it in lemon, garlic, yogurt or herbs, and cook it just to 165 F (74 C) so it "
                 "stays moist. Poaching in gently simmering broth for 12 to 15 minutes is the most foolproof."]},

    {"id": "cooking.basics.burger_secret",
     "any": ["good burger", "good burgers", "great burger", "great burgers", "perfect burger", "perfect burgers",
             "best burger", "best burgers", "juicy burger", "juicy burgers", "juicier burgers", "juiciest burger",
             "tasty burger", "tasty burgers", "homemade burger", "homemade burgers", "good hamburger",
             "perfect hamburger", "best hamburger", "juicy hamburger", "homemade hamburgers"],
     "also": [["secret", "secrets", "tips", "tip", "trick", "tricks", "how do i", "how to", "make", "making",
               "what makes", "key"]],
     "not": NOT_FOOD_FOR + _GRILL + _NOT_PLACES + ["veggie", "vegan", "plant based", "beyond", "impossible",
                                                   "toppings", "topping", "sides", "side dish", "calories"],
     "answers": ["Start with 80/20 ground chuck, since the fat keeps it juicy, and handle it as little as possible: "
                 "shape loose patties a little wider than the bun, press a shallow dimple in the center so they stay "
                 "flat, and salt them only just before cooking. Sear them in a very hot cast-iron pan, about 4 "
                 "minutes a side for medium, flip once and never press them down. Toast the buns while the patties "
                 "rest for a minute."]},

    {"id": "cooking.basics.cooking_for_one",
     "any": ["cooking for one", "cook for one", "cooking for myself", "cook for myself", "cooking just for me",
             "cook just for me", "cooking for 1", "for one person", "single serving", "single servings",
             "single portion", "single portions", "small portions", "smaller portions", "just for myself",
             "cooking for just me", "cooking alone", "live alone", "living alone", "live by myself"],
     "also": [["cook", "cooking", "meal", "meals", "recipe", "recipes", "dinner", "dinners", "groceries", "grocery",
               "leftovers", "food"]],
     "not": NOT_FOOD_FOR + ["portion size", "portion sizes", "how much should i eat", "overeat", "overeating",
                            "lose weight", "weight loss", "diet", "lonely", "loneliness"],
     "answers": ["Cook once, eat twice: make a full recipe of something that reheats well, like chili, soup, curry or a "
                 "pasta bake, and freeze single portions for nights you don't feel like cooking. Halve recipes for "
                 "things that don't keep, like fish or stir-fries, buy loose produce and bulk-bin grains so you get "
                 "just what you need, and keep eggs and frozen vegetables on hand for quick meals."]},

    {"id": "cooking.basics.pinch_dash",
     "any": ["pinch", "pinches", "dash", "dashes", "smidgen"],
     "also": [["how much", "how many", "what is", "mean", "means", "measure", "measurement", "measurements",
               "amount", "equal", "equals", "teaspoon", "teaspoons", "tsp"],
              ["recipe", "recipes", "salt", "pepper", "spice", "spices", "cooking", "baking", "cook", "bake",
               "teaspoon", "teaspoons", "tsp", "hot sauce", "vanilla", "seasoning", "sugar", "cinnamon", "nutmeg",
               "cayenne", "bitters"]],
     "not": NOT_FOOD_FOR + ["pinched", "pinching", "pinch me", "in a pinch", "nerve", "dash cam", "dashboard",
                            "doordash", "meter", "metre", "sprint", "em dash", "en dash", "hyphen", "punctuation",
                            "morse", "difference", "vs", "versus"],
     "answers": ["A pinch is about 1/16 teaspoon (roughly 0.3 ml), the amount you can hold between your thumb and "
                 "forefinger, and a dash is a little more, about 1/8 teaspoon, often a quick shake of a liquid like hot "
                 "sauce or bitters. Both just mean a little: add it, taste and adjust. A smidgen is half a pinch."]},

    {"id": "cooking.basics.vegetable_stock",
     "any": ["vegetable stock", "veggie stock", "vegetable broth", "veggie broth", "veg stock"],
     "also": [["make", "making", "homemade", "how do i", "how to", "recipe", "from scratch", "scraps", "my own"]],
     "not": NOT_FOOD_FOR + ["instead", "substitute", "store bought", "buy", "brand", "cube", "cubes", "bouillon",
                            "freeze", "freezer", "last", "keep"],
     "answers": ["Simmer a roughly chopped onion, 2 carrots, 2 celery sticks, a few garlic cloves, a handful of "
                 "mushrooms and parsley stems, a bay leaf and some peppercorns in about 2 liters (8 cups) of cold water "
                 "for 45 minutes to an hour, then strain. A freezer bag of saved scraps, like onion ends, carrot peels "
                 "and herb stems, works too; leave out cabbage and broccoli, which turn it bitter."]},
]
