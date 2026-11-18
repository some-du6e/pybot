"""Pairing and styling asks the broad entries answer generically: shoes for a dress of a named color, boots
with a dress or with a cut of jeans (yes/no asks get a yes first), a pocket square next to a tie, where a
tie bar goes, a shirt collar under a sweater, carrying summer dresses into fall and whether a trend suits
you. Also the most sustainable fabrics, why an automatic watch stops, dinner at a resort, brands that look
expensive for less and whether celebrity labels are worth it.
"""

from ._shared import colors_in, garment_color, has_phrase

DRESS = ["dress", "dresses", "gown", "gowns", "frock", "sundress", "midi", "maxi"]

# Shoes for a dress, by the dress's color (canonical names from _shared._COLORS).
_DRESS_SHOES = {
    "red": "With a red dress, nude or black heels are the classic picks: nude lengthens the leg and lets the red "
           "stand out, black adds drama for evening. Gold or metallic sandals look festive and leopard print is a "
           "fun twist; skip shoes in a slightly different red, which looks like a near miss.",
    "navy": "Navy is easy to pair: nude or blush heels keep it soft, silver or gold metallics dress it up for "
            "evening, and burgundy, emerald or red shoes add a confident pop. Black works too, and tan sandals suit "
            "a daytime event.",
    "green": "Nude, gold and tan shoes suit a green dress best, and black looks sharp with a deep emerald for "
             "evening. For a pop, try blush pink or burgundy; with olive or sage, tan sandals or brown leather keep "
             "it earthy.",
    "white": "Nude, tan or metallic shoes keep a white dress light and fresh, pastels look sweet for daytime, and "
             "a bold red or cobalt pair makes a statement. Black works for evening contrast but can look heavy in "
             "summer.",
    "pink": "Nude, silver and white shoes suit a pink dress, and gold works with warmer pinks; for contrast, try "
            "navy, red or burgundy. Black is fine for evening with hot pink but heavy with soft blush.",
    "blue": "Nude, silver and white shoes suit a blue dress, tan sandals work for daytime, and for contrast try "
            "red, yellow or blush pink. Black pairs well with cobalt and royal blue for evening.",
    "yellow": "Nude, tan and white shoes keep a yellow dress bright and summery, gold sandals dress it up, and "
              "cobalt or gray makes a fun contrast. Black can look harsh with pastel yellow but works with mustard.",
    "purple": "Silver, nude and black shoes suit a purple dress, gold flatters plum and deep violet, and gray or "
              "soft pink pairs nicely with lavender and lilac.",
    "burgundy": "Nude, black and gold heels suit burgundy best, leopard print or blush pink make a softer pairing, "
                "and oxblood or wine-colored shoes give a sleek monochrome look.",
    "gray": "Black, silver or nude heels suit a gray dress, and burgundy, blush pink or cobalt shoes bring it to "
            "life.",
    "charcoal": "Black, silver or nude heels suit a charcoal dress, and burgundy, blush pink or cobalt shoes bring "
                "it to life.",
    "orange": "Nude, tan and gold go best with orange, coral or rust, white suits daytime, and navy or cobalt "
              "makes a bold contrast.",
    "tan": "Nude, brown or black shoes suit a beige or camel dress, and burgundy, white or metallic heels add "
           "interest.",
    "brown": "Tan, nude, gold and burgundy suit a brown dress, and cream or white keep it fresh.",
    "black": "Almost anything goes with black: black heels for a sleek look, nude to lengthen the leg, gold or "
             "silver metallics for evening, or red, cobalt or leopard print for a pop.",
}
COLOR_WORDS = ["navy", "navy blue", "dark blue", "midnight blue", "charcoal", "gray", "grey", "silver", "black",
               "brown", "chocolate", "tan", "camel", "beige", "taupe", "white", "off white", "cream", "ivory",
               "olive", "sage", "emerald", "green", "mint", "burgundy", "maroon", "wine red", "oxblood", "red",
               "scarlet", "pink", "hot pink", "blush", "fuchsia", "mustard", "yellow", "purple", "lavender",
               "lilac", "violet", "plum", "orange", "rust", "terracotta", "coral", "peach", "blue", "light blue",
               "royal blue", "cobalt", "baby blue"]


SHOE_NAMES = ["shoes", "shoe", "heels", "pumps", "sandals", "flats", "booties", "wedges", "stilettos", "mules"]


def _dress_shoes(turn, ctx):
    c = garment_color(turn, DRESS)
    if not c:
        c = (colors_in(turn) or [""])[0]
        if c and c == garment_color(turn, SHOE_NAMES):
            return ""   # "Do black shoes go with my dress?" names the shoes' color, not the dress's
    return _DRESS_SHOES.get(c, "")


def _yes(turn, text):
    return ("Yes, " + text[0].lower() + text[1:]) if turn.qtype == "yesno" else text


_BOOTS_KNEE = ("Knee-high boots look great with a dress or skirt: with a midi, let the hem overlap the top of the "
               "boot so no gap shows, and with a mini or knee-length dress leave a little leg or tights between "
               "them. Sleek leather suits dressier styles, suede or slouchy boots suit knits.")
_BOOTS_COMBAT = ("Chunky combat boots with a floaty midi, slip or floral dress is a classic mix of soft and tough; "
                 "leave a gap of leg or tights between hem and boot, and a denim or leather jacket ties it "
                 "together.")
_BOOTS_COWBOY = ("Cowboy boots look great with a flowy midi, a mini or a sundress, the classic country-concert "
                 "look; let a little leg show above the boot and keep the rest simple, like a denim jacket.")
_BOOTS_ANKLE = ("Ankle boots look great with a midi or knee-length dress: leave a little leg or tights showing "
                "between the hem and the boot, and slim, slightly heeled or sock-style boots keep the look light. "
                "Chunkier boots suit a short or flowy dress, and with a maxi the hem can cover the top of the boot.")


def _boots_dress(turn, ctx):
    if has_phrase(turn, ["knee high", "knee boots", "tall boots", "over the knee", "riding boots", "thigh high"]):
        return _yes(turn, _BOOTS_KNEE)
    if has_phrase(turn, ["combat boots", "doc martens", "dr martens", "docs", "lug sole", "chunky boots"]):
        return _yes(turn, _BOOTS_COMBAT)
    if has_phrase(turn, ["cowboy boots", "western boots", "cowgirl boots"]):
        return _yes(turn, _BOOTS_COWBOY)
    return _yes(turn, _BOOTS_ANKLE)


_JEANS_SKINNY = ("Almost any boot works with skinny jeans: tuck them into knee-high riding or over-the-knee boots, "
                 "or wear ankle or Chelsea boots with the hem just grazing the top or cuffed once. Combat boots and "
                 "heeled booties suit them too.")
_JEANS_WIDE = ("Flared, bootcut and wide-leg jeans go over the boot: heeled ankle boots or pointed booties keep "
               "the leg line long, with the hem almost touching the floor, and cowboy boots suit a bootcut. Chunky "
               "lug-sole boots work with baggier fits.")
_JEANS_STRAIGHT = ("Straight and cropped jeans look best with ankle or Chelsea boots, the hem just touching the "
                   "top of the boot or cuffed once to show a sliver of ankle; lug-sole and combat boots work too.")
_JEANS_ANY = ("Ankle and Chelsea boots go with most jeans, the hem just touching the top of the boot or cuffed "
              "once; tuck skinny jeans into knee-high boots, and let flared or bootcut jeans fall over heeled "
              "boots.")


def _boots_jeans(turn, ctx):
    if has_phrase(turn, ["skinny", "slim", "jeggings", "tuck", "tucked", "tucking"]):
        return _yes(turn, _JEANS_SKINNY)
    if has_phrase(turn, ["flare", "flared", "flares", "bootcut", "boot cut", "wide", "wide leg", "baggy",
                         "bell bottoms"]):
        return _yes(turn, _JEANS_WIDE)
    if has_phrase(turn, ["straight", "straight leg", "cropped", "mom", "boyfriend", "ankle length"]):
        return _yes(turn, _JEANS_STRAIGHT)
    return _yes(turn, _JEANS_ANY)


_SUSTAINABLE = ("Linen and hemp are among the greenest fabrics, needing little water or pesticide, followed by "
                "organic cotton, Tencel lyocell (made in a closed loop that recycles its solvent) and recycled "
                "polyester or nylon. Conventional cotton is thirsty and virgin polyester is made from oil and sheds "
                "microplastics, though buying fewer, longer-lasting pieces matters more than any one fiber.")
_BAMBOO = ("Bamboo grows fast with little water or pesticide, but most bamboo fabric is a viscose made with harsh "
           "solvents, so it's only as green as the factory. Look for bamboo lyocell or an FSC or OEKO-TEX label; "
           "linen, hemp and organic cotton are surer bets.")


def _sustainable(turn, ctx):
    return _BAMBOO if has_phrase(turn, ["bamboo"]) else _SUSTAINABLE


ENTRIES = [
    {"id": "fashion.pair.shoes_dress_color",
     "any": ["shoes", "shoe", "heels", "pumps", "sandals", "flats", "footwear", "booties", "wedges", "stilettos",
             "mules"],
     "also": [DRESS, COLOR_WORDS],
     "not": ["color dress", "colour dress", "what dress", "which dress", "dress shoes", "dress shoe", "socks",
             "clean*", "wash*", "stretch*", "break in", "size", "sizes", "hurt*", "pain", "suit", "suits", "tuxedo",
             "tux", "wall", "walls", "paint*", "room", "bedroom"],
     "weight": 0.15,   # outranks the color-blind fashion.style.shoes_with line for dresses
     "ask": "",
     "answers": [_dress_shoes]},

    {"id": "fashion.pair.boots_with_dress",
     "any": ["ankle boots", "ankle boot", "booties", "knee high boots", "knee boots", "tall boots",
             "over the knee boots", "riding boots", "combat boots", "cowboy boots", "western boots",
             "chelsea boots", "doc martens", "dr martens", "boots"],
     "also": [DRESS + ["mini", "skirt", "skirts", "sundresses", "slip dress", "sweater dress"],
              ["with", "wear", "wearing", "pair", "paired", "style", "styling", "look"]],
     "not": ["suit", "jeans", "pants", "trousers", "leggings", "clean*", "wash*", "waterproof*", "break in",
             "size", "sizes", "hurt*", "snow", "hiking", "work boots", "dress code", "rain boots", "dress boots",
             "dress boot"],
     "weight": 0.15,   # a plain "boots" ask must outrank the color-blind fashion.style.shoes_with line
     "ask": "",
     "answers": [_boots_dress]},

    {"id": "fashion.pair.boots_with_jeans",
     "any": ["boots", "boot", "booties", "chelsea boots", "ankle boots", "knee high boots", "combat boots",
             "cowboy boots"],
     "also": [["jeans", "denim", "jean", "jeggings"],
              ["skinny", "straight", "wide", "bootcut", "boot cut", "flare", "flared", "flares", "mom", "baggy",
               "cropped", "slim", "wide leg", "go with", "goes with", "wear with", "look good with", "pair",
               "tuck*", "with jeans", "with my jeans"]],
     "not": ["clean*", "wash*", "waterproof*", "break in", "size", "sizes", "hurt*", "stretch*", "boot camp",
             "boot up", "reboot", "computer", "laptop", "car boot", "trunk", "jean jacket", "denim jacket"],
     "weight": 0.1,
     "ask": "",
     "answers": [_boots_jeans]},

    {"id": "fashion.style.pocket_square_tie",
     "any": ["pocket square", "pocket squares", "pocket handkerchief", "pocket hanky", "handkerchief", "hanky"],
     "also": [["match*", "same", "coordinat*", "complement*", "go with", "goes with", "clash*"],
              ["tie", "ties", "necktie", "neckties", "bow tie", "bow ties"]],
     "weight": 0.1,
     "ask": "",
     "answers": ["Don't match them exactly: a pocket square in the same fabric as the tie looks like a boxed set. "
                 "Pick up a secondary color from the tie, choose a different pattern or texture, or go with a "
                 "plain white linen square in a straight fold, which works with any tie and suit."]},

    {"id": "fashion.style.tie_bar",
     "any": ["tie bar", "tie bars", "tie clip", "tie clips", "tie clasp", "tie clasps", "tie pin", "tie pins",
             "tie tack"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Place a tie bar between the third and fourth buttons of your shirt, roughly mid-chest and level "
                 "with the floor, and clip it through both blades of the tie and the shirt placket so it actually "
                 "holds the tie in place. It should be narrower than the tie, about three quarters of its width, "
                 "and it works best with a suit or blazer rather than a vest, which hides it."]},

    {"id": "fashion.style.collar_under_sweater",
     "any": ["collar", "collars", "collared shirt", "collared shirts", "button down", "button downs", "button up",
             "dress shirt", "oxford shirt", "shirt under"],
     "also": [["sweater", "sweaters", "jumper", "jumpers", "crew neck", "crewneck", "v neck", "cardigan",
               "cardigans", "pullover", "knit", "knits", "quarter zip"]],
     "not": ["dog*", "cat*", "pet*", "collarbone*", "flea*", "blue collar", "white collar", "pill*", "shrink*",
             "wash*", "clean*", "moth*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Pick a thin, close-fitting knit like merino so the shirt doesn't bunch, and a button-down collar "
                 "or a shirt with collar stays so the points stay put. Under a crew neck, smooth the collar flat "
                 "with the points tucked just under the neckline; under a V-neck, let the points rest inside the "
                 "V, and let the shirt cuffs show a little past the sleeves."]},

    {"id": "fashion.style.summer_into_fall",
     "any": ["into fall", "into autumn", "into winter", "for fall", "for autumn", "transition*", "cooler weather",
             "colder weather", "cooler months", "colder months", "chilly weather", "when it gets cold",
             "when it gets colder", "when it gets cool", "when it gets cooler", "year round", "all year"],
     "also": [["summer dress", "summer dresses", "sundress", "sundresses", "slip dress", "slip dresses", "dresses",
               "dress", "floral dress", "maxi dress", "skirt", "skirts", "summer clothes", "summer wardrobe",
               "summer pieces", "summer outfits"],
              ["summer", "sundress", "sundresses", "slip dress", "slip dresses", "strappy", "sleeveless", "linen",
               "floral", "florals"]],
     "not": ["dress code", "dress up", "dress down", "kid*", "baby*", "plant*", "garden*", "lawn*", "car", "dog*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Layer a fitted tee or thin turtleneck under slip and strappy dresses, or a chunky cardigan, denim "
                 "or leather jacket over them, and add opaque tights. Swap sandals for ankle boots, loafers or "
                 "knee-high boots and straw bags for leather; darker or richer florals carry into fall best."]},

    {"id": "fashion.style.trend_suits_me",
     "any": ["trying too hard", "try too hard", "suit me", "suits me", "work for me", "works for me", "right for me",
             "look good on me", "looks good on me", "pull off", "pull it off", "pull this off", "costume",
             "not really me", "not me"],
     "also": [["trend", "trends", "trendy", "trending", "fad", "fads"]],
     "not": ["hair*", "makeup", "glasses", "frames", "color*", "colour*", "job", "career", "dog*", "too old",
             "my age", "for my age"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Try it in one piece first, in a color and cut you already wear, and style it with your usual "
                 "basics: if you'd happily wear it three different ways and it fits your everyday life, it's yours. "
                 "If you keep adjusting it or feel like you're in a costume, skip it; the trends that suit you "
                 "usually echo shapes you already love."]},

    {"id": "fashion.material.sustainable",
     "any": ["sustainable", "most sustainable", "eco friendly", "environmentally friendly", "greenest",
             "better for the planet", "better for the environment", "kind to the planet", "low impact",
             "environmental impact", "carbon footprint", "eco"],
     "also": [["fabric", "fabrics", "material", "materials", "fiber", "fibers", "fibre", "fibres", "textile",
               "textiles", "cotton", "polyester", "linen", "hemp", "bamboo", "tencel", "lyocell", "viscose",
               "rayon"]],
     "not": ["furniture", "sofa", "couch", "rug*", "carpet*", "curtain*", "build*", "house", "home", "floor*",
             "insulation", "packaging", "diaper*", "nappies", "nappy", "straw*", "cup*", "bottle*", "food",
             "garden*", "car", "phone", "mattress*", "bedding", "sheets", "towel*", "wall*", "paint*", "kitchen",
             "bathroom", "green color", "olive green", "green dress", "green shirt"],
     "ask": "",
     "answers": [_sustainable]},

    {"id": "fashion.watch.automatic_stops",
     "any": ["stops", "stopped", "stopping", "keeps stopping", "stop working", "stops working", "stopped working",
             "died", "dies", "runs down", "ran down", "running slow", "runs slow", "losing time", "loses time",
             "lose time", "gaining time", "gains time", "runs fast", "power reserve", "wind it", "winding",
             "watch winder", "overnight"],
     "also": [["automatic", "automatics", "mechanical", "self winding", "kinetic"], ["watch", "watches",
                                                                                     "wristwatch"]],
     "ask": "",
     "answers": ["An automatic only winds while it's moving on your wrist, and most hold about 40 hours of power, so "
                 "a still desk day or a night on the nightstand can let it run down. Give the crown 20 to 40 turns "
                 "before you put it on, if your model hand-winds, or keep it on a watch winder; if it stops even "
                 "when worn every day, it's due for a service."]},

    {"id": "fashion.occasion.resort_dinner",
     "any": ["resort", "resorts", "all inclusive", "a la carte"],
     "also": [["dinner", "dinners", "restaurant", "restaurants", "dress code", "evening", "evenings", "a la carte",
               "night", "nights"],
              ["wear", "wearing", "dress", "dressed", "attire", "outfit", "outfits", "clothes", "pack", "bring",
               "dress code"]],
     "not": ["cruise*", "ski*", "kid*", "baby*", "toddler*"],
     "weight": 0.1,
     "ask": "",
     "answers": ["Resort restaurants usually ask for 'elegant casual' at dinner: for men, long trousers or smart "
                 "chinos, a collared shirt or a nice polo, and loafers or other closed-toe shoes; for women, a "
                 "sundress, a maxi skirt or a dressy jumpsuit with sandals. Shorts, tank tops, swimwear, flip-flops "
                 "and caps are often turned away at the a la carte restaurants, though the buffet is more relaxed."]},

    {"id": "fashion.shop.look_expensive",
     "any": ["look expensive", "looks expensive", "look more expensive", "expensive looking", "high end look",
             "look high end", "look luxe", "designer look", "dupe", "dupes", "designer prices", "without the price",
             "without paying", "affordable", "cheap", "cheaper", "budget", "inexpensive", "less expensive",
             "affordable alternative*", "high street"],
     "also": [["brand", "brands", "store", "stores", "shop", "shops", "label", "labels", "retailer", "retailers"],
              ["clothes", "clothing", "fashion", "stylish", "style", "designer", "wardrobe", "outfit", "outfits",
               "look", "pieces", "basics"]],
     "not": ["furniture", "decor", "home", "makeup", "skincare", "perfume*", "fragrance*", "phone*", "laptop*",
             "car", "cars", "wine", "kid*", "baby*", "toddler*", "grocer*", "food", "sustainab*", "ethical*",
             "eco", "worth", "fast fashion", "shein", "temu", "quality"],
     "ask": "",
     "answers": ["Uniqlo for merino, cashmere and basics, COS, Mango, Massimo Dutti and & Other Stories look far "
                 "pricier than they are, as do J.Crew and Banana Republic, and Quince for cashmere and silk. "
                 "Whatever the label, stick to natural fabrics, neutral colors and a good fit, and skip big "
                 "logos."]},

    {"id": "fashion.shop.celebrity_brand_worth",
     "any": ["worth it", "worth the money", "worth the price", "worth buying", "good quality", "quality",
             "overpriced", "paying for the name", "for the name", "just the name", "legit", "any good", "hype",
             "overrated"],
     "also": [["celebrity", "celebrities", "celeb", "celebs", "influencer", "influencers"],
              ["brand", "brands", "line", "lines", "label", "labels", "collection", "collections", "clothing",
               "fashion", "collab", "collabs", "merch"]],
     "not": ["perfume*", "fragrance*", "makeup", "skincare", "tequila", "wine", "food", "restaurant*", "book*",
             "movie*"],
     "ask": "",
     "answers": ["It depends on the label: The Row from the Olsen twins and Victoria Beckham are serious design "
                 "houses, and Skims gets good reviews for fabric and size range, but many celebrity and influencer "
                 "lines are licensing deals made in the same factories as fast fashion, with a markup for the name. "
                 "Judge each piece like any other: fabric content, stitching and reviews."]},
]
