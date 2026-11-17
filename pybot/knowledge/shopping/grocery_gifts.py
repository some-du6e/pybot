"""A gift picked up at the grocery store or drugstore on the way: a farewell, a host, a forgotten
birthday. What to grab so it doesn't look last-minute.

Last-minute gifts in general are in gifts.py; farewell gift ideas with more time are
shopping.gift.farewell.
"""

STORE = ["grocery store", "grocery stores", "supermarket", "the grocery", "grocery", "target", "walmart", "costco",
         "trader joe's", "trader joes", "whole foods", "cvs", "walgreens", "drugstore", "pharmacy", "gas station",
         "corner store", "convenience store"]

ENTRIES = [
    {"id": "shopping.gift.from_grocery_store",
     "any": STORE,
     "also": [["gift", "gifts", "present", "presents", "farewell", "going away", "goodbye party", "leaving party",
               "leaving do", "send off", "send-off", "host gift", "hostess gift", "housewarming", "thank you gift",
               "birthday", "anniversary", "bring to a party", "bring to the party", "doesn't look last minute",
               "does not look last minute", "not look last minute", "look thoughtful"]],
     "not": ["groceries for", "meal", "meals", "dinner", "lunch", "snack for me", "recipe*", "budget", "save money",
             "coupons", "gift card balance", "job at", "work at", "working at"],
     # Naming the store must beat the general last-minute and host gift rows (gifts.py).
     "weight": 0.15,
     "answers": ["Grab a potted plant or a bouquet (rewrap it in plain paper and string), a bar of good chocolate or a "
                 "box of nice cookies, and a card you can write a few real lines in; that's what makes it feel "
                 "thought out. A bottle of wine, good coffee or a small candle works too, and a gift bag from the "
                 "card aisle hides any store packaging."],
     "ask": ""},
]
