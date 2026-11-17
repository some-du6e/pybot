"""Selling what you make or own online: pricing handmade items and taking product photos.

Where to sell handmade things (Etsy, craft fairs) is hobbies.hobby_life; selling a car or a house is elsewhere.
"""

# The person makes the things: bare product nouns ("what price for earrings?") are often buyer asks.
MAKER = ["handmade", "homemade", "hand made", "etsy", "craft", "crafts", "crafty", "my jewelry", "jewelry i make",
         "my earrings", "my candles", "my soap", "my soaps", "my pottery", "my ceramics", "my knitting", "my crochet",
         "my quilts", "my paintings", "my prints", "my stickers", "i make", "i made", "things i make",
         "my creations", "my art", "my artwork", "small business", "craft fair", "craft fairs", "market stall"]

SELL = ["sell", "selling", "sold", "etsy", "listing", "listings", "online shop", "my shop", "storefront", "ebay",
        "depop", "poshmark", "vinted", "mercari", "facebook marketplace", "shopify", "product", "products",
        "craft fair", "craft fairs", "buyers", "customers"]

ENTRIES = [
    {"id": "shopping.sell.pricing",
     "any": ["how much should i charge", "how much to charge", "how much do i charge", "what should i charge",
             "what to charge", "how should i price", "how to price", "how do i price", "how much should i sell",
             "how much to sell", "what price", "price my", "price them", "price it", "pricing", "undercharging",
             "charging enough"],
     "also": [MAKER],
     "not": ["babysit", "babysitting", "tutor", "tutoring", "lessons", "freelance", "consulting", "hourly rate for",
             "rent", "house", "car", "lawn", "dog walking", "photography session"],
     "answers": ["A common formula is materials plus your time at an hourly wage you'd accept, plus about 10% for "
                 "overhead, then double it for the retail price, which leaves room for fees (Etsy takes about 10% in "
                 "all) and later wholesale. Check what similar handmade pieces sell for, and don't underprice: buyers "
                 "often read a very low price as low quality."],
     "ask": "What do you make?"},
    {"id": "shopping.sell.photos",
     "any": ["photo", "photos", "pictures", "picture", "photograph", "photographing", "product shots"],
     "also": [SELL, ["take", "taking", "good", "better", "nicer", "how", "tips", "look professional", "lighting"]],
     "not": ["sell my photos", "sell photos", "selling photos", "sell my photography", "stock photos",
             "photography business", "house", "home", "real estate", "apartment", "room", "rooms", "airbnb",
             "rental", "car", "dating", "profile picture", "passport", "id photo"],
     "answers": ["Shoot in soft daylight by a window on a plain white or neutral background, with a sheet of white card "
                 "opposite to soften shadows. Take a clean main shot, close-ups of the details, one that shows the "
                 "size (on a hand, or next to a coin) and one styled or in use, then crop square and keep the colors "
                 "true. A phone and a cheap lightbox are all you need."],
     "ask": "What are you selling?"},
]
