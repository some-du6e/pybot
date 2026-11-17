"""Pastime facts that are not hobby facets: how chess pieces move and which openings to learn,
identifying birds, and pottery without a kiln (ENTRIES, read by the knowledge module)."""

_CHESS_PIECES = ["chess", "chess pieces", "knight", "knights", "bishop", "bishops", "rook", "rooks", "pawn", "pawns"]

ENTRIES = [
    {"id": "hobbies.crafts.storage",
     "any": ["storage", "storing", "store my", "store all", "store them", "store it", "store the", "store your",
             "store craft*", "organiz*", "organis*", "declutter*"],
     "also": [["craft*", "art supplies", "yarn", "yarn stash", "fabric stash", "beads", "sewing supplies",
               "sewing stuff", "scrapbook*", "washi tape", "paintbrushes"]],
     "not": ["craft store", "craft stores", "beer", "beers", "softener", "aircraft", "business", "inventory"],
     "answers": ["Clear, labeled stackable bins keep supplies visible, and a rolling cart with drawers holds paints, "
                 "tools and small kits right where you work. Hang a pegboard for scissors, tape and ribbon, sort beads "
                 "and buttons into tackle boxes or jars, and file paper and fabric upright on shelves or in magazine "
                 "holders so you can see everything at a glance."],
     "ask": "What kind of crafts do you do?"},
    {"id": "hobbies.chess.piece_moves",
     "any": ["move", "moves", "moving", "movement", "movements"],
     "also": [_CHESS_PIECES],
     "not": ["bed", "beds", "furniture", "house", "apartment", "abroad", "city", "piano", "career", "job"],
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
