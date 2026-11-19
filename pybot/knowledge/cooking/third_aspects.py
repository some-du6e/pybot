"""Third aspects of everyday cooking topics (task #772, round 3): the follow-on questions people ask
once the basic method is known. Whether a food is gluten-free, swapping almond, coconut or oat flour
for wheat flour, food sticking to stainless steel, keeping fried food crisp, a buttermilk soak before
frying, storing knives, silicone or bristle pastry brushes, food documentaries and travel food shows,
dairy-free desserts, sugar substitutes for baking, the cut for pot roast, smells in a cutting board,
desserts to make ahead, a special breakfast, cheap cuts of meat and old handwritten recipe cards.

Each entry needs the aspect words and the food, tool or dish, so the method entries in techniques.py,
frying.py, equipment.py, baking.py and diets.py keep the plain how-to asks.
"""

from ._shared import NOT_FOOD_FOR, is_yesno

# (words, answer) for "Is X gluten-free?", checked in order: the first food named answers.
_GLUTEN = [
    (("oat", "oats", "oatmeal", "oat flour", "porridge", "granola", "rolled oats", "steel cut oats"),
     "Oats are gluten-free on their own, but most are grown and milled alongside wheat, so ordinary oats are often "
     "cross-contaminated. For anyone with celiac disease, buy oats labeled certified gluten-free; a few people with "
     "celiac also react to avenin, the protein in oats themselves, so add them slowly."),
    (("buckwheat", "soba"),
     "Yes, buckwheat is gluten-free: despite the name it isn't wheat at all but a seed related to rhubarb. Soba "
     "noodles are often a buckwheat and wheat blend, though, so look for ones labeled 100 percent buckwheat."),
    (("rice", "brown rice", "wild rice", "rice flour", "rice noodles", "basmati", "jasmine rice", "sushi rice",
      "arborio", "glutinous rice", "sticky rice"),
     "Yes, all plain rice is gluten-free, including brown, wild and sticky rice: glutinous rice is named for its "
     "gluey texture, not for gluten. Watch flavored rice mixes, stock cubes and sauces like soy sauce, which can "
     "contain wheat."),
    (("quinoa",),
     "Yes, quinoa is naturally gluten-free; it's a seed, not a grain, and a complete protein. Rinse it before "
     "cooking to wash off its bitter coating, and pick a brand labeled gluten-free if cross-contact matters."),
    (("corn", "cornmeal", "polenta", "grits", "corn tortillas", "cornstarch", "cornflour", "popcorn",
      "tortilla chips", "masa"),
     "Yes, corn is gluten-free, and so are cornmeal, polenta, grits, cornstarch, popcorn and plain corn tortillas. "
     "Check labels on tortillas and chips, though: some are mixed with wheat flour or made on shared lines."),
    (("barley", "rye", "spelt", "farro", "bulgur", "couscous", "semolina", "durum", "kamut", "einkorn", "seitan",
      "malt"),
     "No: barley, rye, spelt, farro, bulgur, couscous, semolina and seitan all contain gluten, since they're wheat "
     "or its close relatives, and malt is made from barley. Rice, quinoa, millet, buckwheat, corn and certified "
     "gluten-free oats are the safe swaps."),
    (("beer", "beers", "lager", "ale"),
     "Most beer isn't: it's brewed from barley and often wheat. Look for beers labeled gluten-free, brewed from "
     "sorghum, rice or millet; 'gluten-reduced' beers still aren't safe for celiac disease. Wine, cider and "
     "distilled spirits are gluten-free."),
    (("wine", "cider", "vodka", "whiskey", "whisky", "tequila", "rum", "gin"),
     "Yes: wine, cider and distilled spirits like vodka, gin, rum, tequila and whiskey are considered gluten-free, "
     "since distilling removes the gluten even from grain spirits. Beer and flavored malt drinks are the ones to "
     "avoid."),
    (("potato", "potatoes", "sweet potato", "sweet potatoes", "fries", "french fries"),
     "Yes, potatoes and sweet potatoes are naturally gluten-free. The catch is what goes on them: fries can share "
     "a fryer with breaded foods, and some seasoned fries and wedges are coated in wheat flour."),
    (("millet", "sorghum", "amaranth", "teff", "tapioca", "arrowroot", "cassava"),
     "Yes, millet, sorghum, amaranth, teff, tapioca, arrowroot and cassava are all naturally gluten-free, and they "
     "make good flours for gluten-free baking. As with any grain, a brand labeled gluten-free avoids cross-contact."),
    (("chocolate",),
     "Plain chocolate is usually gluten-free, since cocoa, sugar and milk contain none. Check the label for barley "
     "malt, wafers, cookie pieces or a 'may contain wheat' warning, which are common in filled bars."),
    (("vinegar", "balsamic"),
     "Yes, almost all vinegar is gluten-free, including distilled, apple cider, wine, rice and balsamic vinegar. "
     "Malt vinegar is the exception: it's made from barley."),
    (("lentils", "chickpeas", "beans", "hummus", "peas"),
     "Yes, lentils, chickpeas, beans and hummus are naturally gluten-free. Dried lentils can pick up stray wheat or "
     "barley grains in processing, so rinse them and pick through them, or buy a brand labeled gluten-free."),
    (("tofu", "tempeh"),
     "Plain tofu is gluten-free. Flavored and marinated tofu can contain soy sauce made with wheat, and some tempeh "
     "is made with barley, so check the label."),
    (("cheese", "milk", "yogurt", "yoghurt", "butter", "cream", "eggs", "egg"),
     "Yes, plain eggs, milk, butter, cream, yogurt and natural cheese are gluten-free. Watch flavored yogurts with "
     "granola or cookie bits, and some processed cheese sauces thickened with wheat flour."),
]
_GLUTEN_WORDS = sorted({w for words, _ in _GLUTEN for w in words})


def _gluten(turn, ctx):
    for words, text in _GLUTEN:
        for w in words:
            if (" " in w and (" %s " % w) in turn.padded) or (" " not in w and w in turn.wordset):
                return text
    return _GLUTEN[0][1]


# (words, answer) for almond, coconut and oat flour in place of wheat flour.
_FLOURS = [
    (("coconut flour",),
     "Not cup for cup: coconut flour soaks up far more liquid than wheat flour. Use about 1/4 cup of coconut flour "
     "for every cup of all-purpose, and add one extra egg (or about 1/4 cup of liquid) for each 1/4 cup you use. "
     "It works best in recipes written for it, like muffins and pancakes."),
    (("oat flour",),
     "Yes, mostly: use about 1 1/3 cups of oat flour for each cup of all-purpose flour in cookies, muffins and "
     "pancakes. With no gluten, it gives a softer, more crumbly texture, so it suits quick bakes better than yeast "
     "bread. You can make it by blending rolled oats until fine."),
    (("almond flour", "almond meal", "ground almonds"),
     "You can, but not as a straight swap: almond flour has no gluten and much more fat, so cookies turn out "
     "softer, denser and more tender, and they brown faster. Start by replacing a quarter to half of the flour, or "
     "use a recipe written for almond flour, add an extra egg or 1/2 teaspoon of xanthan gum to hold it together, "
     "and bake about 25 F (15 C) cooler."),
]


def _flour_swap(turn, ctx):
    for words, text in _FLOURS:
        if any((" %s " % w) in turn.padded for w in words):
            return text
    return _FLOURS[-1][1]


FRIED = ["fried chicken", "fried fish", "fried food", "fried foods", "fries", "french fries", "chicken tenders",
         "tempura", "fritters", "onion rings", "deep fry", "deep fried", "deep frying", "frying", "fried",
         "out of the oil", "out of the fryer", "fry"]
BRUSH = ["pastry brush", "pastry brushes", "basting brush", "basting brushes", "kitchen brush", "brush", "brushes"]
BOARD = ["cutting board", "cutting boards", "chopping board", "chopping boards", "wooden board", "wood board",
         "butcher block", "bamboo board"]
SHOW = ["show", "shows", "series", "program", "programs", "programme", "programmes", "tv", "netflix", "watch"]
FOODISH = ["food", "foods", "cooking", "cook", "cuisine", "cuisines", "chef", "chefs", "eating", "eat", "dishes",
           "street food", "restaurants", "culinary"]


ENTRIES = [
    {"id": "cooking.third.gluten_status",
     "any": ["gluten free", "contain gluten", "contains gluten", "have gluten", "has gluten", "got gluten",
             "any gluten", "gluten in", "safe for celiac", "safe for celiacs", "ok for celiac", "ok for celiacs"],
     "also": [_GLUTEN_WORDS],
     "qtypes": ["yesno"],
     "not": NOT_FOOD_FOR + ["soy sauce", "soya sauce", "teriyaki", "tamari", "recipe", "recipes", "bake", "baking",
                           "dense", "crumbly", "binder", "xanthan", "restaurant", "restaurants", "menu"],
     "weight": 0.1,
     "answers": [_gluten]},

    {"id": "cooking.third.alt_flour_swap",
     "any": ["almond flour", "almond meal", "ground almonds", "coconut flour", "oat flour"],
     "also": [["instead", "substitute", "substituting", "swap", "swapping", "replace", "replacing", "in place of",
               "use", "switch", "sub", "rather than", "work"]],
     "not": NOT_FOOD_FOR + ["gluten free", "celiac", "coeliac"],
     "weight": 0.1,
     "answers": [_flour_swap]},

    {"id": "cooking.third.stainless_sticking",
     "any": ["stick", "sticks", "sticking", "stuck", "sticky", "keeps sticking", "get stuck", "gets stuck",
             "stuck to", "sticks to", "sticking to", "stick to", "glued"],
     "also": [["stainless", "stainless steel", "steel pan", "steel pans", "steel skillet", "steel frying pan",
               "tri ply", "clad pan"]],
     "not": NOT_FOOD_FOR + ["non stick", "nonstick", "sticker", "stickers"],
     "weight": 0.2,
     "answers": ["Food sticks to stainless steel when the pan or the oil isn't hot enough, or when you move it too "
                 "soon. Heat the empty pan over medium for 2 to 3 minutes, until a drop of water skitters across it "
                 "in a ball, then add the oil and wait until it shimmers. Pat meat and fish dry, don't crowd the pan, "
                 "and leave the food alone: it releases on its own once a crust forms."]},

    {"id": "cooking.third.fried_crisp",
     "any": ["crispy", "crisp", "crunchy", "crunch", "soggy", "limp", "greasy", "go soft", "goes soft",
             "get soft", "gets soft", "turn soft", "turns soft"],
     "also": [FRIED],
     "not": NOT_FOOD_FOR + ["air fryer", "air fry", "air fried", "air frying", "reheat", "reheating", "reheated",
                           "leftover", "leftovers", "oven fried", "oven fry", "bake", "baked", "baking", "roast",
                           "roasted", "potato chips", "bacon", "tofu", "skin"],
     "weight": 0.1,
     "answers": ["Drain fried food on a wire rack set over a baking sheet, not on paper towels, which trap steam and "
                 "soften the bottom. Salt it while it's hot, and keep batches warm on the rack in a 200 F (95 C) "
                 "oven instead of covering them. Crispness starts in the pot: keep the oil at 325 to 350 F (165 to "
                 "175 C), fry in small batches so it doesn't cool, and mix a few tablespoons of cornstarch into the "
                 "flour."]},

    {"id": "cooking.third.buttermilk_soak",
     "any": ["buttermilk"],
     "also": [["chicken", "fried chicken", "drumsticks", "thighs", "wings", "tenders"],
              ["soak", "soaking", "soaked", "marinate", "marinating", "marinade", "brine", "brining", "dip",
               "before frying", "before i fry", "why", "how long", "overnight", "should i"]],
     "not": NOT_FOOD_FOR + ["substitute", "instead", "do not have", "no buttermilk", "out of buttermilk",
                           "without buttermilk", "replace", "make buttermilk", "pancakes", "biscuits"],
     "weight": 0.1,
     "answers": [lambda turn, ctx: ("Yes, " if is_yesno(turn) else "") + (
         "a buttermilk soak is the classic step for fried chicken: its mild acid and the salt you add tenderize the "
         "meat and season it through, and the buttermilk left on the pieces helps the flour coating cling. Stir a "
         "tablespoon of salt and a dash of hot sauce into 2 cups (500 ml) of buttermilk, soak the chicken in the "
         "fridge for 4 to 24 hours, then let the excess drip off before you dredge.")]},

    {"id": "cooking.third.knife_storage",
     "any": ["store", "storing", "storage", "stored", "magnetic strip", "magnetic strips", "knife block",
             "knife blocks", "in a drawer", "in the drawer", "knife holder", "knife holders"],
     "also": [["knife", "knives"]],
     "not": NOT_FOOD_FOR + ["sharpen", "sharpening", "sharpener", "hone", "honing", "how often", "dishwasher",
                           "buy", "buying", "which knife", "what knife", "best knife", "set", "store bought"],
     "weight": 0.1,
     "answers": ["Keep them out of a loose drawer, where the blades knock against other tools and chip. A wall-"
                 "mounted magnetic strip, a knife block or an in-drawer knife organizer all protect the edge; slide "
                 "blades into a block with the spine down so the edge doesn't drag. Dry them before you put them "
                 "away, and use blade guards on any that live in a drawer."]},

    {"id": "cooking.third.brush_material",
     "any": ["silicone", "bristle", "bristles", "natural hair", "boar hair", "boar bristle", "nylon"],
     "also": [BRUSH],
     "not": NOT_FOOD_FOR + ["hair brush", "hairbrush", "toothbrush", "paint", "painting", "makeup", "grill brush",
                           "grill grates", "grates"],
     "weight": 0.1,
     "answers": ["Each has its job. Silicone brushes clean easily, go in the dishwasher, never shed and handle hot "
                 "glazes, marinades and barbecue sauce, but they hold less liquid and can leave streaks. Natural-"
                 "bristle brushes soak up more and lay a thin, even coat of egg wash or melted butter on delicate "
                 "pastry, but they need hand washing and can shed a bristle. Many cooks keep one of each: silicone "
                 "for savory jobs, bristle for baking."]},

    {"id": "cooking.third.food_documentaries",
     "any": ["documentary", "documentaries", "docuseries", "docu series", "food doc", "food docs"],
     "also": [FOODISH + ["sushi", "baking", "kitchen", "kitchens", "restaurant"]],
     "not": NOT_FOOD_FOR + ["nature", "animal", "animals", "true crime", "history", "war", "music", "sports"],
     "weight": 0.1,
     "answers": ["Chef's Table on Netflix is the standout, with each episode a beautifully shot portrait of one chef. "
                 "Jiro Dreams of Sushi follows an 85-year-old Tokyo sushi master, Salt Fat Acid Heat teaches the "
                 "basics of good cooking as it travels, and Street Food visits street cooks across Asia and Latin "
                 "America. For where our food comes from, try Food, Inc. or Rotten."]},

    {"id": "cooking.third.travel_food_shows",
     "any": ["travel", "travels", "traveling", "travelling", "around the world", "different countries",
             "other countries", "different cultures", "other cultures", "world cuisine", "world cuisines",
             "international", "global", "abroad", "different cuisines", "explore"],
     "also": [SHOW, FOODISH],
     "not": NOT_FOOD_FOR + ["trip", "flight", "flights", "pack", "packing", "visa", "passport", "hotel",
                           "eat when", "safe to eat", "food poisoning", "allergy", "allergies"],
     "weight": 0.05,
     "answers": ["Anthony Bourdain's Parts Unknown and No Reservations are the classics, mixing food, culture and "
                 "travel in every episode. Somebody Feed Phil on Netflix is lighter and funnier, Street Food visits "
                 "street cooks across Asia and Latin America, and Stanley Tucci: Searching for Italy tours Italian "
                 "cooking one region at a time."]},

    {"id": "cooking.third.dairy_free_dessert",
     "any": ["lactose intolerant", "lactose intolerance", "lactose free", "dairy free", "dairy allergy",
             "allergic to dairy", "allergic to milk", "milk allergy", "no dairy", "can not have dairy",
             "can not eat dairy", "without dairy", "avoid dairy", "avoids dairy", "off dairy"],
     "also": [["dessert", "desserts", "sweet", "sweets", "treat", "treats", "cake", "cakes", "pudding",
               "something sweet", "bake for", "baking for"]],
     "not": NOT_FOOD_FOR + ["ice cream brand", "symptoms", "test", "doctor"],
     "weight": 0.15,
     "answers": ["Plenty of desserts are dairy-free by nature: a fruit crumble or crisp topped with oil or vegan "
                 "butter, sorbet, meringues or a pavlova with whipped coconut cream, angel food cake, or a rich "
                 "chocolate mousse made with coconut cream. For cakes and brownies, use a neutral oil or vegan block "
                 "butter instead of butter and oat or almond milk instead of milk, and check that the chocolate is "
                 "dairy-free."]},

    {"id": "cooking.third.baking_sweeteners",
     "any": ["sweetener", "sweeteners", "erythritol", "stevia", "monk fruit", "allulose", "splenda", "sucralose",
             "xylitol", "sugar substitute", "sugar substitutes", "sugar replacement", "sugar replacements",
             "sugar alternative", "sugar alternatives", "sugar free", "instead of sugar"],
     "also": [["bake", "baking", "baked", "cake", "cakes", "cookies", "cookie", "muffins", "brownies", "dessert",
               "desserts", "pie", "cheesecake", "frosting", "birthday cake"],
              ["diabetic", "diabetes", "blood sugar", "sugar free", "keto", "low carb", "which", "what", "best",
               "work", "works", "use", "recommend", "good"]],
     "not": NOT_FOOD_FOR + ["honey", "maple", "dates", "banana", "bananas", "applesauce", "coffee", "tea", "drink",
                           "drinks", "soda"],
     "weight": 0.1,
     "answers": ["For baking, erythritol or allulose blends, often mixed with monk fruit (Swerve and Lakanto are "
                 "common brands), work best: they measure cup for cup like sugar and bake with a similar texture, "
                 "and allulose even browns like sugar. Pure stevia and monk fruit are hundreds of times sweeter, so "
                 "use them only in recipes written for them. Xylitol works too, but it's toxic to dogs."]},

    {"id": "cooking.third.pot_roast_cut",
     "any": ["cut", "cuts", "cut of beef", "cut of meat", "kind of beef", "type of beef", "kind of meat",
             "type of meat", "which beef", "what beef", "which meat", "what meat", "roast should i buy"],
     "also": [["pot roast", "pot roasts", "braised beef", "beef roast", "roast beef", "slow cooker roast"]],
     "not": NOT_FOOD_FOR + ["leftover", "leftovers", "carve", "carving", "slice it", "sandwich"],
     "weight": 0.15,
     "answers": ["Chuck roast is the best cut for pot roast: it's well marbled and full of connective tissue that "
                 "melts into tender, shreddable meat after about 3 hours of slow braising. Brisket works well too, "
                 "while bottom round or rump roast is leaner and slices neatly but dries out more easily. Look for a "
                 "3 to 4 pound (1.5 to 2 kg) chuck roast with plenty of fat running through it."]},

    {"id": "cooking.third.board_smell",
     "any": ["smell", "smells", "smelly", "odor", "odors", "odour", "odours", "stink", "stinks", "stinky",
             "garlic smell", "onion smell", "fishy"],
     "also": [BOARD],
     "not": NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": ["Sprinkle the board with coarse salt and scrub it with the cut side of half a lemon, let it sit for "
                 "5 minutes, then rinse and dry it standing on its edge. For stubborn smells, spread on a paste of "
                 "baking soda and water or wipe it with white vinegar. Once it's dry, a thin coat of food-grade "
                 "mineral oil keeps smells from soaking in next time."]},

    {"id": "cooking.third.make_ahead_dessert",
     "any": ["make ahead", "made ahead", "ahead of time", "the day before", "the night before", "in advance",
             "prepare ahead", "prep ahead", "a day ahead", "day ahead", "advance", "beforehand"],
     "also": [["dessert", "desserts", "pudding", "puddings", "sweet course"]],
     "not": NOT_FOOD_FOR + ["cake decorating", "decorate", "decorating", "frosting", "frost", "freeze cake"],
     "weight": 0.15,
     "answers": ["Tiramisu, panna cotta, chocolate mousse and cheesecake are all better made the day before, since "
                 "they need hours in the fridge to set. A lemon tart, a trifle, or a fruit crisp you warm up while "
                 "you eat dinner work too, and ice cream or a semifreddo can be made days ahead. Leave whipped cream "
                 "and fresh fruit until just before serving."]},

    {"id": "cooking.third.special_breakfast",
     "any": ["breakfast in bed", "birthday breakfast", "special breakfast", "anniversary breakfast",
             "fancy breakfast", "romantic breakfast", "surprise breakfast", "breakfast for her birthday",
             "breakfast for his birthday", "mother's day breakfast", "mothers day breakfast",
             "father's day breakfast", "fathers day breakfast", "valentine's breakfast"],
     "not": NOT_FOOD_FOR + ["hotel", "restaurant", "restaurants", "cafe", "diner", "near me"],
     "weight": 0.15,
     "answers": ["Keep it simple but make it feel like a treat: fluffy pancakes or French toast with fresh berries "
                 "and whipped cream, or eggs Benedict if you're confident with hollandaise. Add fresh orange juice "
                 "or a mimosa, good coffee and a small flower on the tray. Do the chopping and set out the pans the "
                 "night before, so you're not clattering around while they sleep."]},

    {"id": "cooking.third.cheap_cuts",
     "any": ["cheap cut", "cheap cuts", "cheaper cut", "cheaper cuts", "inexpensive cut", "inexpensive cuts",
             "budget cut", "budget cuts", "tough cut", "tough cuts", "tougher cut", "tougher cuts", "cheap meat",
             "cheaper meat", "cheap steak", "cheap steaks", "budget meat", "affordable cuts", "cheap beef",
             "cheap pork"],
     "not": NOT_FOOD_FOR + ["dog food", "cat food"],
     "weight": 0.15,
     "answers": ["Cook them low and slow, or slice them thin. Chuck, beef shin, pork shoulder and lamb shoulder turn "
                 "meltingly tender after 2 to 3 hours of braising or slow cooking in some liquid, and chicken thighs "
                 "stay juicier than breasts for less money. Cheap steaks like flank, skirt or bavette are best "
                 "marinated, seared hot and sliced thinly against the grain, and a pressure cooker cuts a braise to "
                 "about an hour."]},

    {"id": "cooking.third.recipe_cards",
     "any": ["recipe card", "recipe cards", "handwritten recipe", "handwritten recipes", "hand written recipe",
             "hand written recipes", "recipe box", "recipe tin"],
     "also": [["fade", "fading", "faded", "protect", "protecting", "preserve", "preserving", "frame", "framed",
               "framing", "display", "laminate", "laminating", "stain", "stained", "stains", "damage", "damaged",
               "falling apart", "fragile", "yellow", "yellowing", "torn", "last", "safe", "keep them", "store"]],
     "not": NOT_FOOD_FOR + ["app", "apps", "digital", "website", "cookbook", "book"],
     "weight": 0.15,
     "answers": ["Scan or photograph every card first, so the recipe and the handwriting are safe whatever happens "
                 "to the paper. Then keep the originals in acid-free polypropylene sleeves or an archival box, away "
                 "from sunlight, heat and kitchen steam, and skip laminating, since its heat and glue can damage old "
                 "ink. For one you want on the wall, a framer can mount it behind UV-filtering glass on an acid-free "
                 "mat."]},
]
