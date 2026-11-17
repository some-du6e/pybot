"""Kitchen fixes, quick food-safety checks and small techniques: a split sauce, too much garlic, bland food,
egg whites that won't whip, seized chocolate; raw cookie dough, slightly pink chicken, whether eggs or fish are
fresh, how long food can sit out; zesting, separating and folding eggs, tempering chocolate, carving, brining,
braising and deglazing, and the pan size for lasagna.

Too salty, too spicy and too thin are in techniques.py; fridge life is in kitchen_tips.py.
"""

from ._shared import is_yesno

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "parrot", "hamster",
        "rabbit"]


def _bland(turn, ctx):
    if turn.has_any(("chicken",)):
        return ("Season it ahead: salt chicken at least 30 minutes before cooking, or overnight, or marinate it in "
                "yogurt or oil with garlic, lemon and spices. Brown it well in a hot pan or oven so it gets a golden "
                "crust, then finish with a quick pan sauce, fresh herbs or a squeeze of lemon.")
    return ("Season in layers: add salt a little at a time and taste, then brighten it with a squeeze of lemon or a "
            "splash of vinegar, which wakes up flat flavors. A spoonful of tomato paste, soy sauce, miso or a "
            "Parmesan rind adds savory depth, and fresh herbs, black pepper or a pinch of chili finish it.")


def _raw_dough(turn, ctx):
    lead = "Not completely. " if is_yesno(turn) else ""
    return lead + ("Raw flour can carry E. coli and raw eggs can carry salmonella, so a taste is a small risk but a "
                   "bowlful is a bigger one. For dough you can eat, heat-treat the flour in the microwave to 165 F "
                   "(74 C) and skip the eggs or use pasteurized ones; store-bought edible cookie dough is made that "
                   "way.")


def _pink(turn, ctx):
    if turn.has_any(("pork", "pork chop", "pork chops", "pork loin", "tenderloin")):
        return ("A little pink is fine for pork: it's safe at 145 F (63 C) with a 3-minute rest, which leaves the "
                "center slightly rosy and juicy. Ground pork is different and needs 160 F (71 C).")
    if turn.has_any(("burger", "burgers", "ground beef", "hamburger")):
        return ("For burgers, go by temperature rather than color: ground beef is safe at 160 F (71 C), since grinding "
                "spreads surface bacteria through the meat. A steak can be pink inside, but a burger should reach "
                "160 F in the center.")
    lead = "Go by temperature, not color. " if is_yesno(turn) else ""
    return lead + ("Chicken is safe once the thickest part reaches 165 F (74 C), and thighs can stay slightly pink "
                   "near the bone even when done. Without a thermometer, if the juices run pink or the meat looks "
                   "glossy and translucent, put it back for a few more minutes.")


def _eggs_fresh(turn, ctx):
    return ("Do the float test: lower the egg into a bowl of water. Fresh eggs sink and lie flat, older ones stand on "
            "end but are still fine to cook, and an egg that floats should be thrown out. Refrigerated eggs usually "
            "keep 3 to 5 weeks, and a bad one smells unmistakably of sulfur when you crack it.")


def _fish_fresh(turn, ctx):
    return ("Fresh fish smells clean, like the sea, never fishy or sour; the flesh is firm and springs back when "
            "pressed, and fillets look moist and glossy, not dull or brown at the edges. Whole fish should have clear, "
            "bulging eyes and bright red gills. Cook or freeze it within 1 to 2 days.")


# Food that already sat out all night: the ask is whether to eat it, so the answer leads with the verdict.
_OVERNIGHT = ("overnight", "all night", "last night", "since yesterday", "all day", "since this morning")


def _sit_out(turn, ctx):
    if any((" %s " % w) in turn.padded for w in _OVERNIGHT):
        return ("Sadly, it's not worth the risk: throw it out. Bacteria multiply fast in food that sits between 40 and "
                "140 F (4 and 60 C) for over 2 hours, and some make toxins that boiling doesn't break down, even when it "
                "looks and smells fine. Next time, split a big pot into shallow containers so it cools quickly, and get "
                "it into the fridge within 2 hours.")
    return ("Cooked food is safe at room temperature for up to 2 hours, or 1 hour when it's above 90 F (32 C), such as "
            "at a picnic; after that, bacteria multiply fast between 40 and 140 F (4 and 60 C). Refrigerate leftovers "
            "within that window, and throw out anything left out overnight.")


ENTRIES = [
    {"id": "cooking.fix.split_sauce",
     "any": ["split", "curdled", "curdle", "curdling", "broke", "broken", "separated", "separating", "seperated",
             "grainy"],
     "also": [["sauce", "hollandaise", "mayo", "mayonnaise", "gravy", "custard", "cream sauce", "cheese sauce",
               "alfredo", "aioli", "bechamel", "ganache"]],
     "not": PETS + ["bill", "check", "relationship", "parents", "glass", "bottle"],
     "weight": 0.1,
     "answers": ["Take it off the heat right away and whisk in a tablespoon of cold water or cream. For a broken "
                 "hollandaise or mayo, whisk a fresh egg yolk in a clean bowl and slowly drizzle the split sauce into "
                 "it. A curdled cream or cheese sauce often smooths out with a quick blitz of a stick blender; next "
                 "time, keep the heat low and add dairy off the boil."]},
    {"id": "cooking.fix.too_much_garlic",
     "any": ["too much garlic", "too garlicky", "so much garlic", "overpowering garlic", "garlic is overpowering",
             "too much onion", "too much ginger", "too much lemon", "too much vinegar", "too sour", "too sweet",
             "too much sugar"],
     "also": [["sauce", "soup", "dish", "stew", "curry", "chili", "dressing", "food", "recipe", "pasta", "fix",
               "fixing", "save", "balance", "tone down", "how"]],
     "not": PETS + ["coffee", "tea", "cake", "cookies", "baking", "diet", "eat too much", "eating too much"],
     "weight": 0.1,
     "answers": [lambda turn, ctx: (
         "Dilute it: make more of the dish without the garlic and combine, or add extra tomatoes, cream, stock or "
         "beans. Simmering it longer mellows raw garlic, and a squeeze of lemon or a pinch of sugar softens a harsh "
         "bite."
         if turn.has_any(("garlic", "garlicky", "onion", "ginger")) else
         "Balance it with the opposite taste: a pinch of salt or a splash of lemon or vinegar cuts too much sweetness, "
         "while a little sugar, honey, cream or butter softens something too sour. If it's still too strong, add more "
         "of the base, like stock, tomatoes or cream, to dilute it.")]},
    {"id": "cooking.fix.bland",
     "any": ["bland", "tasteless", "no flavor", "no flavour", "lacks flavor", "lacking flavor", "needs more flavor",
             "more flavorful", "more flavourful", "more flavor", "more flavour", "flavorless", "flavourless",
             "tastes like nothing", "taste like nothing", "boring taste", "tastes boring", "tastes flat"],
     "also": [["soup", "soups", "stew", "chili", "sauce", "curry", "chicken", "rice", "food", "cooking", "dish",
               "dishes", "meals", "beans", "lentils", "pasta", "stir fry", "meat", "tofu", "dinner"]],
     "not": PETS + ["diet", "sick", "covid", "cold", "taste buds", "lost my sense", "pregnant", "vegetables taste"],
     "weight": 0.1,
     "answers": [_bland]},
    {"id": "cooking.fix.egg_whites",
     "any": ["egg whites", "egg white", "meringue", "meringues"],
     "also": [["will not whip", "won't whip", "not whipping", "will not peak", "not peaking", "no peaks",
               "will not form", "stiff peaks", "soft peaks", "not stiff", "runny", "flat", "fold", "folding",
               "whip", "whipping", "beat", "beating", "why"]],
     "not": PETS + ["protein", "calories", "healthy", "nutrition", "face", "skin", "hair", "omelette", "omelet",
                    "carton", "substitute", "instead"],
     "weight": 0.1,
     "answers": [lambda turn, ctx: (
         "Stir about a quarter of the whipped whites into the batter to lighten it, then add the rest and fold with a "
         "big spatula: cut down through the middle, sweep along the bottom and up the side, and turn the bowl a "
         "quarter turn each time. Stop as soon as no white streaks remain, since overmixing knocks out the air."
         if turn.has_any(("fold", "folding")) else
         "Even a trace of fat stops whites from whipping, so use a spotless glass or metal bowl, not plastic, and make "
         "sure no yolk got in. Room-temperature whites whip faster, a pinch of cream of tartar or a few drops of lemon "
         "juice helps them hold, and add sugar slowly only once they're foamy.")]},
    {"id": "cooking.fix.seized_chocolate",
     "any": ["seized", "seize", "seizing", "grainy chocolate", "lumpy chocolate", "chocolate went hard",
             "chocolate turned hard", "chocolate got thick"],
     "also": [["chocolate", "candy melts", "white chocolate"]],
     "not": PETS,
     "weight": 0.15,
     "answers": [lambda turn, ctx: (
         ("Yes, usually. " if is_yesno(turn) else "") +
         "Stir in boiling water a teaspoon at a time until it turns smooth again; it won't set shiny, but it's fine "
         "for sauces, brownies or ganache. Seizing happens when a drop of water or steam gets in, so keep the bowl and "
         "spoon dry and melt chocolate gently over low heat.")]},
    {"id": "cooking.fix.temper_chocolate",
     "any": ["temper chocolate", "tempering chocolate", "tempered chocolate", "temper the chocolate", "temper dark",
             "temper milk chocolate", "chocolate shiny", "chocolate snap"],
     "not": PETS,
     "weight": 0.1,
     "answers": ["Melt two-thirds of the chopped chocolate gently to about 115 F (46 C) for dark chocolate, then stir "
                 "in the remaining third off the heat until it cools to 88 to 90 F (31 to 32 C), or 86 to 88 F (30 to "
                 "31 C) for milk chocolate. Test a smear on parchment: it should set glossy and snap within 5 "
                 "minutes."]},
    {"id": "cooking.safety.raw_dough",
     "any": ["cookie dough", "raw dough", "cake batter", "brownie batter", "raw batter", "raw flour", "uncooked flour"],
     "also": [["safe", "eat", "eating", "ate", "okay", "ok", "bad", "sick", "risk", "dangerous", "harmful"]],
     "not": PETS + ["ice cream", "freeze", "freezing", "chill", "chilling", "how long", "recipe", "make"],
     "weight": 0.1,
     "answers": [_raw_dough]},
    {"id": "cooking.safety.pink_meat",
     "any": ["pink", "pinkish", "rare", "undercooked", "under cooked", "raw in the middle", "raw inside"],
     "also": [["chicken", "turkey", "pork", "pork chop", "pork chops", "burger", "burgers", "ground beef",
               "hamburger"]],
     "not": PETS + ["hair", "paint", "dress", "shirt", "color scheme", "flamingo", "pink eye", "salmon color",
                    "breast cancer", "rare breed", "rare disease"],
     "weight": 0.1,
     "answers": [_pink]},
    {"id": "cooking.safety.eggs_fresh",
     "any": ["eggs still good", "egg still good", "egg is still good", "eggs are still good", "egg is bad",
             "eggs are bad", "eggs gone bad", "egg gone bad", "eggs go bad", "egg go bad", "float test", "rotten egg",
             "rotten eggs", "egg is fresh", "eggs are fresh", "eggs fresh", "egg fresh", "bad egg", "bad eggs",
             "expired eggs", "eggs expired", "eggs past", "eggs after the expiration", "old eggs", "eggs last",
             "eggs keep", "long do eggs", "eggs good for", "tell if eggs", "tell if an egg"],
     "not": PETS + ["smell in", "house", "drain", "fart", "gas", "chicken coop", "hens", "freeze"],
     "weight": 0.15,
     "answers": [_eggs_fresh]},
    {"id": "cooking.safety.fish_fresh",
     "any": ["fish is fresh", "fresh fish", "fish fresh", "fish has gone bad", "fish is bad", "fish gone off",
             "fish smells", "fish is still good", "seafood is fresh", "fresh seafood", "fish has gone off",
             "fish go bad"],
     "also": [["tell", "know", "check", "sure", "how", "smell", "smells", "buy", "buying", "pick", "look for"]],
     "not": PETS + ["tank", "aquarium", "pond", "goldfish", "fishing", "keep alive", "restaurant", "near me",
                    "where to buy", "market near"],
     "weight": 0.1,
     "answers": [_fish_fresh]},
    {"id": "cooking.safety.sit_out",
     "any": ["sit out", "sitting out", "sat out", "left out", "leave out", "leave it out", "left it out", "left them out",
             "stay out", "out of the fridge", "at room temperature", "unrefrigerated", "out overnight", "out all night",
             "on the counter", "without refrigeration", "left it on the stove", "left them on the stove",
             "left on the stove", "on the stove overnight", "on the stove all night", "on the stovetop overnight",
             "forgot to refrigerate", "forgot to put it in the fridge", "never put it in the fridge"],
     "also": [["food", "cooked", "leftovers", "leftover", "chicken", "rice", "pizza", "meat", "soup", "pasta",
               "casserole", "turkey", "dish", "dishes", "potato salad", "dinner", "lunch", "how long", "chili", "stew",
               "curry", "sauce", "beans", "pot", "takeout", "take out", "still safe", "safe to eat", "okay to eat",
               "ok to eat", "eat it"]],
     "not": PETS + ["butter", "bread", "fruit", "bananas", "tomatoes", "eggs", "cake", "cookies", "pie", "dough",
                    "sourdough", "starter", "milk", "breast milk", "formula", "wine", "cheese", "left out of",
                    "feel left out", "feeling left out", "leave out the", "friends", "group"],
     "weight": 0.1,
     "answers": [_sit_out]},
    {"id": "cooking.tech.zest",
     "any": ["zest", "zesting", "zester"],
     "also": [["lemon", "lemons", "lime", "limes", "orange", "oranges", "citrus", "how", "without", "what is"]],
     "not": PETS + ["zest for life", "zest for", "soap"],
     "weight": 0.1,
     "answers": ["Rub the washed fruit over a Microplane or the fine side of a box grater, turning it as you go, to take "
                 "off only the colored skin; the white pith underneath is bitter. No grater? Peel thin strips with a "
                 "vegetable peeler and chop them finely. One lemon gives about a tablespoon of zest."]},
    {"id": "cooking.tech.separate_eggs",
     "any": ["separate eggs", "separate an egg", "separate the eggs", "separating eggs", "separate the yolk",
             "separate egg whites", "separate yolks", "separate the whites", "separating the yolk",
             "egg separator"],
     "not": PETS,
     "weight": 0.1,
     "answers": ["Crack the egg on a flat surface, then pass the yolk back and forth between the shell halves over a "
                 "bowl, letting the white fall in, or tip the egg into your clean hand and let the white slip through "
                 "your fingers. Separate each egg over a small bowl first so one broken yolk doesn't spoil the batch; "
                 "cold eggs separate more easily."]},
    {"id": "cooking.tech.carve",
     "any": ["carve", "carving", "carve up"],
     "also": [["turkey", "chicken", "roast", "ham", "prime rib", "brisket", "leg of lamb", "roast beef"]],
     "not": PETS + ["pumpkin", "wood", "soap", "statue", "knife set", "electric knife"],
     "weight": 0.1,
     "answers": ["Let the bird rest 20 to 30 minutes, then cut through the skin between leg and body, pull the leg "
                 "outward and cut through the joint; separate the drumstick from the thigh at the joint. Slice down "
                 "along one side of the breastbone, follow the ribcage to free each breast in one piece, and slice it "
                 "crosswise against the grain. Take off the wings at the joint last."]},
    {"id": "cooking.tech.brine",
     "any": ["brine", "brining", "brined", "dry brine", "wet brine"],
     "also": [["turkey", "chicken", "pork", "pork chops", "meat", "how", "how long", "should i"]],
     "not": PETS + ["pickles", "pickle", "olives", "shrimp", "fish tank", "aquarium", "brine shrimp"],
     "weight": 0.1,
     "answers": ["The easiest way is a dry brine: rub about 1 tablespoon of kosher salt per 4 to 5 lb (2 kg) of meat all "
                 "over and under the skin, and refrigerate it uncovered for 1 to 3 days for a turkey, or overnight for "
                 "a chicken. For a wet brine, dissolve 1 cup (about 280 g) of kosher salt in 2 gallons (7.5 L) of "
                 "water and soak the turkey in the fridge for 12 to 24 hours, then rinse and pat it dry."]},
    {"id": "cooking.tech.braise",
     "any": ["braise", "braising", "braised"],
     "also": [["what is", "what does", "meat", "beef", "short ribs", "lamb", "pork", "chicken", "method", "mean",
               "technique", "dutch oven", "stew"]],
     "not": PETS + ["pot roast", "cabbage", "red cabbage", "slow cooker or", "knee", "knees", "ankle", "wrist", "back",
                    "hiking", "injury", "teeth"],
     "weight": 0.05,
     "answers": ["Brown the meat well in a heavy Dutch oven, soften onions, carrots and garlic in the fat, then add wine "
                 "or stock to come about halfway up the meat. Cover and cook it gently at 300 to 325 F (150 to 165 C) "
                 "for 2 1/2 to 3 1/2 hours, until fork-tender. Chuck, short ribs, lamb shanks and pork shoulder are "
                 "ideal for braising."]},
    {"id": "cooking.tech.deglaze",
     "any": ["deglaze", "deglazing", "deglazed", "pan sauce", "fond"],
     "not": PETS + ["fond of", "fondant", "fondue"],
     "weight": 0.1,
     "answers": ["After searing meat, pour off most of the fat, then add about 1/2 cup (120 ml) of wine, stock or even "
                 "water to the hot pan and scrape up the browned bits with a wooden spoon as it sizzles. Let it reduce "
                 "by half, then swirl in a knob of cold butter or a spoonful of mustard for a quick pan sauce."]},
    {"id": "cooking.equip.lasagna_pan",
     "any": ["size pan", "pan size", "size dish", "size baking dish", "size of pan", "size of dish", "what size",
             "how deep", "what pan", "which pan", "kind of pan", "type of pan"],
     "also": [["lasagna", "lasagne"]],
     "not": PETS + ["serving", "servings", "portion", "portions", "slice"],
     "weight": 0.1,
     "answers": ["A 9 by 13 inch (23 by 33 cm) baking dish is the standard for lasagna, holding 3 layers and 8 to 12 "
                 "servings; an 8 or 9 inch (20 to 23 cm) square dish suits half a recipe. Pick one at least 2 1/2 to 3 "
                 "inches (6 to 8 cm) deep, and set it on a sheet pan in case the sauce bubbles over."]},
]
