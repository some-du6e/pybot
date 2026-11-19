"""Daily calcium (task #977), asked on its own ("How much calcium do I need per day?") or after a diet
chat ("I can't have dairy and want more calcium." -> "How much do I need a day?")."""

ENTRIES = [
    {"id": "health.calcium.daily_amount",
     "any": ["calcium"],
     "also": [["how much", "how many mg", "how many milligrams", "daily", "a day", "per day", "each day",
               "recommended", "intake", "enough", "rda"]],
     "not": ["dog", "dogs", "cat", "cats", "puppy", "kitten", "chicken", "chickens", "plant", "plants", "tomato*",
             "deposit*", "buildup", "build up", "scale", "kettle"],
     "weight": 0.15,
     "ask": "",
     "answers": ["The usual target is 1,000 mg of calcium a day for adults, going up to 1,200 mg for women past 50 and "
                 "men past 70. A glass of milk, lactose-free milk or fortified soy milk, or a pot of yogurt, gives "
                 "roughly 300 mg, so three servings plus leafy greens like kale or bok choy gets you there."]},
]
