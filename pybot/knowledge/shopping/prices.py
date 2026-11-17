"""Comparing prices for a thing the user is about to buy: the tools that show one model's price across
stores and over time, plus what to check so the comparison is fair (the exact model number for TVs and
laptops, unlocked vs carrier phones), ending with a question about the model.

The device modules answer what to choose; this entry answers the price-comparison ask, so it carries
a weight over them. Live prices and "is X on sale now" are live asks (pybot/live/shopping.py).
"""

_FAIR = [
    (["laptop", "laptops", "computer", "computers", "macbook", "chromebook"],
     " Compare the exact model number, since the same name can hide different chips, RAM and storage."),
    (["tv", "tvs", "television", "televisions"],
     " Match the full model number, including the year code, since big stores sell slightly different versions."),
    (["phone", "phones", "iphone", "smartphone", "galaxy", "pixel"],
     " Check whether each price is for an unlocked phone or tied to a carrier plan, which changes the real cost."),
]


def _compare(turn, ctx):
    text = ("Google Shopping shows one product's price across many stores, CamelCamelCamel and Keepa track Amazon's "
            "price history, and browser extensions like Honey or Capital One Shopping flag cheaper sellers and "
            "coupons at checkout.")
    for words, tip in _FAIR:
        if turn.has_any(words):
            return text + tip
    return text + " Price-match policies at stores like Best Buy and Target can save you a second trip."


ENTRIES = [
    {"id": "shopping.buy.compare_prices",
     "any": ["compare prices", "comparing prices", "compare the prices", "price comparison", "price comparisons",
             "compare deals", "comparing deals", "find the best price", "find the lowest price", "find the cheapest",
             "get the best price", "get the lowest price", "price check", "price tracker", "price trackers",
             "track the price", "track prices"],
     "not": ["near me", "right now", "today", "currently", "flight", "flights", "hotel", "hotels", "airfare",
             "insurance", "car insurance", "gas prices", "grocery", "groceries", "stock", "stocks", "crypto",
             "what is a price tracker", "sell", "selling", "price my", "car", "cars", "vehicle", "truck", "house",
             "home", "apartment", "rent"],
     # The comparison is the ask even when a device is named: the device modules answer the device itself.
     "weight": 0.2,
     "answers": [_compare],
     "ask": "Which model are you looking at?"},
]
