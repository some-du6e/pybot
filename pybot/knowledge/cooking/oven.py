"""Oven cooking: temperatures and times for roasting vegetables, chicken, turkey, pork, beef, ham,
fish, potatoes and bacon, plus preheating and fan ovens.

Each answer leads with the temperature (F and C) and the time, then the one tip that matters.
Cakes, bread and pizza live in baking.py, safe internal temperatures in safety.py, and
stovetop chicken and steak in frying.py.
"""

from ._shared import NOT_FOOD_FOR, has

ROAST = ["roast", "roasts", "roasting", "roasted", "oven", "ovens", "sheet pan", "oven roast", "oven roasted"]
STOVETOP = ["in a pan", "on the stove", "stovetop", "stove top", "skillet", "frying pan", "pan fry", "pan fried",
            "pan frying", "pan sear", "pan seared", "saute", "saut"]
OTHER_METHODS = ["grill", "grilled", "grilling", "barbecue", "bbq", "air fryer", "air fry", "slow cooker",
                 "crock pot", "crockpot", "instant pot", "pressure cooker", "smoker", "deep fry", "deep fried", "fry",
                 "fried", "frying"]

def _roast_vegetables(turn, ctx):
    if has(turn, ("potato", "potatoes", "spuds")) and has(turn, ("crispy", "crisp", "crispier", "crunchy")):
        return ("For crispy roast potatoes, cut them into chunks, boil them in salted water for 8 to 10 minutes until the "
                "edges soften, then drain and shake them in the pot to rough up the surfaces. Tip them into a pan of "
                "oil or fat that has been heating in a 425 F (220 C) oven, turn them to coat, and roast 40 to 50 "
                "minutes, flipping once, until deep golden and crunchy.")
    return ("Roast most vegetables at 425 F (220 C). Cut them into even pieces, toss with a little oil and salt, and "
            "spread them in a single layer with some space so they brown instead of steaming. Dense ones like "
            "potatoes, carrots, squash and beets take 30 to 45 minutes; broccoli, cauliflower, Brussels sprouts, "
            "peppers and zucchini take 15 to 25. Turn them once halfway through.")


def _lamb(turn, ctx):
    if has(turn, ("chop", "chops", "rack", "cutlets")):
        return ("Lamb chops cook fast: season them well and sear in a very hot pan or on the grill for 3 to 4 minutes per "
                "side for medium-rare, about 130 to 135 F (54 to 57 C) inside. A whole rack of lamb takes about 15 to "
                "20 minutes at 425 F (220 C) after browning. Rest it 5 minutes; garlic, rosemary and a squeeze of "
                "lemon are the classic partners.")
    if has(turn, ("shoulder", "slow", "pulled", "tender")):
        return ("Lamb shoulder loves long, slow cooking: rub it with garlic, rosemary, salt and olive oil, add a splash of "
                "stock or wine, cover tightly and roast at 300 F (150 C) for about 4 hours, until it pulls apart with a "
                "fork. Uncover for the last 20 to 30 minutes at 400 F (200 C) to crisp the outside.")
    return ("Roast a bone-in leg of lamb at 350 F (175 C) for about 20 minutes per pound, until the thickest part reads "
            "130 to 135 F (54 to 57 C) for medium-rare or 140 F (60 C) for medium. Cut small slits all over and push "
            "in slivers of garlic and sprigs of rosemary first, rub it with olive oil and salt, and rest it 15 to 20 "
            "minutes before carving.")


ENTRIES = [
    {"id": "cooking.oven.roast_vegetables",
     "any": ["vegetable", "vegetables", "veggie", "veggies", "root vegetables", "brussels sprouts", "broccoli",
             "cauliflower", "carrot", "carrots", "parsnip", "parsnips", "potatoes", "sweet potato", "sweet potatoes",
             "butternut squash", "squash", "zucchini", "courgettes", "asparagus", "bell peppers", "peppers", "beets",
             "eggplant", "aubergine"],
     "also": [ROAST],
     "not": ["chicken", "turkey", "beef", "pork", "lamb", "ham", "pot roast", "steak", "salmon", "fish",
             "baked potato", "baked potatoes", "bake potatoes", "whole potatoes", "jacket potato", "jacket potatoes",
             "garden", "grow", "growing", "plant", "planting"] + OTHER_METHODS + NOT_FOOD_FOR,
     "answers": [_roast_vegetables]},

    {"id": "cooking.oven.best_roasting_vegetables",
     "any": ["best vegetables", "good vegetables", "which vegetables", "what vegetables", "what veggies",
             "which veggies", "best veggies", "vegetables are best", "vegetables are good", "vegetables roast well",
             "vegetables to roast", "veggies to roast", "vegetables for roasting", "veggies for roasting"],
     "also": [ROAST],
     "not": ["garden", "grow", "growing", "plant", "planting"] + NOT_FOOD_FOR,
     "answers": ["Sturdy vegetables roast best: potatoes, sweet potatoes, carrots, parsnips, butternut squash, "
                 "Brussels sprouts, broccoli, cauliflower, red onions and bell peppers all turn sweet with crisp "
                 "edges. Toss them with oil and salt and roast at 425 F (220 C), about 30 to 45 minutes for the "
                 "roots and 15 to 25 for the rest. Watery ones like cucumber and lettuce are better left raw."]},

    {"id": "cooking.oven.whole_chicken",
     "any": ["whole chicken", "roast chicken", "roasted chicken", "roasting chicken", "roast a chicken",
             "roasting a chicken", "roast the chicken", "roast my chicken"],
     "also": [ROAST + ["bake", "baking", "cook", "cooking", "how long", "temperature", "degrees", "minutes",
                       "hours", "crispy", "juicy", "dry", "make"]],
     "not": ["carve", "carving", "leftover", "leftovers", "soup", "stock", "coop", "backyard", "hens"]
            + OTHER_METHODS + NOT_FOOD_FOR,
     "answers": ["Roast a whole chicken at 425 F (220 C) for about 1 hour 15 minutes for a 4 lb (1.8 kg) bird, "
                 "or roughly 20 minutes per pound. Pat the skin very dry, rub it with butter or oil, salt and "
                 "pepper, and roast it breast side up. It's done when the thickest part of the thigh reads 165 F "
                 "(74 C) and the juices run clear; rest it 10 to 15 minutes before carving."]},

    {"id": "cooking.oven.chicken_pieces",
     "any": ["chicken breast", "chicken breasts", "chicken thigh", "chicken thighs", "chicken legs",
             "chicken drumsticks", "drumsticks", "chicken wings", "chicken tenders", "chicken pieces",
             "chicken quarters"],
     "also": [ROAST + ["bake", "baking", "baked", "how long", "temperature", "degrees", "minutes", "juicy", "dry",
                       "rubbery", "cook", "cooking", "cooked"]],
     "not": STOVETOP + OTHER_METHODS + ["fried chicken", "coop", "backyard", "hens"] + NOT_FOOD_FOR,
     "answers": ["Bake boneless chicken breasts at 400 to 425 F (200 to 220 C) for 20 to 25 minutes, and bone-in "
                 "thighs, drumsticks or wings for 35 to 45. Pound breasts to an even thickness, season them well, "
                 "and take them out as soon as the center reaches 165 F (74 C), then rest them 5 minutes. "
                 "Overcooking is what makes chicken breast dry, so a thermometer is worth having."]},

    {"id": "cooking.oven.pot_roast",
     "any": ["pot roast", "pot roasts", "chuck roast", "braise", "braised", "braising", "tender roast",
             "roast tender", "tough roast", "roast is tough", "roast was tough", "roast came out tough",
             "fork tender"],
     "also": [["cook", "cooking", "make", "making", "tender", "how", "best", "method", "way", "time", "long",
               "oven", "slow cooker", "crock pot", "tips", "tough", "dry", "chewy", "temperature", "beef", "meat"]],
     "not": ["grill", "grilled", "grilling", "smoker", "short ribs", "cabbage", "leeks", "recipe ideas"]
            + NOT_FOOD_FOR,
     "answers": ["Low and slow is the secret. Use a well-marbled chuck roast, season it and brown it on all sides "
                 "in a hot Dutch oven, then add onions, carrots and about 2 cups (500 ml) of broth or wine, cover, "
                 "and braise it in a 300 F (150 C) oven for 3 to 4 hours, or in a slow cooker on low for 8 hours. "
                 "It's ready when it pulls apart easily with a fork; if it's still tough, it needs more time, "
                 "not less."]},

    {"id": "cooking.oven.baked_potato",
     "any": ["baked potato", "baked potatoes", "bake a potato", "bake potatoes", "bake the potatoes",
             "baking potatoes", "baking a potato", "jacket potato", "jacket potatoes", "whole potatoes", "russet",
             "russets"],
     "also": [["bake", "baked", "baking", "oven", "how long", "temperature", "degrees", "crispy", "jacket"]],
     "not": ["boil", "boiled", "boiling", "mashed", "air fryer", "grill"] + NOT_FOOD_FOR,
     "answers": ["Bake whole potatoes at 400 to 425 F (200 to 220 C) for 45 to 60 minutes, until a knife slides "
                 "into the center with no resistance. Scrub russets, prick them a few times with a fork, rub the "
                 "skins with oil and coarse salt for a crisp jacket, and set them right on the oven rack. Wrapping "
                 "them in foil steams them, so skip it if you like crispy skin."]},

    {"id": "cooking.oven.fish",
     "any": ["salmon", "salmon fillet", "salmon fillets", "fish fillet", "fish fillets", "cod", "tilapia",
             "halibut", "haddock", "sea bass", "trout", "white fish", "fish"],
     "also": [["bake", "baking", "baked", "oven", "roast", "roasting", "roasted", "cook", "cooking", "cooked",
               "how long", "prepare", "make"]],
     "not": ["fishing", "fish tank", "tank", "tanks", "aquarium", "goldfish", "betta", "pond", "river", "water",
             "fried", "fry", "frying", "fish and chips", "fish oil", "fish sauce", "raw", "sushi", "smoked",
             "feed", "feeding", "pan", "skillet", "stove", "stovetop"] + OTHER_METHODS + NOT_FOOD_FOR,
     "answers": ["The easiest way is to bake it: fillets go in at 400 F (200 C) for 12 to 15 minutes, roughly 4 to "
                 "6 minutes per half inch (1 cm) of thickness. Brush them with oil or melted butter, season with "
                 "salt, pepper and lemon, and take them out when the fish flakes easily with a fork and reaches "
                 "145 F (63 C) in the center; salmon stays juicier pulled a little earlier, around 125 F (52 C)."]},

    {"id": "cooking.oven.turkey",
     "any": ["turkey", "turkeys"],
     "also": [ROAST + ["cook", "cooking", "cooked", "bake", "how long", "minutes", "hours", "per pound", "juicy",
                       "dry", "brine", "brining", "stuffed"]],
     "not": ["istanbul", "ankara", "cappadocia", "visit", "visiting", "travel", "traveling", "travelling", "trip",
             "vacation", "flight", "flights", "country", "turkish", "ground turkey", "turkey burger",
             "turkey burgers", "turkey sandwich", "deli", "wild turkey", "hunting", "thaw", "thawing", "thawed",
             "defrost", "defrosting", "turkey bacon"] + OTHER_METHODS + NOT_FOOD_FOR,
     "answers": ["Roast an unstuffed turkey at 325 F (165 C) for about 13 to 15 minutes per pound, so a 12 to 14 lb "
                 "(5.5 to 6.5 kg) bird takes around 3 to 3 1/2 hours. Rub it with butter and salt, tent the breast "
                 "with foil if it browns too fast, and it's done when the thickest part of the thigh reads 165 F "
                 "(74 C). Let it rest 30 minutes before carving so it stays juicy."]},

    {"id": "cooking.oven.bacon",
     "any": ["bacon"],
     "also": [["cook", "cooking", "cooked", "oven", "bake", "baking", "baked", "crispy", "crisp", "fry", "frying",
               "pan", "how long", "splatter", "splatters", "chewy", "microwave"]],
     "not": ["air fryer", "grill"] + NOT_FOOD_FOR,
     "answers": ["For evenly crisp bacon with no splatter, lay the strips on a foil- or parchment-lined baking sheet "
                 "and bake at 400 F (200 C) for 15 to 20 minutes, no flipping needed. On the stove, start it in a "
                 "cold pan over medium heat so the fat renders slowly, and turn it now and then for 8 to 12 "
                 "minutes. Drain it on paper towels and save the fat for frying eggs or potatoes."]},

    {"id": "cooking.oven.pork",
     "any": ["pork chop", "pork chops", "pork tenderloin", "pork loin", "pork roast"],
     "also": [ROAST + ["cook", "cooking", "cooked", "bake", "baking", "baked", "how long", "temperature",
                       "degrees", "juicy", "dry", "tough", "pan", "sear", "searing", "skillet"]],
     "not": ["pulled pork", "pork shoulder"] + OTHER_METHODS + NOT_FOOD_FOR,
     "answers": ["Pork is safe and juiciest at 145 F (63 C) with a 3 minute rest, so a little pink is fine. Sear "
                 "1 inch (2.5 cm) chops in a hot skillet for 3 to 4 minutes per side, then finish them in a 400 F "
                 "(200 C) oven for 5 to 8 minutes. A whole tenderloin takes 20 to 25 minutes at 425 F (220 C), "
                 "and a loin roast about 20 minutes per pound at 350 F (175 C)."]},

    {"id": "cooking.oven.roast_beef",
     "any": ["roast beef", "prime rib", "rib roast", "beef tenderloin", "standing rib", "top round", "sirloin roast",
             "beef roast"],
     "also": [ROAST + ["cook", "cooking", "cooked", "how long", "temperature", "degrees", "medium rare", "rare",
                       "medium", "per pound", "make", "tender"]],
     "not": ["pot roast", "chuck", "sandwich", "sandwiches", "deli", "braise", "braised"] + OTHER_METHODS
            + NOT_FOOD_FOR,
     "answers": ["Let the roast sit out for an hour, season it generously, and start it at 450 F (230 C) for 15 to "
                 "20 minutes to brown, then turn the oven down to 325 F (165 C) and allow about 15 minutes per "
                 "pound for medium-rare. Go by a thermometer: take it out at 120 to 125 F (49 to 52 C) for "
                 "medium-rare or 130 to 135 F (54 to 57 C) for medium, then rest it 20 minutes while it climbs "
                 "another 5 to 10 degrees."]},

    {"id": "cooking.oven.ham",
     "any": ["ham", "spiral ham", "glazed ham", "honey ham"],
     "also": [["cook", "cooking", "bake", "baking", "oven", "heat", "reheat", "warm", "how long", "glaze",
               "temperature", "per pound", "dry"]],
     "not": ["sandwich", "sandwiches", "deli", "slices"] + NOT_FOOD_FOR,
     "answers": ["Most hams are sold fully cooked, so you're really just reheating: bake it cut side down in a "
                 "covered pan with a splash of water at 325 F (165 C) for about 10 to 15 minutes per pound, until "
                 "the center reaches 140 F (60 C). Brush on a glaze (brown sugar, honey and mustard is a classic) "
                 "for the last 20 to 30 minutes and leave it uncovered so it caramelizes."]},

    {"id": "cooking.oven.preheat",
     "any": ["preheat", "preheating", "preheated", "pre heat", "pre heating", "pre heated"],
     "also": [["oven", "ovens", "bake", "baking", "roast", "roasting", "how long", "need to", "have to",
               "necessary", "why", "important"]],
     "not": ["pan", "skillet", "grill", "air fryer", "wok"],
     "answers": ["Most ovens take 10 to 15 minutes to preheat to 350 F (175 C) and a little longer for 425 F and up, "
                 "and many keep climbing after the beep, so an oven thermometer is handy. Preheating matters most "
                 "for cakes, cookies, bread and pastry, which need full heat from the start to rise and set "
                 "properly; casseroles and slow roasts are more forgiving."]},

    {"id": "cooking.oven.convection",
     "any": ["convection", "fan oven", "fan assisted", "fan forced", "fan setting"],
     "also": [["oven", "ovens", "bake", "baking", "roast", "roasting", "cook", "cooking", "setting", "fan",
               "recipe", "temperature"]],
     "not": ["conduction", "radiation", "currents", "current", "heat transfer", "mantle", "air rises", "science",
             "atmosphere", "ocean", "weather", "convection heater", "heater"],
     "answers": ["A convection (fan) oven blows hot air around the food, so it cooks and browns faster. Lower the "
                 "recipe temperature by about 25 F (15 C), or keep it and start checking 5 to 10 minutes early. "
                 "The fan is great for roasting vegetables and meat and for crisp cookies; for delicate cakes, "
                 "custards and quick breads, many bakers switch it off."]},

    {"id": "cooking.oven.meatloaf",
     "any": ["meatloaf", "meat loaf"],
     "also": [ROAST + ["cook", "cooking", "bake", "baking", "how long", "temperature", "done", "dry", "moist",
                       "fall apart", "falls apart", "falling apart", "make", "making", "tips"]],
     "not": ["recipe ideas", "sides", "side dish", "side dishes", "serve with", "leftover", "leftovers"]
            + NOT_FOOD_FOR,
     "answers": ["Bake a 2 lb (900 g) meatloaf at 350 F (175 C) for about 1 hour to 1 hour 15 minutes, until the center "
                 "reaches 160 F (71 C). Mix in breadcrumbs soaked in milk and an egg so it stays moist and holds "
                 "together, shape it free-form on a lined sheet pan so the outside browns, glaze it with ketchup and "
                 "brown sugar for the last 15 minutes, and rest it 10 minutes before slicing."]},

    {"id": "cooking.oven.meatballs",
     "any": ["meatball", "meatballs"],
     "also": [ROAST + ["cook", "cooking", "bake", "baking", "how long", "temperature", "fry", "frying", "pan", "done",
                       "dry", "tender", "soft", "fall apart", "falling apart", "make", "making", "tips", "tough"]],
     "not": ["ikea", "restaurant", "near me", "recipe ideas", "sides", "leftover", "leftovers"] + NOT_FOOD_FOR,
     "answers": ["For tender meatballs, mix the meat with breadcrumbs soaked in milk, an egg, grated onion or garlic and "
                 "Parmesan, without overworking it. Roll them about 1 1/2 inches (4 cm) across and bake them on a lined "
                 "sheet at 400 F (200 C) for 18 to 22 minutes, or brown them in a pan for 8 to 10 minutes and finish "
                 "simmering in sauce, until they reach 160 F (71 C) inside."]},

    {"id": "cooking.oven.lamb",
     "any": ["lamb", "leg of lamb", "lamb chops", "rack of lamb", "lamb shoulder", "lamb roast", "roast lamb"],
     "also": [ROAST + ["cook", "cooking", "cooked", "bake", "how long", "temperature", "degrees", "medium rare",
                       "per pound", "tender", "make", "making", "sear", "pan", "grill", "slow"]],
     "not": ["mary had", "lambs", "sheep", "farm", "farming", "baby lamb", "spring lamb born", "lamb of god",
             "silence of the lambs"] + NOT_FOOD_FOR,
     "answers": [_lamb]},
]
