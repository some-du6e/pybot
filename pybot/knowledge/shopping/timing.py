"""When to buy: the time of year a kind of thing is cheapest (TVs, laptops, phones, cars, mattresses,
furniture, appliances, seasonal clothes, toys, outdoor gear, holiday decorations), else the general
sales calendar.

Groceries are food.grocery.best_time (pybot/knowledge/food/groceries.py), flights and trips are travel
asks, and "is anything on sale right now?" is a live ask, so those stay out.
"""

# (words naming the thing, when it is cheapest). Checked in order: "exercise bike" before "bike",
# "winter coat" before "coat", "car seat" is not a car.
_WHEN = [
    (["tv", "tvs", "television", "televisions", "oled", "4k tv", "smart tv"],
     "TVs are cheapest from Black Friday through the Super Bowl in early February, as stores clear stock before "
     "the new models arrive in spring."),
    (["laptop", "laptops", "computer", "computers", "macbook", "macbooks", "chromebook", "chromebooks", "pc",
      "desktop", "tablet", "tablets", "ipad", "ipads"],
     "Laptops and tablets dip during back-to-school sales (July to early September), on Amazon Prime Day in July, "
     "and on Black Friday and Cyber Monday; students can get education pricing from Apple, Dell and others all year."),
    (["iphone", "iphones", "phone", "phones", "smartphone", "smartphones", "galaxy", "pixel"],
     "Phones drop in price right after a new model comes out (new iPhones in September, Samsung's Galaxy S phones "
     "early in the year), when the older ones get discounted, and carriers run their biggest deals on Black Friday."),
    (["car seat", "car seats", "stroller", "strollers", "crib", "cribs"],
     "Baby gear like car seats, strollers and cribs is often discounted on Black Friday and Amazon Prime Day, and "
     "Target's car seat trade-in events, usually in spring and fall, give a coupon toward a new one."),
    (["car", "cars", "vehicle", "vehicles", "truck", "trucks", "suv", "suvs", "minivan", "used car", "new car"],
     "For a car, shop at the end of the month, quarter or year, when dealers push to hit sales targets, and from "
     "October to December, when the new model year arrives and last year's cars are discounted. Weekdays are "
     "quieter for negotiating."),
    (["mattress", "mattresses"],
     "Mattresses go on sale on holiday weekends, especially Presidents Day, Memorial Day, Labor Day and Black "
     "Friday, when most brands take 20 to 30% off or add free pillows and bedding."),
    (["furniture", "couch", "couches", "sofa", "sofas", "sectional", "dining table", "dresser", "bed frame"],
     "Furniture is cheapest in January and July, when stores clear space for new collections, and on Presidents "
     "Day and Labor Day weekends."),
    (["appliance", "appliances", "washer", "washers", "washing machine", "dryer", "dryers", "fridge", "fridges",
      "refrigerator", "refrigerators", "dishwasher", "dishwashers", "stove", "oven", "freezer"],
     "Big appliances are cheapest on holiday weekends (Memorial Day, Labor Day, Black Friday) and in September and "
     "October, when new models arrive and last year's get marked down."),
    (["treadmill", "treadmills", "exercise bike", "exercise bikes", "rowing machine", "home gym", "gym equipment",
      "fitness equipment", "exercise equipment", "workout equipment", "fitness gear", "dumbbells", "weights",
      "peloton", "elliptical"],
     "Fitness equipment is often discounted in January, when brands chase New Year's resolutions, and on Black "
     "Friday; late spring and summer, when demand drops, bring clearance deals too."),
    (["winter coat", "winter coats", "winter clothes", "winter clothing", "coat", "coats", "boots", "sweater",
      "sweaters", "parka", "parkas", "winter jacket", "snow boots", "ski gear", "ski jacket"],
     "Winter coats, boots and sweaters hit clearance from late January through February, often at 50 to 70% off, "
     "as stores make room for spring stock."),
    (["swimsuit", "swimsuits", "bathing suit", "bathing suits", "summer clothes", "summer clothing", "sandals",
      "shorts"],
     "Summer clothes and swimsuits go on clearance from mid-July through August, once back-to-school and fall "
     "stock arrives."),
    (["bike", "bikes", "bicycle", "bicycles", "e bike", "ebike"],
     "Bikes are cheapest in fall and winter, when shops clear out this year's models before the new ones arrive "
     "in spring."),
    (["grill", "grills", "bbq", "barbecue", "patio furniture", "outdoor furniture", "lawn mower", "mower",
      "camping gear", "tent", "tents"],
     "Grills, patio furniture, mowers and camping gear are cheapest at the end of summer, from Labor Day into "
     "October, when stores clear seasonal stock."),
    (["toy", "toys", "lego", "legos"],
     "Toys are cheapest from Black Friday to mid-December, with another round of markdowns right after Christmas."),
    (["christmas decorations", "christmas lights", "decorations", "ornaments", "wrapping paper", "halloween costume",
      "halloween costumes", "costume", "costumes"],
     "Holiday decorations, lights, costumes and wrapping paper are cheapest in the days right after the holiday, "
     "often 50 to 90% off, so stock up for next year then."),
    (["headphones", "earbuds", "airpods", "camera", "cameras", "console", "consoles", "playstation", "xbox",
      "nintendo", "smartwatch", "smartwatches", "apple watch", "electronics", "gadgets", "speaker", "speakers"],
     "Electronics like headphones, cameras and consoles see their best prices on Black Friday and Cyber Monday and "
     "on Amazon Prime Day in July, and older models drop whenever a new one launches."),
]

_GENERAL = ("The best times to buy are Black Friday through Cyber Monday, Amazon Prime Day in July, holiday "
            "weekends like Presidents Day, Memorial Day and Labor Day, and end-of-season clearance, when stores "
            "make room for new stock.")

_TRACKER = " A price tracker like CamelCamelCamel or Google Shopping's price history shows whether a sale is really low."


def _best_time(turn, ctx):
    for words, when in _WHEN:
        if turn.has_any(words):
            return when + _TRACKER
    return _GENERAL + _TRACKER


ENTRIES = [
    {"id": "shopping.buy.best_time",
     "any": ["best time to buy", "best time of year to buy", "best time of the year to buy", "best month to buy",
             "best season to buy", "best time to shop for", "best time to get", "best time to purchase",
             "cheapest time", "cheapest month", "cheapest time of year", "when should i buy", "when to buy",
             "when is the best time", "when's the best time", "what is the best time", "best time of year",
             "best time of the year", "what month", "which month", "month is best", "time of year is best",
             "when's the cheapest", "when is the cheapest", "when are they cheapest", "cheapest season",
             "go on sale", "goes on sale", "going on sale", "biggest sales", "best sales", "wait for a sale",
             "wait to buy", "should i wait to buy", "get cheaper", "gets cheaper", "drop in price", "drops in price",
             "prices drop", "prices go down", "go on clearance", "goes on clearance", "hit clearance",
             "on clearance", "get marked down", "gets marked down", "marked down", "clearance sale",
             "clearance sales", "end of season sale", "end of season sales", "end of season clearance"],
     "also": [["buy", "buying", "purchase", "purchasing", "shop for", "shopping for", "get a new", "on sale",
               "sale", "sales", "deal", "deals", "discount", "discounts", "discounted", "cheap", "cheaper",
               "cheapest", "price", "prices", "clearance", "markdown", "markdowns", "marked down"]],
     "not": ["visit", "visiting", "travel", "traveling", "travelling", "trip", "vacation", "fly", "flying", "flight",
             "flights", "airfare", "plane ticket", "plane tickets", "hotel", "hotels", "cruise", "book", "booking",
             "plant", "planting", "grow", "growing", "harvest", "fish", "fishing", "hunt", "post", "stocks",
             "stock market", "shares", "invest", "investing", "crypto", "bitcoin", "house", "a home", "new home",
             "first home", "real estate", "grocery", "groceries", "supermarket", "produce", "fruit", "vegetables",
             "concert", "tickets", "ticket", "near me", "right now", "today", "this week", "currently",
             "happening now", "black friday deals", "what is on sale"],
     # A timing ask about a thing: the device and transport modules answer the thing or its cost.
     "weight": 0.05,
     "answers": [_best_time]},
]
