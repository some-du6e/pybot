"""Clothing sizes across countries and brands: US, UK and EU women's sizes from the user's own number,
men's suits and shirts, and vanity sizing. Shoes are shopping.sizes.shoe_conversion (bulk_sizes.py)."""

import re

_NUM = re.compile(r"\b(us|usa|american|uk|british|eu|european|french|italian|german|size)\s+(?:size\s+)?(\d{1,2})\b")
_SYSTEM = {"us": "us", "usa": "us", "american": "us", "uk": "uk", "british": "uk", "eu": "eu", "european": "eu",
           "french": "eu"}


def _from_number(text):
    """(us size, uk size, eu size) for a women's size the message states with its system, else None."""
    for word, num in _NUM.findall(text):
        n = int(num)
        system = _SYSTEM.get(word)
        if system is None:
            if word == "size" and re.search(r"\b(us|usa|american)\b", text):
                system = "us"
            else:
                continue
        if system == "us" and 0 <= n <= 24 and n % 2 == 0:
            return n, n + 4, n + 32
        if system == "uk" and 4 <= n <= 28 and n % 2 == 0:
            return n - 4, n, n + 28
        if system == "eu" and 32 <= n <= 56 and n % 2 == 0:
            return n - 32, n - 28, n
    return None


def _conversion(turn, ctx):
    sizes = _from_number(turn.text)
    if sizes and not turn.has_any(("men s", "mens", "suit", "suits", "blazer", "dress shirt", "neck")):
        us, uk, eu = sizes
        return ("A women's US %d is a UK %d and an EU %d on most French or Spanish labels (Italian sizes run 4 "
                "higher, so IT %d, and German ones 2 lower). Brands still vary, so check the chart in centimeters "
                "against your bust, waist and hip measurements before you order." % (us, uk, eu, eu + 4))
    return ("For women's clothes, add 4 to a US size for the UK (US 8 = UK 12) and 32 for most EU labels "
            "(US 8 = EU 40), with Italian sizes 4 higher still. Men's suits go from US 40 to EU 50 (add 10), and "
            "shirt collars convert inches to centimeters (15.5 = 39 or 40). Brands vary, so check each chart in "
            "centimeters against your measurements.")


ENTRIES = [
    {"id": "shopping.sizes.clothing_conversion",
     "any": ["eu size", "eu sizes", "european size", "european sizes", "uk size", "uk sizes", "us size", "us sizes",
             "american size", "american sizes", "italian size", "italian sizes", "french size", "french sizes",
             "size conversion", "convert sizes", "convert my size", "size equivalent", "what size is that in",
             "what is that in", "in european sizes", "in eu sizes", "in uk sizes", "in us sizes", "in american sizes",
             "european sizing", "uk sizing", "us sizing", "eu sizing"],
     "also": [["size", "sizes", "sizing", "dress", "dresses", "clothes", "clothing", "shirt", "shirts", "jeans",
               "pants", "trousers", "skirt", "jacket", "suit", "coat", "top", "tops"]],
     "not": ["shoe", "shoes", "sneakers", "trainers", "boots", "heels", "sandals", "loafers", "ring", "rings", "bra",
             "bras", "baby", "babies", "toddler", "kids", "children", "paper", "a4", "letter size", "tv", "screen",
             "bed", "mattress", "sheets", "luggage", "carry on", "suitcase", "photo", "frame", "pizza", "coffee"],
     "answers": [_conversion],
     "ask": ""},

    {"id": "shopping.sizes.vanity",
     "any": ["vanity sizing", "vanity sizes", "vanity size", "sizes keep getting bigger", "sizes getting bigger",
             "sizes have changed", "sizes changed", "smaller size than i used to", "a smaller size at",
             "smaller size in some stores", "fit a smaller size", "fit into a smaller size", "different size at every store",
             "different size in every store", "different size in each store", "different sizes in different stores"],
     "answers": ["Vanity sizing is brands cutting clothes bigger while keeping the smaller number on the label, "
                 "because shoppers like fitting into a 6. It's why a women's US 8 today would have been about a 14 "
                 "in the 1950s, and why your size can swing two numbers between brands. Go by your measurements "
                 "and each brand's own chart, not the label."],
     "ask": ""},
]
