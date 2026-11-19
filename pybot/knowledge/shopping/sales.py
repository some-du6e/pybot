"""Sale events and what they are good for: "I'm looking for deals on furniture for Memorial Day. Are there
any good sales?" gets what that event usually discounts for that kind of thing (Black Friday and Cyber
Monday, Prime Day, the holiday weekends, back-to-school, Boxing Day), never what is on sale now.

"Is anything on sale right now?" is the live need shop.sales, getting ready for Black Friday is
shopping.trip.black_friday and "when is the best time to buy X" is shopping.buy.best_time.
"""

_EVENTS = [
    ("black friday", ["black friday", "cyber monday", "thanksgiving sale", "thanksgiving sales", "doorbuster",
                      "doorbusters"]),
    ("prime day", ["prime day", "prime big deal days", "prime deals"]),
    ("holiday weekend", ["memorial day", "labor day", "presidents day", "presidents' day", "president's day",
                         "fourth of july", "4th of july", "independence day", "columbus day", "veterans day"]),
    ("back to school", ["back to school", "back-to-school", "tax free weekend", "sales tax holiday"]),
    ("boxing day", ["boxing day", "after christmas", "after-christmas", "day after christmas", "january sales",
                    "new year sale", "new year sales", "new year's sale"]),
]

_KINDS = [
    ("electronics", ["electronics", "tv", "tvs", "television", "televisions", "laptop", "laptops", "computer",
                     "computers", "headphones", "earbuds", "tablet", "tablets", "ipad", "phone", "phones", "camera",
                     "cameras", "console", "consoles", "playstation", "xbox", "nintendo", "gadgets", "smartwatch",
                     "airpods", "speaker", "speakers", "tech"]),
    ("mattress", ["mattress", "mattresses"]),
    ("furniture", ["furniture", "couch", "couches", "sofa", "sofas", "sectional", "dining table", "dresser",
                   "bed frame", "bedroom set"]),
    ("appliances", ["appliance", "appliances", "washer", "washers", "dryer", "fridge", "refrigerator", "dishwasher",
                    "air fryer", "stand mixer", "coffee maker", "vacuum", "vacuums", "kitchen"]),
    ("outdoor", ["grill", "grills", "patio", "outdoor furniture", "lawn mower", "camping", "outdoor gear"]),
    ("toys", ["toy", "toys", "lego", "legos"]),
    ("clothes", ["clothes", "clothing", "fashion", "shoes", "jeans", "coat", "coats", "dresses", "apparel", "boots",
                 "sneakers", "jackets"]),
]

_HOLIDAY_NAMES = [("memorial day", "Memorial Day"), ("labor day", "Labor Day"), ("presidents", "Presidents Day"),
                  ("president's", "Presidents Day"), ("fourth of july", "Fourth of July"),
                  ("4th of july", "Fourth of July"), ("independence day", "Fourth of July"),
                  ("columbus day", "Columbus Day"), ("veterans day", "Veterans Day")]

_SAY = {
    ("black friday", "electronics"):
        "Yes, Black Friday is one of the best times of year for electronics: TVs, laptops, headphones, tablets and "
        "game consoles usually hit their lowest prices, often 20 to 40% off, at Best Buy, Amazon, Walmart and Target, "
        "and many deals start online the week before.",
    ("black friday", "toys"):
        "Yes, Black Friday brings some of the year's best toy prices: LEGO sets, board games and big-name toys are "
        "often 20 to 50% off at Target, Walmart and Amazon.",
    ("black friday", "clothes"):
        "Yes, most clothing stores run sitewide sales of 30 to 50% off from Black Friday through Cyber Monday, often "
        "with extra coupon codes on top.",
    ("black friday", "appliances"):
        "Yes, Black Friday is great for appliances: air fryers, stand mixers and coffee makers are often 30 to 50% off, "
        "and Home Depot, Lowe's and Best Buy discount big appliances by 20 to 40%.",
    ("black friday", None):
        "Yes, Black Friday through Cyber Monday brings the year's biggest sales on electronics, toys, small appliances "
        "and clothes, often 20 to 50% off, and many deals now start online the week before.",
    ("prime day", None):
        "Yes, Amazon's Prime Day, usually in July, has the year's best prices on Amazon's own devices like Echo, Kindle "
        "and Fire TV, plus big discounts on headphones, small appliances and laptops. Target and Walmart run rival "
        "sales the same week, and you need Prime, though a free trial counts.",
    ("holiday weekend", "mattress"):
        "Yes, {day} weekend is one of the best times to buy a mattress: most brands, from Casper and Saatva to Mattress "
        "Firm, take 20 to 40% off or add free pillows and bedding.",
    ("holiday weekend", "furniture"):
        "Yes, {day} weekend is one of the best times for furniture: Wayfair, Ashley, Pottery Barn and most other stores "
        "run sales of 20 to 40% off, often with free delivery.",
    ("holiday weekend", "appliances"):
        "Yes, {day} weekend is one of the best times for big appliances: Home Depot, Lowe's and Best Buy usually take 20 "
        "to 40% off washers, dryers, fridges and dishwashers.",
    ("holiday weekend", "outdoor"):
        "Yes, {day} weekend sales are good for grills, patio furniture and outdoor gear, especially at Home Depot, Lowe's "
        "and REI.",
    ("holiday weekend", "clothes"):
        "Yes, many clothing stores run sitewide {day} weekend sales of 25 to 50% off, often with extra savings online.",
    ("holiday weekend", "electronics"):
        "Some: {day} weekend brings decent deals on TVs and laptops, but the deepest electronics discounts come on Black "
        "Friday and Amazon Prime Day.",
    ("holiday weekend", None):
        "Yes, {day} weekend sales are best for mattresses, furniture and big appliances, often 20 to 40% off, plus "
        "sitewide clothing sales.",
    ("back to school", None):
        "Yes, back-to-school season (July to early September) brings good deals on laptops, tablets, school supplies, "
        "dorm essentials and kids' clothes, and several states have sales-tax holidays in August.",
    ("boxing day", None):
        "Yes, Boxing Day and the week after Christmas bring big markdowns on holiday decorations (often 50 to 90% "
        "off), winter clothes, TVs and gift sets, as stores clear their stock.",
}

_TRACKER = " A price tracker like CamelCamelCamel or Google Shopping shows whether a deal is really a low price."


def _sale(turn, ctx):
    event = next((e for e, words in _EVENTS if turn.has_any(words)), None)
    if event is None:
        return ""
    kind = next((k for k, words in _KINDS if turn.has_any(words)), None)
    text = _SAY.get((event, kind)) or _SAY[(event, None)]
    if "{day}" in text:  # the answers hold literal "%" signs, so no %-formatting here
        text = text.replace("{day}", next((n for key, n in _HOLIDAY_NAMES if turn.has(key)), "Holiday"))
    if not (turn.qtype == "yesno" or turn.has_any(("are there", "is there", "will there", "any good", "any deals",
                                                    "any sales", "worth shopping"))):
        # Not a yes/no ask: drop the verdict opener ("Yes, Black Friday is..." -> "Black Friday is...").
        for opener in ("Yes, ", "Some: "):
            if text.startswith(opener):
                text = text[len(opener)].upper() + text[len(opener) + 1:]
    return text + _TRACKER


_SALE_EVENT = {
    "id": "shopping.buy.sale_event",
     "any": [w for _, words in _EVENTS for w in words],
     "also": [["sale", "sales", "deal", "deals", "discount", "discounts", "bargain", "bargains", "savings", "markdown",
               "markdowns", "on sale", "good prices", "cheaper"]],
     "not": ["tips", "tip", "advice", "prepare", "how do i", "how can i", "how should i", "strategy", "survive",
             "history", "origin", "why is it called", "what is black friday", "what is cyber monday", "worth it",
             "worth waiting", "should i wait", "when is", "when are", "when does", "when do", "what date", "what day",
             "right now", "today",
             "currently", "this week", "happening now", "work", "working", "shift", "employee", "employees",
             "near me"],
     # The event's deals are the ask; an entry for the thing itself (a winter coat) answers how to choose it.
     "weight": 0.05,
     "answers": [_sale],
     "ask": ""}

ENTRIES = [
    _SALE_EVENT,
    # "Do stores have good deals on couches over Labor Day weekend?": the item's answer, ahead of the
    # event overview (shopping.choices.holiday_sale) that lists what goes on sale.
    dict(_SALE_EVENT, id="shopping.buy.sale_event_item",
         also=_SALE_EVENT["also"] + [[w for _, words in _KINDS for w in words]]),
]
