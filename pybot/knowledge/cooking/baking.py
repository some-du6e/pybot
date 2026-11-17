"""Baking basics: what goes in a cake and why, mixing without a mixer, decorating, frosting and icing,
egg, butter, buttermilk and flour substitutes, baking soda vs powder, times and temperatures, how to
tell a cake is done, sunken or dry cakes, cookies, bread, pie crust, pizza, sourdough and whipped cream.

Cutting sugar and healthier baking swaps belong to the healthy-cooking entries, not here.
"""

from ._shared import NOT_FOOD_FOR, has, is_yesno

CAKE = ["cake", "cakes", "sponge", "sponge cake", "cupcake", "cupcakes", "vanilla cake", "birthday cake",
        "layer cake", "chocolate cake"]
BAKED_GOODS = ["bake", "baking", "baked", "cake", "cakes", "cookie", "cookies", "muffin", "muffins", "brownie",
               "brownies", "cupcake", "cupcakes", "bread", "banana bread", "pancake", "pancakes", "waffle", "waffles",
               "batter", "recipe", "recipes", "dessert", "desserts", "scones", "biscuits", "loaf", "pie", "pies"]
# Flavor and recipe asks want kinds, not technique; the entries also skip ideas asks (not_qtypes).
NOT_DESSERT_IDEAS = ["flavor", "flavors", "flavour", "flavours", "recipe", "recipes", "favorite"] + NOT_FOOD_FOR
NOT_COOKIE = ["browser", "website", "websites", "web", "chrome", "safari", "firefox", "clear", "delete", "deleting",
              "privacy", "tracking", "accept", "computer", "phone", "online", "internet", "laptop"]


def _no_mixer(turn, ctx):
    lead = "Yes. " if is_yesno(turn) else ""
    if has(turn, ("cookie", "cookies")):
        return lead + ("Cookie dough is easy to mix by hand. Use butter soft enough to dent with a finger (or melted, "
                       "for chewier cookies), beat it with the sugars using a wooden spoon for 2 to 3 minutes, stir "
                       "in the egg and vanilla, then mix in the flour just until no dry streaks remain. Chilling the "
                       "dough for 30 minutes makes it easier to scoop.")
    if has(turn, ("frosting", "buttercream", "icing")):
        return lead + ("Beat very soft butter with a wooden spoon or sturdy whisk until creamy, then add sifted "
                       "powdered sugar a little at a time with a splash of milk, beating hard between additions. "
                       "It takes about 5 minutes of elbow grease, and sifting the sugar first keeps it smooth.")
    lead = "Yes, cakes were made by hand long before electric mixers. " if is_yesno(turn) else ""
    return lead + ("Let the butter soften to room temperature, beat it with the sugar using a wooden spoon or whisk "
                   "for 3 to 5 minutes until pale and fluffy, beat in the eggs one at a time, then gently fold in "
                   "the flour just until it disappears. Oil-based cakes and muffins are even easier: whisk the wet "
                   "and dry ingredients separately, then stir them together.")


def _decorate(turn, ctx):
    if has(turn, ("birthday", "birthdays")):
        lead = "What a lovely birthday treat! "
    elif has(turn, ("wedding", "anniversary", "shower", "party", "celebration", "graduation")):
        lead = "Fun project! "
    else:
        lead = ""
    if has(turn, ("cupcake", "cupcakes")) and not has(turn, ("cake", "cakes")):
        return lead + ("Let the cupcakes cool completely, then pipe frosting in a spiral from the outside in, using a "
                       "zip-top bag with one corner snipped off (or a star tip for a bakery look), or simply swirl it "
                       "on with a knife. Top with sprinkles, a fresh berry, chocolate chips or crushed cookies.")
    return lead + ("Let the cake cool completely, then spread a thin crumb coat of frosting and chill it for 20 minutes "
                   "so the crumbs are locked in. Add a thicker final layer and smooth it with an offset spatula or "
                   "butter knife, then keep the finish simple: sprinkles, fresh berries, chocolate shavings or "
                   "rosettes piped from a zip-top bag with one corner snipped off all look great without special "
                   "tools.")


def _frosting(turn, ctx):
    if turn.has("cream cheese"):
        return ("Beat 8 oz (225 g) of softened cream cheese with 1/2 cup (115 g) of soft butter until smooth, then "
                "beat in 3 to 4 cups (360 to 480 g) of powdered sugar and 1 teaspoon of vanilla. Keep both at cool "
                "room temperature, not melty, and don't overbeat it or it turns runny; chill it for 20 minutes if "
                "it's too soft to spread.")
    if has(turn, ("runny", "thin", "watery", "melting", "soft")):
        return ("Runny frosting usually means the butter was too warm or there's too much liquid. Chill it for 15 to 20 "
                "minutes and beat it again, then add powdered sugar a few tablespoons at a time until it holds its "
                "shape. Always frost a completely cooled cake, since even a slightly warm one will melt it.")
    return ("Classic buttercream is easy: beat 1 cup (225 g) of soft butter until creamy, then gradually beat in 3 to 4 "
            "cups (360 to 480 g) of powdered sugar, 2 to 3 tablespoons of milk or cream, 1 teaspoon of vanilla and a "
            "pinch of salt. Add more sugar to stiffen it for piping or a splash more milk to loosen it, and only "
            "frost once the cake has cooled completely, or it will melt and slide.")


# Stovetop words: "my recipe calls for butter, can I saute in olive oil?" is a cooking swap, not a baking one.
_STOVETOP = ("saute", "sauté", "sauteing", "sautéing", "sauteed", "fry", "frying", "fried", "pan", "skillet", "roast",
             "roasting", "veggies", "vegetables", "onions", "eggs", "stir")


def _butter_swap(turn, ctx):
    if has(turn, BAKED_GOODS + ["frosting", "crust", "pastry"]) and not (
            has(turn, _STOVETOP) and not has(turn, [w for w in BAKED_GOODS if w not in ("recipe", "recipes")])):
        return ("In cakes, muffins, brownies and quick breads, use 3/4 cup of a neutral oil (canola, sunflower or melted "
                "coconut oil) for each cup of butter, or replace up to half the butter with unsweetened applesauce, "
                "mashed banana or Greek yogurt for a lighter bake. For cookies, pie crust and frosting, where butter "
                "gives the texture, a plant-based butter block swaps in 1:1 and works best.")
    text = ("For cooking, olive oil or another vegetable oil swaps in for butter when you sauté, roast or fry: use "
            "about three-quarters as much, so 3 tablespoons of oil for every 4 of butter, since butter is only about "
            "80 percent fat. Ghee or a plant-based butter gives the closest buttery flavor, and a pinch of salt makes "
            "up for salted butter.")
    return ("Yes. " + text) if is_yesno(turn) else text


def _cake_time(turn, ctx):
    if has(turn, ("cupcake", "cupcakes")):
        return ("Bake cupcakes at 350 F (175 C) for 18 to 22 minutes, or mini cupcakes for 10 to 12, filling the liners "
                "about two-thirds full. They're done when a toothpick in the center comes out clean or with a few "
                "moist crumbs and the tops spring back when pressed lightly.")
    return ("Most cakes bake at 350 F (175 to 180 C) on the middle rack: two 9 inch (23 cm) round layers take about 25 "
            "to 35 minutes, a 9 x 13 inch sheet cake 30 to 40, cupcakes 18 to 22, and a Bundt or loaf cake 45 to 60. "
            "Start checking a few minutes early; it's done when a skewer in the center comes out clean and the top "
            "springs back when pressed lightly.")


def _done_test(turn, ctx):
    text = ("Push a toothpick or skewer into the center: a cake is done when it comes out clean or with just a few "
            "moist crumbs, the top springs back when pressed lightly, and the edges are starting to pull away from the "
            "pan. An instant-read thermometer works too, with most cakes done at about 200 to 210 F (93 to 99 C) in "
            "the middle.")
    if has(turn, ("raw", "gooey", "wet", "underbaked", "uncooked")):
        text += (" If the outside browns before the middle sets, your oven may run hot: lower it by 25 F (15 C), tent "
                 "the top with foil and give it 5 to 10 minutes more.")
    elif has(turn, ("brownie", "brownies")):
        text += " Brownies are the exception: take them out while a few moist crumbs still cling, for a fudgy middle."
    return text


def _flour_swap(turn, ctx):
    if turn.has("cake flour"):
        return ("To make cake flour, measure 1 cup of all-purpose flour, take out 2 tablespoons and replace them with 2 "
                "tablespoons of cornstarch, then sift it together twice. Cake flour has less protein, which gives a "
                "softer, finer crumb, so it's worth it for sponges, chiffon and white cakes.")
    if turn.has("self rising") or turn.has("self raising"):
        return ("Make your own: for each cup (125 g) of all-purpose flour, whisk in 1 1/2 teaspoons of baking powder "
                "and 1/4 teaspoon of salt. British self-raising flour has no salt, so 2 teaspoons of baking powder per "
                "150 g of plain flour is the usual swap there.")
    return ("Bread flour has more protein (12 to 14 percent, against about 10 to 12 for all-purpose), which builds more "
            "gluten for chewy, tall loaves, bagels and pizza. You can swap all-purpose for bread flour 1:1 in most "
            "yeast recipes; the bread will just be a little softer and less chewy.")


def _pizza(turn, ctx):
    if turn.has("dough") and has(turn, ("make", "making", "homemade", "recipe", "scratch", "knead", "kneading")):
        return ("For two 12 inch (30 cm) pizzas, mix 500 g (4 cups) of bread or all-purpose flour, 325 ml (1 1/3 cups) of "
                "warm water, 7 g (one packet) of instant yeast, 10 g (2 teaspoons) of salt and a tablespoon of olive "
                "oil. Knead 8 to 10 minutes until smooth, then let it rise until doubled, 1 to 2 hours, or overnight in "
                "the fridge for better flavor. Bake as hot as your oven goes on a preheated stone or tray.")
    return ("Bake pizza as hot as your oven goes, usually 475 to 500 F (245 to 260 C), on a pizza stone or steel (or an "
            "upside-down baking sheet) preheated for 45 minutes to an hour; it takes about 8 to 12 minutes. Stretch "
            "the dough by hand rather than rolling it, go light on the sauce and toppings so the middle isn't soggy, "
            "and let cold dough sit at room temperature for 30 minutes first so it stretches easily.")


def _which_flour(turn, ctx):
    if has(turn, ("cake", "cakes", "sponge", "cupcakes")):
        return ("For light, tender cakes, use cake flour, which has the least protein (about 7 to 9 percent) and gives a "
                "fine, soft crumb; all-purpose works fine for most everyday cakes, brownies and muffins. To fake cake "
                "flour, replace 2 tablespoons of each cup of all-purpose flour with cornstarch.")
    if has(turn, ("pizza",)):
        return ("For pizza, Italian \"00\" flour gives the classic soft, chewy Neapolitan crust in a very hot oven, while "
                "bread flour makes a chewier, sturdier New York style crust in a home oven. All-purpose flour works "
                "too; the crust is just a little softer.")
    if has(turn, ("cookie", "cookies", "pie", "pastry", "biscuits", "scones")):
        return ("All-purpose flour is the standard for cookies, pie crust, biscuits and scones: its medium protein (about "
                "10 to 12 percent) gives tenderness with enough structure. Pastry flour makes crusts and biscuits a "
                "little more tender, while bread flour makes cookies chewier.")
    return ("For yeast bread, use bread flour: its higher protein (12 to 14 percent) builds more gluten, so the loaf "
            "rises taller with a chewier crumb. All-purpose flour works in a pinch, giving a slightly softer bread, and "
            "whole wheat flour adds flavor but makes a denser loaf, so start by swapping in about a quarter of it.")


def _sourdough(turn, ctx):
    if turn.has("starter") or not has(turn, ("bread", "loaf", "bake", "baking")):
        return ("Stir 50 g of whole wheat or all-purpose flour with 50 g of lukewarm water in a jar, cover it loosely and "
                "keep it at warm room temperature. Every 24 hours, discard all but about 50 g and feed it another 50 g "
                "each of flour and water. After 5 to 10 days it should reliably double within 4 to 8 hours of a "
                "feeding and smell pleasantly tangy; then it's ready to bake with.")
    return ("Sourdough takes time more than effort: mix 500 g of bread flour, 350 g of water, 100 g of bubbly starter "
            "and 10 g of salt, give it 4 sets of stretch-and-folds 30 minutes apart, then let it rise until about 50 "
            "percent bigger, 4 to 6 hours. Shape it, refrigerate it overnight, and bake in a preheated Dutch oven at "
            "475 F (245 C), 20 minutes covered and 20 to 25 uncovered.")


ENTRIES = [
    {"id": "cooking.bake.cake_ingredients",
     "any": ["ingredients", "ingredient", "what do i need to make", "what do i need to bake", "what you need to make",
             "what you need to bake", "what goes into", "what goes in", "made of", "made from"],
     "also": [CAKE],
     "not": ["substitute", "substitutes", "replace", "replacement", "instead of", "without", "allergy", "allergic",
             "free", "vegan", "decorate", "decorating", "frosting", "icing", "healthy", "healthier", "cheesecake",
             "carrot cake", "rice cake", "rice cakes", "crab cakes", "fish cakes"] + NOT_FOOD_FOR,
     "answers": ["A basic cake needs flour for structure, sugar for sweetness and moisture, eggs to bind and lift it, "
                 "butter or oil for tenderness, milk for moisture and baking powder to make it rise, plus a pinch of "
                 "salt and some vanilla. A classic sponge uses equal weights of butter, sugar and flour, about 225 g "
                 "each, with 4 eggs and 2 teaspoons of baking powder; in cups that's roughly 1 cup of butter, 1 cup "
                 "of sugar and 1 3/4 cups of flour."]},

    {"id": "cooking.bake.no_mixer",
     "any": ["without a mixer", "without mixer", "without an electric mixer", "without a stand mixer",
             "without a hand mixer", "no mixer", "do not have a mixer", "do not own a mixer",
             "do not have an electric mixer", "do not have a stand mixer", "do not have a hand mixer", "by hand",
             "mix by hand", "mixing by hand", "whisk by hand", "without a whisk"],
     "also": [["cake", "cakes", "bake", "baking", "batter", "cupcake", "cupcakes", "cookie", "cookies", "frosting",
               "buttercream", "brownies", "muffins", "icing"]],
     "not": ["knead", "kneading", "dough", "bread", "wash", "washing", "dishes", "sew", "sewing", "draw",
             "drawing", "whipped cream", "cream"] + NOT_COOKIE,
     "weight": 0.05,
     "answers": [_no_mixer]},

    {"id": "cooking.bake.decorate_cake",
     "any": ["decorate", "decorating", "decorated", "decoration", "decorations", "decorator"],
     "also": [CAKE],
     "not": ["party decorations", "balloons", "streamers", "venue", "room", "house", "tree", "office",
             "rice cake", "rice cakes"],
     "answers": [_decorate]},

    {"id": "cooking.bake.frosting",
     "any": ["frosting", "buttercream", "butter cream", "cream cheese frosting", "frost a cake", "frost the cake",
             "frosting a cake"],
     "not": ["decorate", "decorating", "without a mixer", "no mixer", "by hand", "glass", "window", "windows",
             "hair", "tips"],
     "answers": [_frosting]},

    {"id": "cooking.bake.icing",
     "any": ["icing", "royal icing", "glaze", "powdered sugar glaze", "sugar glaze"],
     "also": [["cake", "cakes", "cupcake", "cupcakes", "cookie", "cookies", "cinnamon rolls", "donuts", "doughnuts",
               "make", "homemade", "recipe", "bake", "baking", "pipe", "piping", "bundt"]],
     "not": ["knee", "ankle", "injury", "injuries", "swelling", "sprain", "sprained", "muscle", "muscles", "back",
             "shoulder", "wrist", "pain", "sore", "bruise", "ice pack", "hockey", "pottery", "ceramic", "ceramics",
             "ham", "road", "roads", "wings", "plane", "decorate", "decorating", "by hand", "without a mixer"]
            + NOT_COOKIE,
     "answers": ["For a simple glaze, whisk 1 cup (120 g) of powdered sugar with 1 1/2 to 2 tablespoons of milk or "
                 "lemon juice until smooth, thick but pourable, and drizzle it over cooled cakes, cinnamon rolls or "
                 "cookies. For royal icing that dries hard on decorated cookies, beat 1 egg white (or 1 tablespoon "
                 "of meringue powder with 2 tablespoons of water) with about 1 1/2 cups of powdered sugar until it "
                 "holds stiff peaks."]},

    {"id": "cooking.bake.egg_substitute",
     "any": ["egg substitute", "egg substitutes", "substitute for egg", "substitute for eggs", "substitute eggs",
             "substitute egg", "replace eggs", "replace egg", "replace the eggs", "replacement for eggs",
             "egg replacement", "egg replacer", "instead of eggs", "instead of egg", "without eggs", "without egg",
             "no eggs", "egg free", "eggless", "out of eggs", "do not have eggs", "do not have any eggs",
             "ran out of eggs", "egg allergy", "allergic to eggs", "flax egg"],
     "also": [BAKED_GOODS],
     "not": NOT_FOOD_FOR,
     "answers": ["For each egg, use one of these: 1 tablespoon of ground flaxseed stirred into 3 tablespoons of water "
                 "and left for 5 minutes (a \"flax egg\"), 1/4 cup (60 g) of unsweetened applesauce or mashed ripe "
                 "banana, or 1/4 cup of plain yogurt. Flax works best in cookies, muffins and pancakes, fruit purees "
                 "in moist cakes and brownies, and for recipes with more than 2 or 3 eggs, an eggless recipe is the "
                 "safer bet."]},

    {"id": "cooking.bake.butter_substitute",
     "any": ["butter substitute", "butter substitutes", "substitute for butter", "substitute butter",
             "replace butter", "replace the butter", "replacement for butter", "butter replacement",
             "instead of butter", "without butter", "no butter", "out of butter", "do not have butter",
             "do not have any butter", "ran out of butter", "dairy free butter", "oil instead of butter",
             "oil for butter", "swap butter", "swap the butter", "calls for butter", "recipe says butter",
             "olive oil instead", "use olive oil", "use oil instead", "oil work instead", "swap in olive oil",
             "swap in oil"],
     "also": [BAKED_GOODS + ["frosting", "pie crust", "cook", "cooking", "fry", "frying", "saute", "saut", "pan",
                             "eggs", "vegetables", "roast", "roasting"]],
     "not": ["skin", "hair", "peanut butter"] + NOT_FOOD_FOR,
     "answers": [_butter_swap]},

    {"id": "cooking.bake.buttermilk",
     "any": ["buttermilk"],
     "also": [["substitute", "substitutes", "replace", "replacement", "instead", "without", "do not have", "out of",
               "make", "homemade", "swap", "alternative"]],
     "not": NOT_FOOD_FOR,
     "answers": ["Make your own: put 1 tablespoon of lemon juice or white vinegar in a measuring cup, fill it to 1 cup "
                 "(240 ml) with milk, stir and let it sit 5 to 10 minutes until slightly thickened. Plain yogurt or "
                 "sour cream thinned with a little milk to a pourable consistency also works 1:1, and both give the "
                 "same tang and tender crumb in pancakes, biscuits and cakes."]},

    {"id": "cooking.bake.soda_vs_powder",
     "any": ["baking soda", "baking powder", "bicarbonate of soda", "bicarb"],
     "also": [["difference", "different", "vs", "versus", "instead", "substitute", "substitutes", "substituting",
               "same", "replace", "swap", "interchangeable", "or", "which", "both", "what does", "what is", "do",
               "does", "need", "out of", "do not have", "use"]],
     "not": ["clean", "cleaning", "stain", "stains", "odor", "odors", "smell", "smells", "deodorize",
             "deodorizer", "drain", "drains", "teeth", "toothpaste", "laundry", "carpet", "fridge", "volcano",
             "experiment", "experiments", "reaction", "react", "reacts", "chemical", "chemistry", "heartburn",
             "bath", "skin", "face", "hair", "mattress", "oven cleaner", "acid and base", "science"]
            + NOT_FOOD_FOR,
     "answers": ["Baking soda is pure sodium bicarbonate: it needs an acid in the recipe (buttermilk, yogurt, lemon, "
                 "brown sugar or cocoa) to make bubbles, and it's 3 to 4 times stronger. Baking powder is baking soda "
                 "with the acid already mixed in, so it works with plain milk. To swap, use about 3 teaspoons of "
                 "baking powder for 1 teaspoon of soda, or 1/4 teaspoon of soda plus 1/2 teaspoon of cream of tartar "
                 "for each teaspoon of powder."]},

    {"id": "cooking.bake.cake_time_temp",
     "any": ["cake", "cakes", "cupcake", "cupcakes", "sponge", "layer cake", "sheet cake", "bundt", "loaf cake",
             "pound cake"],
     "also": [["temperature", "how long", "what temp", "degrees", "how many minutes", "oven temperature",
               "bake time", "baking time", "time to bake", "long to bake", "how hot"]],
     "not": ["sank", "sink", "sinking", "sunk", "dry", "dense", "cool", "cooling", "store", "storing", "last",
             "keep", "fridge", "freeze", "freezer", "frosting", "decorate", "decorating", "thaw", "room temperature",
             "rice cake", "rice cakes", "cheesecake", "done", "ready"] + NOT_FOOD_FOR,
     "answers": [_cake_time]},

    {"id": "cooking.bake.cake_cooling",
     "any": ["cool", "cooling", "cool down", "cooled"],
     "also": [CAKE, ["how long", "before", "when", "frost", "frosting", "remove", "pan", "rack", "out of the pan"]],
     "not": ["ideas", "design", "designs", "cool cake"],
     "answers": ["Let a cake cool in its pan for 10 to 15 minutes, until the pan is comfortable to touch, then run a "
                 "knife around the edge and turn it out onto a wire rack. Leave it to cool completely, about 1 to 2 "
                 "hours, before frosting; chilling the layers for 30 minutes after that makes them even easier to "
                 "stack and frost."]},

    {"id": "cooking.bake.done_test",
     "any": ["is done", "is ready", "is baked", "are done", "are ready", "is cooked", "it is done", "know when",
             "tell when", "tell if", "know if", "check if", "test if", "toothpick test", "baked through",
             "cooked through", "underbaked", "under baked", "raw in the middle", "gooey in the middle",
             "wet in the middle"],
     "also": [["cake", "cakes", "cupcake", "cupcakes", "brownie", "brownies", "banana bread", "muffin", "muffins",
               "loaf cake", "sponge"]],
     "not": NOT_FOOD_FOR,
     "answers": [_done_test]},

    {"id": "cooking.bake.cake_sank",
     "any": ["sank", "sink", "sinks", "sinking", "sunk", "sunken", "collapsed", "collapse", "collapses",
             "collapsing", "fell", "caved", "deflated", "deflates", "dip in the middle"],
     "also": [["cake", "cakes", "cupcake", "cupcakes", "sponge", "banana bread", "loaf", "muffins"]],
     "not": ["kitchen sink", "the sink", "dishwasher", "asleep", "fell off", "dropped"],
     "answers": ["A cake usually sinks in the middle because it was underbaked, the oven door was opened too early, or "
                 "there was too much baking powder, baking soda or sugar. Check your oven with a thermometer, keep the "
                 "door shut for the first two-thirds of the baking time, measure leavening exactly with level spoons, "
                 "and only take it out when a skewer in the center comes out clean and the top springs back."]},

    {"id": "cooking.bake.cake_texture",
     "any": ["dry", "dense", "crumbly", "moist", "moister", "tough", "rubbery", "heavy", "fluffy", "fluffier",
             "light and fluffy", "soft", "softer"],
     "also": [["cake", "cakes", "cupcake", "cupcakes", "sponge", "banana bread", "muffin", "muffins", "pound cake",
               "loaf cake"]],
     "not": ["sank", "sink", "sunk", "collapsed", "frosting", "rice cake", "rice cakes"] + NOT_FOOD_FOR,
     "answers": ["Dry or dense cakes usually come from too much flour or overbaking. Spoon the flour into the cup and "
                 "level it (or weigh it, about 125 g per cup), have the butter, eggs and milk at room temperature, mix "
                 "the flour in only until it disappears, and start checking 5 minutes before the recipe says. For "
                 "extra moisture, add sour cream, yogurt or buttermilk to the batter, brush the layers with simple "
                 "syrup, and wrap them tightly once cool."]},

    {"id": "cooking.bake.cookie_texture",
     "any": ["cookie", "cookies"],
     "also": [["chewy", "chewier", "crispy", "crispier", "crunchy", "crunchier", "soft", "softer", "flat", "flatter",
               "spread", "spreading", "spreads", "hard", "cakey", "thin", "puffy", "dry", "thick", "thicker"]],
     "not": NOT_COOKIE + NOT_FOOD_FOR,
     "answers": ["Butter and sugar decide the texture. For chewy cookies, use more brown sugar than white, melted butter "
                 "and an extra egg yolk, and take them out when the centers still look slightly underdone; for crisp "
                 "ones, use more white sugar and bake a couple of minutes longer. If they spread flat, chill the dough "
                 "for at least 30 minutes, make sure the butter is soft but not greasy, and bake on a cool tray lined "
                 "with parchment."]},

    {"id": "cooking.bake.cookie_time_temp",
     "any": ["cookie", "cookies"],
     "also": [["how long", "temperature", "degrees", "what temp", "how hot", "how many minutes", "bake time",
               "baking time", "burn", "burnt", "burning", "bottoms"]],
     "not": NOT_COOKIE + ["store", "storing", "last", "keep", "fresh", "freeze", "dough last"] + NOT_FOOD_FOR,
     "answers": ["Most drop cookies, like chocolate chip, bake at 350 to 375 F (175 to 190 C) for 8 to 12 minutes on the "
                 "middle rack. Take them out when the edges are golden and the centers look just set, even a little "
                 "soft, and let them firm up on the tray for 5 minutes. If the bottoms burn, use a light-colored "
                 "sheet lined with parchment and don't put the tray on the lowest rack."]},

    {"id": "cooking.bake.bread",
     "any": ["bread", "loaf", "loaves", "bread dough", "homemade bread", "yeast bread", "sandwich bread"],
     "also": [["bake", "baking", "baked", "make", "making", "homemade", "knead", "kneading", "rise", "rising",
               "proof", "proofing", "yeast", "first time", "beginner", "beginners", "learn", "how to"]],
     "not": ["banana bread", "zucchini bread", "cornbread", "corn bread", "breadcrumbs", "bread crumbs", "pizza",
             "garlic bread", "gluten", "sourdough", "bread machine", "flatbread", "naan", "pita", "bread pudding",
             "french toast", "stale", "store", "storing", "freeze", "mold", "moldy", "last", "lasts",
             "last longer", "keep fresh", "fresh longer", "calories", "healthy",
             "healthiest", "white bread", "whole wheat", "rye", "ducks", "birds", "not rise", "did not rise",
             "does not rise", "will not rise", "flat", "dense", "why does", "why do", "why did", "why is",
             "why will", "what makes", "science",
             "carbon dioxide", "chemistry", "chemical", "meatloaf", "cake", "cakes", "knead", "kneading",
             "kneaded"] + NOT_FOOD_FOR,
     "answers": ["A simple first loaf needs just flour, water, yeast and salt: about 500 g (4 cups) of bread flour, "
                 "350 ml (1 1/2 cups) of warm water, 7 g (one packet) of instant yeast and 10 g (2 teaspoons) of "
                 "salt. Knead for 8 to 10 minutes until smooth and stretchy, let it rise until doubled (1 to 2 hours), "
                 "shape it, let it rise again for about 45 minutes, then bake at 425 F (220 C) for 30 to 35 minutes, "
                 "until it sounds hollow when tapped underneath."]},

    {"id": "cooking.bake.bread_rise",
     "any": ["not rise", "not rising", "did not rise", "does not rise", "will not rise", "never rose", "no rise",
             "flat", "dense", "too dense", "gummy", "doughy", "is not rising", "why did not my", "why does not my",
             "why will not my", "why is not my", "not risen", "barely rose", "barely rising", "barely risen",
             "hardly rose", "hardly rising", "never rises", "failed to rise", "fail to rise", "fails to rise",
             "rise properly", "rising properly", "getting my bread to rise", "getting my dough to rise",
             "getting bread to rise", "getting dough to rise", "getting the dough to rise",
             "get my bread to rise", "get my dough to rise", "get the dough to rise"],
     "also": [["bread", "loaf", "dough", "yeast", "rolls", "pizza dough", "buns"]],
     "not": ["banana bread", "cornbread", "cake", "cakes", "science"] + NOT_FOOD_FOR,
     "answers": ["Dough that won't rise usually has tired yeast or is too cold. Check the yeast's date (proof it in warm "
                 "water with a pinch of sugar: it should foam within 10 minutes), keep the water lukewarm, around 100 "
                 "to 110 F (38 to 43 C), since much hotter kills yeast, and keep the salt from touching the yeast "
                 "directly. Then give the dough a warm, draft-free spot and more time; in a cool kitchen it can take "
                 "2 to 3 hours to double."]},

    {"id": "cooking.bake.banana_bread",
     "any": ["banana bread", "banana loaf"],
     "also": [["make", "making", "bake", "baking", "moist", "how long", "temperature", "ripe", "dense", "tips",
               "perfect", "best", "how to", "sink", "sank", "gummy"]],
     "not": ["calories", "healthy", "store", "storing", "freeze"] + NOT_FOOD_FOR,
     "answers": ["Use very ripe bananas with plenty of brown spots (about 3 medium, or 1 1/2 cups mashed), stir the "
                 "batter only until the flour disappears, and bake it in a greased 9 x 5 inch loaf pan at 350 F "
                 "(175 C) for 55 to 65 minutes, until a skewer in the center comes out clean. Tent it with foil if the "
                 "top browns too fast, and let it cool 10 minutes in the pan before turning it out."]},

    {"id": "cooking.bake.pie_crust",
     "any": ["pie crust", "pie crusts", "pie dough", "pie pastry", "shortcrust", "pie shell", "blind bake",
             "blind baking", "flaky crust", "pastry dough", "tart crust", "tart shell"],
     "not": ["store bought", "buy", "graham cracker"] + NOT_FOOD_FOR,
     "answers": ["Keep everything cold: cut 1/2 cup (115 g) of cold butter into 1 1/4 cups (160 g) of flour with a pinch "
                 "of salt until it looks like coarse crumbs with some pea-sized bits, then add ice water a tablespoon "
                 "at a time, 3 to 5 in all, just until it holds together. Chill the disc for at least an hour before "
                 "rolling, and don't overwork it, which makes it tough. For a crisp bottom, blind bake at 400 F "
                 "(200 C) with pie weights for 15 to 20 minutes."]},
    # "Crust" alone when the message is about a pie or tart: the Earth-science primer also takes "crust".
    {"id": "cooking.bake.pie_crust_word",
     "any": ["crust", "crusts"],
     "also": [["pie", "pies", "tart", "tarts", "quiche", "galette", "pastry", "bake", "baking", "thanksgiving"]],
     "not": ["store bought", "buy", "graham cracker", "pizza", "bread", "earth", "earths", "planet", "mantle",
             "core", "layer", "layers", "plate", "plates", "rock", "rocks", "ocean"] + NOT_FOOD_FOR,
     "answers": ["Keep everything cold: cut 1/2 cup (115 g) of cold butter into 1 1/4 cups (160 g) of flour with a pinch "
                 "of salt until it looks like coarse crumbs with some pea-sized bits, then add ice water a tablespoon "
                 "at a time, 3 to 5 in all, just until it holds together. Chill the disc for at least an hour before "
                 "rolling, and don't overwork it, which makes it tough. For a crisp bottom, blind bake at 400 F "
                 "(200 C) with pie weights for 15 to 20 minutes."]},
    # Baking for a group at work, school or next door: what travels and shares well.
    {"id": "cooking.bake.to_share",
     "any": ["bake something", "bake for", "baking for", "baked goods", "what to bake", "what should i bake",
             "what can i bake", "something to bake", "bake to bring", "bake and bring", "homemade treats",
             "treats for", "something sweet for"],
     "also": [["coworker", "coworkers", "co worker", "co workers", "colleague", "colleagues", "office", "at work",
               "for work", "to work", "my team", "the team", "classroom", "my class", "neighbor", "neighbors",
               "neighbour", "neighbours", "teacher", "teachers", "staff", "volunteers", "church", "meeting"]],
     "not": ["bake sale", "fundrais*", "allerg*", "gluten"] + NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": ["Bars and sturdy cookies travel best: brownies, blondies, lemon bars, chocolate chip or oatmeal "
                 "cookies, or a sheet cake you can cut into squares. Banana bread or muffins suit a morning meeting. "
                 "Bring them pre-cut with napkins, and add a small label if they contain nuts."]},

    {"id": "cooking.bake.measuring",
     "any": ["cup of flour", "cups of flour", "measure flour", "measuring flour", "measure the flour",
             "flour in grams", "grams of flour", "cup of sugar", "cups of sugar", "cup of butter", "cups of butter",
             "stick of butter", "sticks of butter", "grams in a cup", "grams per cup", "cups to grams",
             "grams to cups", "cup in grams"],
     "not": ["day", "per day", "a day", "diet", "healthy", "calories", "coffee", "tea"],
     "answers": ["Rough weights per US cup: all-purpose flour 120 to 125 g (4.25 oz), granulated sugar 200 g, packed "
                 "brown sugar 220 g, powdered sugar 120 g, and butter 225 g, which is two sticks, so one stick is "
                 "113 g or 8 tablespoons. When measuring flour by volume, spoon it into the cup and level it with a "
                 "knife instead of scooping, which can pack in 20 percent extra and make bakes dry."]},

    {"id": "cooking.bake.flour_swaps",
     "any": ["cake flour", "self rising", "self raising", "bread flour"],
     "also": [["substitute", "substitutes", "instead", "replace", "replacement", "swap", "make", "homemade",
               "do not have", "out of", "difference", "vs", "versus", "same", "use", "can i use", "all purpose",
               "plain flour", "what is"]],
     "not": NOT_FOOD_FOR,
     "answers": [_flour_swap]},

    {"id": "cooking.bake.which_flour",
     "any": ["flour", "flours"],
     "also": [["type", "types", "kind", "kinds", "which", "what flour", "best flour", "difference", "should i use",
               "what kind", "best"],
              ["bread", "loaf", "cake", "cakes", "cookie", "cookies", "pizza", "pie", "pastry", "biscuits", "scones",
               "baking", "bake", "sponge", "cupcakes", "muffins"]],
     "not": ["cake flour", "self rising", "self raising", "gluten", "gluten free", "allergy", "almond flour",
             "coconut flour", "healthy", "healthier", "keto", "low carb", "flower", "flowers"] + NOT_FOOD_FOR,
     "answers": [_which_flour]},

    {"id": "cooking.bake.cheesecake",
     "any": ["cheesecake", "cheesecakes"],
     "also": [["tips", "crack", "cracks", "cracked", "cracking", "make", "making", "bake", "baking", "how long",
               "temperature", "done", "water bath", "first time", "creamy", "perfect", "jiggle", "sink", "sank"]],
     "not": ["restaurant", "factory", "near me", "calories", "no bake", "store", "freeze", "leftover"] + NOT_DESSERT_IDEAS,
     "not_qtypes": ["ideas"],
     "answers": ["Have the cream cheese, eggs and sour cream at room temperature, beat the cream cheese smooth before "
                 "adding the rest, and mix the eggs in on low just until combined, since whipping in air causes "
                 "cracks. Bake at 325 F (165 C), ideally in a water bath, for about 55 to 70 minutes, until the edges "
                 "are set but the center still jiggles slightly, then cool it in the turned-off oven with the door "
                 "ajar for an hour and chill overnight."]},

    {"id": "cooking.bake.brownies",
     "any": ["brownie", "brownies"],
     "also": [["fudgy", "fudgier", "chewy", "cakey", "dry", "how long", "gooey", "crackly", "shiny", "tips",
               "perfect", "make", "making", "bake", "baking", "temperature", "moist", "hard", "overbaked"]],
     "not": ["egg substitute", "without eggs", "no eggs", "instead of eggs", "instead of butter", "without butter",
             "done", "ready", "calories", "healthy", "store", "freeze", "points", "brownie points", "girl scouts",
             "scouts"] + NOT_DESSERT_IDEAS,
     "not_qtypes": ["ideas"],
     "answers": ["For fudgy brownies, use more chocolate and butter than flour (melted chocolate rather than cocoa alone), "
                 "and stir the flour in only until it disappears. For the shiny, crackly top, whisk the eggs and sugar "
                 "hard for 2 to 3 minutes first. Bake at 350 F (175 C), about 20 to 25 minutes in a 9 x 13 inch pan or "
                 "25 to 30 in an 8 inch square, and take them out while a toothpick still has moist crumbs."]},

    {"id": "cooking.bake.muffins",
     "any": ["muffin", "muffins"],
     "also": [["rise", "domed", "dome", "tall", "flat", "dense", "tough", "dry", "fluffy", "moist", "tips",
               "perfect", "how long", "temperature", "bake", "baking", "make", "making", "sink", "sank"]],
     "not": ["english muffin", "english muffins", "egg substitute", "without eggs", "no eggs", "instead of eggs",
             "instead of butter", "calories", "healthy", "healthier", "store", "freeze", "muffin top", "belly"]
            + NOT_DESSERT_IDEAS,
     "not_qtypes": ["ideas"],
     "answers": ["Stir the wet and dry ingredients together only until no flour shows (a lumpy batter makes tender "
                 "muffins, while overmixing makes them tough), fill the cups almost to the top, and let the batter rest "
                 "15 minutes if you can. For tall domes, start them at 425 F (220 C) for 5 minutes, then lower to 350 F "
                 "(175 C) for another 15 to 18 minutes, until a toothpick comes out clean."]},

    {"id": "cooking.bake.pizza",
     "any": ["pizza", "pizzas", "pizza dough", "pizza crust", "pizza stone", "pizza steel"],
     "also": [["bake", "baking", "oven", "temperature", "how long", "degrees", "crispy", "crisp", "soggy", "dough",
               "crust", "homemade", "stone", "steel", "make", "making", "stretch", "knead"]],
     "not": ["order", "ordering", "delivery", "near me", "restaurant", "place", "places", "healthy", "healthier",
             "calories", "toppings", "topping", "frozen pizza", "reheat", "reheating", "leftover", "leftovers",
             "party", "slice", "slices", "how many pizzas", "dominos", "pizza hut", "pizza oven"] + NOT_FOOD_FOR,
     "answers": [_pizza]},

    {"id": "cooking.bake.melt_chocolate",
     "any": ["melt chocolate", "melting chocolate", "melt the chocolate", "melted chocolate", "chocolate melt",
             "chocolate seized", "chocolate seize", "chocolate seizing", "melt chocolate chips",
             "melting chocolate chips", "chocolate went grainy", "chocolate is grainy"],
     "not": ["fountain", "car", "summer", "hot car", "dog", "dogs"],
     "answers": ["Chop the chocolate into small, even pieces and melt it gently: in the microwave at 50 percent power in "
                 "20 to 30 second bursts, stirring between each, or in a heatproof bowl over barely simmering water "
                 "without letting the bowl touch it. Keep every drop of water out, since even a little makes chocolate "
                 "seize into a grainy lump; if it does, stir in a teaspoon of hot water or neutral oil to rescue it for "
                 "baking."]},

    {"id": "cooking.bake.room_temperature",
     "any": ["room temperature", "soften butter", "softened butter", "soften the butter", "softening butter"],
     "also": [["butter", "eggs", "egg", "ingredients", "milk", "cream cheese", "baking", "bake", "cake", "cookies",
               "recipe", "recipes", "batter"]],
     "not": ["wine", "beer", "store", "storing", "leave", "left", "how long can", "safe", "fridge", "water",
             "aquarium", "fish", "bottle", "formula", "leftover", "leftovers", "spoil", "spoiled", "go bad"]
            + NOT_FOOD_FOR,
     "answers": ["Room-temperature butter traps tiny air bubbles when you cream it with sugar, which makes cakes and "
                 "cookies lighter, and room-temperature eggs and milk blend in smoothly instead of making the batter "
                 "curdle. Take them out 30 to 60 minutes ahead; in a hurry, cut the butter into small cubes or grate "
                 "it, and set the eggs in a bowl of warm water for 10 minutes."]},

    {"id": "cooking.bake.knead",
     "any": ["knead", "kneading", "kneaded"],
     "not": ["massage", "paws", "making biscuits", "muscles", "back"] + NOT_FOOD_FOR,
     "answers": ["Push the dough away with the heel of your hand, fold it back over, give it a quarter turn and repeat "
                 "for 8 to 10 minutes, until it's smooth, springy and only slightly tacky. To check, stretch a small "
                 "piece thin: if it lets light through without tearing (the windowpane test), the gluten is ready. "
                 "Add as little extra flour as you can, and a stand mixer with a dough hook does the job in 5 to 7 "
                 "minutes."]},

    {"id": "cooking.bake.sourdough",
     "any": ["sourdough starter", "sourdough"],
     "also": [["make", "making", "start", "feed", "feeding", "create", "how", "begin", "bubbly", "bubbles", "rise",
               "active", "first", "beginner", "bake", "baking", "bread", "loaf", "tips"]],
     "not": ["bakery", "buy", "near me", "restaurant", "healthy", "healthier", "calories", "gluten"] + NOT_FOOD_FOR,
     "answers": [_sourdough]},

    {"id": "cooking.bake.whipped_cream",
     "any": ["whipped cream", "whip cream", "whipping cream", "whip the cream", "whip heavy cream"],
     "also": [["make", "making", "how", "whip", "whipping", "hand", "homemade", "stiff", "peaks", "runny", "thick",
               "fluffy", "without"]],
     "not": ["canned", "aerosol", "spray can", "calories"] + NOT_FOOD_FOR,
     "answers": ["Chill the cream, bowl and whisk first, then whip cold heavy cream (at least 30 percent fat) with 1 to "
                 "2 tablespoons of powdered sugar per cup and a little vanilla. With a mixer it takes 2 to 4 minutes, "
                 "by hand about 5 to 8, until soft peaks just hold their shape. Stop as soon as it gets there: "
                 "overwhipped cream turns grainy and then becomes butter."]},
]
