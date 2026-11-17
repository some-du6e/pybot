"""Keeping a collection in order: storing, sorting, protecting and cataloging (format in
__init__.py). Display ideas stay with the hobbies.collecting topic in pybot/topics/leisure.py."""

COLLECTIONS = [
    {"id": "stamps",
     "names": ["stamp", "stamps", "philately", "philatelist", "philatelic"],
     "store": "Keep your stamps in a stockbook or a stamp album, sorted by country and then by year or theme, and "
              "handle them with stamp tongs rather than fingers. Use hingeless mounts for mint stamps, store albums "
              "upright somewhere cool and dry, and use a catalog like Scott or Stanley Gibbons to identify them.",
     "ask": "Do you collect a particular country or theme?"},
    {"id": "coins",
     "names": ["coin", "coins", "numismatics", "numismatist", "numismatic"],
     "store": "Hold coins by the edges and never clean them, since cleaning can wipe out much of their value. Store "
              "them in PVC-free flips, 2x2 holders or a coin album, sorted by country, denomination and date, "
              "somewhere cool and dry, and keep a simple list or spreadsheet of what you have.",
     "ask": "Do you focus on a particular country or era?"},
    {"id": "cards",
     "names": ["trading card", "trading cards", "pokemon cards", "pokemon card", "baseball cards", "sports cards",
               "football cards", "basketball cards", "hockey cards", "magic cards", "yugioh cards", "card collection",
               "tcg"],
     "store": "Put each card in a penny sleeve, and valuable ones in a toploader or semi-rigid holder. File the rest in "
              "side-loading, PVC-free 9-pocket binder pages or long storage boxes, sorted by set and card number, "
              "away from sunlight and damp, and track what you own in a spreadsheet or collection app.",
     "ask": ""},
    {"id": "vinyl",
     "names": ["vinyl", "vinyls", "records", "record collection", "vinyl records", "lps"],
     "store": "Store records upright, never stacked flat, in anti-static inner sleeves and plastic outer sleeves, on "
              "sturdy shelves (cube shelves like the IKEA Kallax fit LPs perfectly), away from heat and sunlight. "
              "Sort them by artist or genre, and catalog them for free on Discogs.",
     "ask": ""},
    {"id": "comics",
     "names": ["comics", "comic books", "comic book", "comic", "manga"],
     "store": "Bag and board each comic with acid-free backing boards and polypropylene or Mylar bags, then file them "
              "upright in comic boxes by title and issue number, somewhere cool, dry and dark. Keep key issues apart, "
              "and track your collection in a spreadsheet or an app like League of Comic Geeks.",
     "ask": ""},
    {"id": "toys",
     "names": ["toys", "vintage toys", "action figures", "action figure", "funko pops", "funko", "figurines",
               "dolls", "diecast", "die cast", "model cars", "hot wheels", "lego sets"],
     "store": "Sort toys by line, series or era into clear, labeled bins with dividers, keep boxed pieces upright and "
              "out of sunlight, and bag small accessories with the figure they belong to. Glass cabinets like the "
              "IKEA Detolf keep displayed pieces dust-free, and a photo inventory helps for insurance.",
     "ask": ""},
    {"id": "rocks",
     "names": ["rocks", "minerals", "crystals", "fossils", "gems", "gemstones", "rock collection", "shells",
               "seashells"],
     "store": "Keep specimens in egg cartons or compartment boxes (tackle or bead boxes work well), each with a small "
              "label saying what it is and where and when you found it. Wrap fragile pieces in tissue, keep "
              "colorful minerals out of sunlight so they don't fade, and number each piece to match a notebook.",
     "ask": ""},
    {"id": "postcards",
     "names": ["postcards", "postcard"],
     "store": "Store postcards upright in acid-free archival sleeves, in a postcard album or a box with dividers by "
              "country, place or theme, away from sunlight and damp. Note the date and sender on each sleeve, not on "
              "the card.",
     "ask": ""},
    {"id": "sneakers",
     "names": ["sneakers", "sneaker", "trainers", "shoe collection", "jordans"],
     "store": "Keep sneakers in their boxes or in clear drop-front boxes, stuffed with acid-free paper or shoe trees, "
              "somewhere cool, dry and dark, with silica gel packs to keep moisture out. Label the boxes, and rotate "
              "pairs you wear so the soles don't crumble from sitting unworn for years.",
     "ask": ""},
    {"id": "books",
     "names": ["books", "book collection", "first editions", "rare books"],
     "store": "Shelve books upright, not packed too tight, out of direct sunlight and away from damp walls, and sort "
              "them by genre, author or series. Protect dust jackets with clear covers, and catalog them in a free "
              "app like LibraryThing or StoryGraph.",
     "ask": ""},
    {"id": "any",
     "generic": True,
     "names": [],
     "store": "Sort your collection into categories that make sense to you, such as type, era, theme or value, and "
              "give each its own labeled box, binder or shelf. Keep a simple inventory in a spreadsheet or app with a "
              "photo of each piece, and store everything away from sunlight, heat and damp.",
     "ask": "What do you collect?"},
]
