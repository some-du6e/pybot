"""Fashion rows for dressing up and getting away: cocktail and party dresses, resort and vacation wear,
and accessories, overall and per season. "I'm looking for a new cocktail dress. What styles are
popular right now?" is a dress, not a drink (food.cocktails keeps clothes words out), and "What
accessories are trending this summer?" gets straw bags and sunglasses, not the general list."""

_SUMMER = ["summer", "summertime", "hot weather", "warm weather", "beach", "vacation"]
_WINTER = ["winter", "cold weather", "snow", "holiday season"]
_FALL = ["fall", "autumn"]
_SPRING = ["spring", "springtime"]
_ACCESSORIES = ["accessories", "accessory", "accessorize", "accessorizing", "accessorise"]
_NOT_ACC = ["phone", "phones", "laptop*", "car", "cars", "camera*", "kitchen", "bathroom", "gaming", "console*",
            "dog*", "cat*", "pet*", "bike*", "home", "decor*", "hair accessor*"]

TRENDS = [
    {"id": "fashion.cocktail_dresses", "rank": 2,
     "any": ["cocktail dress*", "party dress*", "evening dress*", "cocktail attire", "semi formal dress*",
             "dress for a cocktail party", "dress for a party", "holiday party dress*", "going out dress*"],
     "not": ["wedding dress*", "bridal", "dress code"],
     "colors": "Lately the big cocktail dress colors are classic black, deep red and burgundy, emerald and cobalt, "
               "with metallics and sequins for evening and soft pastels for daytime parties.",
     "answer": "Lately the big cocktail dresses are sleek satin slip dresses, one-shoulder and halter necklines, "
               "structured minis, corset-style bodices, and sequins or velvet for evening, in bold colors like "
               "red, cobalt and emerald. A well-cut black or jewel-tone midi with heels works for almost any "
               "cocktail event."},

    {"id": "fashion.resort_wear", "rank": 2,
     "any": ["resort wear", "resortwear", "resort fashion", "resort style", "resort clothes", "resort outfit*",
             "vacation outfit*", "vacation clothes", "vacation wardrobe", "vacation fashion", "holiday wardrobe",
             "beach outfit*", "beachwear", "beach wear", "beach clothes", "beach fashion", "cruise wear",
             "cruise outfit*", "tropical vacation outfit*"],
     "answer": "Lately the big resort looks are matching linen sets, crochet and knit cover-ups, flowy maxi dresses "
               "and kaftans, bold tropical prints alongside crisp white, wide-leg linen trousers, raffia bags and "
               "oversized straw hats. A linen set you can wear together or apart packs the most outfits."},

    {"id": "fashion.accessories_summer", "rank": 2, "any": _ACCESSORIES, "also": [_SUMMER], "not": _NOT_ACC,
     "answer": "For summer, the big accessories lately are straw and bucket hats, oversized or slim retro "
               "sunglasses, woven and raffia bags, slides and strappy sandals, silk scarves tied in the hair, and "
               "layered gold jewelry with shells and pearls. A straw bag and a good pair of sunglasses do the most "
               "work."},
    {"id": "fashion.accessories_winter", "rank": 2, "any": _ACCESSORIES, "also": [_WINTER], "not": _NOT_ACC,
     "answer": "For winter, the big accessories lately are chunky knit and oversized wool scarves, slouchy beanies "
               "and earmuffs, leather gloves lined with cashmere, shearling and faux fur trims, and lug-sole boots, "
               "with gold jewelry to brighten dark coats. A big scarf in camel, cream or plaid does the most."},
    {"id": "fashion.accessories_fall", "rank": 2, "any": _ACCESSORIES, "also": [_FALL], "not": _NOT_ACC,
     "answer": "For fall, the big accessories lately are suede and leather bags in brown and burgundy, wool berets "
               "and fedoras, plaid and blanket scarves, knee-high and Chelsea boots, and chunky gold jewelry. A "
               "brown suede bag or a plaid scarf makes an outfit feel autumnal at once."},
    {"id": "fashion.accessories_spring", "rank": 2, "any": _ACCESSORIES, "also": [_SPRING], "not": _NOT_ACC,
     "answer": "For spring, the big accessories lately are silk scarves, ballet flats and Mary Janes, bags in "
               "pastels and soft neutrals, bows and hair clips, pearl and charm jewelry, and slim retro "
               "sunglasses. A silk scarf tied on a bag or in your hair is the easiest update."},
    # "What are some must-have accessories for women?" wants lasting basics (fashion.goal.accessories_essentials)
    {"id": "fashion.accessories", "rank": 2, "any": _ACCESSORIES,
     "not": _NOT_ACC + ["must have", "must haves", "essential*", "every woman", "every man", "basic*", "staple*"],
     "answer": "Lately the big accessories are bag charms, silk scarves tied on bags or in the hair, chunky gold "
               "hoops and layered necklaces, slim retro sunglasses, slouchy suede bags and skinny belts over coats "
               "and dresses. One statement piece, like bold earrings or a bright bag, lifts a simple outfit."},
]
