"""Frying and stovetop cooking: which oil to fry with, smoke points, olive oil, deep-frying, reusing
oil, stir-fry, searing, pan steak and chicken, fried rice, fried eggs, sautéing and air fryers.

Note: accented letters split words in normalization, so "sauté" arrives as "saut".
"""

from ._shared import NOT_FOOD_FOR, has, is_yesno

FRY = ["fry", "fried", "frying", "fries", "deep fry", "deep frying", "deep fried", "fritter", "fritters",
       "tempura", "doughnuts", "donuts", "french fries"]
NOT_OIL = ["car", "cars", "engine", "motor", "oil change", "essential", "essential oils", "hair", "skin", "face",
           "massage", "painting", "paint", "lamp", "fish oil", "cod liver"]
NOT_GRILL = ["grill", "grilled", "grilling", "grills", "bbq", "barbecue", "barbecuing"]


def _olive_oil(turn, ctx):
    lead = "Yes, you can. " if is_yesno(turn) else ""
    return lead + ("Extra virgin olive oil starts smoking around 375 to 405 F (190 to 205 C), which is plenty for "
                   "sautéing, pan-frying, roasting and even shallow frying, and it holds up well to heat. For "
                   "deep-frying or a very hot sear, a cheaper refined (\"light\") olive oil or a neutral oil like "
                   "canola or peanut is the better pick.")


def _reuse_oil(turn, ctx):
    if has(turn, ("dispose", "disposing", "disposal", "drain", "rid", "throw")):
        return ("Let used oil cool completely, then pour it into a sealable container (the bottle it came in, a jar or a "
                "milk carton) and put it in the trash, or take larger amounts to a recycling center that accepts "
                "cooking oil. Never pour it down the sink or toilet: it hardens in the pipes and causes clogs. "
                "If it's still clean, strain it and reuse it a few more times first.")
    lead = "Yes, frying oil" if is_yesno(turn) else "Frying oil"
    return lead + (" can be reused 3 or 4 times, a few more for fries and vegetables than for fish or breaded "
                   "chicken. Let it cool, strain it through a fine sieve or coffee filter, and store it covered in "
                   "a cool, dark place. Throw it out once it smells off, turns dark or foams, and keep separate oil "
                   "for fish so its flavor doesn't carry over.")


def _air_fryer_foil(turn, ctx):
    lead = "Yes, you can. " if is_yesno(turn) else ""
    return lead + ("Foil or parchment is fine in an air fryer as long as the food weighs it down, so it can't blow "
                   "up into the heating element, and you leave space around the edges for the hot air to move. "
                   "Never preheat with an empty liner inside, and skip foil for acidic foods like tomatoes or "
                   "citrus, which react with it.")


def _air_fryer_health(turn, ctx):
    lead = "Generally, yes. " if is_yesno(turn) else ""
    return lead + ("Air frying uses a teaspoon to a tablespoon of oil instead of a pot full, so air-fried fries or "
                   "chicken can have far less fat and fewer calories than deep-fried versions, often 70 to 80 "
                   "percent less fat. It's still only as healthy as what goes in the basket: vegetables, fish and "
                   "lean meat beat frozen breaded snacks.")


ENTRIES = [
    {"id": "cooking.fry.oil_choice",
     "any": ["oil", "oils", "cooking oil", "frying oil"],
     "also": [FRY],
     "not": NOT_OIL + ["healthy", "healthier", "healthiest", "unhealthy", "calories", "cholesterol", "heart", "diet",
                       "olive oil", "air fryer", "air fry", "air fried", "reuse", "re use", "reusing", "reused",
                       "dispose", "disposal", "smoke point", "smoking point", "fire", "grease fire", "stir fry",
                       "stir frying", "get rid of", "throw away", "throw out", "throw it out", "down the drain",
                       "down the sink", "used oil", "used frying oil", "old oil", "leftover oil"] + NOT_FOOD_FOR,
     "answers": ["Use a neutral oil with a high smoke point: peanut oil is the classic for fried chicken and fries, "
                 "and canola, vegetable, sunflower or rice bran oil work just as well for less money. Heat it to "
                 "about 350 F (175 C), 325 to 350 F for bone-in chicken and up to 375 F (190 C) for fries and "
                 "fish, and fry in small batches so the temperature doesn't crash. Drain on a wire rack so it "
                 "stays crisp."]},

    {"id": "cooking.fry.smoke_point",
     "any": ["smoke point", "smoke points", "smoking point", "smoking points", "oil smoking", "oil smokes",
             "oil is smoking", "oil starts smoking", "high heat oil", "oil for high heat", "oils for high heat",
             "oil burns", "oil burning", "burnt oil", "burning oil"],
     "not": NOT_OIL + NOT_FOOD_FOR,
     "answers": ["The smoke point is the temperature where an oil starts to break down, smoke and taste bitter. "
                 "Roughly: refined avocado oil about 520 F (270 C), refined peanut and sunflower oil about 450 F "
                 "(230 C), canola and vegetable oil 400 to 450 F (205 to 230 C), extra virgin olive oil 375 to "
                 "405 F (190 to 205 C) and butter 350 F (175 C). Use the high ones for searing and deep-frying, "
                 "and turn the heat down if your pan is smoking hard."]},

    {"id": "cooking.fry.olive_oil",
     "any": ["olive oil", "extra virgin", "evoo"],
     "also": [["fry", "frying", "fried", "cook", "cooking", "cook with", "high heat", "heat", "heating", "sear",
               "searing", "saute", "saut", "roast", "roasting", "smoke", "smoking", "burn", "deep fry", "stir fry"]],
     "not": NOT_OIL + ["ear", "ears", "dressing", "salad", "drizzle", "instead of butter", "substitute", "replace",
                       "baking", "bake", "health benefits", "benefits"] + NOT_FOOD_FOR,
     "answers": [_olive_oil]},

    {"id": "cooking.fry.deep_fry",
     "any": ["deep fry", "deep frying", "deep fried", "deep fryer", "deep fryers", "fry at home", "frying at home"],
     "not": ["oil", "oils", "air fryer", "healthy", "healthier", "unhealthy", "bad for you", "calories", "diet",
             "cholesterol", "heart", "turkey"] + NOT_FOOD_FOR,
     "answers": ["Use a heavy, deep pot filled no more than halfway with a neutral oil like peanut or canola, and "
                 "clip on a thermometer: most foods fry best at 350 to 375 F (175 to 190 C). Pat the food dry, lower "
                 "it in gently in small batches so the oil stays hot, and drain on a wire rack. Keep a lid nearby "
                 "and never put water on an oil fire: slide the lid on and turn off the heat."]},

    {"id": "cooking.fry.reuse_oil",
     "any": ["reuse", "re use", "reusing", "reused", "dispose", "disposing", "disposal", "get rid of",
             "throw away", "throw out", "throw it out", "pour down the drain", "down the drain", "down the sink",
             "used oil", "used frying oil", "old oil", "old frying oil", "leftover oil"],
     "also": [["oil", "oils", "frying oil", "cooking oil", "grease", "fat"]],
     "not": NOT_OIL + ["body fat", "belly fat", "lose fat"],
     "answers": [_reuse_oil]},

    {"id": "cooking.fry.stir_fry",
     "any": ["stir fry", "stir fries", "stir frying", "stir fried", "stirfry", "wok hei"],
     "also": [["heat", "hot", "pan", "wok", "skillet", "how", "tips", "best", "first time", "never", "technique",
               "make", "making", "cook", "cooking", "oil", "soggy", "mushy", "watery", "vegetables", "veggies",
               "chicken", "beef", "tofu", "shrimp", "properly", "right"]],
     "not": ["sauce", "sauces", "season a wok", "seasoning", "calories", "ideas", "vegetarian ideas", "recipe",
             "recipes", "restaurant", "takeout", "order", "delivery"] + NOT_FOOD_FOR,
     "answers": ["Get your wok or largest skillet very hot over high heat, until a drop of water sizzles away in a "
                 "second or two, then add a tablespoon or two of high-smoke-point oil like peanut or canola and "
                 "swirl it around. Chop everything before you start, sear the meat or tofu in small batches and "
                 "set it aside, then add vegetables hardest first (carrots and broccoli, then peppers and snap "
                 "peas), keep it all moving, and add the sauce in the last minute."]},

    {"id": "cooking.fry.stir_fry_sauce",
     "any": ["stir fry sauce", "stir fry sauces", "sauce for stir fry", "sauce for a stir fry",
             "sauce for my stir fry", "stir frying sauce"],
     "not": NOT_FOOD_FOR,
     "answers": ["A simple all-purpose stir-fry sauce: 3 tablespoons of soy sauce, 1 tablespoon each of rice "
                 "vinegar and honey or brown sugar, 1 teaspoon of sesame oil, a grated garlic clove and a teaspoon "
                 "of grated ginger, plus 1 teaspoon of cornstarch whisked into 1/4 cup (60 ml) of water or stock. "
                 "Pour it in during the last minute and toss until it turns glossy and thick."]},

    {"id": "cooking.fry.sear",
     "any": ["sear", "searing", "seared", "get a crust", "good crust", "brown crust", "golden crust",
             "brown the meat", "browning meat", "browning the meat", "brown meat"],
     "also": [["steak", "steaks", "meat", "beef", "chicken", "pork", "scallop", "scallops", "tuna", "roast", "lamb",
               "chop", "chops", "pan", "skillet", "salmon", "fish", "tofu", "duck"]],
     "not": NOT_GRILL + NOT_FOOD_FOR,
     "answers": ["For a deep brown sear, pat the meat completely dry and salt it, then heat a heavy pan (cast iron "
                 "or stainless steel) over medium-high to high heat until a thin film of oil shimmers and just "
                 "begins to smoke. Lay the meat in and leave it alone for 2 to 4 minutes, until it releases easily "
                 "from the pan, then flip. Don't crowd the pan, or the meat will steam instead of browning."]},

    {"id": "cooking.fry.steak",
     "any": ["steak", "steaks", "ribeye", "rib eye", "sirloin", "filet mignon", "strip steak", "new york strip",
             "t bone", "flank steak", "skirt steak"],
     "also": [["cook", "cooking", "cooked", "pan", "skillet", "cast iron", "medium rare", "medium", "rare",
               "well done", "how long", "temperature", "doneness", "perfect", "tender", "juicy", "tough", "sear",
               "searing", "stove", "stovetop"]],
     "not": NOT_GRILL + ["restaurant", "restaurants", "steakhouse", "near me", "order", "ordering", "sauce",
                         "marinade", "marinate", "price", "buy", "cut of", "best cut", "cuts", "side", "sides",
                         "side dish", "side dishes", "serve with", "goes with", "pair", "wine", "oven", "air fryer",
                         "sous vide"] + NOT_FOOD_FOR,
     "answers": ["Take the steak out of the fridge 30 minutes ahead, pat it dry and salt it generously. Sear it in a "
                 "very hot cast iron or heavy pan with a little high-smoke-point oil for about 3 to 4 minutes per "
                 "side for a 1 inch (2.5 cm) steak, adding butter, garlic and thyme to baste in the last minute. "
                 "Aim for 130 to 135 F (54 to 57 C) for medium-rare or 140 to 145 F (60 to 63 C) for medium, and "
                 "rest it 5 minutes before slicing."]},

    {"id": "cooking.fry.pan_chicken",
     "any": ["chicken breast", "chicken breasts", "chicken thigh", "chicken thighs", "chicken cutlet",
             "chicken cutlets", "chicken tenders"],
     "also": [["pan", "skillet", "stove", "stovetop", "stove top", "pan fry", "pan fried", "pan sear",
               "pan seared", "saute", "saut", "frying pan"]],
     "not": ["sheet pan", "oven", "bake", "baked", "baking", "roast", "roasted", "roasting", "air fryer",
             "deep fry", "deep fried"] + NOT_GRILL + NOT_FOOD_FOR,
     "answers": ["Pound the breasts to an even 3/4 inch (2 cm), pat them dry and season, then cook them in a little "
                 "oil in a hot skillet over medium-high heat for 5 to 7 minutes per side, without moving them, until "
                 "golden and 165 F (74 C) in the center. Thighs take about the same time and stay juicier. Let the "
                 "chicken rest 5 minutes before slicing so the juices stay in."]},

    {"id": "cooking.fry.pan_fish",
     "any": ["salmon", "salmon fillet", "salmon fillets", "fish fillet", "fish fillets", "cod", "tilapia", "halibut",
             "sea bass", "trout", "white fish", "fish"],
     "also": [["pan", "skillet", "stove", "stovetop", "stove top", "pan fry", "pan fried", "pan frying", "pan sear",
               "pan seared", "crispy skin", "frying pan"]],
     "not": ["fishing", "fish tank", "tank", "aquarium", "goldfish", "betta", "pond", "river", "oven", "bake",
             "baked", "baking", "deep fry", "deep fried", "batter", "battered", "fish and chips", "sheet pan",
             "air fryer"] + NOT_GRILL + NOT_FOOD_FOR,
     "answers": ["Pat the fillets very dry and season them, then heat a tablespoon of oil in a non-stick or "
                 "well-seasoned pan over medium-high heat until it shimmers. Lay the fish in skin side down, press it "
                 "flat for 10 seconds, and cook without moving it for 4 to 5 minutes, until the skin is crisp and the "
                 "flesh is opaque most of the way up, then flip for 1 to 2 minutes. It's done when it flakes easily, "
                 "about 145 F (63 C)."]},

    {"id": "cooking.fry.shrimp",
     "any": ["shrimp", "prawns", "prawn"],
     "also": [["cook", "cooking", "cooked", "how long", "pan", "saute", "saut", "grill", "grilling", "boil",
               "boiling", "overcook", "overcooked", "rubbery", "tough", "done", "devein", "peel", "peeling", "sear"]],
     "not": ["allergy", "allergic", "aquarium", "tank", "pet shrimp", "thaw", "thawing", "defrost", "frozen",
             "restaurant", "near me"] + NOT_FOOD_FOR,
     "answers": ["Shrimp cook in just a few minutes, so have everything else ready first. Pat them dry, then saute them "
                 "in a hot pan with a little oil or butter for 1 to 2 minutes per side (grill them about the same, or "
                 "boil them for 2 to 3 minutes), until they turn pink and opaque and curl into a loose C shape. A "
                 "tight O shape means they're overcooked and rubbery."]},

    {"id": "cooking.fry.sausages",
     "any": ["sausage", "sausages", "bratwurst", "brats", "hot dogs", "hot dog", "kielbasa", "italian sausage"],
     "also": [["cook", "cooking", "how long", "pan", "fry", "frying", "bake", "baking", "oven", "grill", "grilling",
               "boil", "boiling", "done", "pink", "temperature", "burst", "split", "splitting"]],
     "not": ["hot dog stand", "my dog", "your dog", "a dog", "the dog", "dog food", "eating contest", "calories",
             "healthy", "restaurant", "near me"] + [w for w in NOT_FOOD_FOR if w not in ("dog", "dogs")],
     "answers": ["Cook fresh sausages gently so they don't burst: in a pan over medium-low heat with a splash of oil for "
                 "12 to 15 minutes, turning often, or on a lined tray in a 400 F (200 C) oven for 20 to 25 minutes, "
                 "turning once. They're done at 160 F (71 C) inside, or 165 F (74 C) for chicken and turkey sausage. "
                 "Precooked sausages and hot dogs just need 5 to 8 minutes to heat through."]},

    {"id": "cooking.fry.homemade_fries",
     "any": ["french fries", "fries", "homemade fries", "oven fries", "potato wedges", "wedges"],
     "also": [["make", "making", "homemade", "crispy", "crisp", "crispier", "soggy", "how", "at home",
               "double fry", "bake", "oven"]],
     "not": ["restaurant", "mcdonalds", "fast food", "calories", "healthy", "healthier", "near me", "order",
             "oil", "oils", "air fryer", "air fry", "frozen", "lemon wedges", "lime wedges", "wedges of",
             "golf", "shoes", "heels", "sandals"] + NOT_FOOD_FOR,
     "answers": ["For crispy homemade fries, cut russet potatoes into 1/4 to 1/2 inch (1 cm) sticks, soak them in cold "
                 "water for 30 minutes to rinse off starch, and dry them thoroughly. Fry them twice: first at 325 F "
                 "(160 C) for 5 to 6 minutes until soft but pale, then at 375 F (190 C) for 2 to 3 minutes until "
                 "golden, and salt them right away. For oven fries, toss them in oil and bake at 425 F (220 C) for "
                 "30 to 35 minutes, flipping once."]},

    {"id": "cooking.fry.fried_rice",
     "any": ["fried rice"],
     "not": ["restaurant near", "restaurants near", "best restaurant", "good restaurant", "order", "near me", "calories",
             "takeout"] + NOT_FOOD_FOR,
     "answers": ["The secret to great fried rice is cold, day-old cooked rice: fresh rice is too moist and goes "
                 "mushy. Get a wok or large skillet very hot with a little oil, scramble an egg and set it aside, "
                 "stir-fry garlic, scallions and diced vegetables for a minute, then add the rice, press it against "
                 "the pan to toast, and season with soy sauce and a few drops of sesame oil before tossing the egg "
                 "back in."]},

    {"id": "cooking.fry.fried_egg",
     "any": ["fry an egg", "fry eggs", "fry egg", "fried egg", "fried eggs", "frying eggs", "frying an egg",
             "sunny side up", "over easy", "over medium"],
     "not": ["sidewalk", "pavement", "hot outside", "weather", "car hood"] + NOT_FOOD_FOR,
     "answers": ["Heat a non-stick or well-seasoned pan over medium-low heat with a teaspoon of butter or oil, crack "
                 "the egg in and cook it 2 to 3 minutes, until the white is set and the yolk still runny for sunny "
                 "side up. For over easy, flip it gently and give it 20 to 30 seconds more, or a minute for over "
                 "medium. Covering the pan for the last minute sets the top of the white without flipping."]},

    {"id": "cooking.fry.saute",
     "any": ["saute", "sauteed", "sauteing", "saut", "sautee", "sauteeing"],
     "also": [["vegetable", "vegetables", "veggies", "onion", "onions", "garlic", "spinach", "mushroom",
               "mushrooms", "zucchini", "peppers", "greens", "kale", "how", "what does", "mean", "means",
               "difference"]],
     "not": ["chicken breast", "chicken breasts", "chicken thigh", "chicken thighs"] + NOT_FOOD_FOR,
     "answers": ["Sautéing means cooking small pieces quickly in a little fat over medium-high heat, stirring or "
                 "tossing often. Heat the pan first, add a tablespoon of oil or butter, and cook in a single layer: "
                 "onions and peppers take 5 to 8 minutes, mushrooms 6 to 8 (salt them at the end so they brown), "
                 "spinach and garlic just a minute or two. Crowding the pan steams the food instead of browning "
                 "it."]},

    {"id": "cooking.fry.air_fryer",
     "any": ["air fryer", "air fryers", "air fry", "air frying", "air fried", "airfryer"],
     "not": ["buy", "buying", "worth", "purchase", "should i get", "brand", "model", "recommend", "versus",
             "vs", "better than", "healthy", "healthier", "health", "unhealthy", "calories", "foil", "parchment",
             "aluminum foil", "baking paper"] + NOT_FOOD_FOR,
     "answers": ["Preheat the air fryer for 3 to 5 minutes, cook in a single layer without crowding the basket, and "
                 "shake or flip everything halfway through. Most foods cook at 375 to 400 F (190 to 200 C): fries "
                 "and wings take about 15 to 25 minutes, chicken breasts 15 to 20, and vegetables 10 to 15. A light "
                 "spray of oil helps things crisp, and for oven recipes lower the temperature about 25 F (15 C) "
                 "and cut the time by about a fifth."]},

    {"id": "cooking.fry.air_fryer_foil",
     "any": ["foil", "aluminum foil", "tin foil", "parchment", "parchment paper", "baking paper"],
     "also": [["air fryer", "air fryers", "air fry", "air frying", "airfryer"]],
     "answers": [_air_fryer_foil]},

    {"id": "cooking.fry.air_fryer_buying",
     "any": ["air fryer", "air fryers", "airfryer"],
     "also": [["buy", "buying", "worth", "worth it", "purchase", "should i get", "get one", "recommend",
               "good idea", "brand", "model", "size", "vs oven", "versus", "better than an oven",
               "instead of an oven"]],
     "not": ["healthy", "healthier", "health", "calories", "foil", "parchment"],
     "answers": ["An air fryer is worth it if you want crispy food fast with little oil: it's a compact, powerful "
                 "convection oven that preheats in minutes and is great for frozen fries, wings, roasted vegetables "
                 "and reheating pizza, using less energy than a full oven. The trade-off is a small basket, so for "
                 "a family of three or four get one around 5 to 6 quarts (5 liters), and a basket-style model is "
                 "the easiest to clean."]},

    {"id": "cooking.fry.air_fryer_health",
     "any": ["air fryer", "air fryers", "air fry", "air frying", "air fried", "airfryer"],
     "also": [["healthy", "healthier", "health", "unhealthy", "calories", "fat", "less oil"]],
     "answers": [_air_fryer_health]},
]
