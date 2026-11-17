"""Vintage clothing beyond where to buy it (wardrobe.vintage_where) and what each decade wore
(culture.decades): telling real vintage, styling it, cleaning it, vintage vs retro, labels to look for, the
eras people collect, and whether it's worth it. Each entry needs its ask plus "vintage" or "retro" and a
clothes word, so "retro games" and "vintage furniture" stay out. A plain "what's popular in vintage" keeps
the fashion.vintage topic tip.
"""

from ._shared import WEAR

VINTAGE = ["vintage", "retro"]
CLOTHES = WEAR + ["clothing", "clothes", "fashion", "dresses", "jacket*", "denim", "tee", "tees", "t shirt*",
                  "coat*", "sweater*", "shirt*", "skirt*", "handbag*", "purse*", "piece", "pieces", "wardrobe",
                  "outfit*", "style", "styles", "find", "finds", "thrift*"]
NOT = ["car", "cars", "furniture", "decor*", "home", "house", "wine", "guitar*", "camera*", "toys", "records",
       "vinyl", "video game*", "games", "gaming", "console*", "computer*", "watch", "watches", "jewelry", "photo*",
       "filter*", "font*", "poster*", "car show*"]

ENTRIES = [
    {"id": "fashion.vintage.authentic",
     "any": ["tell if", "tell whether", "know if", "know whether", "really vintage", "real vintage", "truly vintage",
             "actually vintage", "authentic*", "fake*", "date it", "date a", "how old it is", "identify", "spot real",
             "is it real"],
     "also": [VINTAGE, CLOTHES],
     "not": NOT,
     "answers": ["Check the label and the construction. A US care-instruction tag only became required in the "
                 "early 1970s, so no care tag hints at something older; a metal zip in the back or side of a dress "
                 "usually means before the late 1960s, when nylon zips took over; an ILGWU union label dates US-made "
                 "women's clothes to 1995 or before; "
                 "and single-stitch hems on T-shirts mean the mid-1990s or earlier. Worn-in fading and old "
                 "fonts on the label help too."]},

    {"id": "fashion.vintage.style",
     "any": ["how to style", "how do i style", "how can i style", "how should i style", "how to wear",
             "how do i wear", "how can i wear", "how should i wear", "wear vintage", "style vintage", "styling",
             "without looking", "costume", "old fashioned", "outdated", "modern", "mix vintage"],
     "also": [VINTAGE, CLOTHES],
     "not": NOT,
     "answers": ["Mix one vintage piece with modern basics so it looks like style, not a costume: a 70s suede "
                 "jacket over a plain tee and straight jeans, a 50s-style skirt with a simple knit and sneakers, or "
                 "a vintage band tee under a blazer. Keep the fit current, have anything boxy tailored, and skip "
                 "head-to-toe looks from one decade."]},

    {"id": "fashion.vintage.care",
     "any": ["clean*", "wash*", "care for", "take care", "smell*", "musty", "odor*", "odour*", "stain*", "store",
             "storing", "preserve*", "look after"],
     "also": [VINTAGE, CLOTHES],
     "not": NOT,
     "answers": ["Go gently: spot-test first, then hand-wash sturdy cotton, linen and polyester in cool water with a "
                 "mild detergent and dry it flat or in the shade. Take silk, wool, rayon, beaded and very old pieces "
                 "to a dry cleaner who handles vintage. For a musty smell, air it outside or mist it with equal parts "
                 "white vinegar or vodka and water, and store pieces on padded hangers or folded in acid-free "
                 "tissue."]},

    {"id": "fashion.vintage.define",
     "any": ["difference between vintage and retro", "vintage and retro", "retro and vintage", "vintage vs retro",
             "vintage versus retro", "vintage or retro", "what counts as vintage", "count as vintage",
             "counts as vintage", "considered vintage", "what is vintage", "how old", "define vintage",
             "definition of vintage", "vintage mean", "vintage means", "what does vintage", "antique"],
     "also": [VINTAGE, CLOTHES],
     "not": NOT,
     "answers": ["Clothing is usually called vintage once it's at least 20 years old, and antique at 100 or more, "
                 "while retro means a new piece made in an older style. So a real 1970s denim jacket is vintage, a "
                 "new jacket cut to look 70s is retro, and thrift just means secondhand of any age."]},

    {"id": "fashion.vintage.brands",
     "any": ["brand*", "label*", "designer*", "names to look for"],
     "also": [VINTAGE, CLOTHES],
     "not": NOT,
     "answers": ["Sought-after vintage labels include Levi's (especially 501s and trucker jackets), 90s Ralph "
                 "Lauren, Tommy Hilfiger and Champion, Carhartt workwear, Harley-Davidson and band tees, Burberry "
                 "trench coats, and designer pieces from Chanel, Yves Saint Laurent and Diane von Furstenberg, "
                 "whose 70s wrap dresses are classics."]},

    {"id": "fashion.vintage.era",
     "any": ["era", "eras", "decade", "decades", "time period", "which years"],
     "also": [VINTAGE, CLOTHES],
     "not": NOT,
     "answers": ["Lately the 1970s and 1990s are the most sought-after vintage eras: 70s suede, flares, prairie "
                 "dresses and leather jackets, and 90s denim, band tees, slip dresses and sportswear. 1950s and 60s "
                 "dresses with fitted waists and full skirts stay popular, and 80s pieces are loved for bold "
                 "blazers and statement shoulders."]},

    {"id": "fashion.vintage.worth",
     "any": ["worth it", "worth the money", "worth buying", "worth the price", "good investment", "investment",
             "so expensive", "expensive", "pricey", "benefits", "why buy", "why do people", "better than",
             "pros and cons", "sustainable"],
     "also": [VINTAGE, CLOTHES],
     "not": NOT,
     "answers": ["Often, yes: good vintage is usually better made than fast fashion, with sturdier fabric and "
                 "stitching, it's one of a kind, and buying it keeps clothes out of landfill. Prices vary a lot, so "
                 "thrift stores and estate sales are cheapest, curated shops charge more for cleaned, sorted pieces, "
                 "and designer and rare band pieces can even rise in value."]},
]
