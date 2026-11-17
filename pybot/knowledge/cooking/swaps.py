"""Single-ingredient swaps: sour cream, mayo, heavy cream, oil in baking, rice, pasta, breadcrumbs, wine, milk,
whole-wheat flour, brown and powdered sugar, cornstarch.

Eggs, butter, buttermilk and cake or self-raising flour are in baking.py; less sugar, natural sweeteners and
general healthy swaps are in healthy.py; fresh vs dried herbs is in techniques.py. Each entry needs the
ingredient plus a swap word ("instead", "substitute", "out of", "do not have"...), and answers with the swap
and its ratio first.
"""

from ._shared import NOT_FOOD_FOR, has, is_yesno

SUB = ["instead", "substitute", "substitutes", "substituting", "substitution", "substitutions", "replace",
       "replacing", "replacement", "replacements", "swap", "swaps", "swapping", "alternative", "alternatives",
       "in place of", "do not have", "do not have any", "out of", "ran out", "run out", "without", "stand in",
       "other than", "replacement for", "work instead"]
BAKE = ["bake", "baking", "baked goods", "cake", "cakes", "cupcakes", "cookie", "cookies", "muffin", "muffins",
        "brownie", "brownies", "banana bread", "quick bread", "loaf", "batter", "pancakes", "waffles", "recipe",
        "recipes"]


def _yes(turn, text, lead="Yes. "):
    return (lead + text) if is_yesno(turn) else text


def _sour_cream(turn, ctx):
    return _yes(turn, "Plain Greek yogurt is the easiest swap, cup for cup, in dips, dressings, tacos, soups and "
                      "baking. Full-fat yogurt works best in cooking; stir it in off the heat so it doesn't curdle. "
                      "Creme fraiche, cream cheese thinned with a little milk, or cottage cheese blended smooth also "
                      "work.")


def _mayo(turn, ctx):
    return _yes(turn, "Plain Greek yogurt is the closest swap for mayo in chicken, tuna or egg salad and in "
                      "creamy dressings; add a squeeze of lemon and a little mustard to sharpen it. Mashed avocado "
                      "or hummus work well on sandwiches and wraps, and a simple vinaigrette is lighter still for "
                      "coleslaw and potato salad.")


def _heavy_cream(turn, ctx):
    if has(turn, ("whip", "whipped", "whipping cream", "topping")):
        return ("For whipping, chill a can of full-fat coconut milk overnight, scoop off the solid cream and whip "
                "it with a little sugar; it peaks just like dairy cream. Store-bought whipping cream alternatives "
                "made from oat or soy also work. Milk and butter won't whip, but they're fine in sauces.")
    return _yes(turn, "For sauces, soups and baking, mix 3/4 cup (180 ml) of whole milk with 1/4 cup (55 g) of "
                      "melted butter to replace 1 cup of heavy cream, or use half-and-half or evaporated milk. For "
                      "a dairy-free option, use full-fat coconut milk or soaked cashews blended with water. None of "
                      "these whip, so keep coconut cream for toppings.")


def _oil_in_baking(turn, ctx):
    return _yes(turn, "Unsweetened applesauce can replace the oil in cakes, muffins, brownies and quick breads cup "
                      "for cup. Swapping half gives the best texture, since replacing all of it makes the crumb "
                      "denser and a little rubbery. Mashed ripe banana or plain Greek yogurt work the same way, and "
                      "check for doneness a few minutes early.")


def _rice(turn, ctx):
    return ("Cauliflower rice is the classic low-carb swap: pulse florets in a food processor until rice-sized, "
            "or buy it frozen, and saute it in a little oil for 5 to 7 minutes. Riced broccoli or shredded cabbage "
            "work in stir-fries and burrito bowls. If you just want more fiber and protein than white rice, try "
            "quinoa, farro, bulgur or barley.")


def _pasta(turn, ctx):
    return ("Zucchini noodles are the easiest swap: spiralize them or slice with a peeler, and saute for just 2 to "
            "3 minutes so they don't go watery. Spaghetti squash is great too: halve it, roast cut side down at "
            "400 F (200 C) for 35 to 45 minutes and fork out the strands. For something closer to pasta, chickpea "
            "or lentil pasta has about twice the protein and more fiber.")


def _breadcrumbs(turn, ctx):
    return ("Crushed crackers, cornflakes or tortilla chips make a crunchy coating, and quick or rolled oats, "
            "pulsed in a blender if you like, bind meatballs, meatloaf and burgers just as well, using the same "
            "amount. For gluten-free or low-carb dishes, use almond flour, grated Parmesan or crushed pork rinds.")


def _wine(turn, ctx):
    return ("Use the same amount of stock, chicken or beef for red wine and chicken or vegetable for white, with "
            "a tablespoon of red or white wine vinegar or lemon juice per cup for the acidity wine brings. In "
            "desserts and pan sauces, unsweetened grape, apple or cranberry juice also works.")


def _milk(turn, ctx):
    return ("Any unsweetened plant milk works cup for cup: soy and oat milk are closest to dairy in baking, and "
            "almond is lighter. You can also use half plain yogurt and half water, or evaporated milk mixed half "
            "and half with water. In a pinch, water plus a tablespoon of melted butter per cup works in most "
            "batters.")


def _whole_wheat(turn, ctx):
    lead = "Yes, but start" if is_yesno(turn) else "Start"
    return lead + (" by swapping half the white flour for whole-wheat: it absorbs more liquid and makes bakes "
                   "denser and nuttier, so add 1 to 2 extra tablespoons of liquid per cup and let the batter or "
                   "dough rest 10 to 20 minutes. White whole-wheat flour is milder and can replace all-purpose "
                   "almost completely in muffins, pancakes and cookies.")


def _brown_sugar(turn, ctx):
    return ("Mix 1 cup (200 g) of white sugar with 1 tablespoon of molasses for light brown sugar, or 2 "
            "tablespoons for dark; rub it together with a fork until even. Coconut sugar also swaps in one for one. "
            "Plain white sugar works in a pinch, but cookies come out crisper and less chewy.")


def _powdered_sugar(turn, ctx):
    return ("Blend 1 cup (200 g) of granulated sugar with 1 tablespoon of cornstarch in a blender or spice grinder "
            "for 30 to 60 seconds, until it's a fine powder. Let the dust settle before opening the lid, and sift "
            "it before using it in frosting or glaze.")


def _meat(turn, ctx):
    if turn.has_any(("burger", "burgers", "patty", "patties")):
        return ("Black bean or chickpea patties are the classic homemade swap: mash a can of beans with breadcrumbs, an "
                "egg and spices, shape and pan-fry them 4 to 5 minutes a side. Grilled portobello mushroom caps work "
                "well too, and plant-based patties like Beyond or Impossible cook just like beef.")
    return ("Crumbled firm tofu, lentils, black beans or finely chopped mushrooms and walnuts all soak up seasoning "
            "like ground meat does, so they work in tacos, chili, bolognese and stuffed peppers. Tempeh and seitan are "
            "chewier, and plant-based grounds like Beyond or Impossible cook just like beef.")


def _cornstarch(turn, ctx):
    return ("Use 2 tablespoons of all-purpose flour for each tablespoon of cornstarch to thicken sauces, gravies "
            "and pie fillings, and simmer a couple of minutes to cook out the raw taste. Arrowroot, potato starch "
            "or tapioca starch swap in one for one and stay glossy, which suits fruit pies and stir-fry sauces.")


def _baking_powder(turn, ctx):
    return _yes(turn, "For each teaspoon of baking powder, mix 1/4 teaspoon of baking soda with 1/2 teaspoon of cream "
                      "of tartar. No cream of tartar? Use the same 1/4 teaspoon of soda and swap 1/2 cup (120 ml) of "
                      "the milk for buttermilk or plain yogurt, or add a teaspoon of lemon juice or vinegar to the wet "
                      "ingredients, then bake right away so the bubbles don't fade.")


ENTRIES = [
    {"id": "cooking.swap.sour_cream",
     "any": ["sour cream"],
     "also": [SUB + ["greek yogurt", "yogurt", "dairy free", "vegan", "healthier", "lighter"]],
     "not": NOT_FOOD_FOR,
     "weight": 0.05,
     "answers": [_sour_cream]},
    {"id": "cooking.swap.mayo",
     "any": ["mayo", "mayonnaise"],
     "also": [SUB + ["healthier", "healthy", "lighter", "greek yogurt", "egg free", "vegan"]],
     "not": NOT_FOOD_FOR + ["skin", "hair"],
     "weight": 0.05,
     "answers": [_mayo]},
    {"id": "cooking.swap.heavy_cream",
     "any": ["heavy cream", "double cream", "whipping cream", "heavy whipping cream", "thickened cream",
             "cooking cream", "single cream", "light cream"],
     "also": [SUB + ["dairy free", "vegan", "healthier", "lighter", "low fat"]],
     "not": NOT_FOOD_FOR + ["skin", "face"],
     "weight": 0.05,
     "answers": [_heavy_cream]},
    {"id": "cooking.swap.oil_in_baking",
     "any": ["applesauce", "apple sauce", "instead of oil", "substitute for oil", "replace oil", "replace the oil",
             "oil substitute", "oil substitutes", "replacement for oil", "instead of vegetable oil",
             "instead of the oil", "without oil", "oil free", "no oil"],
     "also": [["oil", "oils"], BAKE],
     "not": NOT_FOOD_FOR + ["fry", "frying", "fried", "saute", "roast", "roasting", "car", "engine", "skin",
                            "hair"],
     "weight": 0.05,
     "answers": [_oil_in_baking]},
    {"id": "cooking.swap.rice",
     "any": ["instead of rice", "substitute for rice", "rice substitute", "rice substitutes", "replace rice",
             "rice alternative", "rice alternatives", "alternative to rice", "alternatives to rice", "cauliflower rice",
             "riced cauliflower", "low carb rice", "lower carb rice", "instead of white rice",
             "substitute for white rice", "replace white rice", "other than rice", "without rice"],
     "not": NOT_FOOD_FOR + ["brown rice instead", "rice cooker", "rice flour"],
     "weight": 0.05,
     "answers": [_rice]},
    {"id": "cooking.swap.pasta",
     "any": ["instead of pasta", "pasta substitute", "pasta substitutes", "pasta alternative", "pasta alternatives",
             "alternative to pasta", "alternatives to pasta", "replace pasta", "substitute for pasta",
             "low carb pasta", "lower carb pasta", "zucchini noodles", "zoodles", "spaghetti squash",
             "instead of noodles", "instead of spaghetti", "noodle alternative", "noodle alternatives",
             "other than pasta", "without pasta"],
     "not": NOT_FOOD_FOR + ["pasta water", "pasta sauce", "fresh pasta"],
     "weight": 0.05,
     "answers": [_pasta]},
    {"id": "cooking.swap.breadcrumbs",
     "any": ["breadcrumbs", "bread crumbs", "breadcrumb", "panko"],
     "also": [SUB + ["gluten free", "low carb"]],
     "not": NOT_FOOD_FOR + ["website", "navigation"],
     "weight": 0.05,
     "answers": [_breadcrumbs]},
    {"id": "cooking.swap.wine",
     "any": ["wine"],
     "also": [SUB + ["non alcoholic", "alcohol free", "no alcohol", "without alcohol"],
              ["cook", "cooking", "recipe", "recipes", "sauce", "stew", "risotto", "braise", "deglaze", "dish",
               "marinade", "calls for"]],
     "not": NOT_FOOD_FOR + ["glass of", "pair", "pairing", "pairs", "with dinner", "serve",
                            "gift", "bottle"],
     "weight": 0.05,
     "answers": [_wine]},
    {"id": "cooking.swap.milk",
     "any": ["milk"],
     "also": [SUB, BAKE + ["cook", "cooking", "mac and cheese", "mashed potatoes", "sauce", "soup"]],
     "not": NOT_FOOD_FOR + ["buttermilk", "breast milk", "formula", "coconut milk", "condensed milk",
                            "evaporated milk", "almond milk instead", "oat milk instead", "milk chocolate",
                            "coffee", "tea", "cereal", "lactose intolerant", "drink", "drinking"],
     "weight": 0.03,
     "answers": [_milk]},
    {"id": "cooking.swap.whole_wheat",
     "any": ["whole wheat flour", "wholemeal flour", "whole grain flour", "whole wheat pastry flour",
             "white whole wheat"],
     "also": [SUB + ["use whole wheat", "healthier"],
              ["white flour", "all purpose", "plain flour", "regular flour", "bread", "cake", "cakes", "cookies",
               "muffins", "pancakes", "baking", "bake", "recipe", "recipes"]],
     "not": NOT_FOOD_FOR,
     "weight": 0.05,
     "answers": [_whole_wheat]},
    {"id": "cooking.swap.brown_sugar",
     "any": ["brown sugar"],
     "also": [SUB + ["make", "homemade", "make my own"]],
     "not": NOT_FOOD_FOR + ["brown sugar scrub", "scrub", "skin"],
     "weight": 0.05,
     "answers": [_brown_sugar]},
    {"id": "cooking.swap.powdered_sugar",
     "any": ["powdered sugar", "icing sugar", "confectioners sugar", "confectioner's sugar"],
     "also": [SUB + ["make", "homemade", "make my own"]],
     "not": NOT_FOOD_FOR,
     "weight": 0.05,
     "answers": [_powdered_sugar]},
    {"id": "cooking.swap.meat",
     "any": ["meat substitute", "meat substitutes", "meat alternative", "meat alternatives", "instead of meat",
             "replace meat", "replace the meat", "substitute for meat", "without meat", "meatless", "meat free",
             "instead of ground beef", "instead of beef", "substitute for ground beef", "replace ground beef",
             "plant based meat", "vegetarian burger", "veggie burger", "veggie burgers", "swap for ground beef",
             "swap the ground beef", "swap out the meat", "swap for meat", "swap the meat", "swap for beef",
             "use instead of ground beef", "use instead of meat"],
     "also": [["taco", "tacos", "burger", "burgers", "patty", "patties", "chili", "bolognese", "lasagna", "meatballs",
               "sauce", "recipe", "recipes", "cook", "cooking", "dish", "dishes", "dinner", "meal", "meals", "use",
               "good", "best"]],
     "not": NOT_FOOD_FOR + ["restaurant", "fast food", "healthy", "healthier", "protein powder", "monday"],
     "weight": 0.1,
     "answers": [_meat]},
    {"id": "cooking.swap.cornstarch",
     "any": ["cornstarch", "corn starch", "cornflour"],
     "also": [SUB],
     "not": NOT_FOOD_FOR + ["baby powder", "skin", "slime", "oobleck"],
     "weight": 0.05,
     "answers": [_cornstarch]},
    # Out of baking powder: the swap first. Powder in place of soda is the other way round (baking.py).
    {"id": "cooking.swap.baking_powder",
     "any": ["baking powder"],
     "also": [SUB + ["use", "make my own", "make baking powder", "homemade baking powder", "forgot", "no baking powder"]],
     "not": NOT_FOOD_FOR + ["instead of baking soda", "instead of soda", "for baking soda", "replace baking soda",
                            "replacing baking soda", "out of baking soda", "no baking soda", "without baking soda",
                            "do not have baking soda", "substitute for baking soda", "substitute baking soda",
                            "difference", "different", "versus", "vs", "clean", "cleaning", "teeth", "skin",
                            "aluminum", "expired", "expire", "still good", "go bad", "test"],
     "weight": 0.1,
     "answers": [_baking_powder]},
]
