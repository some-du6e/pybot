"""Everyday kitchen know-how: reheating leftovers (pizza, rice, pasta, fries, steak), cleaning a burnt pot,
ripening avocados, freezing bread, how long cooked food keeps in the fridge, the best beef cut for stew,
which wine to cook with, keeping food warm for guests, cooking frozen vegetables, and side dishes for a main.

Side-dish rows use the id prefix meals.sides: they are meal ideas, not technique answers, and the cooking
tests keep technique answers ("cooking.*") off side-dish asks.
"""

from ._shared import NOT_FOOD_FOR, is_yesno

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "parrot", "hamster",
        "rabbit"]


def _reheat(turn, ctx):
    t = turn
    if t.has_any(("pizza",)):
        return ("Use a skillet: heat the slice over medium-low for 3 to 5 minutes until the base is crisp, then add a "
                "few drops of water to the pan and cover for a minute to melt the cheese. An oven at 375 F (190 C) "
                "on a preheated tray takes about 10 minutes, and an air fryer at 350 F (175 C) about 3 or 4. The "
                "microwave makes the crust soggy.")
    if t.has_any(("rice",)):
        return ("Sprinkle a tablespoon or two of water over the rice, cover it with a damp paper towel or a lid and "
                "microwave for 1 to 2 minutes, stirring halfway, until steaming hot all the way through. Only "
                "reheat rice once, and eat leftovers within a day or two of cooking.")
    if t.has_any(("fries", "chips", "french fries")):
        return ("Spread the fries in a single layer and reheat them in an air fryer at 375 F (190 C) for 3 to 5 "
                "minutes, or in a 425 F (220 C) oven on a preheated tray for 5 to 10, or toss them in a hot skillet "
                "with a little oil. Skip the microwave, which makes them limp.")
    if t.has_any(("steak", "roast beef", "prime rib")):
        return ("Warm it gently so it doesn't overcook: put the steak on a rack in a 250 F (120 C) oven for about 20 "
                "to 30 minutes until warmed through, then sear it for a minute a side in a hot pan to crisp the "
                "outside. Thin slices can simply go into a hot pan with a splash of broth for a minute.")
    if t.has_any(("pasta", "spaghetti", "noodles", "lasagna", "mac and cheese")):
        return ("Add a splash of water, milk or sauce so it doesn't dry out, then warm it in a covered pan over "
                "medium-low heat, stirring now and then, or microwave it covered in 1-minute bursts. A lasagna "
                "reheats best covered with foil in a 350 F (175 C) oven for 20 to 30 minutes.")
    return ("Reheat leftovers until they're steaming hot all the way through, 165 F (74 C), and only once. Add a "
            "splash of water or broth to rice, pasta and stews so they don't dry out, cover them in the microwave "
            "and stir halfway, and use the oven, a skillet or an air fryer for anything that should stay crisp.")


def _burnt_pot(turn, ctx):
    return ("Cover the burnt layer with water, add 2 tablespoons of baking soda (or a cup of white vinegar) and bring "
            "it to a boil for 5 to 10 minutes, then let it cool and scrape with a wooden spoon or a non-scratch "
            "scrubber. For stubborn spots on stainless steel, scrub with a paste of baking soda and water or Bar "
            "Keepers Friend. Never use steel wool on non-stick.")


def _avocado(turn, ctx):
    return ("Put them in a paper bag with a banana or an apple and leave it at room temperature: the ethylene gas "
            "the fruit gives off ripens avocados in 1 to 2 days. They're ready when they yield to gentle pressure. "
            "Then move them to the fridge, where they keep 2 to 3 more days.")


def _freeze_bread(turn, ctx):
    lead = "Yes, bread freezes very well for up to 3 months. " if is_yesno(turn) else "Bread freezes well for up to 3 months. "
    return lead + ("Slice it first, wrap it tightly in plastic wrap or a freezer bag with the air pressed out, and "
                   "toast slices straight from frozen. Thaw a whole loaf at room temperature for 2 to 3 hours, then "
                   "crisp it in a 350 F (175 C) oven for 5 to 10 minutes.")


_FRIDGE = [
    (("raw chicken", "raw turkey", "raw poultry", "raw ground", "ground beef", "ground meat", "mince", "raw fish",
      "fresh fish", "raw seafood", "raw shrimp"),
     "Raw chicken, ground meat and fresh fish keep only 1 to 2 days in the fridge at 40 F (4 C) or below; steaks, "
     "chops and roasts last 3 to 5 days. If you won't cook them in time, freeze them, and thaw them in the fridge."),
    (("hard boiled eggs", "boiled eggs", "hard-boiled eggs"),
     "Hard-boiled eggs keep up to a week in the fridge, ideally unpeeled in a covered container. Peeled ones are "
     "best eaten within a few days, and they shouldn't sit at room temperature for more than 2 hours."),
    (("soup", "stew", "chili"),
     "Soup, stew and chili keep 3 to 4 days in a covered container in the fridge, and 2 to 3 months in the freezer. "
     "Cool it quickly by splitting it into shallow containers, and bring it back to a full simmer when you reheat "
     "it."),
]


def _fridge_life(turn, ctx):
    for keys, text in _FRIDGE:
        if turn.has_any(keys):
            return text
    return ("Cooked leftovers like chicken, meat, rice, pasta and casseroles keep 3 to 4 days in the fridge at 40 F "
            "(4 C) or below. Refrigerate them within 2 hours of cooking in shallow covered containers, or freeze "
            "them for 2 to 3 months; when in doubt, throw it out.")


def _cake_sticking(turn, ctx):
    return ("Grease the pan well with butter or oil, line the bottom with a circle of parchment paper, and dust the "
            "sides with flour (or cocoa for a chocolate cake). Let the cake cool in the pan for 10 to 15 minutes, "
            "run a thin knife around the edge, then turn it out onto a rack: cakes stick when they're turned out "
            "too hot or left to cool completely in the pan.")


def _whole_wheat_bread(turn, ctx):
    return ("Whole-wheat flour soaks up more water, so add about 2 extra tablespoons of water per cup of flour and "
            "let the dough rest 20 to 30 minutes before kneading, which softens the bran. Expect a denser, nuttier "
            "loaf; for a lighter one, use half white bread flour, and a spoonful of honey helps the rise and "
            "tames the bitterness.")


def _slow_cooker_chicken(turn, ctx):
    if turn.has_any(("frozen",)):
        lead = "No, thaw it first. " if is_yesno(turn) else "Thaw it first. "
        return lead + ("Frozen chicken warms so slowly in a slow cooker that it can sit for hours between 40 and 140 F "
                       "(4 and 60 C), where bacteria multiply. Thaw it overnight in the fridge or in cold water, or use "
                       "a pressure cooker like an Instant Pot, which can cook it from frozen.")
    return ("Boneless chicken breasts take about 3 to 4 hours on low or 2 to 3 on high, and thighs 4 to 6 hours on low "
            "or about 3 on high, until they reach 165 F (74 C). Breasts dry out if left all day, so use thighs for long "
            "cooking, and shred the meat with two forks right in the sauce.")


def _stew_cut(turn, ctx):
    return ("Beef chuck is the best cut for stew: it's well marbled and full of connective tissue that melts into "
            "tender, juicy meat after 2 to 3 hours of gentle simmering. Brisket, short ribs and bottom round also "
            "work, but skip lean cuts like sirloin or tenderloin, which turn dry and stringy.")


def _cooking_wine(turn, ctx):
    return ("Use a dry wine you'd happily drink, not salted 'cooking wine': Sauvignon Blanc, Pinot Grigio or dry "
            "vermouth for white, and Merlot, Cabernet Sauvignon, Chianti or Cotes du Rhone for red. Avoid oaky "
            "Chardonnay and sweet wines, since cooking concentrates those flavors, and an inexpensive bottle is "
            "perfectly fine.")


def _keep_warm(turn, ctx):
    return ("Hold cooked dishes in the oven at its lowest setting, around 200 F (95 C), covered with foil, and keep "
            "hot food above 140 F (60 C) so it stays safe. A slow cooker on warm is perfect for soups, mashed "
            "potatoes and meatballs, and a cooler lined with towels keeps a wrapped roast hot for an hour or more.")


def _frozen_veg(turn, ctx):
    return ("Don't thaw them first: roast frozen vegetables straight from the bag on a preheated sheet pan at 425 F "
            "(220 C) with oil and salt for 20 to 25 minutes, turning once, so they brown instead of steaming. For a "
            "quick side, steam or microwave them with a splash of water for 3 to 5 minutes, or add them straight to "
            "soups and stir-fries.")


_SIDES = [
    (("steak", "steaks", "ribeye", "sirloin", "filet mignon", "prime rib", "roast beef"),
     "Classic steak sides are a baked potato, garlic mashed potatoes or crispy roast potatoes, roasted asparagus or "
     "green beans, creamed spinach, sauteed mushrooms and a crisp Caesar or wedge salad. Pick one starch and one "
     "green vegetable, and let the steak be the star."),
    (("salmon", "fish", "cod", "tilapia", "shrimp", "seafood", "halibut", "tuna"),
     "Salmon and other fish go well with light sides: roasted asparagus or green beans, lemony rice or quinoa, "
     "roasted baby potatoes, a cucumber or green salad, or garlicky sauteed spinach. A squeeze of lemon or a dill "
     "yogurt sauce ties it all together."),
    (("pork chops", "pork chop", "pork tenderloin", "pork loin", "pork roast", "ham"),
     "Pork chops pair well with something sweet or tangy: applesauce or roasted apples, mashed or roasted sweet "
     "potatoes, green beans, roasted Brussels sprouts or coleslaw, plus mashed potatoes or rice pilaf for the "
     "starch."),
    (("burger", "burgers", "hot dogs", "bbq", "barbecue", "ribs", "pulled pork", "brisket"),
     "Barbecue and burgers call for picnic sides: coleslaw, potato or pasta salad, corn on the cob, baked beans, "
     "fries or sweet potato fries, mac and cheese, and watermelon or a green salad to keep it fresh."),
    (("chili",),
     "Chili's classic partners are cornbread, rice, a baked potato or tortilla chips, with toppings like grated "
     "cheddar, sour cream, chopped onions and avocado, and a crisp green salad or slaw on the side."),
    (("lasagna", "lasagne", "spaghetti", "pasta", "baked ziti"),
     "Pasta dishes like lasagna go best with garlic bread and a crisp green or Caesar salad, plus roasted broccoli, "
     "green beans or zucchini if you want a vegetable. Keep the sides simple, since the pasta is rich."),
    (("turkey", "roast chicken", "chicken", "rotisserie chicken"),
     "Chicken goes with almost anything: roasted or mashed potatoes, rice pilaf, roasted carrots, green beans, "
     "broccoli or Brussels sprouts, a green salad, or corn on the cob. For a roast, add stuffing and gravy."),
    (("curry", "curries"),
     "Serve curry with basmati rice or naan to soak up the sauce, plus cooling raita (yogurt with cucumber), a "
     "simple cucumber and tomato salad, mango chutney, and roasted cauliflower or spinach on the side."),
    (("soup",),
     "Soup goes well with crusty bread or garlic bread, a grilled cheese sandwich, a green salad, or crackers and "
     "cheese, making it a full meal."),
    (("tacos", "enchiladas", "fajitas", "burritos"),
     "Mexican-style mains pair with Mexican rice or cilantro-lime rice, refried or black beans, elote (Mexican "
     "street corn), chips with guacamole and salsa, and a crunchy cabbage slaw."),
    # Rows below come after soup and the meat rows, so lentil soup keeps the soup sides.
    (("lentils", "lentil", "dal", "dahl", "daal"),
     "Lentils go best with a grain: brown or basmati rice is the classic pairing, as in dal and rice or "
     "mujaddara, and quinoa, bulgur, farro or couscous work well too. Add warm naan or flatbread, a spoonful of "
     "yogurt and a squeeze of lemon."),
    (("black beans", "chickpeas", "garbanzo beans", "kidney beans", "pinto beans", "white beans", "cannellini beans",
      "red beans"),
     "Beans pair naturally with grains: rice and beans is a classic for a reason, and corn tortillas, cornbread, "
     "quinoa or crusty bread work too. Add something fresh and bright, like a tomato salad, sliced avocado, "
     "pickled onions or a squeeze of lime."),
    (("tofu",),
     "Tofu goes well with steamed jasmine or brown rice, rice or soba noodles, and quick vegetables like stir-fried "
     "bok choy, broccoli, snap peas or garlicky green beans. A cucumber salad with rice vinegar keeps it fresh."),
    (("lamb", "lamb chops", "leg of lamb", "rack of lamb"),
     "Lamb pairs with roast potatoes or garlic mashed potatoes, roasted carrots and parsnips, green beans or peas "
     "with mint, couscous or a Greek salad. Mint sauce or a garlicky yogurt sauce suits it well."),
    (("meatloaf",),
     "Meatloaf's classic partners are mashed potatoes and gravy, green beans, roasted carrots or corn, mac and "
     "cheese, or a simple green salad; a baked potato works too."),
    (("meatballs",),
     "Meatballs go with spaghetti or another pasta in marinara, creamy mashed potatoes (Swedish style), rice or "
     "egg noodles, with garlic bread and a green salad or roasted broccoli on the side."),
    (("pizza",),
     "Pizza needs only light sides: a green or Caesar salad, garlic knots or breadsticks, chicken wings, roasted "
     "vegetables, or a platter of olives and marinated vegetables."),
    (("quiche", "frittata", "omelet", "omelette"),
     "Quiche and frittata go with a lightly dressed green salad, fresh fruit, roasted potatoes or hash browns, "
     "toast or a croissant, and maybe bacon or a cup of soup for a bigger meal."),
    (("sausages", "sausage", "bratwurst", "brats"),
     "Sausages pair with mashed potatoes, sauerkraut or braised cabbage, roasted peppers and onions, potato "
     "salad, crusty rolls with mustard, or baked beans."),
    (("stir fry", "stir fries", "stir fried"),
     "Serve a stir-fry over steamed jasmine or brown rice, or with lo mein or rice noodles; spring rolls, egg "
     "drop soup or a cucumber salad round it out."),
]
SIDE_MAINS = [name for names, _ in _SIDES for name in names]


def _sides(turn, ctx):
    for keys, text in _SIDES:
        if turn.has_any(keys):
            return text
    return _SIDES[0][1]


ENTRIES = [
    {"id": "cooking.tips.reheat",
     "any": ["reheat", "reheating", "re heat", "warm up leftovers", "warm up leftover", "heat up leftovers",
             "heat up leftover", "warm up pizza", "heat up pizza", "warm up rice", "warm up pasta"],
     "not": PETS + ["baby", "bottle", "breast milk", "formula", "car", "engine", "house", "pool", "coffee"],
     "weight": 0.1,
     "answers": [_reheat]},
    {"id": "cooking.tips.burnt_pot",
     "any": ["burnt pot", "burned pot", "burnt pan", "burned pan", "burnt saucepan", "burned saucepan",
             "burnt on", "burned on", "scorched pot", "scorched pan", "burnt food off", "burnt bottom",
             "burnt the bottom", "burned the bottom", "burnt my pot", "burned my pot", "burnt my pan",
             "burned my pan"],
     "also": [["clean", "cleaning", "get off", "remove", "removing", "fix", "save", "scrub", "get rid"]],
     "not": PETS + ["oven", "toast", "skin", "burn myself", "burned myself", "burnt myself", "my hand", "finger"],
     "weight": 0.1,
     "answers": [_burnt_pot]},
    {"id": "cooking.tips.ripen_avocado",
     "any": ["avocado", "avocados"],
     "also": [["ripen", "ripening", "ripe", "riper", "soften", "not ripe", "unripe", "hard", "faster", "quickly"]],
     "not": PETS + ["tree", "trees", "grow", "growing", "plant", "seed", "pit", "toast", "guacamole", "brown",
                    "browning", "turning brown", "oil", "skin", "face", "hair"],
     "weight": 0.1,
     "answers": [_avocado]},
    {"id": "cooking.tips.freeze_bread",
     "any": ["freeze bread", "freezing bread", "frozen bread", "freeze a loaf", "freeze my bread", "freeze the bread",
             "freeze sourdough", "freeze homemade bread", "bread in the freezer", "bread freeze"],
     "not": PETS + ["dough", "breadcrumbs"],
     "weight": 0.1,
     "answers": [_freeze_bread]},
    {"id": "cooking.tips.fridge_life",
     "any": ["how long", "how many days", "still good", "still safe", "go bad", "goes bad", "last", "keep for",
             "keep in the fridge", "good for"],
     # The first group is the storage context, so "how long should stew simmer?" stays a cooking-time ask.
     "also": [["fridge", "refrigerator", "refrigerated", "leftovers", "leftover", "last", "keep", "go bad",
               "goes bad", "still good", "still safe", "safe to eat", "good for"],
              ["leftovers", "leftover", "cooked", "raw", "boiled eggs", "soup", "stew", "chili", "chicken", "meat", "rice",
               "pasta", "fish", "food", "casserole", "turkey", "ham", "steak", "pork", "beef", "shrimp", "salmon"]],
     # Pet fish: "What fish are good for beginners?" is about a tank, not leftovers.
     "not": PETS + ["tank", "tanks", "aquarium*", "goldfish", "betta*", "guppies", "tetra*",
                    "food poisoning", "power outage*", "power cut*", "blackout", "power goes out", "power went out",
                    "lost power",
                    "breast milk", "formula", "baby", "medicine", "insulin", "battery", "fridge last",
                    "refrigerator last", "fridge work", "cake", "cookies", "bread", "butter", "milk", "cheese",
                    "wine", "beer", "freezer burn", "flowers", "marinate", "marinating", "rest", "thaw",
                    "defrost", "out overnight", "left out", "room temperature", "counter", "dough", "rise",
                    "proof", "chill", "set", "jello", "cheesecake", "brine", "brining", "pickle", "pickles",
                    "soak", "soaking", "oven", "simmer", "simmering", "boil", "boiling", "bake", "baking", "roast",
                    "roasting", "grill", "grilling", "fry", "frying", "cook it", "cook the", "to cook",
                    "cooking time", "on the stove", "slow cooker", "crock pot", "instant pot", "air fryer",
                    "microwave",
                    # "is eating less meat good for the climate?" is about the planet, not storage
                    "climate", "planet", "environment", "emissions", "carbon", "global warming",
                    # "is fish good for your brain?" asks about health, not how long it keeps
                    "good for you", "good for your", "good for my", "good for me", "good for building",
                    "good for losing", "good for weight", "good for muscle", "good for health", "good for the heart",
                    "good for the brain", "good for skin", "good for kids", "good for children", "good for babies",
                    "good for pregnancy", "good for diabetics",
                    # "what food scraps are good for composting?" is about the compost pile
                    "compost*", "scraps"],
     "weight": 0.1,
     "answers": [_fridge_life]},
    {"id": "cooking.tips.cake_sticking",
     "any": ["sticking to the pan", "sticks to the pan", "stuck to the pan", "stuck in the pan", "stick to the pan",
             "sticking to the tin", "sticks to the tin", "stuck to the tin", "stick to the tin", "come out of the pan",
             "get out of the pan", "comes out of the pan", "remove from the pan", "out of the tin", "keep sticking",
             "keeps sticking", "kept sticking", "always sticks"],
     "also": [["cake", "cakes", "bundt", "cheesecake", "brownies", "loaf", "banana bread", "muffins", "cupcakes"]],
     "not": PETS,
     "weight": 0.1,
     "answers": [_cake_sticking]},
    {"id": "cooking.tips.whole_wheat_bread",
     "any": ["whole wheat flour", "wholemeal flour", "whole wheat bread", "wholemeal bread", "whole grain bread",
             "whole wheat loaf"],
     "also": [["bake", "baking", "make", "making", "tips", "dense", "heavy", "rise", "homemade", "loaf", "knead"],
              ["bread", "loaf", "loaves", "dough"]],
     "not": PETS + ["instead", "substitute", "replace", "swap", "buy", "healthier than", "healthy", "calories",
                    "vs", "versus", "or white", "than white"],
     "weight": 0.05,
     "answers": [_whole_wheat_bread]},
    {"id": "cooking.tips.slow_cooker_chicken",
     "any": ["slow cooker", "slow cookers", "crock pot", "crockpot", "slow cooking"],
     "also": [["chicken", "chicken breast", "chicken breasts", "chicken thighs"]],
     "not": PETS + ["recipes", "recipe ideas", "ideas", "what can i make", "soup", "chili", "buy", "brand", "instant pot or",
                    "or instant pot", "vs", "versus"],
     "weight": 0.1,
     "answers": [_slow_cooker_chicken]},
    {"id": "cooking.tips.stew_cut",
     "any": ["cut of beef", "cut of meat", "cuts of beef", "cuts of meat", "best beef", "best meat", "which beef",
             "what beef", "kind of beef", "kind of meat", "type of beef", "type of meat"],
     "also": [["stew", "stews", "beef stew", "braise", "braising", "pot roast", "slow cooker", "slow cooking",
               "crock pot"]],
     "not": PETS,
     "weight": 0.1,
     "answers": [_stew_cut]},
    {"id": "cooking.tips.cooking_wine",
     "any": ["wine to cook with", "wine for cooking", "cooking wine", "wine should i cook with",
             "wine to use in", "wine for the sauce", "wine for a sauce", "wine for beef stew", "wine for stew",
             "wine for risotto", "wine for pasta sauce", "wine in cooking", "wine should i use", "wine do i use"],
     "not": PETS + ["instead", "substitute", "replace", "without", "non alcoholic", "drink with", "pair with",
                    "goes with", "go with", "serve with"],
     "weight": 0.1,
     "answers": [_cooking_wine]},
    {"id": "cooking.tips.keep_warm",
     "any": ["keep food warm", "keep the food warm", "keep it warm", "keep dishes warm", "keep everything warm",
             "keep it hot", "keep food hot", "keep the food hot", "keep warm until", "stay warm until",
             "keep warm for"],
     "also": [["food", "dish", "dishes", "dinner", "meal", "guests", "party", "oven", "serve", "serving", "turkey",
               "potatoes", "pizza", "everyone", "arrive", "arrives", "potluck", "lunch"]],
     "not": PETS + ["baby", "bottle", "coffee", "tea", "house", "room", "myself", "body", "hands", "feet", "tent",
                    "camping", "pool", "car"],
     "weight": 0.1,
     "answers": [_keep_warm]},
    {"id": "cooking.tips.frozen_veg",
     "any": ["frozen vegetables", "frozen veg", "frozen veggies", "frozen broccoli", "frozen peas", "frozen corn",
             "frozen green beans", "frozen spinach", "frozen mixed vegetables", "frozen cauliflower"],
     "also": [["cook", "cooking", "roast", "roasting", "steam", "steaming", "make", "prepare", "best way",
               "how do i", "how to", "taste better", "soggy", "crispy"]],
     "not": NOT_FOOD_FOR + ["healthy", "healthier", "nutritious", "nutrients", "vitamins", "as good as",
                            "than fresh", "or fresh", "vs fresh", "versus fresh", "buy", "brand"],
     "weight": 0.1,
     "answers": [_frozen_veg]},
    {"id": "meals.sides.for_main",
     "any": ["side dish", "side dishes", "sides", "side", "serve with", "goes with", "go with", "goes well with",
             "go well with", "pair with", "pairs well with", "accompany", "eat with", "have with"],
     "also": [SIDE_MAINS],
     "not": PETS + ["wine", "wines", "beer", "drink", "drinks", "cocktail", "sauce", "sauces", "side effect",
                    "side effects", "side hustle", "side job", "sides of the", "other side", "side of the road",
                    "left side", "right side", "inside", "outside", "dessert", "desserts", "spice", "spices",
                    "herbs", "seasoning", "seasonings", "marinade", "rub", "cheese", "salad dressing"],
     "not_qtypes": ["quantity", "when"],  # how long or how hot to cook the side is the side's own entry
     "weight": 0.1,
     "answers": [_sides]},
]
