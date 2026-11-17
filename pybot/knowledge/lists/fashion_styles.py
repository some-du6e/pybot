"""Fashion: styles of items whose rows in fashion.py name brands ("I'm looking for a new watch. What
are some classic styles?" wants dress, diver and field watches, not Rolex and Casio), and single
jewelry pieces that the general jewelry row lumps together. Each style row needs a style word, so
brand and "where to buy" asks keep the brand rows. Also accessories per season ("What are some
popular summer accessories?"), cocktail dresses and resort wear; their "right now" asks are rows in
pybot/trends/fashion_occasions.py."""

STYLE = ["style", "styles", "types", "type of", "kinds", "kind of", "designs", "classic", "look", "looks",
         "cuts", "fits", "shapes", "silhouettes", "trend*", "trendy", "in fashion", "in style"]
NOT_BRAND = ["brand", "brands", "store*", "shop*", "where to buy", "where can i buy", "retailer*", "website*"]
NOT_WATCHING = ["movie*", "show*", "tv", "film*", "watch party", "watch list", "watchlist", "neighborhood watch",
                "night watch", "watch dog*", "watchdog*", "keep watch", "on watch", "to watch", "should i watch",
                "i watch", "we watch", "you watch", "watch a", "watch the", "watching", "smartwatch*",
                "smart watch*", "apple watch*", "fitness tracker*"]

ACCESSORIES = ["accessories", "accessory"]
NOT_ACC = ["phone", "phones", "laptop*", "car", "cars", "camera*", "kitchen", "bathroom", "gaming", "console*",
           "dog*", "cat*", "pet*", "bike*", "home", "decor*", "hair accessor*"]

LISTS = [
    {"id": "fashion.accessories_summer", "any": ACCESSORIES, "not": NOT_ACC,
     "also": [["summer", "summertime", "hot weather", "warm weather", "beach", "vacation"]],
     "answers": ["Popular summer accessories are straw and bucket hats, sunglasses, woven or raffia bags and totes, "
                 "slides and strappy sandals, lightweight silk scarves, and layered gold jewelry with shells or "
                 "pearls. A straw bag and a good pair of sunglasses do the most work."]},
    {"id": "fashion.accessories_winter", "any": ACCESSORIES, "not": NOT_ACC,
     "also": [["winter", "cold weather", "snow"]],
     "answers": ["Popular winter accessories are chunky knit and wool scarves, beanies and earmuffs, leather or "
                 "knit gloves, warm wool socks and lined boots, plus gold jewelry to brighten dark coats. A big scarf "
                 "in camel, cream or plaid does the most for a winter outfit."]},
    {"id": "fashion.accessories_fall", "any": ACCESSORIES, "not": NOT_ACC, "also": [["fall", "autumn"]],
     "answers": ["Popular fall accessories are suede and leather bags in brown or burgundy, wool berets and fedoras, "
                 "plaid and blanket scarves, ankle, Chelsea and knee-high boots, and chunky gold jewelry. A brown "
                 "suede bag or a plaid scarf makes an outfit feel autumnal at once."]},
    {"id": "fashion.accessories_spring", "any": ACCESSORIES, "not": NOT_ACC, "also": [["spring", "springtime"]],
     "answers": ["Popular spring accessories are silk scarves, ballet flats and loafers, bags in pastels and soft "
                 "neutrals, hair clips and bows, pearl and charm jewelry, and light sunglasses. A silk scarf tied on "
                 "a bag or in your hair is the easiest update."]},
    {"id": "fashion.cocktail_dress_styles",
     "any": ["cocktail dress*", "party dress*", "evening dress*", "semi formal dress*"],
     "not": ["wedding dress*", "bridal"],
     "answers": ["Popular cocktail dress styles are the sheath, A-line and fit-and-flare cuts, slip dresses, wrap "
                 "dresses, one-shoulder and halter styles and fitted bodycon minis, in satin, crepe, velvet or "
                 "sequins. A knee-length or midi sheath in black or a jewel tone suits almost any cocktail event."]},
    {"id": "fashion.resort_wear",
     "any": ["resort wear", "resortwear", "resort clothes", "resort outfit*", "vacation outfit*", "vacation clothes",
             "beachwear", "beach wear", "beach outfit*", "beach clothes", "cruise wear", "cruise outfit*"],
     "answers": ["Resort wear staples are linen shirts and trousers, flowy maxi dresses and sundresses, kaftans and "
                 "crochet cover-ups, a swimsuit with a matching sarong, light shorts, espadrilles or sandals, a "
                 "wide-brim straw hat and a woven tote. Keep it to one color palette so everything mixes."]},
    {"id": "fashion.watch_styles",
     "any": ["watch", "watches", "wristwatch*", "timepiece*", "new watch", "a watch", "good watch", "nice watch",
             "first watch", "watch for men", "watch for women"],
     "also": [STYLE],
     "not": NOT_BRAND + NOT_WATCHING,
     "answers": ["The classic watch styles are the dress watch (thin, with a simple dial and a leather strap), the diver "
                 "(water-resistant with a rotating bezel), the rugged field watch, the chronograph with stopwatch "
                 "dials, the pilot watch and the steel sports watch on a bracelet. A simple dress watch or a steel "
                 "diver goes with almost everything."]},
    {"id": "fashion.sneaker_styles",
     "any": ["sneaker*", "trainers", "tennis shoe*", "casual shoe*", "everyday shoe*"],
     "also": [STYLE + ["models", "stylish", "cool", "cute"]],
     "not": NOT_BRAND + ["running", "run", "gym", "workout*", "athletic", "basketball", "hiking", "trail*",
                         "walking all day", "standing all day", "plantar", "flat feet", "kids", "toddler*"],
     "answers": ["Popular sneaker styles are clean white leather low-tops like the Adidas Stan Smith and Nike Air Force "
                 "1, retro runners like the New Balance 550 and 990, slim terrace styles like the Adidas Samba and "
                 "Gazelle, canvas classics like Converse Chucks and Vans Old Skool, and chunky dad sneakers. A white "
                 "leather low-top goes with almost everything."]},
    {"id": "fashion.tee_styles",
     "any": ["t shirt*", "tshirt*", "tees", "tee shirt*", "basic tee*", "plain tee*"],
     "also": [STYLE + ["necklines"]],
     "not": NOT_BRAND + ["golf", "design*", "print*", "custom*", "slogan*", "make my own", "business"],
     "answers": ["Popular T-shirt styles are the classic crew neck, V-necks, boxy and oversized fits, heavyweight "
                 "cotton tees, pocket tees, long-sleeve tees, henleys, ringer tees and vintage-wash graphic and band "
                 "tees. A plain crew neck in heavy cotton, in white, black or gray, is the most versatile."]},
    {"id": "fashion.earring_styles",
     "any": ["earring", "earrings"],
     "not": NOT_BRAND + ["pierc*", "infect*", "allerg*", "clean*", "sensitive", "lost", "back", "backs"],
     "answers": ["Popular earring styles are small gold or silver hoops, chunky gold hoops, diamond or pearl studs, "
                 "huggies that hug the lobe, ear cuffs and climbers, and drop or dangle earrings for evenings. Small "
                 "gold hoops or simple studs go with almost everything."]},
    {"id": "fashion.necklace_styles",
     "any": ["necklace", "necklaces"],
     "not": NOT_BRAND + ["tangl*", "clean*", "tarnish*", "broken", "clasp*", "allerg*", "length for"],
     "answers": ["Popular necklace styles are dainty gold chains for layering, pendant and initial necklaces, pearl "
                 "strands, chokers, chunky chain links, tennis necklaces and longer lariats. A fine 16- to 18-inch "
                 "gold chain with a small pendant is the easiest everyday piece."]},
    {"id": "fashion.bracelet_styles",
     "any": ["bracelet", "bracelets"],
     "not": NOT_BRAND + ["fitness", "tracker*", "medical", "clean*", "tarnish*", "broken", "clasp*", "allerg*",
                         "friendship bracelet*", "make a bracelet", "make bracelets", "diy"],
     "answers": ["Popular bracelet styles are tennis bracelets, gold chain and link bracelets, bangles and cuffs, "
                 "beaded and charm bracelets, and leather or cord bracelets for men. Stacking a few thin pieces "
                 "beside a watch is the easy way to wear them."]},
]
