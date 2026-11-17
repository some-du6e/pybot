"""Shopping comparisons that need an occasion or a kind of shopping: Black Friday or groceries, online or
in a store. See docs/compare.md."""

PAIRS = [
    {"id": "shopping.black_friday_online_in_store",
     "sides": [["online", "online shopping", "shopping online", "buying online", "the internet", "websites", "apps"],
               ["in store", "in person", "store", "stores", "brick and mortar", "physical store", "in stores",
                "shopping in person"]],
     "also": [["black friday", "cyber monday", "doorbuster", "doorbusters", "thanksgiving sales", "holiday sales"]],
     "answer": "Online is usually the better bet now: most stores post the same Black Friday prices on their "
               "websites, often days early, and you can compare prices and skip the lines. Stores mainly win "
               "for a few doorbusters in limited quantities and for big items you want to see first, while "
               "some deals are online-only, so check each store's ad before you go."},
    {"id": "shopping.groceries_online_in_store",
     "sides": [["online", "online shopping", "shopping online", "buying online", "delivery", "grocery delivery",
                "instacart", "pickup", "curbside pickup", "apps"],
               ["in store", "in person", "store", "stores", "in stores", "the store", "shopping in person"]],
     "also": [["groceries", "grocery", "grocery shopping", "food shopping", "supermarket", "instacart"]],
     "answer": "Store pickup is usually the cheapest way to buy groceries online: Walmart, Target and Kroger charge "
               "shelf prices with little or no fee, and ordering from a list cuts impulse buys. Delivery apps like "
               "Instacart often mark prices up and add fees and a tip, while shopping in person lets you pick your "
               "own produce and catch markdowns."},
]
