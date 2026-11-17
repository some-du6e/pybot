"""Food: keeping portions in check when eating at restaurants or ordering takeout.

Portion sizes at home belong to food.portions.* (hand guide, plate method).
"""

PETS = ["dog", "dogs", "puppy", "cat", "cats", "kitten", "pet", "pets"]

ENTRIES = [
    {"id": "food.portions.eating_out",
     "any": ["restaurant", "restaurants", "eating out", "eat out", "dining out", "dine out", "takeout", "take out",
             "buffet", "buffets", "fast food"],
     "also": [["portion*", "overeat*", "eat too much", "eating too much", "eat way too much", "way too much",
               "huge servings", "huge portions", "serving size*", "stuff myself", "stuffed", "too full", "eat less",
               "smaller portions", "control myself", "pig out"]],
     "not": PETS + ["kids menu", "tip", "tipping", "reservation*", "open a restaurant", "restaurant business",
                    "server", "waiter", "waitress", "cost", "price", "budget", "food truck"],
     "weight": 0.1,
     "answers": ["Box up half your plate as soon as it arrives, or order a lunch-size portion, since restaurant servings "
                 "are often two or three normal ones. Starting with a broth soup or side salad, skipping the bread "
                 "basket and sharing a main or dessert help too, and eating slowly gives your stomach time to tell "
                 "you it's full."],
     "ask": ""},
]
