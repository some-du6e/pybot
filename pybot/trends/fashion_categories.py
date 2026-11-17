"""Fashion categories that had no trend row and got the generic "styles that keep coming back" list or
another row: streetwear, formal and evening wear, vintage, office wear, light spring jackets (not wool
winter coats), sandals (not ballet flats), date-night and graduation outfits (not party ideas) and
kids' clothes."""

TRENDS = [
    {"id": "fashion.streetwear", "rank": 2,
     "any": ["streetwear", "street wear", "street style", "street fashion", "skate style", "skater style",
             "hypebeast"],
     "answer": "Lately streetwear has gone baggy and retro: wide-leg cargo and carpenter pants, heavyweight boxy "
               "tees and hoodies, vintage sports jerseys, workwear jackets like Carhartt's, and retro sneakers such "
               "as Adidas Sambas, New Balance 550s and Nike Dunks, with Stussy, Aime Leon Dore, Corteiz and "
               "Supreme among the big names. Big silhouettes with clean sneakers are the core look."},
    {"id": "fashion.formal_wear", "rank": 2,
     "any": ["formal wear", "formalwear", "evening wear", "eveningwear", "evening gown*", "formal gown*",
             "formal dress*", "ball gown*", "gowns", "black tie fashion", "tuxedo*"],
     "not": ["wedding dress*", "bridal", "prom", "rent*"],
     "answer": "Lately formal wear is sleek and a little dramatic: column gowns in satin or crepe, off-the-shoulder "
               "and corset-style bodices, capes and long sleeves, in deep jewel tones, metallics or classic black. "
               "For men, black or midnight-blue tuxedos, velvet dinner jackets and double-breasted cuts lead, with "
               "a patterned bow tie for creative black tie."},
    {"id": "fashion.vintage_trends", "rank": 2,
     "any": ["vintage fashion", "vintage clothing", "vintage clothes", "vintage style", "vintage pieces",
             "retro fashion", "retro style", "retro clothes", "thrifted clothes", "thrift fashion",
             "secondhand fashion", "second hand fashion"],
     "answer": "Lately the big vintage finds are Y2K and 90s pieces like low-rise jeans, slip dresses, baby tees and "
               "track jackets, 70s suede and flares, old band and sports tees, Levi's 501s and well-worn leather "
               "jackets. Mixing one vintage piece with modern basics keeps it from looking like a costume."},
    {"id": "fashion.office_wear", "rank": 2,
     "any": ["office wear", "office fashion", "office style", "office outfit*", "office clothes", "work outfit*",
             "work clothes", "clothes for work", "outfits for work", "workplace fashion", "corporate fashion",
             "business casual", "business attire", "professional clothes", "professional attire", "work fashion"],
     "answer": "Lately office style is relaxed but polished: wide-leg and pleated trousers, oversized or softly "
               "tailored blazers, fine knits and polo-collar sweaters, crisp striped shirts, and loafers or ballet "
               "flats instead of heels, in navy, gray, cream and chocolate brown. A blazer over a knit with wide "
               "trousers is the easy formula."},
    {"id": "fashion.light_jackets", "rank": 2,
     "any": ["spring jacket*", "spring coat*", "light jacket*", "lightweight jacket*", "transitional jacket*",
             "transition jacket*", "summer jacket*", "jacket for spring", "jackets for spring", "coat for spring",
             "jacket for summer"],
     "answer": "Lately the big light jackets are suede and leather bombers, cropped trench coats, chore and barn "
               "jackets with corduroy collars, denim jackets and quilted liner jackets, in tan, olive, brown and "
               "washed black. A trench or a suede jacket works over almost any spring outfit."},
    {"id": "fashion.sandal_trends", "rank": 3,
     "any": ["sandal", "sandals", "slides", "flip flops", "espadrille*", "fisherman sandal*"],
     "not": ["water slide*", "playground", "slides for", "powerpoint", "presentation*"],
     "answer": "Lately the big sandals are fisherman sandals, slim strappy flats, thong sandals, chunky footbed "
               "styles like Birkenstock's Arizona, sporty pairs from Teva and Chaco, and slim slides, with espadrille "
               "wedges for dressier days. A flat leather sandal in tan or black goes with almost everything."},
    {"id": "fashion.date_night", "rank": 2,
     "any": ["date night outfit*", "date outfit*", "outfit for a date", "outfits for a date", "date night look*",
             "date night clothes", "date night fashion", "date night style*", "first date outfit*",
             "outfit for date night", "outfits for date night"],
     "answer": "Lately the big date-night looks are a satin slip skirt or dress with a fitted knit, dark straight "
               "jeans with a silky top or crisp shirt, a cropped leather jacket, and loafers, ballet flats or "
               "simple heels; for men, dark jeans or trousers with a knit polo or an open-collar shirt and clean "
               "leather shoes."},
    {"id": "fashion.graduation_outfits", "rank": 2,
     "any": ["graduation outfit*", "graduation dress*", "graduation clothes", "graduation look*", "graduation fashion",
             "outfit for graduation", "outfits for graduation", "dress for graduation", "grad outfit*",
             "grad dress*", "commencement outfit*"],
     "answer": "Lately the big graduation looks are white or cream dresses, a classic for the graduate, floral and "
               "pastel midis, satin slip dresses and smart jumpsuits, with block heels or flats you can walk in; "
               "for guys, light chinos or trousers with a linen or oxford shirt and loafers. Something light works "
               "best under the gown."},
    {"id": "fashion.kids", "rank": 3,
     "any": ["kids clothing", "kids clothes", "kids fashion", "children's clothing", "childrens clothing",
             "children's clothes", "childrens clothes", "children's fashion", "toddler clothes", "baby clothes",
             "clothes for kids", "clothes for my kids", "kid clothes"],
     "not": ["teen*", "tween*"],
     "answer": "Lately the big kids' looks are relaxed and comfy: wide-leg and baggy jeans, matching sweatsuits, "
               "graphic tees and hoodies, retro sneakers like New Balance and Adidas, and gender-neutral basics in "
               "earthy colors, from brands like Primary, Hanna Andersson, Zara Kids and H&M. Room to grow and easy "
               "washing matter more than trends."},
]
