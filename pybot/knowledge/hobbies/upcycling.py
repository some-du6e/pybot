"""Upcycling as a creative hobby: project ideas, and what to make from old T-shirts and clothes or from
jars and bottles. "What is upcycling?" is the glossary's; furniture makeovers stay with
pybot/knowledge/home/."""

_MAKE = ["make", "making", "do with", "upcycl*", "repurpos*", "reuse", "reusing", "turn", "craft*", "project*",
         "idea*", "diy", "decorat*", "transform", "creative", "new life"]

ENTRIES = [
    {"id": "hobbies.upcycling.ideas",
     "any": ["upcycl*", "repurpos*", "reuse old", "old stuff", "old things", "things i already have", "make from old",
             "make out of old", "make with old", "turn old", "give new life", "new life to", "trash to treasure",
             "recycled materials", "recycled crafts", "crafts from recycled", "crafts with recycled", "junk into",
             "household items"],
     "also": [["idea*", "project*", "what can i", "what could i", "what to make", "things to make", "make", "suggest*",
               "start", "get started", "craft*", "diy", "hobby", "creative", "fun", "popular", "easy", "beginner*"]],
     "not": ["furniture", "dresser", "cabinet*", "sell", "business", "etsy", "recycle bin", "recycling bin", "clean*",
             "declutter*", "organiz*", "storage", "store", "donate", "what is upcycling", "what does upcycling mean",
             "fashion brand*", "landfill", "science", "school", "experiment*", "kids"],
     "answers": ["Easy upcycling projects: turn glass jars into candle holders, herb planters or pantry storage, old "
                 "T-shirts into no-sew tote bags or T-shirt yarn for rugs, a wooden pallet into a shelf or planter, wine "
                 "bottles into vases or lamps, and tin cans into pen pots. Thrift stores are full of cheap pieces to "
                 "practice on, and chalk paint makes any old frame or tray look new."]},
    {"id": "hobbies.upcycling.clothes",
     "any": ["old t shirts", "old tshirts", "old t shirt", "old shirts", "t shirts", "tshirts", "old clothes",
             "old clothing", "old jeans", "old sweaters", "old sweater", "old denim", "worn out clothes"],
     "also": [_MAKE],
     "not": ["donate", "sell", "where to", "where can i", "recycle them", "wash*", "stain*", "shrink*", "fold*",
             "store", "storage", "smell*", "iron*", "dye*", "fit", "size", "buy"],
     "answers": ["Old T-shirts make great no-sew tote bags (cut off the sleeves and neckline, then knot fringe along "
                 "the bottom), T-shirt yarn for crocheting rugs and baskets, a memory quilt, braided dog toys, "
                 "headbands and cleaning rags. Old jeans become patchwork bags, coasters, pocket organizers and "
                 "patches, and sweaters turn into mittens or pillow covers."]},
    {"id": "hobbies.upcycling.jars_bottles",
     "any": ["glass jars", "mason jars", "old jars", "jars", "wine bottles", "glass bottles", "old bottles",
             "tin cans", "empty cans", "empty jars", "empty bottles"],
     "also": [_MAKE],
     "not": ["canning", "can food", "pickl*", "jam", "preserv*", "sterili*", "recycle", "recycling", "baby bottle*",
             "water bottle*", "deposit", "open a jar", "lid stuck", "stuck lid", "smell*", "label*", "store food",
             "freez*"],
     "answers": ["Glass jars make pretty candle holders, herb planters, bathroom and pantry storage, terrariums, vases and "
                 "lanterns with fairy lights inside; paint or frost them, or wrap the rims with twine. Wine bottles "
                 "can be cut into tumblers with a bottle cutter or turned into lamps and vases, and tin cans make "
                 "pen pots and planters with a coat of spray paint."]},
]
