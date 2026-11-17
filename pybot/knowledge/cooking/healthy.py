"""Healthy cooking: where to start, one balanced meal, healthier methods, less oil, less salt, less sugar
in baking, healthier baking, oven-frying instead of deep-frying, lighter versions of favorite dishes,
the healthiest oil, frozen vegetables, getting more vegetables in, and general healthy swaps.

Single-ingredient swaps (sour cream, mayo, cream, rice, pasta...) live in swaps.py. "What are some healthy
dinner ideas?" is a list ask and belongs to the examples rows (meals.healthy_dinners), so the entries here
stay off list asks and answer the how-to and the "where do I start" asks.
"""

from ._shared import NOT_FOOD_FOR, has, is_yesno

HEALTHY = ["healthy", "healthier", "healthiest", "healthily", "nutritious", "low fat", "lower fat", "less fat",
           "low calorie", "lower calorie", "fewer calories", "less calories", "good for you", "better for you",
           "wholesome", "guilt free", "lighter version", "lighter versions", "lighten up", "lighten"]
SUGAR_WORDS = ["sugar", "sugars", "sweetener", "sweeteners", "sweeten", "sweeter", "honey", "maple syrup"]
SWAP_WORDS = ["swap", "swaps", "swapping", "substitute", "substitutes", "substituting", "substitution",
              "substitutions", "replace", "replacing", "replacement", "replacements", "alternative", "alternatives",
              "instead", "in place of"]
FRY_WORDS = ["fry", "fried", "frying", "deep fry", "deep fried", "deep frying", "fries"]
BAKE_WORDS = ["bake", "baking", "baked goods", "cake", "cakes", "cupcake", "cupcakes", "cookie", "cookies",
              "muffin", "muffins", "brownie", "brownies", "banana bread", "loaf", "pie", "pies", "scones",
              "treats", "dessert", "desserts", "pancakes", "waffles", "granola bars"]
# Words that send a healthy-cooking ask to a more specific entry or to another area.
NOT_GENERAL = (SUGAR_WORDS + SWAP_WORDS + FRY_WORDS + BAKE_WORDS + NOT_FOOD_FOR + [
    "oil", "oils", "salt", "sodium", "pasta", "comfort food", "comfort foods", "pizza", "tonight", "snack",
    "snacks", "smoothie", "smoothies", "restaurant", "restaurants", "fast food", "takeout", "order",
    "lunchbox", "lunch box", "school lunch", "school lunches", "plate"])
NOT_EATING_OUT = ["restaurant", "restaurants", "fast food", "takeout", "take out", "order", "ordering", "delivery",
                  "drive through", "menu at", "mcdonald's", "starbucks"]


def _yes(turn, text, lead="Yes. "):
    return (lead + text) if is_yesno(turn) else text


def _start(turn, ctx):
    return ("Start with vegetables: aim to fill half your plate with them, and add extras to dishes you already "
            "make, like spinach in pasta sauce or peppers and broccoli in a stir-fry. Then change one habit at a "
            "time: whole-grain rice or pasta instead of white, olive oil instead of butter, and roasting or "
            "air-frying instead of deep-frying. Garlic, herbs and lemon add flavor without extra salt.")


def _balanced(turn, ctx):
    if has(turn, ("plate", "look", "looks")):
        return ("Picture a dinner plate: fill half with vegetables or salad, a quarter with lean protein such as "
                "fish, chicken, eggs, beans or tofu, and a quarter with whole grains or starchy foods like brown "
                "rice, whole-wheat pasta or potatoes. Add a little healthy fat like olive oil, and drink water "
                "with it.")
    return ("A balanced dinner is half vegetables, a quarter lean protein and a quarter whole grains or potatoes. "
            "An easy one: toss boneless chicken thighs, sweet potato chunks and broccoli in olive oil, garlic and "
            "paprika and roast them on one sheet pan at 425 F (220 C) for about 25 minutes. What protein do you "
            "have on hand?")


def _less_sugar(turn, ctx):
    if has(turn, ("honey", "maple", "agave")):
        return _yes(turn, "Use about 3/4 cup (180 ml) of honey or maple syrup for each cup of sugar, cut the other "
                          "liquid in the recipe by 1/4 cup (60 ml), add a pinch of baking soda if there isn't any, "
                          "and lower the oven by 25 F (15 C), since liquid sweeteners brown faster. Expect a moister, "
                          "denser crumb.")
    if has(turn, ("sweetener", "sweeteners", "natural", "alternative", "alternatives", "substitute", "substitutes",
                  "instead", "replace", "replacement", "swap")):
        return ("Good natural swaps are mashed ripe banana, unsweetened applesauce and chopped or pureed dates, "
                "which add moisture as well as sweetness, plus honey, maple syrup or coconut sugar. Liquid "
                "sweeteners replace sugar at about 3/4 cup per cup with 1/4 cup less liquid. For no added sugar, "
                "stevia, monk fruit or erythritol baking blends measure like sugar.")
    return ("Most cakes, muffins and cookies still work with a quarter to a third less sugar, and few people "
            "notice. Ripe mashed banana, unsweetened applesauce or dates add natural sweetness and moisture, and "
            "vanilla, cinnamon and citrus zest make bakes taste sweeter than they are. Cut back gradually: sugar "
            "also keeps cakes tender, so going below half makes them dry.")


def _healthy_baking(turn, ctx):
    if has(turn, ("pancakes", "pancake", "waffles", "waffle")):
        return ("Swap half the flour for whole-wheat or oat flour, add a mashed banana or a scoop of Greek yogurt to the "
                "batter for moisture and protein, and cut the sugar. Cook them in a non-stick pan with just a wipe of "
                "oil, and top with fresh berries and a spoon of nut butter or yogurt instead of lots of syrup.")
    return ("Swap half the white flour for whole-wheat or oat flour, replace half the butter or oil with "
            "unsweetened applesauce, mashed banana or Greek yogurt, and cut the sugar by a quarter. Oats, nuts, "
            "grated carrot or berries add fiber, and vanilla and cinnamon keep the flavor up. Baking muffins "
            "instead of a big loaf also keeps portions small.")


def _oven_fry(turn, ctx):
    lead = "Yes: oven-fry or air-fry it. " if is_yesno(turn) else "Oven-fry or air-fry instead. "
    return lead + ("Dip chicken pieces or fish in beaten egg or buttermilk, coat them in panko or crushed "
                   "cornflakes with a little paprika and garlic powder, mist with oil and bake on a rack at 425 F "
                   "(220 C) for 20 to 25 minutes, turning once, or air-fry at 400 F (200 C) for 12 to 18. You keep "
                   "the crunch with a fraction of the fat.")


def _less_oil(turn, ctx):
    return ("Measure it instead of pouring: a teaspoon or two is enough for most pans, or use an oil spray. A good "
            "non-stick or well-seasoned cast-iron pan needs very little, and onions and vegetables soften fine in "
            "a splash of water or stock. Roast on parchment, and use steaming, grilling or an air fryer for "
            "browned, crisp food without extra fat.")


def _less_salt(turn, ctx):
    return ("Build flavor with acid and aromatics instead: a squeeze of lemon or a splash of vinegar at the end "
            "makes food taste saltier than it is, and garlic, onion, ginger, fresh herbs, black pepper, smoked "
            "paprika and cumin add depth. Buy low-sodium stock and canned goods, rinse canned beans, which removes "
            "about 40 percent of their sodium, and salt at the table instead of at every step.")


def _methods(turn, ctx):
    return ("Steaming, microwaving and quick stir-frying keep the most vitamins, because vegetables cook fast in "
            "little water; boiling loses the most, since vitamin C and the B vitamins leach into the water. "
            "Roasting and grilling with a little olive oil are healthy too, and the fat helps you absorb vitamins "
            "A, E and K. Cook them just until tender-crisp.")


def _oil(turn, ctx):
    return ("Extra-virgin olive oil is the best all-rounder: it's rich in heart-healthy monounsaturated fat and "
            "antioxidants, and fine for everyday sauteing and roasting. Avocado oil suits high-heat searing, and "
            "canola is a good cheap neutral oil for baking. Keep butter, coconut oil and palm oil, which are high "
            "in saturated fat, for now and then.")


def _frozen(turn, ctx):
    return _yes(turn, "Frozen vegetables are just as nutritious as fresh and sometimes more, because they're "
                      "picked ripe and frozen within hours, while fresh produce loses vitamins during days of "
                      "shipping and storage. Choose plain ones without sauces or added salt, and roast or steam "
                      "them straight from frozen so they don't go soggy.", "Yes. ")


def _more_veg(turn, ctx):
    return ("Add them where they disappear: blend spinach or carrots into pasta sauce and soups, grate zucchini "
            "or carrot into meatballs, burgers and muffins, stir peas into mac and cheese, and add a handful of "
            "greens to smoothies. Then make it a habit to serve one vegetable with every meal, and keep frozen "
            "veg on hand for busy nights.")


def _swaps(turn, ctx):
    return ("Easy swaps: olive oil instead of butter for cooking, Greek yogurt for sour cream or mayo, "
            "whole-wheat pasta, brown rice or quinoa for white, lean ground turkey or lentils for half the beef, "
            "and baking or air-frying instead of deep-frying. In baking, applesauce or mashed banana can replace "
            "half the oil, and you can cut the sugar by a quarter.")


def _makeover(turn, ctx):
    if has(turn, ("mac", "macaroni")):
        return ("Stir pureed butternut squash or cauliflower into the cheese sauce, make it with milk instead of "
                "cream, and use a smaller amount of extra-sharp cheddar so you keep the flavor. Whole-wheat pasta "
                "and a couple of handfuls of broccoli or peas folded in add fiber, and a baked breadcrumb top "
                "gives crunch without much fat.")
    if has(turn, ("pasta", "spaghetti", "noodles", "lasagna", "lasagne", "penne", "linguine")):
        return ("Use whole-wheat or chickpea pasta, or go half and half with zucchini noodles, and make vegetables "
                "the bulk of the bowl: spinach, broccoli, roasted peppers or mushrooms. Pick tomato or olive oil "
                "sauces over cream ones, add lean protein like chicken, shrimp or beans, and keep the pasta to "
                "about 2 oz (56 g) dry per person.")
    if has(turn, ("burger", "burgers", "meatloaf", "meatballs", "chili", "tacos", "taco", "lasagna", "bolognese")):
        return ("Use lean ground turkey, chicken or 90 percent lean beef, or replace half the meat with lentils, "
                "black beans or finely chopped mushrooms, which keep it juicy. Load up on vegetables and salsa, "
                "use whole-wheat buns or tortillas, and choose Greek yogurt instead of sour cream on top.")
    if has(turn, ("potato", "potatoes", "mashed")):
        return ("For mash, use milk or some of the cooking water with a little olive oil instead of lots of butter "
                "and cream, or mash half cauliflower with the potatoes. For crispy wedges, toss them in a "
                "tablespoon of oil and roast at 425 F (220 C) for 30 to 40 minutes, turning once, instead of "
                "frying.")
    return ("Keep the dish and change the method: bake or air-fry instead of deep-frying, use lean ground turkey "
            "or half beans in chili and burgers, swap half the pasta or rice for vegetables or whole grains, and "
            "thicken creamy sauces with blended cauliflower or Greek yogurt instead of cream. A sharp cheese "
            "means a little goes further.")


ENTRIES = [
    # Where to start with healthier cooking in general (plural meals, no single dish or method named).
    {"id": "cooking.healthy.start",
     "any": ["cook healthier", "cooking healthier", "cook healthy", "cooking healthy", "cook more healthily",
             "cook healthily", "cook more healthy", "healthier cooking", "healthy cooking", "healthier meals",
             "healthy meals", "healthier dishes", "meals healthier", "meals more nutritious",
             "more nutritious meals", "food healthier", "cooking more nutritious", "healthier recipes",
             "healthier home cooking", "cooking more healthy", "healthier dinners", "dinners healthier",
             "cooking habits"],
     "not": NOT_GENERAL + NOT_EATING_OUT + ["ideas", "idea", "list", "suggestions", "examples", "options",
                                            "kinds", "types", "some healthy", "some healthier", "week", "weekly",
                                            "prep", "meal plan", "budget", "cheap", "affordable", "weight loss",
                                            "lose weight"],
     "answers": [_start]},
    {"id": "cooking.healthy.start_eating",
     "any": ["eat healthier", "eating healthier", "eat more healthily", "eat healthy", "eating healthy",
             "healthier diet", "healthier lifestyle"],
     "also": [["cook", "cooking", "cooks", "kitchen", "recipes", "home cooked", "meals at home", "cook at home"]],
     "not": NOT_GENERAL + NOT_EATING_OUT + ["ideas", "list", "examples", "options", "kinds", "types",
                                            "weight loss", "lose weight", "budget", "cheap"],
     "answers": [_start]},

    # One balanced meal or plate (singular "healthy meal", "balanced plate"), not a list of dinner ideas.
    {"id": "cooking.healthy.balanced_meal",
     "any": ["healthy meal", "healthy dinner", "healthier meal", "healthier dinner", "nutritious meal",
             "nutritious dinner", "balanced meal", "balanced meals", "balanced dinner", "balanced plate",
             "healthy plate", "well balanced meal", "healthy family meal", "healthy family dinner",
             "meal balanced", "dinner balanced", "plate look like"],
     "not": NOT_FOOD_FOR + NOT_EATING_OUT + SUGAR_WORDS + SWAP_WORDS + [
         "ideas", "idea", "list", "suggestions", "suggest", "examples", "options", "recipes", "some", "few",
         "week", "weekly", "prep", "budget", "cheap", "affordable", "lunch", "lunches", "breakfast", "snack",
         "snacks", "diabetic", "diabetes", "pizza", "pasta"],
     "answers": [_balanced]},

    {"id": "cooking.healthy.less_sugar",
     "any": ["less sugar", "reduce sugar", "reduce the sugar", "reducing sugar", "reducing the sugar", "cut sugar",
             "cut the sugar", "cutting sugar", "cutting the sugar", "cut down on sugar", "cut back on sugar",
             "cut down the sugar", "lower the sugar", "lower sugar", "low sugar", "sugar free", "without sugar",
             "no added sugar", "refined sugar", "instead of sugar", "instead of white sugar", "substitute for sugar",
             "substitutes for sugar", "sugar substitute", "sugar substitutes", "replace sugar", "replace the sugar",
             "replacing sugar", "swap sugar", "sugar alternative", "sugar alternatives", "alternative to sugar",
             "alternatives to sugar", "natural sweetener", "natural sweeteners", "healthier sweetener",
             "healthier sweeteners", "healthy sweetener", "healthy sweeteners", "honey instead",
             "maple syrup instead", "honey for sugar", "maple syrup for sugar", "sweeten naturally",
             "sweeten without sugar", "less sweet", "healthier substitute for sugar", "healthy substitute for sugar",
             "for white sugar", "white sugar"],
     "also": [BAKE_WORDS + ["recipe", "recipes", "cook", "cooking", "oatmeal", "granola", "jam", "sauce",
                            "applesauce", "sweet potato", "cobbler", "crumble"]],
     "not": NOT_FOOD_FOR + ["coffee", "tea", "diet", "blood sugar", "drinks", "soda", "candy", "brown sugar",
                            "powdered sugar", "icing sugar", "confectioners sugar", "caster sugar"],
     "weight": 0.05,
     "answers": [_less_sugar]},

    # A sugar swap phrase is enough on its own here, with no baking word needed.
    {"id": "cooking.healthy.sugar_swap",
     "any": ["substitute for sugar", "substitutes for sugar", "substitute for white sugar", "sugar substitute",
             "sugar substitutes", "alternative to sugar", "alternatives to sugar", "alternative to white sugar",
             "sugar alternative", "sugar alternatives", "instead of sugar", "instead of white sugar",
             "replace sugar", "replacement for sugar", "natural sweetener", "natural sweeteners",
             "healthier sweetener", "healthier sweeteners", "healthy sweetener", "healthy sweeteners",
             "honey instead of sugar", "maple syrup instead of sugar"],
     "not": NOT_FOOD_FOR + ["coffee", "tea", "drinks", "soda", "candy", "blood sugar", "brown sugar",
                            "powdered sugar", "icing sugar", "confectioners sugar", "caster sugar", "lose weight",
                            "weight loss", "artificial", "aspartame", "sucralose", "safe", "cancer", "bad for"],
     "answers": [_less_sugar]},

    {"id": "cooking.healthy.baking",
     "any": HEALTHY,
     "also": [["bake", "baking", "baked goods", "cake", "cakes", "cupcakes", "cookie", "cookies", "muffin", "muffins",
               "brownie", "brownies", "banana bread", "baked treats", "treats", "pancakes", "pancake", "waffles"]],
     "not": NOT_FOOD_FOR + SUGAR_WORDS + ["dessert", "desserts", "ideas", "list", "recipes", "examples", "options",
                                          "baked potato", "baked potatoes", "bake chicken", "baked chicken", "fish",
                                          "salmon", "vegetables", "fries", "air fry", "air fryer", "fried",
                                          "frying"],
     "answers": [_healthy_baking]},

    # Healthier than deep-frying: oven-frying or air-frying.
    {"id": "cooking.healthy.oven_fry",
     "any": HEALTHY + ["alternative to frying", "alternatives to frying", "instead of frying", "without frying",
                       "alternative to deep frying", "instead of deep frying", "without deep frying",
                       "without a deep fryer", "oven fry", "oven fried", "oven frying", "less greasy",
                       "fry without oil", "without all the oil"],
     "also": [FRY_WORDS + ["oven fry", "oven fried", "oven frying", "greasy"]],
     "not": NOT_FOOD_FOR + ["stir fry", "stir frying", "stir fried", "stir fries", "fried rice", "fried egg",
                            "fried eggs", "air fryer or", "versus", "vs", "compared", "than deep frying",
                            "than frying", "healthiest oil", "oil is", "oils are", "which oil", "what oil",
                            "best oil", "french fries", "fries"],
     "answers": [_oven_fry]},

    {"id": "cooking.healthy.less_oil",
     "any": ["less oil", "cut back on oil", "cut down on oil", "cutting down on oil", "reduce oil", "reduce the oil",
             "use less oil", "using less oil", "cook without oil", "cooking without oil", "oil free cooking",
             "less butter", "cut back on butter", "cut down on butter", "less fat", "lower fat", "low fat cooking",
             "too much oil", "so much oil", "without much oil", "without a lot of oil"],
     "also": [["cook", "cooking", "cooked", "fry", "frying", "saute", "sauteing", "roast", "roasting", "pan", "pans",
               "recipe", "recipes", "meal", "meals", "dinner", "dinners", "vegetables", "food", "dishes"]],
     "not": NOT_FOOD_FOR + ["car", "engine", "oil change", "essential oil", "skin", "hair", "face", "fish oil",
                            "air fryer", "air fryers", "baking", "bake", "cake", "cakes", "muffins", "brownies",
                            "milk", "yogurt", "cheese", "diet", "weight"],
     "answers": [_less_oil]},

    {"id": "cooking.healthy.less_salt",
     "any": ["less salt", "cut back on salt", "cut down on salt", "cutting down on salt", "reduce salt",
             "reduce the salt", "reducing salt", "lower sodium", "low sodium", "less sodium", "reduce sodium",
             "reduce my sodium", "without salt", "no salt", "salt free", "low salt", "cut salt", "cut the salt",
             "instead of salt", "replace salt", "salt substitute", "salt substitutes", "alternative to salt",
             "alternatives to salt", "less salty"],
     "also": [["cook", "cooking", "cooked", "meal", "meals", "food", "recipe", "recipes", "dish", "dishes", "season",
               "seasoning", "flavor", "flavour", "flavorful", "taste", "tasty", "dinner", "dinners", "soup", "sauce",
               "kitchen"]],
     "not": NOT_FOOD_FOR + ["too salty", "salt water", "saltwater", "salt lamp", "road", "roads", "pool",
                            "aquarium", "bath", "epsom", "driveway", "sidewalk", "fish tank", "gargle"],
     "answers": [_less_salt]},

    {"id": "cooking.healthy.methods",
     "any": ["healthiest way", "healthiest ways", "healthy way to cook", "healthy ways to cook", "healthiest method",
             "healthiest methods", "healthiest cooking method", "healthiest cooking methods",
             "healthy cooking method", "healthy cooking methods", "healthier way to cook", "healthier ways to cook",
             "most nutrients", "keep the nutrients", "keep nutrients", "retain nutrients", "retain the nutrients",
             "preserve nutrients", "preserve the nutrients", "lose nutrients", "lose their nutrients",
             "lose the nutrients", "destroy nutrients", "kill the nutrients", "lose vitamins", "keep the vitamins",
             "destroy the vitamins", "nutrients when cooking", "nutritious way to cook", "nutrient", "nutrients",
             "vitamin", "vitamins", "nutritional value"],
     "also": [["cook", "cooking", "cooked", "cooks", "prepare", "preparing", "steam", "steaming", "steamed", "boil",
               "boiling", "boiled", "roast", "roasting", "roasted", "microwave", "microwaving", "microwaved", "heat",
               "heating", "raw", "method", "methods", "stir fry", "stir frying"]],
     "not": NOT_FOOD_FOR + ["oil", "oils", "fat", "fats", "lose weight", "weight loss", "supplement", "supplements",
                            "deficiency", "deficient", "pill", "pills", "soil", "fertilizer", "plant food",
                            "blood test", "baby", "formula"],
     "answers": [_methods]},

    {"id": "cooking.healthy.oil",
     "any": ["healthiest oil", "healthiest oils", "healthiest cooking oil", "healthiest cooking oils", "healthy oil",
             "healthy oils", "healthy cooking oil", "healthy cooking oils", "healthier oil", "healthier oils",
             "healthier cooking oil", "oil is healthiest", "oil is the healthiest", "oils are healthiest",
             "oils are the healthiest", "oil is healthy", "oil is healthier", "oil is best for health",
             "best oil for health", "oil is better for you", "oil is good for you", "oils are good for you"],
     "not": NOT_FOOD_FOR + ["skin", "hair", "face", "massage", "essential", "car", "engine", "fish oil",
                            "supplement", "supplements", "olive oil or", "vs", "versus", "frying", "deep fry",
                            "deep frying"],
     "answers": [_oil]},

    {"id": "cooking.healthy.frozen_veg",
     "any": ["frozen vegetables", "frozen veg", "frozen veggies", "frozen produce", "frozen broccoli",
             "frozen spinach", "frozen peas", "frozen fruit", "frozen berries"],
     "also": [["healthy", "healthier", "nutritious", "nutrients", "nutrition", "vitamins", "as good as",
               "good for you", "bad for you", "as fresh", "than fresh", "or fresh", "vs fresh", "versus fresh",
               "fresh ones", "fresh or frozen"]],
     "not": NOT_FOOD_FOR,
     "answers": [_frozen]},

    {"id": "cooking.healthy.more_veg",
     "any": ["more vegetables", "more veggies", "more veg", "sneak vegetables", "sneak veggies", "sneak in vegetables",
             "sneak in veggies", "sneaking vegetables", "hide vegetables", "hide veggies", "hiding vegetables",
             "hidden vegetables", "hidden veggies", "add vegetables", "adding vegetables", "add veggies",
             "extra vegetables", "extra veggies", "vegetables into", "veggies into", "more greens"],
     "also": [["meal", "meals", "dish", "dishes", "food", "cook", "cooking", "recipe", "recipes", "dinner",
               "dinners", "lunch", "breakfast", "sauce", "sauces", "pasta", "diet", "family", "eat", "eating",
               "day"]],
     "not": NOT_FOOD_FOR + ["garden", "gardening", "grow", "growing", "plant", "planting", "seeds", "toddler",
                            "picky", "will not eat", "refuse", "refuses", "hate", "hates"],
     "answers": [_more_veg]},

    # General healthy swaps, when no single ingredient with its own swap entry is named.
    {"id": "cooking.healthy.swaps",
     "any": ["healthy swap", "healthy swaps", "healthier swap", "healthier swaps", "ingredient swap",
             "ingredient swaps", "food swaps", "nutritious swaps", "healthy substitute", "healthy substitutes",
             "healthier substitute", "healthier substitutes", "healthy substitutions", "healthier substitutions",
             "healthy alternatives", "healthier alternatives", "healthier ingredients", "swap ingredients",
             "swap some ingredients", "substitute ingredients", "ingredient substitutes",
             "ingredient substitutions", "swap", "swaps", "substitutes", "substitutions", "alternatives"],
     "also": [HEALTHY + ["nutritious", "nutrition"],
              ["cook", "cooking", "recipe", "recipes", "ingredient", "ingredients", "meal", "meals", "dish",
               "dishes", "baking", "bake", "kitchen", "dinner", "dinners", "food", "foods"]],
     "not": NOT_FOOD_FOR + SUGAR_WORDS + FRY_WORDS + NOT_EATING_OUT + [
         "sour cream", "mayo", "mayonnaise", "heavy cream", "cream", "applesauce", "oil", "butter", "egg", "eggs",
         "rice", "pasta", "noodles", "spaghetti", "breadcrumbs", "bread crumbs", "flour", "salt", "sodium",
         "buttermilk", "milk", "wine", "soda", "drink", "drinks", "coffee", "snack", "snacks", "chips", "candy",
         "pizza", "smoking"],
     "answers": [_swaps]},

    # Lighter versions of a named dish or of comfort food in general.
    {"id": "cooking.healthy.makeover",
     "any": HEALTHY + ["lighter", "less fattening", "less unhealthy"],
     "also": [["comfort food", "comfort foods", "favorite foods", "favorite dishes", "favorite meals",
               "favorite recipes", "favourite foods", "favourite dishes", "favourite meals", "family favorites",
               "classic dishes", "mac and cheese", "macaroni", "pasta", "pasta dishes", "spaghetti", "noodles",
               "lasagna", "lasagne", "burger", "burgers", "meatloaf", "meatballs", "chili", "tacos", "casserole",
               "casseroles", "mashed potatoes", "potatoes", "bolognese", "nachos"]],
     "not": NOT_FOOD_FOR + NOT_EATING_OUT + SUGAR_WORDS + FRY_WORDS + BAKE_WORDS + [
         "pizza", "lighter fluid", "ideas", "list", "examples", "options", "recipes for", "suggest",
         "suggestions", "kinds", "types", "oil", "salt", "sodium", "frozen", "boxed", "healthier than",
         "better than", "than beef", "than regular", "vs", "versus", "compared", "impossible", "beyond meat"],
     "answers": [_makeover]},
]
