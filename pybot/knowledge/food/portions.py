"""Portion sizes: the hand guide and plate method, pasta and rice per person, meat per person, servings
of fruit and vegetables a day, and how much protein a day.
"""

from ._shared import NOT_FOOD_FOR

# The specific portion entries below answer these; the hand guide yields to them.
_SPECIFIC = ["pasta", "spaghetti", "noodles", "rice", "quinoa", "meat", "chicken", "steak", "beef", "pork", "fish",
             "salmon", "turkey", "protein", "fruit", "fruits", "vegetables", "veggies", "veg", "cake", "pizza", "per person",
             "guests", "people"]

_CONTROL = ("control", "controlling", "smaller", "too much", "too big", "overeat", "overeating", "cut down",
            "cut back", "eat less", "seconds")


def _hand_guide(turn, ctx):
    if turn.has_any(_CONTROL):
        return ("Switch to a smaller plate, around 23 cm (9 in) across, and build it as vegetables or salad on one "
                "side, protein such as fish, chicken or beans on one quarter and grains or potatoes on the last "
                "quarter. Dish up in the kitchen rather than at the table, eat slowly without screens, and give it 10 "
                "to 15 minutes before going back for more, since feeling full takes a while.")
    return ("Your hand makes an easy guide: a palm-sized portion of protein like meat, fish or tofu, a fist of "
            "vegetables, a cupped handful of carbs like rice, pasta or potatoes, and a thumb of fats such as oil, "
            "butter or nut butter. Most women do well with about one of each per meal and most men with two.")


ENTRIES = [
    {"id": "food.portions.hand_guide",
     "any": ["portion size", "portion sizes", "portion control", "control my portions", "control portions",
             "controlling portions", "controlling my portions", "smaller portions", "right portion",
             "right portions", "right amount of food", "serving size", "serving sizes", "how much should i eat",
             "how much food should i eat", "how big should my portions", "how big should a portion",
             "how big should portions", "eyeball portions", "without a scale", "without measuring",
             "measure portions", "measuring portions", "hand portions", "hand method", "hand guide", "portions",
             "portion"],
     "not": NOT_FOOD_FOR + _SPECIFIC + ["medicine", "dose", "dosage", "salary", "paycheck", "payment", "share",
                                        "inheritance", "income", "budget", "rent", "savings", "money", "percent",
                                        "percentage"],
     "answers": [_hand_guide]},

    {"id": "food.portions.pasta_rice",
     "any": ["portion of pasta", "portion of rice", "serving of pasta", "serving of rice", "how much pasta",
             "how much rice", "pasta per person", "rice per person", "portion of spaghetti", "how much spaghetti",
             "pasta portion", "pasta portions", "rice portion", "rice portions", "serving size of pasta",
             "serving size of rice", "how much dry pasta", "how much uncooked rice", "how much quinoa",
             "per person", "each person", "for one person", "a portion", "a serving", "per serving"],
     # The amount asked is of the grain itself, so "how much water for rice" stays a cooking ask.
     "also": [["pasta", "spaghetti", "penne", "noodles", "rice", "quinoa", "couscous"]],
     "not": NOT_FOOD_FOR + ["water", "salt", "oil", "sauce", "boil", "boiling", "cook it", "cooking time",
                            "how long", "minutes", "calories", "carbs", "protein", "cost", "price", "freeze",
                            "freezing", "reheat", "reheating", "store", "storing", "fridge", "leftover",
                            "leftovers"],
     "answers": ["Plan on about 2 to 3 oz (55 to 75 g) of dry pasta per person for a main, which cooks up to roughly "
                 "1 to 1 1/2 cups, or about half that as a side. For rice, 1/4 to 1/3 cup (50 to 75 g) uncooked per "
                 "person makes about 3/4 to 1 cup cooked. A cooked portion is about the size of your fist."]},

    {"id": "food.portions.meat",
     "any": ["serving of meat", "portion of meat", "serving of chicken", "portion of chicken", "how much meat",
             "how much chicken", "meat per person", "chicken per person", "how much steak", "serving of fish",
             "portion of fish", "how much fish", "how much salmon", "fish per person", "steak per person",
             "how much beef", "how much ground beef", "how much turkey", "turkey per person", "meat portion",
             "meat portions", "serving of protein", "portion of protein"],
     "not": NOT_FOOD_FOR + ["how long", "minutes", "temperature", "degrees", "oven", "grill", "fridge", "freezer",
                            "freeze", "cost", "price", "a week", "per week", "red meat", "processed", "thanksgiving",
                            "whole turkey", "christmas"],
     "answers": ["A standard serving of cooked meat, chicken or fish is about 3 to 4 oz (85 to 115 g), roughly the "
                 "size and thickness of your palm. When you buy raw meat for a meal, plan on 6 to 8 oz (170 to 225 "
                 "g) per person for boneless cuts and more for bone-in ones like ribs, wings or chops, since it "
                 "shrinks as it cooks."]},

    {"id": "food.portions.fruit_veg",
     "any": ["servings of fruit", "servings of vegetables", "servings of veg", "servings of veggies",
             "portions of fruit", "portions of vegetables", "portions of veg", "5 a day", "five a day",
             "fruit and veg a day", "how much fruit", "how many fruits", "how many vegetables", "how much veg",
             "how much vegetables", "how many veggies", "fruits and vegetables a day", "fruit a day",
             "vegetables a day", "fruit per day", "vegetables per day", "cups of vegetables", "cups of fruit",
             "fruits and vegetables should i eat", "fruit and vegetables should i eat", "fruit and vegetables a day",
             "fruits and veggies a day", "fruit and veggies a day", "servings of fruits"],
     "not": NOT_FOOD_FOR + ["garden", "grow", "plant", "cost", "price", "smoothie", "juice"],
     "answers": ["Aim for at least five portions of fruit and vegetables a day, about 400 g in total, and more is "
                 "better: US guidelines suggest about 2 cups of fruit and 2 1/2 to 3 cups of vegetables for most "
                 "adults. One portion is roughly a medium apple or banana, a handful of berries, a side salad or "
                 "three heaped tablespoons of cooked vegetables."]},

    {"id": "food.portions.protein_needs",
     "any": ["how much protein", "protein a day", "protein per day", "grams of protein", "protein do i need",
             "protein should i eat", "protein should i be eating", "daily protein", "protein intake",
             "enough protein", "protein each day", "protein requirement", "protein requirements"],
     "not": NOT_FOOD_FOR + ["vegetarian", "vegetarians", "vegan", "vegans", "plant based", "in an egg",
                            "in eggs", "in chicken", "in a chicken", "in tofu", "in beans", "in peanut butter",
                            "in a steak", "in salmon", "in fish", "in milk", "in yogurt", "in greek yogurt"],
     "answers": ["Most adults need about 0.8 g of protein per kilogram of body weight a day (0.36 g per pound), so "
                 "about 55 g for a 70 kg (155 lb) person. If you're very active or building muscle, aim higher, around "
                 "1.2 to 1.6 g per kg. Spreading it over your meals with eggs, yogurt, chicken, fish, beans, tofu or "
                 "lentils makes it easy."]},
]
