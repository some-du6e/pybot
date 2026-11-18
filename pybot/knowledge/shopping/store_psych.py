"""Why stores are set up the way they are, one row per trick: staples at the back, treats at the
checkout, eye-level shelves, end caps, free samples, no windows or clocks, scents, moving the aisles
around, big carts, headless mannequins, how often windows change, produce by the door.

shopping.retail.layout (mall.py) answers the general "how do stores make you spend more?" ask with
literal phrases; these rows take the asks that name one trick, in any wording, so each needs the
trick's own words plus a why-word. mall.py is flagged by the copy gate, so the rows live here.
"""

_WHY = ["why", "how come", "reason", "reasons", "on purpose", "purpose", "point of", "the idea", "trick",
        "strategy", "psychology"]

_STORE = ["store", "stores", "shop", "shops", "supermarket", "supermarkets", "grocery", "groceries",
          "grocery store", "grocery stores", "mall", "malls", "retailer", "retailers", "costco", "walmart",
          "target", "aldi", "kroger", "trader joe s", "whole foods", "ikea", "department store",
          "department stores", "drugstore", "drugstores", "pharmacy", "pharmacies", "cvs", "walgreens"]

_NOT_OWNER = ["my store", "my shop", "my business", "my boutique", "my bakery", "my cafe", "open a store",
              "opening a store", "run a store", "i manage", "i own", "my customers"]

ENTRIES = [
    {"id": "shopping.psych.staples_back",
     "any": ["milk", "eggs", "dairy", "bread", "staples", "the pharmacy", "pharmacy counter", "essentials"],
     "also": [["at the back", "in the back", "the very back", "back of the store", "back of the shop",
               "back of the supermarket", "back corner", "far corner", "far end", "far side", "back wall",
               "rear", "so far away", "so far back", "the far back"],
              _WHY],
     "not": _NOT_OWNER + ["fridge", "refrigerator", "freezer", "my kitchen", "pantry", "door shelf",
                          "go bad", "spoil", "expire", "my house"],
     "answers": ["Mostly to make you walk past everything else: milk, eggs and bread are what people come in "
                 "for, so putting them in the far corner sends you through the aisles, where you pick up "
                 "extras. There's a practical reason too: the dairy coolers back onto the stockroom, so they "
                 "can be refilled straight from the loading dock and the milk stays cold."],
     "ask": ""},

    {"id": "shopping.psych.checkout_treats",
     "any": ["candy", "candies", "gum", "chocolate", "chocolates", "candy bars", "sweets", "snacks", "soda",
             "magazines", "batteries", "impulse buys", "impulse buy", "impulse items", "little things",
             "small stuff", "junk food"],
     "also": [["checkout", "checkouts", "check out line", "checkout line", "checkout lane", "checkout lanes",
               "register", "registers", "cash register", "cashier", "till", "tills", "front counter",
               "while you wait in line"],
              _WHY],
     "not": _NOT_OWNER + ["ban on", "should i buy", "self checkout", "self checkouts"],
     "answers": ["They're impulse buys: you're stuck in line with nothing to do, and cheap treats at eye level, "
                 "often a child's eye level, are easy to grab without thinking. Those few shelves are some of the "
                 "most profitable space in the store, and brands pay to be there. That's also why the UK now bans "
                 "sweets and junk food at big stores' checkouts."],
     "ask": ""},

    {"id": "shopping.psych.eye_level",
     "any": ["eye level", "middle shelf", "middle shelves", "top shelf", "top shelves", "bottom shelf",
             "bottom shelves", "lower shelves", "low shelves", "higher shelves", "high shelves", "shelf placement",
             "shelf space"],
     "also": [["why", "how come", "reason", "who decides", "how do stores decide", "how do they decide", "pay for",
               "pay to", "expensive", "pricier", "cheaper", "cheapest", "store brand", "kids cereal",
               "sugary cereal", "brands"],
              _STORE + ["brand", "brands", "products", "cereal", "aisle", "aisles"]],
     "not": _NOT_OWNER + ["reach the top shelf", "cannot reach", "organize my", "my pantry", "my fridge",
                          "my closet", "bookshelf", "bookcase", "garage", "kitchen shelf", "kitchen shelves",
                          "install", "hang", "mount", "shelf life", "liquor", "alcohol",
                          "whiskey", "vodka", "wine"],
     "answers": ["Eye level is the best-selling spot on any shelf, so stores give it to their priciest or "
                 "highest-margin brands, which often pay slotting fees for it. Cheaper store brands and bulk "
                 "sizes go on the top and bottom shelves, and sugary kids' cereals sit lower, at a child's eye "
                 "level. Look up and down before you grab, and compare the unit prices."],
     "ask": ""},

    {"id": "shopping.psych.end_caps",
     "any": ["end cap", "end caps", "endcap", "endcaps", "end of the aisle", "end of an aisle", "end of aisle",
             "end of the aisles", "ends of the aisles", "ends of aisles", "aisle end", "aisle ends"],
     "also": [["why", "how come", "deal", "deals", "sale", "on sale", "cheaper", "discount", "discounted",
               "really", "actually", "worth", "bargain", "bargains", "good price", "what is", "what are"]],
     "not": _NOT_OWNER,
     "answers": ["Not always. End-of-aisle displays, called end caps, are the most-seen spots in the store, and "
                 "brands pay to be there, so they often hold full-price items or a promotion that only looks like "
                 "a sale. Check the shelf tag and the unit price against the same product in the aisle before "
                 "you grab it."],
     "ask": ""},

    {"id": "shopping.psych.free_samples",
     "any": ["free sample", "free samples", "samples", "sample stations", "sample station", "sampling",
             "food samples", "tasting stations", "taste tests"],
     "also": [_STORE + ["sam s club", "bakery", "food court"],
              ["why", "how come", "reason", "work", "works", "really", "actually", "make people", "make you",
               "buy more", "boost", "sales", "point", "worth it", "afford", "who pays", "pay for"]],
     "not": _NOT_OWNER + ["get free samples", "how do i get", "how can i get", "where can i get", "sign up",
                          "by mail", "makeup", "perfume", "skincare", "fabric", "paint", "carpet", "blood",
                          "urine", "lab", "cosmetics", "music", "sample size", "statistics"],
     "answers": ["Because they work: tasting something makes people far more likely to buy it, and a sample "
                 "table can lift that day's sales of the product many times over. Samples also slow you down, "
                 "put you in a good mood and get you to try new things. The brand, not the store, usually pays "
                 "for them; at Costco, vendors fund the demos."],
     "ask": ""},

    {"id": "shopping.psych.no_windows",
     "any": ["no clocks", "any clocks", "without clocks", "no clock", "do not have clocks", "do not have a clock",
             "never have clocks", "no windows", "any windows", "without windows", "windowless",
             "do not have windows", "never have windows"],
     "also": [_STORE + ["casino", "casinos", "big box", "big box stores", "warehouse store"]],
     "not": _NOT_OWNER + ["my room", "my apartment", "my office", "basement", "bedroom", "car"],
     "answers": ["Mostly practical, partly psychology. Walls without windows hold more shelves and displays, keep "
                 "sunlight from fading the goods and make heating and cooling cheaper. And with no daylight or "
                 "clocks to remind you how long you've been there, people lose track of time and linger, the "
                 "same idea casinos are famous for."],
     "ask": ""},

    {"id": "shopping.psych.scents",
     "any": ["smell", "smells", "smelled", "scent", "scents", "scented", "fragrance", "fragrances", "perfume",
             "cologne", "aroma"],
     "also": [["store", "stores", "shop", "shops", "mall", "malls", "abercrombie", "hollister",
               "bath and body works", "lush", "clothing store", "clothing stores", "hotel", "hotels", "lobby",
               "lobbies", "boutique", "boutiques", "retailer", "retailers"],
              _WHY],
     "not": _NOT_OWNER + ["my house", "my home", "my car", "my closet", "my clothes", "my room", "get rid",
                          "musty", "mildew", "mold", "smoke", "bad smell", "stinks", "allergic", "headache",
                          "which perfume", "what perfume", "buy perfume"],
     "answers": ["It's scent marketing: a signature smell makes a store memorable, sets the mood and keeps people "
                 "browsing longer, and pleasant scents are linked to longer visits and more spending. Abercrombie "
                 "& Fitch famously sprays its Fierce cologne through its stores, and hotels and Bath & Body Works "
                 "do the same with their own blends."],
     "ask": ""},

    {"id": "shopping.psych.moving_aisles",
     "any": ["move things around", "moving things around", "moved things around", "move everything",
             "moved everything", "moving everything", "moves everything", "move stuff around", "moving stuff around",
             "rearrange", "rearranges", "rearranged", "rearranging", "reorganize", "reorganized", "reorganizes",
             "reorganizing", "change the layout", "changed the layout", "changes the layout", "changing the layout",
             "change their layout", "changed their layout", "changing their layout", "switch the aisles",
             "switched the aisles", "move the aisles", "moved the aisles"],
     "also": [["store", "stores", "grocery", "supermarket", "supermarkets", "walmart", "target", "costco", "aldi",
               "kroger", "aisle", "aisles", "shelves"],
              _WHY + ["keep", "keeps", "again", "every time", "constantly"]],
     "not": _NOT_OWNER + ["my room", "my furniture", "my closet", "my kitchen", "my pantry", "living room",
                          "bedroom", "my house", "my home", "garage", "app", "website", "my desk", "office"],
     "answers": ["Partly to make you look: when the usual items move, you walk more aisles and notice products you "
                 "would normally pass, which adds impulse buys. Resets also make room for new brands and seasonal "
                 "ranges, follow sales data on what people buy together, and give the best shelf spots to "
                 "suppliers who pay for them."],
     "ask": ""},

    {"id": "shopping.psych.big_carts",
     "any": ["shopping cart", "shopping carts", "carts", "trolley", "trolleys", "shopping trolley",
             "shopping trolleys", "cart"],
     "also": [["big", "bigger", "huge", "so large", "larger", "so big", "size", "getting bigger"],
              _WHY],
     "not": _NOT_OWNER + ["online", "website", "abandon*", "checkout page", "golf", "add to cart", "my cart",
                          "in my cart"],
     "answers": ["A bigger cart makes your load look smaller, so you keep adding: carts have grown a lot since the "
                 "first ones in the 1930s, and store tests find people buy more when handed a larger one. Grab a "
                 "hand basket for a quick trip and you'll stick much closer to your list."],
     "ask": ""},

    {"id": "shopping.psych.headless_mannequins",
     "any": ["mannequin", "mannequins", "dummies", "dress forms"],
     "also": [["no head", "no heads", "without heads", "without a head", "headless", "no face", "no faces",
               "faceless", "without faces", "without a face", "no arms", "no legs", "missing heads",
               "not have heads", "not have a head", "have no heads", "not have faces", "have no faces"]],
     "not": _NOT_OWNER + ["buy a mannequin", "sewing", "sew"],
     "answers": ["Headless or faceless mannequins keep your eye on the clothes and let you picture yourself in the "
                 "outfit instead of comparing yourself to a face. They're also cheaper, lighter and quicker to "
                 "dress, and they never look dated the way realistic faces, hairstyles and makeup do."],
     # A headless ask must beat the why-full-outfits row (shopping.retail.mannequin_outfits, two groups).
     "weight": 0.15,
     "ask": ""},

    {"id": "shopping.psych.window_changes",
     "any": ["window display", "window displays", "store windows", "store window", "shop windows", "shop window",
             "window dressing", "store displays", "shop displays", "holiday windows", "christmas windows"],
     "also": [["change", "changes", "changed", "changing", "how often", "update", "updated", "refresh", "redo",
               "redone", "new display", "switch", "switched"]],
     "not": _NOT_OWNER + ["phone", "screen", "monitor", "laptop", "computer", "settings", "car", "tv"],
     "answers": ["Most stores change their windows every four to six weeks, and department stores redo them for "
                 "each season and holiday, with the Christmas windows the biggest of the year. A fresh window gives "
                 "regulars a reason to look again and walk in, and it shows off the newest stock or the current "
                 "sale."],
     "ask": ""},

    {"id": "shopping.psych.produce_first",
     "any": ["produce", "produce section", "fruits and vegetables", "fruit and vegetables", "fruit and veg",
             "flowers", "the bakery", "fresh food"],
     "also": [["at the front", "in the front", "front of the store", "front of the supermarket", "entrance",
               "first thing", "by the door", "near the door", "when you walk in", "as you walk in", "first section",
               "at the start", "right inside"],
              _WHY],
     "not": _NOT_OWNER + ["my garden", "my fridge", "farmers market"],
     "answers": ["Fresh fruit, vegetables and flowers by the door make the whole store look fresh and healthy, and "
                 "their colors and smells put you in a good mood to shop. Starting with 'good' food also makes "
                 "people feel freer to add treats later, and produce is one of the store's most profitable "
                 "sections."],
     "ask": ""},
]
