"""Reading food labels: the nutrition facts panel, % Daily Value, added sugar (how much a day, its other
names, how to cut back) and sodium (how much is too much, how to eat less). Sugar and salt in baking
and cooking are in pybot/knowledge/cooking/healthy.py, so those asks are left to it.
"""

from ._shared import NOT_FOOD_FOR

# The ask is about an amount: how much a day, a limit, too much.
_AMOUNT = ("how much", "too much", "a day", "per day", "each day", "daily", "limit", "intake", "recommended",
           "maximum", "max", "allowed", "safe amount")
_CUT = ("reduce", "cut", "cutting", "less", "quit", "give up", "stop", "lower", "avoid", "fewer")

_COOKING = ["recipe", "recipes", "cake", "cakes", "cookie", "cookies", "bake", "baking", "baked", "muffin", "muffins",
            "batch", "frosting", "icing", "jam", "dough", "bread", "pasta water", "brine", "brining", "marinade",
            "sauce recipe", "season", "seasoning", "cook", "cooking", "dish", "dishes"]


def _sugar(turn, ctx):
    if turn.has_any(_AMOUNT):
        return ("Health guidelines suggest keeping added sugar under 10% of your calories, about 50 g (12 teaspoons) "
                "on a 2,000-calorie diet, and the American Heart Association recommends at most 25 g (6 teaspoons) a "
                "day for women and 36 g (9 teaspoons) for men. Sugar in whole fruit and plain milk doesn't count; one "
                "can of soda already has about 39 g.")
    if turn.has_any(_CUT):
        return ("Start with drinks, since soda, juice and sweetened coffee are the biggest source of added sugar: "
                "switch to water, sparkling water or unsweetened tea. Then check labels for 'added sugars' (4 g is "
                "about a teaspoon), buy plain yogurt and oatmeal and sweeten them with fruit, and cut back gradually; "
                "your taste buds adjust within a few weeks.")
    return ("Check the 'added sugars' line on the label (4 g is about a teaspoon), then the ingredients: sugar hides "
            "under names like corn syrup, dextrose, maltose, sucrose, cane juice, honey, agave, malt syrup and fruit "
            "juice concentrate. It turns up in bread, pasta sauce, yogurt, granola, cereal and 'low-fat' foods, so "
            "compare brands.")


def _sodium(turn, ctx):
    if turn.has_any(_AMOUNT):
        return ("Most guidelines say under 2,300 mg of sodium a day, about one teaspoon of salt, and ideally closer to "
                "1,500 mg if you have high blood pressure. Most of it comes from packaged and restaurant food rather "
                "than the salt shaker, so on labels treat 5% Daily Value or less per serving as low and 20% or more "
                "as high.")
    return ("Most salt comes from packaged and restaurant food, not the shaker, so cooking at home is the biggest "
            "step. Pick low-sodium soups, broth, canned beans and sauces, rinse canned foods, go easy on bread, "
            "cheese, deli meats and soy sauce, and season with herbs, garlic, citrus and pepper instead; your taste "
            "adjusts in a few weeks.")


ENTRIES = [
    {"id": "food.labels.read",
     "any": ["nutrition label", "nutrition labels", "nutrition facts", "nutrition facts label", "food label",
             "food labels", "nutritional label", "nutritional labels", "nutrition panel", "nutrition information",
             "nutritional information", "read labels", "reading labels", "read the label", "read the labels",
             "read a label", "reading the label", "reading food labels", "labels on food", "food packaging",
             "ingredient list", "ingredients list", "list of ingredients", "back of the package", "back of the box",
             "nutrition info"],
     "not": NOT_FOOD_FOR + ["care label", "care labels", "clothes", "clothing", "laundry", "washing", "shirt",
                            "sweater", "fabric", "wine label", "wine labels", "label maker", "labeling", "labelling",
                            "jars", "organize", "organizing", "medicine", "medication", "makeup", "skincare",
                            "shampoo", "cosmetics", "sugar", "sugars", "sodium", "salt", "daily value"],
     "answers": ["Start with the serving size, since every number below is per serving, and check how many servings "
                 "the package holds. Then use the % Daily Value: 5% or less is low and 20% or more is high, so look "
                 "for low saturated fat, sodium and added sugars and plenty of fiber and protein. Ingredients are "
                 "listed by weight, so the first three tell you most of what you're eating."]},

    {"id": "food.labels.daily_value",
     "any": ["daily value", "daily values", "percent daily value", "percent daily values", "daily value percentage",
             "percentage daily value", "daily recommended value", "percent dv"],
     "not": NOT_FOOD_FOR,
     "answers": ["The % Daily Value shows how much of a day's recommended amount of a nutrient one serving gives you, "
                 "based on a 2,000-calorie diet. As a rule of thumb, 5% or less is low and 20% or more is high: aim "
                 "high for fiber, vitamin D, calcium, iron and potassium, and low for saturated fat, sodium and "
                 "added sugars."]},

    {"id": "food.labels.sugar",
     "any": ["hidden sugar", "hidden sugars", "added sugar", "added sugars", "names for sugar",
             "other names for sugar", "sugar names", "spot sugar", "grams of sugar", "sugar content", "how much sugar",
             "too much sugar", "sugar a day", "sugar per day", "daily sugar", "sugar intake", "sugar limit",
             "reduce sugar", "reduce my sugar", "cut sugar", "cut down on sugar", "cut back on sugar",
             "cutting down on sugar", "cutting back on sugar", "less sugar", "eat less sugar", "eating less sugar",
             "quit sugar", "give up sugar", "stop eating sugar", "cut out sugar", "lower my sugar",
             "sugar consumption", "sugar cravings"],
     # "How much sugar is in a banana?" is a nutrient amount (pybot/modules/food_verdicts.py).
     "not": NOT_FOOD_FOR + _COOKING + ["blood sugar", "diabetes", "diabetic", "glucose", "sugar glider",
                                       "sugar gliders", "sugar daddy", "tea", "coffee", "is in", "are in",
                                       "sugar in"],
     "answers": [_sugar]},

    {"id": "food.labels.sodium",
     "any": ["sodium", "how much salt", "too much salt", "salt a day", "salt per day", "daily salt", "salt intake",
             "eat less salt", "eating less salt", "less salt", "cut down on salt", "cut back on salt", "reduce salt",
             "reduce my salt", "low sodium", "lower sodium", "salty foods", "high in salt", "high in sodium",
             "salt consumption"],
     "not": NOT_FOOD_FOR + _COOKING + ["sodium bicarbonate", "baking soda", "chloride", "element", "atom", "atoms",
                                       "metal", "periodic table", "water softener", "pool", "salt water",
                                       "saltwater", "road salt", "salt lamp", "salt lamps", "fries", "popcorn"],
     "answers": [_sodium]},
]
