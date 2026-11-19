"""Everyday cooking techniques: onions (caramelizing, chopping, tears), garlic, thickening sauces,
fixing salty or spicy dishes, resting meat, eggs (poached, scrambled, omelettes), pancakes, dried beans,
tofu, herbs and spices, stock, gravy and vinaigrette.
"""

from ._shared import NOT_FOOD_FOR, has

MEATS = ["meat", "steak", "steaks", "roast", "chicken", "turkey", "brisket", "pork", "lamb", "beef", "prime rib",
         "tenderloin"]

# Spice pairings: (trigger words, suggestion), checked in order.
PAIRINGS = [
    (("chicken", "turkey"),
     "For chicken, you can't go wrong with garlic, paprika (smoked is great), thyme, rosemary, oregano and lemon "
     "zest; for something warmer, try cumin, coriander and a little chili, or a spoon of curry powder."),
    (("steak", "steaks", "beef", "burger", "burgers"),
     "A good steak needs little more than salt, coarse black pepper and garlic; for roasts and burgers add rosemary, "
     "thyme or onion powder, and for tacos or chili use cumin, chili powder, smoked paprika and oregano."),
    (("pork",),
     "Pork loves garlic, sage, fennel seed, smoked paprika, mustard and a little brown sugar; Chinese five-spice, or "
     "cumin with chili, work beautifully too."),
    (("fish", "salmon", "shrimp", "seafood", "cod", "tilapia"),
     "For fish and seafood, keep it bright: lemon, dill, parsley, garlic and black pepper; paprika, cumin and chili "
     "for blackened fish or tacos; or ginger, soy and sesame for an Asian twist."),
    (("lamb",),
     "Lamb pairs with rosemary, garlic, mint, cumin and coriander, or oregano and lemon for a Greek style."),
    (("potato", "potatoes"),
     "For potatoes, try garlic, rosemary, thyme and paprika, with plenty of salt and a little Parmesan at the end."),
    (("vegetables", "veggies", "vegetable", "broccoli", "cauliflower", "carrots"),
     "For roasted vegetables, garlic, cumin, smoked paprika, chili flakes and thyme all work, with a squeeze of lemon "
     "or a grating of Parmesan at the end."),
    (("tofu",),
     "Tofu soaks up bold flavors: soy sauce, ginger, garlic, chili and sesame, or smoked paprika and cumin for a "
     "smoky, meaty taste."),
    (("rice",),
     "For rice, try cumin seeds, turmeric, a bay leaf or a few cardamom pods in the cooking water, or butter and "
     "chopped parsley stirred in at the end."),
    (("egg", "eggs"),
     "Eggs love chives, black pepper, paprika, dill and a pinch of chili flakes; everything bagel seasoning is a fun "
     "shortcut."),
    (("lentil", "lentils", "dal", "dahl", "daal"),
     "Lentils love cumin, coriander, turmeric and garlic, with ginger and a little chili for a dal; a bay leaf and "
     "thyme suit a French-style lentil salad or soup, and a squeeze of lemon at the end brightens them."),
    (("chickpea", "chickpeas", "garbanzo", "garbanzos"),
     "Chickpeas take cumin, smoked paprika, garlic and coriander well, or garam masala and turmeric for a curry; for "
     "crispy roasted chickpeas, toss them with oil, salt and smoked paprika or chili powder."),
    (("green",),
     "For green beans, garlic, lemon zest, chili flakes and toasted almonds or sesame are the classic partners."),
    (("bean", "beans"),
     "For beans, cumin, garlic, oregano and chili powder or smoked paprika are the classic set, with a bay leaf in "
     "the pot; finish with lime and cilantro for black beans, or rosemary and sage for white beans."),
    (("quinoa", "couscous", "bulgur"),
     "Cook quinoa or couscous in stock instead of water, then season with cumin, garlic, lemon zest and fresh herbs "
     "like parsley or mint; a pinch of cinnamon or turmeric gives a warmer, Middle Eastern style."),
    (("squash", "butternut"),
     "Squash pairs with cinnamon, smoked paprika, cumin and chili for a sweet-and-smoky mix, or "
     "sage and thyme with a drizzle of maple syrup."),
    (("mushroom", "mushrooms"),
     "Mushrooms love garlic, thyme, black pepper and a splash of soy sauce, with parsley or rosemary at the end."),
]


# Best everyday method per vegetable for "how do I cook X?": (trigger words, answer), checked in order.
VEGETABLE_METHODS = [
    (("asparagus",),
     "Snap off the woody ends, toss the spears with olive oil and salt, and roast them at 425 F (220 C) for 10 to 15 "
     "minutes, or saute them for 5 to 7, until bright green and just tender. Finish with a squeeze of lemon and some "
     "grated Parmesan."),
    (("brussels",),
     "Halve them, toss with oil and salt, and roast them cut side down at 425 F (220 C) for 20 to 25 minutes, until "
     "the cut sides are deeply browned and the centers tender. A drizzle of balsamic, honey or crispy bacon bits at the "
     "end makes them a crowd-pleaser."),
    (("broccoli", "broccolini"),
     "Roast the florets with olive oil and salt at 425 F (220 C) for 15 to 20 minutes, until the edges char, or steam "
     "them for about 5 minutes for a softer bite. Finish with lemon, garlic or a pinch of chili flakes."),
    (("green beans", "string beans"),
     "Boil them in well-salted water for 2 to 3 minutes, drain, then toss in a hot pan with butter or olive oil and "
     "garlic for 2 to 3 minutes more. Or roast them at 425 F (220 C) for about 15 minutes until blistered."),
    (("spinach", "kale", "chard", "greens", "collard"),
     "Saute leafy greens in olive oil with sliced garlic over medium heat: spinach wilts in 2 to 3 minutes, kale and "
     "chard (stems removed) take 5 to 7, with a splash of water to help them soften. Season with salt and a squeeze of "
     "lemon at the end."),
    (("butternut squash", "butternut", "acorn squash", "winter squash", "pumpkin"),
     "Peel, seed and cube butternut squash, toss it with olive oil and salt, and roast at 425 F (220 C) for 25 to 35 "
     "minutes, turning once, until tender and caramelized. Or halve it, scoop out the seeds and roast it cut side down "
     "at 400 F (200 C) for 40 to 50 minutes, then scoop out the flesh for soup or mash."),
    (("zucchini", "courgette", "courgettes", "squash"),
     "Slice zucchini into half-moons and saute in a hot pan with oil for 4 to 5 minutes until golden, or roast at "
     "425 F (220 C) for 15 to 20 minutes. Salt it at the end, since salting early draws out water and makes it soggy."),
    (("mushroom", "mushrooms"),
     "Use a hot pan with a little oil, spread the mushrooms in one layer and leave them alone for 3 to 4 minutes so they "
     "brown, then stir and cook a few minutes more. Add butter, garlic and thyme at the end and salt them last, which "
     "keeps them from going watery."),
    (("cauliflower",),
     "Roast florets with olive oil, salt and a pinch of cumin or curry powder at 425 F (220 C) for 25 to 30 minutes, "
     "turning once, until golden at the edges. Steamed for 6 to 8 minutes, it also mashes nicely with butter and "
     "garlic."),
    (("sweet potato", "sweet potatoes", "yam", "yams"),
     "Roast cubes with oil and salt at 425 F (220 C) for 25 to 30 minutes, or bake them whole at 400 F (200 C) for 45 "
     "to 60 minutes, until soft enough to squeeze. A little cinnamon, smoked paprika or chili goes well with their "
     "sweetness."),
    (("carrot", "carrots"),
     "Roast them in chunks with oil, salt and thyme at 425 F (220 C) for 25 to 30 minutes, or simmer slices for 8 to 10 "
     "minutes and toss with butter and a spoonful of honey for glazed carrots."),
    (("eggplant", "eggplants", "aubergine"),
     "Cube or slice it, toss with plenty of olive oil and salt, and roast at 425 F (220 C) for 25 to 30 minutes, until "
     "golden and creamy inside. Eggplant soaks up oil, so be generous, and undercooked eggplant is spongy, so give it "
     "the full time."),
    (("cabbage",),
     "Shred it and saute in butter or oil over medium heat for 8 to 10 minutes until tender and lightly browned, or cut "
     "it into wedges and roast at 425 F (220 C) for 25 to 30 minutes. Caraway seeds, garlic or a splash of vinegar "
     "suit it well."),
    (("beet", "beets", "beetroot"),
     "Wrap whole beets in foil and roast them at 400 F (200 C) for 45 to 60 minutes, until a knife slides in easily, "
     "then rub the skins off with a paper towel once they're cool enough to handle. They're great with goat cheese and "
     "a little vinaigrette."),
]
VEGETABLE_WORDS = sorted(set(w for words, _ in VEGETABLE_METHODS for w in words))


def _cook_vegetable(turn, ctx):
    for words, text in VEGETABLE_METHODS:
        if any(turn.has(w) for w in words):
            return text
    return VEGETABLE_METHODS[0][1]


def _onion_tears(turn, ctx):
    if has(turn, ("why",)):
        return ("Cutting an onion breaks its cells, and an enzyme turns its sulfur compounds into a gas "
                "(syn-propanethial-S-oxide) that drifts up and irritates your eyes, so they make tears to wash it "
                "away. A very sharp knife crushes fewer cells, chilling the onion slows the gas, and cutting near a "
                "fan carries it away.")
    return ("Use a very sharp knife, since a dull blade crushes more cells and releases more of the gas that stings your "
            "eyes. Chill the onion in the fridge for 30 minutes (or the freezer for 10) before cutting, leave the "
            "root end for last because it holds the most of the irritating compounds, and work near a fan or an open "
            "window. Swimming goggles look silly but work every time.")


def _spice_pairings(turn, ctx):
    for words, text in PAIRINGS:
        if has(turn, words):
            return text + " Season with salt first, since it makes every other spice taste brighter."
    return ("Garlic, black pepper, paprika, cumin, oregano and thyme cover most dishes; add salt first, since it makes "
            "every other spice taste brighter.")


ENTRIES = [
    {"id": "cooking.tech.caramelize_onions",
     "any": ["caramelize", "caramelized", "caramelizing", "caramelise", "caramelised", "caramelising"],
     "also": [["onion", "onions", "shallots"]],
     "not": NOT_FOOD_FOR,
     "answers": ["Caramelizing onions takes patience, not heat: slice them thinly, cook them in a tablespoon or two of "
                 "butter or oil with a pinch of salt over medium-low heat, and stir every few minutes for 30 to 45 "
                 "minutes until they're deep golden brown and jammy. If they start to stick or scorch, add a splash "
                 "of water and scrape up the brown bits. Turning up the heat just burns them."]},

    {"id": "cooking.tech.onion_tears",
     "any": ["cry", "crying", "cries", "tears", "teary", "tear up", "eyes water", "eyes watering", "eyes burn",
             "eyes sting", "sting my eyes", "burn my eyes", "eyes to water"],
     "also": [["onion", "onions"]],
     "answers": [_onion_tears]},

    {"id": "cooking.tech.dice_onion",
     "any": ["chop", "chopping", "dice", "dicing", "diced", "cut", "cutting", "slice", "slicing", "mince",
             "mincing"],
     "also": [["onion", "onions"]],
     "not": ["cry", "crying", "tears", "eyes", "cut out", "cut back", "cut down", "allergy", "allergic",
             "green onions", "rings", "cut my finger", "cut my thumb", "cut my hand", "cut myself", "bleed*",
             "bandage*"] + NOT_FOOD_FOR,
     "answers": ["Cut the onion in half through the root, peel it, and lay each half flat side down. Make vertical cuts "
                 "from front to back, stopping just short of the root so the layers hold together, then slice across "
                 "those cuts to get even dice; the closer the cuts, the finer the dice. Curl the fingertips of your "
                 "guiding hand under (the \"claw\") so the knife rides against your knuckles."]},

    {"id": "cooking.tech.garlic",
     "any": ["mince", "mincing", "minced", "chop", "chopping", "crush", "crushing", "peel", "peeling", "prep"],
     "also": [["garlic", "garlic cloves", "clove of garlic", "cloves of garlic"]],
     "not": ["bread", "breath", "smell", "smells", "hands", "supplement", "supplements", "health"] + NOT_FOOD_FOR,
     "answers": ["Press the clove under the flat of your knife to crack the skin, peel it off, then slice it thinly and "
                 "rock the knife back and forth over the slices until fine; a pinch of salt helps it break down into "
                 "a paste. A garlic press or a Microplane is quicker. Add minced garlic to the pan near the end, "
                 "since it burns and turns bitter in under a minute over high heat."]},

    {"id": "cooking.tech.juicy_chicken",
     "any": ["chicken", "chicken breast", "chicken breasts"],
     "also": [["juicy", "dry", "moist", "tender", "rubbery", "tough", "overcooked", "stringy", "chewy"]],
     "not": ["oven", "bake", "baked", "baking", "roast", "roasted", "roasting", "grill", "grilled", "grilling",
             "pan", "skillet", "slow cooker", "crock pot", "instant pot", "air fryer", "fried", "fry", "soup",
             "salad", "sandwich", "coop", "backyard", "hens", "skin", "food", "kibble", "dry food"] + NOT_FOOD_FOR,
     "answers": ["Salt or brine the chicken ahead, even 30 minutes helps, and pound breasts to an even thickness so the "
                 "thin end doesn't dry out before the thick end is done. Cook it hot and fast, in a hot pan or a 425 F "
                 "(220 C) oven, take it off as soon as the thickest part reads 160 to 165 F (71 to 74 C), and rest it "
                 "5 minutes before slicing. Thighs are far more forgiving than breasts if yours keep drying out."]},

    {"id": "cooking.tech.vegetables_well",
     "any": ["vegetables", "veggies", "vegetable"],
     "also": [["cook", "cooking", "prepare", "preparing", "make", "making"],
              ["how", "best way", "tips", "mushy", "soggy", "tasty", "tastier", "taste better", "taste good",
               "flavorful", "delicious", "boring", "bland", "flavor", "flavour"]],
     "not": ["grow", "growing", "garden", "kids", "kid", "children", "child", "picky", "eat more", "get my",
             "healthy", "healthier", "diet", "nutrients", "vitamins", "roast", "roasted", "roasting", "steam",
             "steamed", "steaming", "grill", "grilled", "grilling", "boil", "boiled", "boiling", "stir fry", "soup",
             "frozen", "canned", "store", "storing", "keep fresh", "vegetarian", "vegan", "recipes", "recipe", "dish",
             "dishes"] + NOT_FOOD_FOR,
     "not_qtypes": ["ideas"],
     "answers": ["Use high heat so vegetables brown instead of going soft and watery: roast them at 425 F (220 C) for 20 "
                 "to 40 minutes, or saute them over medium-high heat for 5 to 8 minutes, in a single layer with a "
                 "little oil and salt. Cook them just until tender-crisp, then finish with something bright, like a "
                 "squeeze of lemon, garlic, chili flakes or a little Parmesan."]},

    {"id": "cooking.tech.cook_vegetable",
     "any": VEGETABLE_WORDS,
     "also": [["cook", "cooking", "prepare", "preparing", "make", "making"],
              ["how", "best way", "tips", "easiest", "ways", "good way", "tasty"]],
     "not": ["roast", "roasted", "roasting", "steam", "steamed", "steaming", "boil", "boiled", "boiling", "grill",
             "grilled", "grilling", "blanch", "saute", "saut", "air fryer", "grow", "growing", "garden", "plant",
             "planting", "kids", "kid", "children", "picky", "toddler", "diet", "healthy", "healthier", "store",
             "storing", "keep fresh", "freeze", "soup", "salad", "smoothie", "juice", "raw", "recipe", "recipes",
             "cake", "muffins", "bread", "fries", "chips", "pie", "casserole", "golf", "putting", "lawn", "course",
             "squash court", "racket", "racquet", "play squash", "playing squash", "dish", "dishes"]
            + NOT_FOOD_FOR,
     "not_qtypes": ["ideas"],
     "answers": [_cook_vegetable]},

    {"id": "cooking.tech.fresh_pasta",
     "any": ["homemade pasta", "fresh pasta", "pasta from scratch", "pasta dough", "make my own pasta",
             "make your own pasta", "homemade noodles"],
     "not": ["store bought", "buy", "restaurant", "gluten", "calories", "sauce", "sauces", "dish", "dishes",
             "recipe ideas"] + NOT_FOOD_FOR,
     "not_qtypes": ["ideas"],
     "answers": ["Fresh pasta needs just flour and eggs: about 100 g (3/4 cup) of \"00\" or all-purpose flour per large "
                 "egg, with one egg per person. Make a well in the flour, beat the eggs into it with a fork, then knead "
                 "8 to 10 minutes until smooth and silky, wrap it and rest it 30 minutes. Roll it very thin with a pin "
                 "or machine, cut it, and boil it in salted water for just 2 to 3 minutes."]},

    {"id": "cooking.tech.stew",
     "any": ["stew", "stews", "beef stew", "lamb stew"],
     "also": [["how long", "simmer", "simmering", "make", "making", "cook", "cooking", "tender", "tough", "tips",
               "first time", "slow cooker", "oven"]],
     "not": ["thicken", "too thin", "watery", "runny", "too salty", "too spicy", "leftover", "leftovers", "freeze",
             "store", "reheat", "let it stew", "stew over", "stewing over", "toppings"] + NOT_FOOD_FOR,
     "not_qtypes": ["ideas"],
     "answers": ["For a tender beef stew, brown 2 lb (900 g) of chuck cut into 1 1/2 inch (4 cm) cubes in batches, then "
                 "soften onions and garlic, stir in a spoonful of tomato paste and a little flour, and add about 4 cups "
                 "(1 liter) of broth. Cover and simmer gently for 2 to 2 1/2 hours on the stove or in a 325 F (165 C) "
                 "oven, adding potatoes and carrots for the last 45 minutes. Tough meat just needs more time."]},

    {"id": "cooking.tech.chili",
     "any": ["chili", "chilli", "chili con carne", "pot of chili"],
     "also": [["make", "making", "tips", "how long", "simmer", "simmering", "better", "secret", "best", "thick",
               "flavor", "flavour", "homemade", "first time", "cook", "cooking"]],
     "not": ["chili pepper", "chili peppers", "chilli pepper", "peppers", "too spicy", "spicy", "chili flakes",
             "chili powder", "chilli flakes", "sweet chili", "chili oil", "red hot chili", "thicken", "too thin",
             "watery", "too salty", "leftover", "leftovers", "freeze", "cook off", "contest", "toppings"]
            + NOT_FOOD_FOR,
     "not_qtypes": ["ideas"],
     "answers": ["Brown 1 to 2 lb (450 to 900 g) of ground beef with onion and garlic, then stir in 2 to 3 tablespoons of "
                 "chili powder, a tablespoon of cumin and a little oregano and cook them for a minute so the spices "
                 "bloom. Add crushed tomatoes, a spoonful of tomato paste, beans and a cup of broth, and simmer "
                 "uncovered for 1 to 2 hours, stirring now and then. A square of dark chocolate or a splash of vinegar "
                 "at the end deepens the flavor."]},

    {"id": "cooking.tech.butter_vs_oil",
     "any": ["butter or oil", "oil or butter", "butter vs oil", "oil vs butter", "butter versus oil", "oil versus butter",
             "butter and oil", "oil and butter"],
     "also": [["cook", "cooking", "fry", "frying", "saute", "saut", "sear", "searing", "better", "use", "should i",
               "which", "difference", "pan", "eggs", "steak", "vegetables"]],
     "not": ["baking", "bake", "cake", "cakes", "cookies", "brownies", "muffins", "instead of", "substitute", "skin",
             "hair"] + NOT_FOOD_FOR,
     "answers": ["Use oil for high heat: searing, stir-frying and frying, since butter's milk solids burn at about 350 F "
                 "(175 C). Use butter at medium heat for flavor, like eggs, pancakes, gentle sauteing and finishing "
                 "sauces. The best of both: start with a little oil and add butter partway through, or near the end to "
                 "baste a steak, so you get the flavor without the burning."]},

    {"id": "cooking.tech.soup_basics",
     "any": ["soup", "soups"],
     "also": [["make", "making", "homemade", "from scratch", "how long", "simmer", "simmering", "tips", "how do i",
               "how to", "basic", "first time", "beginner"]],
     "not": ["too salty", "salty", "too thin", "thicken", "thicker", "watery", "runny", "ideas", "restaurant", "near me",
             "canned", "can of", "store", "storing", "freeze", "freezing", "reheat", "leftover", "leftovers",
             "calories", "healthy", "sick", "cold", "flu", "soup kitchen", "volunteer", "chicken soup for the soul",
             "spicy", "too spicy", "suggestions", "suggest", "kinds", "types", "what kind", "popular", "side", "sides"]
            + NOT_FOOD_FOR,
     "answers": ["Most soups follow the same pattern: soften a chopped onion, carrot and celery stick in olive oil for 5 "
                 "to 8 minutes, add garlic and spices for a minute, then pour in about 4 cups (1 liter) of stock with "
                 "your main ingredients, like vegetables, beans, lentils or chicken. Simmer 20 to 30 minutes until "
                 "everything is tender, season with salt at the end, and blend part or all of it if you want it "
                 "creamy."]},

    {"id": "cooking.tech.thicken",
     "any": ["thicken", "thickening", "thicker", "thickener", "too thin", "too watery", "too runny", "runny",
             "watery"],
     "also": [["sauce", "sauces", "soup", "soups", "gravy", "stew", "stews", "chili", "curry", "curries",
               "pan sauce", "pasta sauce", "tomato sauce", "broth"]],
     "not": ["hair", "eyebrows", "beard", "frosting", "smoothie", "nails", "paint", "stool", "eyes"] + NOT_FOOD_FOR,
     "answers": ["The quickest fix is a cornstarch slurry: whisk 1 tablespoon of cornstarch into 2 tablespoons of cold "
                 "water, stir it into the simmering liquid and cook a minute or two until it thickens; that handles "
                 "about 2 cups (500 ml). You can also simmer it uncovered so it reduces, whisk in a roux of equal "
                 "parts butter and flour cooked for 2 minutes, or, for soups, blend part of the soup and stir it back "
                 "in."]},

    {"id": "cooking.tech.too_salty",
     "any": ["too salty", "too much salt", "oversalted", "over salted", "salty", "added too much salt"],
     "also": [["soup", "soups", "sauce", "sauces", "stew", "chili", "curry", "gravy", "dish", "dinner", "cooked",
               "cooking", "made", "added", "recipe", "rice", "pasta", "potatoes", "meat", "broth", "beans", "fix"]],
     "not": ["diet", "eat too much", "eating too much", "blood pressure", "health", "healthy", "craving", "cravings",
             "crave", "intake", "snacks", "chips", "sodium", "sweat", "ocean", "sea", "water"] + NOT_FOOD_FOR,
     "answers": ["Dilute it: add more unsalted liquid (water, unsalted stock, cream or canned tomatoes), or bulk it up "
                 "with more of the unsalted main ingredients like vegetables, beans, rice or pasta. A squeeze of lemon "
                 "or a dash of vinegar doesn't remove salt but balances it, so the dish tastes less salty, and a "
                 "pinch of sugar helps in tomato sauces. The old raw-potato trick barely works, sadly."]},

    {"id": "cooking.tech.too_spicy",
     "any": ["too spicy", "too hot", "too much spice", "too much chili", "too much chilli", "too much heat",
             "too much cayenne", "tone down the spice", "less spicy", "make it less spicy", "reduce the spice",
             "reduce the heat"],
     "also": [["dish", "curry", "chili", "soup", "sauce", "food", "made", "cooked", "cooking", "recipe", "stew",
               "salsa", "dinner", "meal", "fix"]],
     "not": ["weather", "outside", "room", "house", "temperature", "summer", "shower", "bath", "coffee", "tea",
             "drink", "oven", "pan", "grill", "stove", "burner"] + NOT_FOOD_FOR,
     "answers": ["Stir in something creamy, sweet or sour to tame the heat: yogurt, sour cream, coconut milk or cream, a "
                 "spoonful of peanut butter, a pinch of sugar or honey, or a squeeze of lime. You can also make the "
                 "batch bigger with more of the unspiced base, like tomatoes, beans, broth or vegetables. Serve it with "
                 "rice, bread or a cooling yogurt sauce on the side, since dairy eases the burn better than water."]},

    {"id": "cooking.tech.rest_meat",
     "any": ["rest", "resting", "rested", "let it rest", "let it sit"],
     "also": [MEATS],
     "not": ["rest day", "rest days", "workout", "exercise", "gym", "muscle", "muscles", "sleep", "the rest",
             "rest of", "eat", "eating", "diet", "vegetarian", "vegan", "after eating", "marinate", "marinade",
             "dough", "batter"] + NOT_FOOD_FOR,
     "answers": ["Resting lets the juices that were pushed toward the center settle back through the meat, so they stay "
                 "in it instead of running across the board when you slice. Rest steaks and chops about 5 minutes, a "
                 "whole chicken 10 to 15, and big roasts or a turkey 20 to 30, loosely tented with foil. The "
                 "temperature also rises about 5 F (3 C) while it rests, so take it off the heat a little early."]},

    {"id": "cooking.tech.poach_eggs",
     "any": ["poach", "poached", "poaching"],
     "also": [["egg", "eggs"]],
     "not": NOT_FOOD_FOR,
     "answers": ["Bring a pot of water to a bare simmer, with small bubbles rather than a rolling boil, and add a splash "
                 "of vinegar. Crack a very fresh egg into a small cup (or a fine sieve to drain the watery white), stir "
                 "the water into a gentle whirlpool and slide the egg into the center. Cook 3 to 4 minutes for a runny "
                 "yolk, then lift it out with a slotted spoon and blot it on a paper towel."]},

    {"id": "cooking.tech.scrambled_eggs",
     "any": ["scrambled eggs", "scrambled egg", "scramble eggs", "scramble an egg", "scrambling eggs",
             "scramble the eggs", "scramble some eggs"],
     "also": [["how", "fluffy", "creamy", "soft", "perfect", "best", "tips", "make", "making", "cook", "cooking",
               "dry", "rubbery", "watery", "secret", "better"]],
     "not": ["ideas", "breakfast ideas", "what to eat", "calories", "healthy", "how about"] + NOT_FOOD_FOR,
     "answers": ["Whisk 2 or 3 eggs with a pinch of salt until no streaks remain, melt a knob of butter in a non-stick "
                 "pan over medium-low heat, and pour them in. Stir slowly with a spatula, pushing the curds from the "
                 "edges to the middle, and take the pan off the heat while they still look a little wet, since they "
                 "keep cooking on the plate. Low heat is the whole secret; a splash of milk or cream makes them extra "
                 "soft."]},

    {"id": "cooking.tech.omelette",
     "any": ["omelette", "omelettes", "omelet", "omelets"],
     "also": [["how", "make", "making", "cook", "cooking", "fold", "flip", "perfect", "fluffy", "tips", "best",
               "stick", "sticking", "breaks", "falls apart", "secret", "good omelette", "good omelet"]],
     "not": ["calories", "healthy", "restaurant"] + NOT_FOOD_FOR,
     "answers": ["Whisk 2 or 3 eggs with a pinch of salt, melt a little butter in an 8 inch (20 cm) non-stick pan over "
                 "medium heat, and pour them in. Stir for a few seconds, then let them set, pushing the edges toward "
                 "the center and tilting the pan so raw egg runs underneath. When the top is almost set, add cheese, "
                 "ham or cooked vegetables to one half, fold the other half over and slide it out, about 2 to 3 "
                 "minutes in all."]},

    {"id": "cooking.tech.pancakes",
     "any": ["pancake", "pancakes", "flapjacks", "hotcakes"],
     "also": [["fluffy", "fluffier", "flat", "rubbery", "tough", "dense", "thin", "how to make", "make", "making",
               "perfect", "tips", "flip", "flipping", "when to flip", "temperature", "heat", "burn", "burnt",
               "burning", "raw", "gummy", "batter", "stick", "sticking", "cook", "cooking"]],
     "not": ["egg substitute", "without eggs", "no eggs", "instead of eggs", "buttermilk", "toppings", "topping",
             "ideas", "restaurant", "near me", "calories", "healthy", "healthier", "protein", "pancake mix",
             "box mix", "pancake day", "pancake tuesday", "shrove", "pan"] + NOT_FOOD_FOR,
     "answers": ["For fluffy pancakes, stir the batter only until the flour disappears (a few lumps are fine), let it "
                 "rest 5 to 10 minutes, and make sure your baking powder is fresh. Cook on a lightly buttered pan or "
                 "griddle over medium heat, about 375 F (190 C), and flip once bubbles pop on the surface and the "
                 "edges look set, usually after 2 to 3 minutes; the second side needs about a minute. If they brown "
                 "before the middle cooks, turn the heat down."]},

    {"id": "cooking.tech.dried_beans",
     "any": ["dried beans", "dry beans", "soak beans", "soaking beans", "soak the beans", "cook beans",
             "cooking beans", "beans from scratch", "chickpeas", "black beans", "kidney beans", "pinto beans",
             "lentils"],
     "also": [["soak", "soaking", "soaked", "cook", "cooking", "cooked", "boil", "simmer", "how long", "overnight",
               "from scratch", "dried", "dry", "tender", "hard", "still hard"]],
     "not": ["canned", "calories", "protein", "salad", "recipe", "recipes", "ideas", "hummus", "grow", "growing",
             "instant pot", "pressure cooker"] + NOT_FOOD_FOR,
     "answers": ["Soak dried beans overnight in plenty of cold water (or boil them 2 minutes and let them sit an hour), "
                 "then drain, cover with fresh water by 2 inches (5 cm) and simmer gently with the lid ajar. Black "
                 "beans take about 1 to 1 1/2 hours, chickpeas 1 1/2 to 2, and kidney beans 1 to 1 1/2 after a 10 "
                 "minute hard boil, which makes them safe to eat. Lentils need no soaking and cook in 20 to 30 "
                 "minutes."]},

    {"id": "cooking.tech.tofu",
     "any": ["tofu"],
     "also": [["crispy", "crisp", "cook", "cooking", "make", "making", "how to", "fry", "frying", "bake", "baking",
               "press", "pressing", "soggy", "prepare", "season", "marinate", "air fryer", "bland"]],
     "not": ["calories", "protein", "healthy", "recipe ideas"] + NOT_FOOD_FOR,
     "answers": ["Use firm or extra-firm tofu and press it for 15 to 30 minutes between towels under something heavy, "
                 "then cut it into cubes and toss with a tablespoon each of soy sauce and cornstarch. Pan-fry in a hot, "
                 "oiled pan for 2 to 3 minutes per side, or bake at 400 F (200 C) for 25 to 30 minutes, flipping "
                 "halfway, until golden and crisp. Add any sauce at the very end so it stays crunchy."]},

    {"id": "cooking.tech.fresh_vs_dried_herbs",
     "any": ["dried herbs", "fresh herbs", "dried basil", "dried oregano", "dried thyme", "dried parsley",
             "dried rosemary", "fresh basil", "fresh thyme", "fresh parsley", "fresh rosemary", "fresh cilantro",
             "dried dill", "fresh dill", "dry herbs"],
     "also": [["instead", "substitute", "convert", "conversion", "ratio", "how much", "swap", "replace", "vs",
               "versus", "difference", "when to add", "add", "use"]],
     "not": ["grow", "growing", "garden", "plant", "store", "storing", "keep fresh", "keep them fresh", "dry them",
             "drying", "how to dry", "preserve", "freeze"],
     "answers": ["Use about a third as much dried herb as fresh: 1 teaspoon of dried for 1 tablespoon of fresh. Add "
                 "dried herbs early in cooking so they have time to soften and release their flavor, and stir in "
                 "tender fresh herbs like basil, parsley, cilantro and dill at the end; woody ones like rosemary, "
                 "thyme and sage can go in early either way."]},

    {"id": "cooking.tech.spice_basics",
     "any": ["spice", "spices", "spice rack", "seasoning", "seasonings", "herbs and spices"],
     "also": [["essential", "essentials", "basic", "basics", "starter", "every kitchen", "must have", "must haves",
               "stock", "need", "beginner", "beginners", "pantry", "rack", "collection", "first"]],
     "not": ["cast iron", "wok", "pan", "skillet", "grill", "grates", "spice girls", "spice up", "spice things up",
             "relationship", "life", "spicy", "pumpkin spice", "latte", "chicken", "beef", "steak", "pork", "fish",
             "salmon", "vegetables", "potatoes", "lamb", "tofu", "rice"],
     "answers": ["A great starter spice rack: kosher salt, black peppercorns, garlic powder, onion powder, smoked or "
                 "sweet paprika, ground cumin, chili flakes, cinnamon, dried oregano and bay leaves, plus an Italian "
                 "herb blend. That covers roast chicken, chili, tacos, pasta sauce and most baking. Buy small jars, "
                 "keep them away from the stove's heat, and replace ground spices after about a year, when they "
                 "smell faint."]},

    {"id": "cooking.tech.spice_pairings",
     "any": ["spice", "spices", "seasoning", "seasonings", "herbs", "rub", "dry rub", "flavor", "flavour"],
     "also": [["chicken", "turkey", "beef", "steak", "steaks", "burger", "burgers", "pork", "fish", "salmon",
               "shrimp", "seafood", "lamb", "potato", "potatoes", "vegetables", "veggies", "broccoli",
               "cauliflower", "tofu", "rice", "eggs", "lentil", "lentils", "dal", "dahl", "chickpea", "chickpeas",
               "garbanzo", "beans", "black beans", "kidney beans", "quinoa", "couscous", "squash", "butternut squash",
               "mushroom", "mushrooms", "green beans"],
              ["what", "which", "best", "good", "goes with", "go with", "go well", "pair", "pairs", "recommend",
               "ideas", "should i use", "add"]],
     "not": ["cast iron", "wok", "skillet", "spicy food", "too spicy", "season tickets", "hunting", "winter",
             "summer", "spring", "autumn", "harvest", "grow", "growing", "garden", "plant", "planting", "wine",
             "grill grates"] + NOT_FOOD_FOR,
     "answers": [_spice_pairings]},

    {"id": "cooking.tech.stock",
     "any": ["stock", "broth", "bone broth", "chicken stock", "beef stock", "homemade stock"],
     "also": [["make", "making", "homemade", "from scratch", "how", "bones", "carcass", "simmer", "simmering",
               "how long"]],
     "not": ["stock market", "stocks", "in stock", "stock up", "stocking", "invest", "investing", "shares",
             "out of stock", "stock photo", "stock photos", "stock image", "stock images", "stock options",
             "drink", "drinking", "sipping", "benefits", "health", "healthy", "pantry", "fridge", "kitchen",
             "store", "vegetable stock", "veggie stock", "vegetable broth", "veggie broth", "veg stock"] + NOT_FOOD_FOR,
     "answers": ["For chicken stock, cover a roast chicken carcass or about 2 lb (1 kg) of wings or backs with cold "
                 "water, add an onion, a carrot, a celery stick, a bay leaf and a few peppercorns, and simmer very "
                 "gently, uncovered, for 3 to 4 hours, skimming off any foam. Strain and chill it, then lift off the "
                 "fat; it keeps 4 days in the fridge or about 6 months frozen. For beef stock, roast the bones first "
                 "and simmer 6 to 8 hours."]},

    {"id": "cooking.tech.gravy",
     "any": ["gravy"],
     "also": [["make", "making", "how", "homemade", "lumpy", "from drippings", "drippings", "from scratch",
               "without drippings", "easy", "simple"]],
     "not": ["gravy train", "thin", "thicken", "runny", "watery", "too thin"] + NOT_FOOD_FOR,
     "answers": ["Pour off all but about 2 tablespoons of fat from the roasting pan, whisk in 2 tablespoons of flour "
                 "over medium heat and cook for a minute until golden, then slowly whisk in 2 cups (500 ml) of warm "
                 "stock, scraping up the browned bits. Simmer 5 minutes until it coats a spoon and season with salt "
                 "and pepper. No drippings? Use 2 tablespoons of butter instead, and if it's lumpy, strain it or "
                 "blitz it with a stick blender."]},

    {"id": "cooking.tech.vinaigrette",
     "any": ["vinaigrette", "vinaigrettes", "salad dressing", "salad dressings", "homemade dressing",
             "dressing for salad", "dressing for my salad", "make dressing", "make a dressing"],
     "not": ["store bought", "brand", "calories", "healthy", "healthiest", "ranch", "caesar"] + NOT_FOOD_FOR,
     "answers": ["A basic vinaigrette is 3 parts oil to 1 part vinegar or lemon juice: whisk 1 tablespoon of red wine "
                 "vinegar with 1 teaspoon of Dijon mustard, a pinch of salt and pepper and a little minced shallot or "
                 "garlic, then slowly whisk in 3 tablespoons of olive oil, or shake it all in a jar. The mustard keeps "
                 "it from separating, and a drizzle of honey balances sharper vinegars."]},
]
