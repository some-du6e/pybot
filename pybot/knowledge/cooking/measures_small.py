"""Tiny recipe measures: a pinch, a dash and a smidgen ("What's the difference between a pinch and a
dash?" got the metric-system topic). Needs a how-much or meaning word, so "add a pinch of salt to my
coffee?" stays with its own entries."""

ENTRIES = [
    {"id": "cooking.measure.pinch_dash",
     "any": ["pinch and a dash", "dash and a pinch", "pinch or a dash", "dash or a pinch", "pinch and dash",
             "dash and pinch", "pinch vs dash", "dash vs pinch", "pinch vs a dash", "pinch versus a dash",
             "pinch versus dash", "pinch of", "dash of", "smidgen", "a pinch", "a dash"],
     "also": [["how much", "what is", "what does", "mean", "means", "meaning", "difference", "measure*", "teaspoon*",
               "tsp", "equal*", "amount", "vs", "versus", "how big", "how many", "exactly", "in grams"]],
     "not": ["run", "running", "sprint", "race", "track", "punctuation", "hyphen", "dashboard", "dashcam", "doordash",
             "skin", "nerve", "pinched", "in a pinch", "crab", "lobster", "mouse", "button"],
     "answers": ["A dash is about 1/8 teaspoon and a pinch is about half that, 1/16 teaspoon, roughly what you can hold "
                 "between your thumb and forefinger; a smidgen is half a pinch, 1/32 teaspoon. For liquids like hot "
                 "sauce or bitters, a dash is one quick shake of the bottle."]},
]
