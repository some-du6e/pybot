"""Pastime facts that are not hobby facets: how chess pieces move and which openings to learn,
identifying birds, and pottery without a kiln (ENTRIES, read by the knowledge module)."""

_CHESS_PIECES = ["chess", "chess pieces", "knight", "knights", "bishop", "bishops", "rook", "rooks", "pawn", "pawns"]

ENTRIES = [
    {"id": "hobbies.crafts.yarn_storage",
     "any": ["storage", "storing", "store my", "store all", "store them", "store it", "store the", "store your",
             "organiz*", "organis*", "declutter*", "tangled", "tangling", "tangles"],
     "also": [["yarn", "yarn stash", "skein*", "wool stash"]],
     "not": ["craft store", "craft stores", "business"],
     "answers": ["Sort skeins by color or weight into clear plastic bins or zip-top bags, which keep out dust and "
                 "moths, and tuck in cedar blocks or lavender sachets. Cube shelves with clear bins or an over-the-door "
                 "shoe organizer show off the colors, and winding loose skeins into balls or cakes with a ball winder "
                 "stops the tangles."],
     "ask": "What do you knit or crochet most?"},
    {"id": "hobbies.reading.focus",
     "any": ["zone out", "zoning out", "zones out", "lose focus", "losing focus", "stay focused", "staying focused",
             "concentrate", "concentrating", "concentration", "distracted", "mind wanders", "mind wandering",
             "reread*", "re read*", "focus"],
     "also": [["reading", "read", "book", "books", "paragraph", "paragraphs", "page", "pages", "novel", "novels",
               "chapter*"]],
     "not": ["dyslexi*", "glasses", "eyes", "exam", "exams", "test", "textbook*", "homework", "studying", "study",
             "lecture*", "class", "meeting*", "emails", "kid", "kids", "child", "son", "daughter"],
     "answers": ["Read in short sessions of 20 to 30 minutes somewhere quiet, with your phone in another room, and "
                 "read actively: ask yourself a question before each chapter and sum up each section in a line, in "
                 "your head or in the margin. Reading a page aloud helps when you drift, and if a book keeps losing "
                 "you, it's fine to switch to one that grips you."],
     "ask": ""},
    {"id": "hobbies.crafts.candle_safety",
     "any": ["safe", "safety", "dangerous", "danger", "fire hazard", "hazardous", "risky", "toxic"],
     "also": [["candle making", "making candles", "make candles", "make my own candles", "candlemaking",
               "candle wax", "melting wax", "melt wax"]],
     "answers": ["Yes, with a few precautions: melt wax in a double boiler or pouring pitcher, never straight on the "
                 "burner, and keep it under about 85 C (185 F) with a thermometer. Never leave melting wax alone, keep "
                 "a lid and a fire extinguisher nearby (never put water on a wax fire), and work with a window open "
                 "when you add fragrance."],
     "ask": ""},
    {"id": "hobbies.collect.investment",
     "any": ["investment", "investments", "invest in", "investing in", "worth investing", "go up in value",
             "gain value", "increase in value", "appreciate in value", "goes up in value"],
     "also": [["pokemon", "trading cards", "baseball cards", "sports cards", "football cards", "basketball cards",
               "comic books", "comics", "stamps", "stamp collection", "coin collection", "vinyl", "lego sets",
               "funko pops", "sneakers", "collectibles", "collectables", "collection", "collecting", "magic cards"]],
     "not": ["gold", "silver", "bullion", "bitcoin", "crypto*", "stocks", "index fund*", "real estate"],
     "answers": ["Usually not: most cards and collectibles never rise in value, and prices swing with hype, so buy "
                 "what you enjoy owning. The pieces that do gain value are rare, in mint condition and often "
                 "professionally graded (a PSA 9 or 10 for cards), so if value matters, buy graded or sealed items "
                 "from reputable sellers and never spend more than you'd be happy to keep."],
     "ask": ""},
    {"id": "hobbies.paddling.what_to_bring",
     "any": ["bring", "pack", "packing", "wear", "take with me"],
     "also": [["kayak*", "canoe*", "paddleboard*", "paddle board*", "paddling"]],
     "not": ["roof", "roof rack", "car", "truck", "store a kayak", "storing"],
     "answers": ["Wear a life jacket (PFD) the whole time, plus quick-dry synthetic clothes, not cotton, dressed for "
                 "the water temperature rather than the air. Bring plenty of water, sunscreen, a hat, sunglasses with "
                 "a strap, snacks, a whistle, and a dry bag for your phone, keys and a spare layer."],
     "ask": ""},
    {"id": "hobbies.book_club.picks",
     "any": ["book club", "book clubs", "reading group", "book group"],
     "also": [["good books", "books to", "books for", "what books", "which books", "book suggestions", "book ideas",
               "recommend*", "suggest*", "titles", "novels", "what to read", "what should we read", "picks"]],
     "answers": ["Good book club picks give people something to debate, like The Midnight Library, Where the Crawdads "
                 "Sing, Educated, Lessons in Chemistry, The Kite Runner, Little Fires Everywhere or Project Hail Mary. "
                 "Keep them under about 400 pages so everyone finishes, and mix in a memoir or a classic now and then."],
     "ask": ""},
    {"id": "hobbies.crafts.storage",
     "any": ["storage", "storing", "store my", "store all", "store them", "store it", "store the", "store your",
             "store craft*", "organiz*", "organis*", "declutter*"],
     "also": [["craft*", "art supplies", "fabric stash", "beads", "sewing supplies", "sewing stuff", "scrapbook*",
               "washi tape", "paintbrushes"]],
     "not": ["craft store", "craft stores", "beer", "beers", "softener", "aircraft", "business", "inventory", "yarn",
             "skein*"],
     "answers": ["Clear, labeled stackable bins keep supplies visible, and a rolling cart with drawers holds paints, "
                 "tools and small kits right where you work. Hang a pegboard for scissors, tape and ribbon, sort beads "
                 "and buttons into tackle boxes or jars, and file paper and fabric upright on shelves or in magazine "
                 "holders so you can see everything at a glance."],
     "ask": "What kind of crafts do you do?"},
    {"id": "hobbies.chess.piece_moves",
     "any": ["move", "moves", "moving", "movement", "movements"],
     "also": [_CHESS_PIECES],
     # Counting moves (how many to checkmate, fewest moves) asks about a game, not how each piece moves.
     "not": ["bed", "beds", "furniture", "house", "apartment", "abroad", "city", "piano", "career", "job",
             "how many moves", "fewest moves", "fastest checkmate", "quickest checkmate", "checkmate in",
             "mate in", "best move", "best moves", "next move", "winning move*", "good moves"],
     "answers": ["The king moves one square in any direction, and the queen any number of squares in a straight "
                 "line or diagonal. Rooks move in straight lines, bishops diagonally, and knights in an L, two squares "
                 "one way and one to the side, jumping over pieces. Pawns move forward one square (two on their first "
                 "move) and capture diagonally."],
     "ask": ""},
    {"id": "hobbies.chess.openings",
     "any": ["opening", "openings", "first moves", "first move"],
     "also": [["chess"]],
     "answers": ["Good openings for beginners are the Italian Game (1.e4 e5 2.Nf3 Nc6 3.Bc4) and the London System "
                 "with white, and the Sicilian or Caro-Kann against 1.e4 with black. More than any line, follow the "
                 "principles: control the center, develop your knights and bishops early, castle, and don't bring "
                 "your queen out too soon."],
     "ask": ""},
    {"id": "hobbies.birds.identify",
     "any": ["identify*", "identification", "tell what bird*", "tell which bird*", "figure out what bird*",
             "find out what bird*", "know what bird*", "what bird is singing", "bird id", "id birds", "id a bird"],
     "also": [["bird", "birds", "birding", "birdwatching", "bird watching", "birdsong", "birdsongs", "songbird*",
               "bird call*", "bird song*"]],
     "answers": ["The free Merlin Bird ID app from the Cornell Lab is the easiest way: it names a bird from a photo, "
                 "a recording of its song or a few answers about its size, colors and where you saw it. Note the "
                 "size and shape, markings, behavior and habitat, and compare them with a regional field guide like "
                 "Sibley or Peterson."],
     "ask": "Where do you usually see them?"},
    {"id": "hobbies.pottery.no_kiln",
     "any": ["kiln", "kilns"],
     "also": [["without", "no", "do not have", "does not need", "do not need", "not need", "instead of",
               "alternative*", "at home", "in my oven", "home oven", "regular oven"]],
     "answers": ["Yes: air-dry clay hardens in a day or two with no firing (seal it with varnish, since it isn't "
                 "waterproof or food-safe), and polymer clay bakes hard in a home oven at about 130 C (275 F). For "
                 "real stoneware or mugs you can drink from, many pottery studios and community centers will fire "
                 "your pieces for a small fee."],
     "ask": ""},
]
