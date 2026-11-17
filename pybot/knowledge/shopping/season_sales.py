"""Sales and discounts on seasonal clothes with no sale event named: "I'm looking for discounts on summer
clothes. Are there any sales going on?" gets when that season's clearance runs and where to look.

Named events (Black Friday, Memorial Day) are shopping.buy.sale_event, "when is the best time to buy a
coat?" is shopping.buy.best_time.
"""

_SUMMER = ["summer clothes", "summer clothing", "summer outfits", "summer dresses", "summer wardrobe",
           "summer shoes", "summer stuff", "swimsuit", "swimsuits", "bathing suit", "bathing suits", "swimwear",
           "sandals", "shorts", "sundresses"]
_WINTER = ["winter clothes", "winter clothing", "winter coat", "winter coats", "winter jacket", "winter jackets",
           "winter boots", "winter wardrobe", "winter gear", "snow boots", "parka", "parkas", "puffer", "puffers",
           "coats", "sweaters", "ski jacket", "ski jackets"]
_SPRING_FALL = ["spring clothes", "spring clothing", "fall clothes", "fall clothing", "autumn clothes",
                "autumn clothing", "seasonal clothes", "seasonal clothing", "last season"]

_TAIL = (" Check the clearance racks and outlet sections, and sign up for store emails for an extra coupon on "
         "top of the markdown.")


def _season(turn, ctx):
    if turn.has_any(_SUMMER):
        return ("End-of-season clearance is your best bet: summer clothes and swimsuits go on sale from mid-July "
                "through August, and the deepest markdowns, often 50 to 70% off, come around Labor Day as fall "
                "stock arrives." + _TAIL)
    if turn.has_any(_WINTER):
        return ("Winter coats, boots and sweaters are marked down from after Christmas through March, often 50 to "
                "70% off, as stores clear space for spring, and Presidents Day sales add more." + _TAIL)
    return ("Clothes are cheapest at the end of each season, when stores clear racks for the next one: summer "
            "styles in late July and August, fall and winter styles from January to March." + _TAIL)


ENTRIES = [
    {"id": "shopping.sales.season_clothes",
     "any": _SUMMER + _WINTER + _SPRING_FALL,
     "also": [["sale", "sales", "discount", "discounts", "discounted", "deal", "deals", "clearance", "markdown",
               "markdowns", "bargain", "bargains", "on sale", "coupon", "coupons", "cheap", "cheaper", "good price",
               "good prices", "save money", "saving money"]],
     "not": ["black friday", "cyber monday", "prime day", "memorial day", "labor day", "presidents day",
             "fourth of july", "4th of july", "boxing day", "back to school", "best time", "when should i buy",
             "when to buy", "what month", "which month", "wash", "washing", "store them", "storing", "pack",
             "packing", "sell", "selling", "my store", "my shop", "work", "job"],
     "answers": [_season],
     "ask": ""},
]
