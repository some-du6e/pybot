"""Keeping a collection in order: storing, sorting, protecting and cataloging (format in
__init__.py). Display ideas stay with the hobbies.collecting topic in pybot/topics/leisure.py.
`alone` names imply a collection by themselves ("my vinyl records", "old coins"); the other names
need a word like "collection" or "collector" in the message, since "records" or "stamps" alone
are often tax records or postage."""

COLLECTIONS = [
    {"id": "stamps",
     "alone": ["stamp album", "stamp albums", "stockbook", "philately", "rare stamps", "old stamps", "vintage stamps"],
     "names": ["stamp", "stamps", "philately", "philatelist", "philatelic"],
     "value": "Look each stamp up in a catalog like Scott or Stanley Gibbons, which lists values by condition, then "
              "compare recent sold prices on eBay or at stamp auctions; most common stamps are worth only cents. "
              "Centering, perforations, gum and hinge marks matter a lot, and a stamp club or dealer can appraise "
              "rare ones.",
     "find": "Stamp dealers, stamp shows and auctions, eBay and HipStamp, and your local stamp club are the best "
             "sources, and a bag of used worldwide 'kiloware' is a cheap way to find lots. Old family letters and "
             "albums are worth asking about too.",
     "start": "Start with a stockbook, stamp tongs and a magnifier, plus the stamps from your own mail or a bag of "
              "used worldwide stamps. Pick a focus like one country or a theme such as birds or space, and join a "
              "local stamp club or the American Philatelic Society to learn.",
     "store": "Keep your stamps in a stockbook or a stamp album, sorted by country and then by year or theme, and "
              "handle them with stamp tongs rather than fingers. Use hingeless mounts for mint stamps, store albums "
              "upright somewhere cool and dry, and use a catalog like Scott or Stanley Gibbons to identify them.",
     "ask": "Do you collect a particular country or theme?"},
    {"id": "coins",
     "alone": ["old coins", "rare coins", "vintage coins", "antique coins", "foreign coins", "silver coins", "coin album", "state quarters"],
     "names": ["coin", "coins", "numismatics", "numismatist", "numismatic"],
     "value": "A coin's value depends on rarity, condition and demand: check the date and mint mark (a small letter "
              "like D or S), look it up in the Red Book or on PCGS CoinFacts, and compare recent sold prices on "
              "eBay. Never clean it, and have possibly valuable coins graded by PCGS or NGC.",
     "find": "Start with pocket change and bank rolls, then try coin shops, coin shows, the US Mint for new releases, "
             "and eBay or auction houses like Heritage for older pieces. Buy valuable coins already graded by PCGS or "
             "NGC to avoid fakes.",
     "start": "Start with pocket change and a coin folder for a series you like, such as state quarters or Lincoln "
              "cents, and learn to read dates and mint marks. A guide like the Red Book and a local coin club help "
              "you learn values; always hold coins by the edges.",
     "store": "Hold coins by the edges and never clean them, since cleaning can wipe out much of their value. Store "
              "them in PVC-free flips, 2x2 holders or a coin album, sorted by country, denomination and date, "
              "somewhere cool and dry, and keep a simple list or spreadsheet of what you have.",
     "ask": "Do you focus on a particular country or era?"},
    {"id": "cards",
     "alone": ["trading cards", "pokemon cards", "baseball cards", "sports cards", "football cards", "basketball cards", "hockey cards", "magic cards", "yugioh cards"],
     "names": ["trading card", "trading cards", "pokemon cards", "pokemon card", "baseball cards", "sports cards",
               "football cards", "basketball cards", "hockey cards", "magic cards", "yugioh cards", "card collection",
               "tcg"],
     "value": "Look up recent sold prices, not asking prices, on eBay, or price guides like PriceCharting and "
              "TCGplayer. Rarity, first editions and condition matter most, and a card graded 9 or 10 by PSA or "
              "Beckett can be worth many times an ungraded copy.",
     "store": "Put each card in a penny sleeve, and valuable ones in a toploader or semi-rigid holder. File the rest in "
              "side-loading, PVC-free 9-pocket binder pages or long storage boxes, sorted by set and card number, "
              "away from sunlight and damp, and track what you own in a spreadsheet or collection app.",
     "ask": ""},
    {"id": "vinyl",
     "alone": ["vinyl records", "vinyl", "vinyls", "lps", "vinyl lps"],
     "names": ["vinyl", "vinyls", "records", "record collection", "vinyl records", "lps"],
     "value": "Find the exact pressing on Discogs by matching the catalog number and the code etched in the run-out "
              "groove, then check its recent sales. First pressings, rare releases and near-mint records with "
              "original sleeves are worth the most; most common records sell for a few dollars.",
     "find": "Record stores, thrift shops, flea markets, garage sales and record fairs are great for bargains, and "
             "Discogs and eBay for specific pressings. Record Store Day each April brings special releases.",
     "store": "Store records upright, never stacked flat, in anti-static inner sleeves and plastic outer sleeves, on "
              "sturdy shelves (cube shelves like the IKEA Kallax fit LPs perfectly), away from heat and sunlight. "
              "Sort them by artist or genre, and catalog them for free on Discogs.",
     "ask": ""},
    {"id": "comics",
     "alone": ["comic books", "comic book", "comics", "manga"],
     "names": ["comics", "comic books", "comic book", "comic", "manga"],
     "value": "Look up the issue's recent sold prices on eBay or GoCollect: first appearances of major characters, key "
              "issues and older comics in great condition are worth the most. Professional grading by CGC can "
              "multiply the value of a valuable book.",
     "store": "Bag and board each comic with acid-free backing boards and polypropylene or Mylar bags, then file them "
              "upright in comic boxes by title and issue number, somewhere cool, dry and dark. Keep key issues apart, "
              "and track your collection in a spreadsheet or an app like League of Comic Geeks.",
     "ask": ""},
    {"id": "toys",
     "alone": ["action figures", "funko pops", "vintage toys", "hot wheels", "diecast cars"],
     "names": ["toys", "vintage toys", "action figures", "action figure", "funko pops", "funko", "figurines",
               "dolls", "diecast", "die cast", "model cars", "hot wheels", "lego sets"],
     "store": "Sort toys by line, series or era into clear, labeled bins with dividers, keep boxed pieces upright and "
              "out of sunlight, and bag small accessories with the figure they belong to. Glass cabinets like the "
              "IKEA Detolf keep displayed pieces dust-free, and a photo inventory helps for insurance.",
     "ask": ""},
    {"id": "rocks",
     "alone": ["minerals", "fossils", "crystals", "gemstones"],
     "names": ["rocks", "minerals", "crystals", "fossils", "gems", "gemstones", "rock collection", "shells",
               "seashells"],
     # found outdoors, not at flea markets (task #267)
     "find": "Look wherever rock is exposed and wearing away: beaches, riverbeds and gravel bars, road cuts, and "
             "cliffs of layered sedimentary rock, where fossils wash out after storms; shells gather at the tide line "
             "at low tide. Many state parks, fee-dig sites and beaches let you keep what you find, but national parks "
             "don't, and local rock and mineral clubs run field trips.",
     "store": "Keep specimens in egg cartons or compartment boxes (tackle or bead boxes work well), each with a small "
              "label saying what it is and where and when you found it. Wrap fragile pieces in tissue, keep "
              "colorful minerals out of sunlight so they don't fade, and number each piece to match a notebook.",
     "ask": ""},
    {"id": "postcards",
     "alone": ["vintage postcards", "old postcards"],
     "names": ["postcards", "postcard"],
     "find": "Flea markets, antique shops, estate sales and postcard shows are full of vintage cards, and eBay and "
             "Etsy have huge selections. Postcrossing lets you swap new postcards with people all over the world.",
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
     "alone": ["rare books", "first editions"],
     "names": ["books", "book collection", "first editions", "rare books"],
     "store": "Shelve books upright, not packed too tight, out of direct sunlight and away from damp walls, and sort "
              "them by genre, author or series. Protect dust jackets with clear covers, and catalog them in a free "
              "app like LibraryThing or StoryGraph.",
     "ask": ""},
    {"id": "any",
     "generic": True,
     "names": [],
     "value": "Look up recent sold prices, not asking prices, on eBay for the same item in the same condition, and "
              "check a price guide or collectors' forum for your field. Rarity, condition and demand set the value, "
              "so get anything that might be valuable professionally appraised or graded.",
     "find": "Good places to find more are flea markets, antique stores, estate and garage sales, thrift shops and "
             "collector shows, plus eBay, Etsy and collectors' forums online. Joining a collectors' club is the best "
             "way to trade and hear about sales.",
     "start": "Pick a focus you love and can afford, like one country's stamps, state quarters, a band's records or one "
              "toy line, and learn about it from a guide, a club or an online forum. Set a monthly budget, buy the best "
              "condition you can afford, and keep a simple list of what you have.",
     "store": "Sort your collection into categories that make sense to you, such as type, era, theme or value, and "
              "give each its own labeled box, binder or shelf. Keep a simple inventory in a spreadsheet or app with a "
              "photo of each piece, and store everything away from sunlight, heat and damp.",
     "ask": "What do you collect?"},
]
