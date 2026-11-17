"""Fashion: styles of items whose rows in fashion.py name brands ("I'm looking for a new watch. What
are some classic styles?" wants dress, diver and field watches, not Rolex and Casio), and single
jewelry pieces that the general jewelry row lumps together. Each row needs a style word, so brand
and "where to buy" asks keep the brand rows."""

STYLE = ["style", "styles", "types", "type of", "kinds", "kind of", "designs", "classic", "look", "looks",
         "cuts", "fits", "shapes", "silhouettes", "trend*", "trendy", "in fashion", "in style"]
NOT_BRAND = ["brand", "brands", "store*", "shop*", "where to buy", "where can i buy", "retailer*", "website*"]
NOT_WATCHING = ["movie*", "show*", "tv", "film*", "watch party", "watch list", "watchlist", "neighborhood watch",
                "night watch", "watch dog*", "watchdog*", "keep watch", "on watch", "to watch", "should i watch",
                "i watch", "we watch", "you watch", "watch a", "watch the", "watching", "smartwatch*",
                "smart watch*", "apple watch*", "fitness tracker*"]

LISTS = [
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
