"""TVs on Black Friday: whether the doorbuster sets are lower quality, and whether it's the cheapest time to buy.

When to buy a TV in general is shopping.buy.best_time (timing.py).
"""

TV = ["tv", "tvs", "television", "televisions", "4k tv", "smart tv", "oled", "flat screen"]
BF = ["black friday", "cyber monday", "doorbuster", "doorbusters", "holiday sale", "holiday sales", "thanksgiving sale",
      "thanksgiving sales"]

ENTRIES = [
    {"id": "shopping.black_friday.tv_quality",
     "any": ["lower quality", "low quality", "worse quality", "cheaper quality", "cheaply made", "made cheaper",
             "different models", "special models", "cheaper models", "worse", "lesser", "same quality", "same tvs",
             "same tv", "catch", "too good to be true", "a scam", "really a deal", "derivative"],
     "also": [TV, BF],
     "answers": ["Some are: many doorbuster TVs are special models made for the sale, with cheaper panels, slower "
                 "processors or fewer HDMI ports than the brand's regular line. Check the exact model number against "
                 "reviews, compare it with the regular models, which also get real discounts, and look for one "
                 "released earlier in the year."],
     "ask": ""},

    {"id": "shopping.black_friday.tv_timing",
     "any": ["cheapest time", "best time", "best deal", "best deals", "lowest price", "lowest prices", "cheapest",
             "wait", "wait until", "really cheaper", "worth waiting", "worth it", "better deals"],
     "also": [TV, BF],
     "not": ["lower quality", "low quality", "worse quality", "special models", "derivative"],
     "answers": ["It's one of the two best times: Black Friday through Cyber Monday brings the year's lowest prices on "
                 "most TVs, and the weeks before the Super Bowl in early February come close. Spring is the other "
                 "window for last year's models, as new ones arrive. Track the model's price for a few weeks first so "
                 "you know a real deal when you see it."],
     "ask": ""},
]
