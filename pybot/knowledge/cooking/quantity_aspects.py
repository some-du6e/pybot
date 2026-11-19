"""How much, how long and how often for overnight oats and a sourdough starter (task #942), asked on
its own ("What's the milk to oats ratio for overnight oats?") or after a first answer about making
them ("How much milk per serving?", "How many days until it's ready?", "How often do I feed it?"),
which the contextual layer reads with the earlier message in front."""

from ._shared import NOT_FOOD_FOR

STARTER = ["sourdough starter", "sourdough starters", "starter", "levain", "sourdough culture", "wild yeast"]
NOT_STARTER = ["car", "engine", "battery", "motor", "fire starter", "fire", "charcoal", "grill", "pokemon", "pokémon",
               "starter pack", "starter kit for", "conversation starter*", "starter home", "self starter", "appetizer*",
               "starters for", "lawn", "seed starter", "plant*"]

OATS = ["overnight oats", "overnight oat", "soaked oats", "fridge oats", "refrigerator oats", "overnight oatmeal",
        "overnight porridge", "bircher", "bircher muesli"]

ENTRIES = [
    {"id": "cooking.oats.overnight_ratio",
     "any": OATS,
     "also": [["how much milk", "how much liquid", "how much yogurt", "how much yoghurt", "how much water",
               "how much almond milk", "how much oat milk", "how much oats", "how many oats", "milk per", "liquid per",
               "oats per", "per serving", "per jar", "per portion", "ratio", "proportion*", "how much do i use",
               "how much should i use", "how much do i need", "how much of each", "measurements", "how much do i put",
               "how much should i put", "how much goes in"]],
     "not": NOT_FOOD_FOR + ["calorie*", "protein", "sugar", "cost", "price", "cheap", "expensive"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Use equal parts: about 1/2 cup (45 g) of rolled oats to 1/2 cup (120 ml) of milk for each serving, "
                 "plus 1/4 cup of yogurt for creaminess if you like. Add a tablespoon of chia seeds with an extra "
                 "splash of milk, since chia soaks it up, then stir, seal the jar and chill it overnight."]},

    {"id": "cooking.oats.overnight_soak_time",
     "any": OATS,
     "also": [["how long", "how many hours", "how much time", "how soon", "how early", "minimum time", "at least",
               "how far ahead", "the night before", "how many days", "keep for", "last", "lasts", "stay good",
               "keep in the fridge", "keep in fridge"]],
     "not": NOT_FOOD_FOR + ["calorie*", "protein", "sugar", "cost", "price"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Overnight oats need at least 4 to 6 hours in the fridge, and 8 to 12 gives the softest, creamiest "
                 "texture; steel-cut oats need the full 12. Once made, they keep 3 to 4 days in sealed jars, so you "
                 "can prep several breakfasts at once."]},

    {"id": "cooking.bake.starter_ready_time",
     "any": STARTER,
     "also": [["how long", "how many days", "how many weeks", "how much time", "how soon", "how quickly", "when will it",
               "when is it", "when can i", "when will i", "until it is ready", "till it is ready", "before it is ready",
               "ready to use", "ready to bake", "ready for baking", "ready for bread", "is it ready", "be ready"]],
     "not": NOT_STARTER + ["fridge", "refrigerator", "vacation", "away"],
     "weight": 0.15,
     "ask": "",
     "answers": ["A new sourdough starter usually takes 5 to 10 days of daily feeding to be ready, and up to two weeks "
                 "in a cool kitchen. It's ready when it reliably doubles within 4 to 8 hours of a feeding, smells "
                 "pleasantly tangy and is full of bubbles; don't worry if it goes quiet around day 3 or 4."]},

    {"id": "cooking.bake.starter_feeding_schedule",
     "any": STARTER,
     "also": [["how often", "how frequently", "how many times", "every day", "daily", "twice a day", "once a day",
               "feeding schedule", "when do i feed", "when should i feed", "when to feed"],
              ["feed", "feeding", "feeds", "fed", "refresh", "refreshing", "discard"]],
     "not": NOT_STARTER,
     "weight": 0.15,
     "ask": "",
     "answers": ["Feed a starter kept at room temperature once a day, or every 12 hours once it's active and rising "
                 "fast: discard all but about 50 g, then stir in equal weights of flour and water. One kept in the "
                 "fridge only needs a feeding once a week; give it a feeding or two at room temperature before "
                 "you bake."]},
]
