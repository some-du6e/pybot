"""Meal planning and everyday cooking habits: freezer meals, meal-prep containers, a shopping list from a meal
plan, whether cooking at home is cheaper, getting out of a recipe rut, a recipe for the weekend, cold-weather
dishes, sheet-pan and one-pot dinners, trying other cuisines, cooking with kids, cooking at home instead of
ordering in, organizing recipes and storing fresh herbs.

Weekly meal plans themselves are the fallback topic cooking.meal_planning; lists of meal-prep, budget, quick or
family dinners are the examples rows in pybot/knowledge/lists/ideas.py.
"""

from ._shared import NOT_FOOD_FOR

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "parrot", "hamster",
        "rabbit"]
FOOD_WORDS = ["recipe", "recipes", "dish", "dishes", "meal", "meals", "dinner", "dinners", "food", "foods", "soup",
              "soups", "stew", "stews", "cook", "cooking", "lunch", "supper"]
# A named diet, ingredient or method means a more specific entry or list row should answer.
NOT_SPECIFIC = ["vegetarian", "vegan", "plant based", "gluten free", "keto", "chicken", "beef", "pork", "fish", "salmon",
                "shrimp", "pasta", "dessert", "desserts", "cake", "cookies", "bread", "baking", "bake", "healthy",
                "healthier", "breakfast", "salad", "slow cooker", "crock pot", "air fryer", "instant pot", "budget",
                "cheap", "kids", "toddler", "picky"]


def _freezer(turn, ctx):
    return ("Soups, chili and stews freeze best, along with lasagna, enchiladas, meatballs in sauce, burritos, "
            "casseroles, curries, and muffins or breakfast burritos. Cool food quickly, freeze it flat in labeled "
            "bags or containers, use it within 2 to 3 months and thaw it overnight in the fridge. Skip creamy "
            "sauces, fried food and salad greens, which go soggy or split.")


def _containers(turn, ctx):
    return ("Glass containers with snap-lock lids, like Pyrex or Glasslock, are the best all-rounders: they go from "
            "fridge to microwave, don't stain or hold smells, and last for years. BPA-free plastic ones are lighter "
            "to carry, divided containers keep sauces and sides apart, and freezer bags laid flat save space. Most "
            "prepped meals keep 3 to 4 days in the fridge.")


def _shopping_list(turn, ctx):
    return ("Write down each meal for the week, list every ingredient with amounts, then check your fridge and "
            "pantry and cross off what you have. Group the rest by store section, like produce, meat, dairy and "
            "pantry, so you shop in one pass. Keep a running note on your phone for staples as they run out; apps "
            "like AnyList or Mealime can build the list from your recipes.")


def _cheaper(turn, ctx):
    lead = "Yes, usually by a lot. " if turn.qtype == "yesno" else ""
    return lead + ("A home-cooked dinner typically costs a third to a fifth of the same meal at a restaurant, "
                   "often $3 to $5 a serving against $15 or more, and even meal kits run around $10 a serving. "
                   "Cooking in batches, taking leftovers for lunch and buying staples like rice, beans and frozen "
                   "vegetables widens the gap.")


def _rut(turn, ctx):
    return ("Try one new recipe a week rather than changing everything: pick a cuisine to explore, like Thai curries "
            "or Mexican stews, or one new ingredient. Sites like BBC Good Food, Allrecipes, NYT Cooking and Budget "
            "Bytes let you search by what's in your fridge, and theme nights like Taco Tuesday or stir-fry Friday "
            "make planning easier.")


def _weekend(turn, ctx):
    return ("A weekend is perfect for something slow: a beef ragu or short ribs braised for three hours, homemade "
            "pizza from scratch, a chicken tikka masala with homemade naan, or a whole roast chicken with crispy "
            "potatoes. If you like baking, try no-knead bread or cinnamon rolls. What kind of food do you enjoy?")


def _cold_weather(turn, ctx):
    return ("Something warm and slow: beef stew, chili, chicken noodle soup, French onion soup, shepherd's pie or "
            "mac and cheese. Chili is the easiest: brown ground beef with onion and garlic, add chili powder, cumin, "
            "canned tomatoes and kidney beans, and simmer for 30 to 60 minutes. Serve it with cornbread or grated "
            "cheese.")


def _sheet_pan(turn, ctx):
    return ("Try chicken thighs with potatoes and broccoli: toss everything in olive oil, garlic, paprika and salt, "
            "and roast at 425 F (220 C) for 30 to 35 minutes, adding the broccoli for the last 15. Other easy ones "
            "are sausages with peppers and onions, salmon with asparagus (12 to 15 minutes at 400 F/200 C) and "
            "chicken fajitas with sliced peppers.")


def _one_pot(turn, ctx):
    return ("One-pot favorites are chili, beef stew, chicken and rice, jambalaya, lentil curry, risotto, chicken "
            "noodle soup and one-pot pasta, where the pasta cooks right in the sauce with just enough water. They "
            "save washing up, and most taste even better the next day.")


def _world(turn, ctx):
    return ("Start with cuisines that use ingredients you can find easily: Italian (carbonara, risotto), Mexican "
            "(tacos, enchiladas), Indian (chana masala, butter chicken), Thai (green curry, pad thai) and Japanese "
            "(teriyaki salmon, miso soup). Buy a few key pantry items for each, like curry paste, fish sauce, garam "
            "masala or miso, and cook one new dish a week.")


def _kids(turn, ctx):
    if turn.has_any(("by themselves", "on their own", "by himself", "by herself", "alone", "without help",
                     "without me")):
        return ("Without heat, kids can make sandwiches and wraps, yogurt parfaits, fruit kebabs, overnight oats, "
                "pasta salad with cooked pasta, and microwave quesadillas or mug cakes. From about age 10, most can "
                "manage scrambled eggs, pancakes or boxed mac and cheese on the stove with an adult nearby.")
    return ("Give them jobs that match their age: toddlers can wash vegetables, tear lettuce and stir; 4 to 6 year "
            "olds can measure, mix, mash and crack eggs; 7 to 10 year olds can peel, grate, cut soft foods and "
            "follow a simple recipe; preteens can use the stove and oven with supervision. Letting them choose and "
            "cook one meal a week builds real confidence.")


def _cook_at_home(turn, ctx):
    return ("Start small: aim for three home-cooked dinners a week, plan them on the weekend and shop once. Keep fast "
            "staples on hand, like pasta, eggs, rice, canned beans, frozen vegetables and a good jar of sauce, and "
            "learn two or three 20-minute meals, like a stir-fry, tacos or pasta with garlic and spinach, for the "
            "nights you'd normally order in. Cooking double gives you lunch too.")


def _organize(turn, ctx):
    return ("Pick one system and put everything in it. A recipe app like Paprika saves recipes from any website "
            "and scales them, while a binder with plastic sleeves and tabs by course (mains, sides, baking, "
            "desserts) suits printed and handwritten ones. Photograph family recipe cards so they're backed up "
            "too.")


def _coupons(turn, ctx):
    return ("Start with the store's app and weekly ad: most supermarkets have digital coupons you load onto your "
            "loyalty card, and the biggest savings come from stacking a manufacturer coupon with a store sale on the "
            "same item. Cashback apps like Ibotta and Fetch add a little more. Only clip coupons for things you'd buy "
            "anyway, since a deal on something new isn't a saving.")


_SEASONS = [
    (("spring",), "In spring, look for asparagus, peas, artichokes, radishes, spinach, new potatoes, rhubarb and "
                  "strawberries."),
    (("summer",), "In summer, look for tomatoes, corn, zucchini, cucumbers, peppers, green beans, berries, peaches, "
                  "cherries and watermelon."),
    (("fall", "autumn"), "In fall, look for apples, pears, grapes, pumpkins and winter squash, sweet potatoes, Brussels "
                         "sprouts, cauliflower and cranberries."),
    (("winter",), "In winter, look for citrus like oranges, grapefruit and clementines, plus cabbage, kale, leeks, "
                  "carrots, parsnips, beets and other root vegetables."),
]


def _in_season(turn, ctx):
    for keys, text in _SEASONS:
        if turn.has_any(keys):
            return text + (" In-season produce is usually cheaper and tastier because it's plentiful, so plan meals "
                           "around what's piled high and on sale, and freeze extras at their peak.")
    return ("Learn a rough calendar: spring brings asparagus, peas and strawberries; summer tomatoes, corn, zucchini, "
            "berries and peaches; fall apples, pears, squash and sweet potatoes; and winter citrus, cabbage, kale and "
            "root vegetables. In-season produce is cheaper because it's plentiful, so buy what's piled high and on "
            "sale, plan meals around it, and freeze extra berries or corn at their peak.")


def _herbs(turn, ctx):
    return ("Treat soft herbs like flowers: trim the stems and stand parsley, cilantro and dill in a jar of water in "
            "the fridge, loosely covered with a bag, but keep basil on the counter, since cold turns it black. Wrap "
            "hardy herbs like rosemary, thyme and sage in a damp paper towel in a container in the fridge. Most "
            "keep 1 to 2 weeks.")


ENTRIES = [
    {"id": "cooking.plan.freezer_meals",
     "any": ["freezer meal", "freezer meals", "freezer friendly", "meals to freeze", "dishes to freeze",
             "food to freeze", "foods to freeze", "meals that freeze", "dishes that freeze", "foods that freeze",
             "freeze for later", "freeze ahead", "make ahead and freeze", "meals i can freeze",
             "things i can freeze", "freezer cooking", "stock my freezer", "fill my freezer", "fill the freezer",
             "stock the freezer", "freezer stash", "freeze well", "freezes well", "freeze best",
             "in advance and freeze", "ahead and freeze", "freeze before"],
     # Stocking the freezer before or after a baby arrives is a freezer-meal ask, so only baby food words stay out.
     "not": [w for w in NOT_FOOD_FOR if w not in ("my baby", "a baby", "babies", "pregnant", "pregnancy")] + [
         "breast milk", "how long", "thaw", "defrost", "freezer burn", "ice cream", "ice cubes", "for my baby",
         "for the baby", "puree", "purees"],
     "weight": 0.1,
     "answers": [_freezer]},
    {"id": "cooking.plan.containers",
     "any": ["meal prep container", "meal prep containers", "food container", "food containers",
             "storage containers", "containers"],
     "also": [["meal prep", "meal prepping", "leftovers", "lunch", "lunches", "food", "meals", "prepped"]],
     "not": PETS + ["plant", "plants", "garden", "closet", "moving", "shipping", "recycle", "recycling", "toys",
                    "clothes", "bins", "garage", "fish tank"],
     "weight": 0.1,
     "answers": [_containers]},
    {"id": "cooking.plan.shopping_list",
     "any": ["shopping list", "grocery list", "shopping lists", "grocery lists"],
     "also": [["meal plan", "meal plans", "meal planning", "plan", "menu", "menus", "recipes", "week", "weekly"]],
     "not": PETS + ["app for", "what should be", "what to put", "what should i put", "staples", "essentials",
                    "first apartment", "basics", "christmas", "gift"],
     "weight": 0.1,
     "answers": [_shopping_list]},
    {"id": "cooking.plan.cheaper_at_home",
     "any": ["cheaper to cook", "cheaper to eat at home", "cook at home cheaper", "cooking at home cheaper",
             "cheaper than eating out", "cheaper than takeout", "cheaper than ordering", "cheaper than going out",
             "cheaper than restaurants", "cheaper than a restaurant", "eating out vs cooking", "cooking at home vs",
             "cook at home vs", "save by cooking at home", "save money by cooking", "save money cooking at home",
             "cost of cooking at home", "cooking at home save"],
     "not": PETS,
     "weight": 0.1,
     "answers": [_cheaper]},
    {"id": "cooking.plan.recipe_rut",
     "any": ["same meals", "same old meals", "same dishes", "same recipes", "same things every", "same food every",
             "same thing every", "cooking rut", "dinner rut", "meal rut", "recipe rut", "in a rut",
             "bored of cooking", "bored with cooking", "tired of cooking", "bored of my meals", "bored of the same",
             "tired of the same", "find new recipes", "find recipes", "recipe inspiration", "where to find recipes",
             "where can i find recipes", "find good recipes", "new recipe ideas", "mix up my meals",
             "shake up my meals", "change up my meals"],
     "also": [FOOD_WORDS + ["make", "eat", "eating"]],
     "not": PETS + NOT_SPECIFIC + ["workout", "routine", "job", "relationship", "outfit", "clothes"],
     "weight": 0.05,
     "answers": [_rut]},
    {"id": "cooking.plan.weekend_recipe",
     "any": ["new recipe to try", "recipe to try this weekend", "recipe to try", "something new to cook",
             "something new to make", "something new for dinner", "weekend cooking project", "cooking project",
             "cook this weekend", "make this weekend", "new dish to try", "dish to try", "recipe for the weekend",
             "weekend recipe", "new recipe this weekend", "challenging recipe", "ambitious recipe",
             "fun recipe to try", "fun recipe"],
     "not": PETS + NOT_SPECIFIC + ["party", "guests", "hosting", "date", "romantic", "anniversary", "birthday",
                                   "kids", "family"],
     "weight": 0.05,
     "answers": [_weekend]},
    {"id": "cooking.plan.cold_weather",
     "any": ["cold night", "cold nights", "cold winter", "winter night", "winter nights", "winter evening",
             "cold day", "cold days", "cold weather", "chilly", "rainy day", "rainy night", "snow day", "snowy",
             "winter", "autumn", "fall dinner", "fall dinners", "fall recipes", "fall dishes", "fall meals",
             "warm me up", "warm you up", "warming"],
     "also": [FOOD_WORDS],
     "not": NOT_FOOD_FOR + ["car", "tires", "garden", "plants", "lawn", "house", "home heating", "heating bill",
                            "clothes", "coat", "jacket", "skin", "sick", "flu", "have a cold", "got a cold", "with a cold",
                            "caught a cold",
                            "sore throat", "camping", "hike", "hiking", "travel", "trip", "vacation", "destination",
                            "olympics", "sports", "clean", "cleaning", "fruit", "vegetables in season",
                            "in season", "restaurant", "restaurants", "drink", "drinks", "hot chocolate", "tea",
                            "coffee"],
     "weight": 0.05,
     "answers": [_cold_weather]},
    {"id": "cooking.plan.sheet_pan",
     "any": ["sheet pan dinner", "sheet pan dinners", "sheet pan meal", "sheet pan meals", "sheet pan recipe",
             "sheet pan recipes", "sheet pan supper", "traybake", "traybakes", "tray bake", "tray bakes",
             "one tray dinner", "one tray meal", "sheet pan chicken"],
     "not": NOT_FOOD_FOR + ["cookies", "cake", "brownies", "clean", "cleaning", "buy", "warped", "warping",
                            "parchment"],
     "weight": 0.1,
     "answers": [_sheet_pan]},
    {"id": "cooking.plan.one_pot",
     "any": ["one pot", "one pan", "one skillet", "single pot", "one dish meal", "one dish meals"],
     "also": [["meal", "meals", "dinner", "dinners", "recipe", "recipes", "dish", "dishes", "supper", "cooking"]],
     "not": NOT_FOOD_FOR + ["buy", "best pan", "which pan", "what pan", "pot or", "pan or", "clean", "cleaning"],
     "weight": 0.1,
     "answers": [_one_pot]},
    {"id": "cooking.plan.world_cuisines",
     "any": ["food from other countries", "foods from other countries", "dishes from other countries",
             "recipes from other countries", "food from around the world", "dishes from around the world",
             "recipes from around the world", "cuisines from around the world", "international food",
             "international dishes", "international recipes", "international cuisine", "international cooking",
             "world cuisine", "world cuisines", "different cuisines", "new cuisines", "other cuisines",
             "new cuisine", "different cuisine", "foreign food", "foreign dishes", "global cuisine",
             "cook food from", "cooking food from other"],
     "also": [["cook", "cooking", "make", "making", "try", "trying", "recipes", "start", "learn", "explore",
               "home"]],
     "not": PETS + ["restaurant", "restaurants", "near me", "travel", "trip", "visit", "visiting", "order",
                    "delivery", "eat out", "eating out"],
     "weight": 0.1,
     "answers": [_world]},
    {"id": "cooking.plan.kids_cooking",
     "any": ["kids involved", "children involved", "kids to help", "kids help", "cook with my kids",
             "cooking with my kids", "cooking with kids", "cook with kids", "cooking with children",
             "cook with my children", "cooking with my children", "kids in the kitchen", "children in the kitchen",
             "teach my kids to cook", "teach my child to cook", "teach kids to cook", "teach children to cook",
             "teach my son to cook", "teach my daughter to cook", "teaching my kids to cook", "kids cook",
             "kids can cook", "children can cook", "kids can make", "kid can make", "child can make",
             "kids to cook", "children to cook", "son to cook", "daughter to cook", "kids cooking",
             "kids enjoy cooking", "help me cook", "help in the kitchen"],
     "also": [["cook", "cooking", "kitchen", "meal", "meals", "recipe", "dinner", "food", "bake", "baking",
               "make"]],
     "not": PETS + ["recipes", "recipe", "ideas", "snack", "snacks", "lunch", "lunches",
                    "birthday", "party", "picky"],
     "weight": 0.1,
     "answers": [_kids]},
    {"id": "cooking.plan.cook_at_home",
     "any": ["cook more at home", "cooking more at home", "cook at home more", "cooking at home more",
             "instead of ordering", "instead of takeout", "instead of take out", "instead of eating out",
             "stop ordering", "stop eating out", "less takeout", "order less", "ordering takeout",
             "ordering take out", "eat out less", "eating out less", "rely on takeout", "too much takeout",
             "cook at home instead", "cooking at home instead", "start cooking at home"],
     "also": [["cook", "cooking", "meals", "meal", "dinner", "dinners", "home"]],
     "not": PETS + ["cheaper", "cost", "save money", "how much", "healthy", "healthier", "healthily", "nutritious"],
     "weight": 0.05,
     "answers": [_cook_at_home]},
    {"id": "cooking.plan.organize_recipes",
     "any": ["organize", "organise", "organizing", "organising", "organized", "keep track", "store my", "save my",
             "save recipes", "recipe organizer", "recipe organization", "recipe binder", "recipe box"],
     "also": [["recipe", "recipes"]],
     "not": PETS + ["recipe swap", "meal plan", "meal planning", "pantry", "fridge", "kitchen", "spices"] + ["family cookbook", "make a cookbook", "make a recipe book", "print", "publish", "gift"],
     "weight": 0.05,
     "answers": [_organize]},
    # Grocery budgeting beyond the meal plan: coupons and buying produce in season.
    {"id": "cooking.plan.coupons",
     "any": ["coupon", "coupons", "couponing", "digital coupons", "cashback app", "cashback apps", "cash back apps",
             "rebate app", "rebate apps"],
     "also": [["grocery", "groceries", "grocery shopping", "supermarket", "food", "save", "saving", "tips", "how",
               "use", "using", "store", "strategy", "worth it", "start"]],
     "not": PETS + ["today", "right now", "this week", "code", "codes", "promo", "amazon", "clothes", "online shopping",
                    "restaurant", "pizza", "uber", "doordash", "gas", "electronics", "travel"],
     "weight": 0.1,
     "answers": [_coupons]},
    {"id": "cooking.plan.in_season",
     "any": ["in season", "seasonal produce", "seasonal fruit", "seasonal fruits", "seasonal vegetables",
             "shopping in season", "buy in season", "buying in season", "eat seasonally", "eating seasonally",
             "seasonal eating", "shop seasonally", "shopping seasonally", "seasonal food", "seasonal foods"],
     "also": [["produce", "fruit", "fruits", "vegetables", "veggies", "veg", "food", "foods", "grocery", "groceries",
               "shopping", "shop", "market", "farmers", "eat", "eating", "cook", "cooking", "buy", "buying", "save",
               "cheaper", "strategy", "money"]],
     "not": PETS + ["fashion", "clothes", "outfit", "colors", "football", "basketball", "baseball", "hockey", "soccer",
                    "hunting", "deer", "flu", "allergy", "allergies", "tv", "show", "anime", "travel", "visit",
                    "vacation", "trip", "flights", "wedding", "garden", "gardening", "grow", "growing", "plant",
                    "planting", "trend", "trends", "trendy"],
     "weight": 0.1,
     "answers": [_in_season]},
    {"id": "cooking.plan.store_herbs",
     "any": ["fresh herbs", "herbs fresh", "basil", "cilantro", "parsley", "coriander", "dill", "mint"],
     "also": [["store", "storing", "keep", "keeping", "last longer", "stay fresh", "fresh longer", "go bad",
               "wilting", "wilt", "fridge", "refrigerator", "preserve"]],
     "not": PETS + ["grow", "growing", "plant", "planting", "garden", "seeds", "dried", "dry them", "drying", "freeze",
                    "freezing", "pesto", "mint condition", "breath", "toothpaste", "gum", "tea"],
     # The herb word plus a storage word is narrow, and a generic "how does a fridge keep things cold" entry
     # otherwise wins on the word fridge.
     "weight": 0.2,
     "answers": [_herbs]},
]
