"""Breakfast asks with a need the general breakfast lists miss: one to eat on the go, one that keeps you
full until lunch, a way out of the same breakfast every day, a savory one instead of sweet, and a
low-carb one. Each entry needs a breakfast word plus the need, so plain "what's good for breakfast?"
asks keep food.meals.breakfast and the examples lists; a breakfast without eggs stays with
food.breakfast.no_eggs (food/meal_asks.py).
"""

from ._shared import NOT_FOOD_FOR

_BREAKFAST = ["breakfast", "breakfasts", "morning meal"]
_NOT = NOT_FOOD_FOR + ["dog", "dogs", "cat", "cats", "hotel", "hotels", "bed and breakfast", "restaurant",
                       "restaurants", "egg free", "without egg*", "no egg*", "allergic to egg*", "do not like egg*",
                       "do not eat egg*", "vegan"]

ENTRIES = [
    {"id": "food.breakfast.on_the_go",
     "any": _BREAKFAST,
     "also": [["on the go", "on the run", "in the car", "while driving", "while i drive", "grab and go", "grab-and-go",
               "commute", "commuting", "commuter", "on the way to work", "on my way to work", "take to work", "bring to work", "eat at work",
               "at the office", "eat on the way",
               "on the bus", "on the train", "take with me", "bring with me", "eat at my desk", "at my desk",
               "portable", "while walking", "one hand", "one handed", "in the morning rush", "out the door"]],
     "not": _NOT + ["sit down", "brunch"],
     "answers": ["Make-ahead picks travel best: overnight oats or chia pudding in a jar, a breakfast burrito wrapped "
                 "in foil, or egg muffins baked on Sunday and grabbed cold. With no prep at all, take a banana and "
                 "a peanut butter sandwich, or Greek yogurt, a hard-boiled egg and an apple."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.keeps_full",
     "any": _BREAKFAST,
     "also": [["keep me full", "keeps me full", "keep me fuller", "keeps me fuller", "keep you full",
               "keeps you full", "stay full", "staying full", "full until lunch", "full till lunch", "full longer",
               "fuller longer", "fuller for longer", "full for longer", "keep me going", "keeps me going",
               "hold me over", "holds me over", "hold me until", "tide me over", "hungry by", "hungry again",
               "hungry an hour", "starving by", "starving before", "more filling", "most filling", "filling",
               "satisfying", "stick with me", "sticks with me"]],
     "not": _NOT,
     "answers": ["Pair protein with fiber, since both digest slowly: Greek yogurt with berries and a handful of "
                 "nuts, two eggs on whole-grain toast with avocado, or oatmeal cooked in milk with a spoon of peanut "
                 "butter and chia seeds. About 20 to 30 g of protein holds most people until lunch, while a pastry "
                 "or sugary cereal leaves you hungry in an hour or two."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.bored",
     "any": _BREAKFAST,
     "also": [["tired of", "bored of", "bored with", "sick of", "same breakfast", "same thing every",
               "same old", "in a rut", "breakfast rut", "switch up", "switch it up", "mix up", "mix it up",
               "change up", "change it up", "shake up", "something different", "something new", "new breakfast",
               "different breakfast", "new breakfast ideas", "break out of", "get out of", "monotonous", "boring"]],
     "not": _NOT + ["egg", "eggs", "toast", "bread", "peanut butter", "cereal", "oatmeal", "oats", "kids", "kid",
                    "picky"],
     "answers": ["Rotate a few new formats instead of new toppings: shakshuka (eggs poached in spiced tomato sauce), "
                 "a breakfast quesadilla with eggs, black beans and cheese, savory oatmeal with a fried egg and soy "
                 "sauce, or a smoothie bowl topped with granola. A pan of baked oatmeal or a batch of egg muffins on "
                 "Sunday gives you something different on weekdays too."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.savory",
     "any": _BREAKFAST,
     "also": [["savory", "savoury", "not sweet", "nothing sweet", "instead of sweet", "less sweet",
               "not so sweet", "salty", "something savory", "something savoury", "not sugary", "less sugary"]],
     "not": _NOT,
     "answers": ["Try a breakfast burrito with scrambled eggs, black beans and salsa, avocado toast with a fried egg "
                 "and chili flakes, shakshuka with crusty bread, or savory oatmeal topped with cheese, scallions and "
                 "an egg. Without eggs, hummus toast with tomato and cucumber or leftover rice fried with "
                 "vegetables works just as well."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.low_carb",
     "any": _BREAKFAST,
     "also": [["low carb", "low carbs", "lower carb", "keto", "no carbs", "no carb", "without carbs",
               "fewer carbs", "less carbs", "cut carbs", "cutting carbs", "cutting back on carbs", "carb free"]],
     "not": _NOT,
     "answers": ["Build it around eggs, dairy and nuts: an omelet with spinach, mushrooms and cheese, egg muffins "
                 "baked ahead for the week, Greek yogurt with walnuts and a few berries, or chia pudding made with "
                 "unsweetened almond milk. Smoked salmon with cream cheese on cucumber slices is a good no-cook "
                 "one. Toast, cereal and juice carry most of a usual breakfast's carbs, so those are what to skip."],
     "ask": "",
     "weight": 0.2},
]
