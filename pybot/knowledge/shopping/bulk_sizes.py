"""Two buying details: storing staples bought in bulk so they keep, and converting shoe sizes between
EU, UK and US when ordering from another country's store.

What to buy in bulk and whether it's cheaper is food.bulk; fit and comfort of shoes is fashion.fit.shoes.
"""

BULK = ["bulk", "costco", "sam's club", "bj's", "warehouse club", "big bag", "huge bag", "large bag", "big bags",
        "huge bags", "large bags", "big sack", "sack of", "50 pound", "25 pound", "20 pound", "10 pound", "50 lb",
        "25 lb", "20 lb", "10 lb", "50 pounds", "25 pounds", "20 pounds", "10 pounds", "kilo bag", "bought a lot",
        "stocked up", "stock up"]

STAPLE = ["rice", "flour", "oats", "oatmeal", "beans", "pasta", "sugar", "grains", "lentils", "quinoa", "cereal",
          "cornmeal", "nuts", "dry goods"]

ENTRIES = [
    {"id": "shopping.bulk.storage",
     "any": ["store", "storing", "storage", "keep", "keep it", "keep them", "go bad", "goes bad", "going bad",
             "spoil", "spoiling", "last", "lasts", "stay fresh", "keep fresh", "bugs", "weevils", "pantry moths",
             "moths", "shelf life"],
     "also": [BULK, STAPLE],
     "not": ["cooked", "leftover", "leftovers", "fridge", "recipe", "recipes", "how to cook", "cook it"],
     "answers": ["Decant it into sealed containers, such as food-grade buckets with gasket lids or large glass "
                 "jars, and store them in a cupboard away from heat, light and damp. A few days in the freezer "
                 "before storing kills any weevil or moth eggs. Kept like that, white rice lasts for years, white "
                 "flour about a year, and brown rice and whole-wheat flour around six months, or longer frozen."],
     "ask": ""},
    # "Any tips for storing bulk purchases?": a mixed haul, not one staple.
    {"id": "shopping.bulk.storage_mixed",
     "any": ["store", "storing", "storage", "keep", "keeping", "organize", "organizing", "organise", "organising"],
     "also": [BULK + ["bulk purchases", "bulk buys", "bulk items", "bulk shopping", "bulk haul"]],
     "not": STAPLE + ["cooked", "leftover", "leftovers", "recipe", "recipes", "store brand*", "which store*",
                      "what store*", "stores sell", "stores offer", "store near", "worth it", "cheaper",
                      "membership"],
     "answers": ["Split big packs into the amounts you actually use as soon as you get home: freeze meat, bread "
                 "and cheese in portions in labeled freezer bags, and move dry goods into airtight containers. Date "
                 "everything and put new stock behind old so it gets used first, and keep extra paper goods and "
                 "cleaning supplies together on one shelf so you can see what you have."],
     "ask": ""},
    # "Which stores have good deals on bulk items?"
    {"id": "shopping.bulk.where_to_buy",
     "any": ["store", "stores", "shop", "shops", "where", "places", "retailer*"],
     "also": [["bulk"], ["which", "what", "where", "any", "best", "good", "cheapest", "recommend*", "specific"]],
     "not": ["store brand*", "how to store", "how do i store", "how should i store", "storing", "storage",
             "keep", "go bad", "membership worth", "is it worth", "worth it"],
     "answers": ["Warehouse clubs like Costco, Sam's Club and BJ's have the lowest unit prices on bulk staples, meat, "
                 "paper goods and cleaning supplies, for a membership of about $50 to $65 a year. Without one, Aldi, "
                 "Lidl and WinCo are cheap for everyday groceries, and the bulk bins at stores like Sprouts or Whole "
                 "Foods let you buy grains, nuts and spices by weight."],
     "ask": ""},
    {"id": "shopping.sizes.shoe_conversion",
     "any": ["eu size", "eu sizes", "european size", "european sizes", "uk size", "uk sizes", "us size", "us sizes",
             "american size", "american sizes", "convert", "converting", "conversion", "equivalent", "size chart",
             "sizes chart", "eu", "european", "european shoe size", "european shoe sizes", "eu shoe size", "eu shoe sizes",
             "us shoe size", "us shoe sizes", "uk shoe size", "uk shoe sizes", "what's that in", "what is that in",
             "what size is that in", "in european sizes", "in eu sizes", "in us sizes", "in uk sizes"],
     "also": [["shoe", "shoes", "sneakers", "trainers", "boots", "heels", "sandals", "loafers"],
              ["eu", "european", "europe", "uk", "british", "us", "american", "italian", "convert", "conversion",
               "equivalent", "translate"]],
     "not": ["clothes", "dress", "jeans", "shirt", "bra", "ring", "kids", "toddler", "baby", "width", "wide"],
     "answers": ["Roughly, a women's US size is the EU size minus 31 (EU 38 is about a US 7 to 7.5) and a men's US size "
                 "is the EU size minus 33 (EU 42 is about a US 9). UK sizes run about 2 below US for women and 1 below "
                 "for men. Brands vary, so measure your foot length in centimeters and check that brand's own chart."],
     "ask": ""},
]
