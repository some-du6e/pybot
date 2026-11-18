"""Garden tool care: cleaning sap off and sharpening pruners, shears and loppers, and keeping spades, trowels
and other tools from rusting over winter. Which tools to buy is gardening.py's. Also spade versus shovel."""

_TOOLS = ["pruner", "pruners", "pruning shears", "garden shears", "hedge shears", "secateurs", "loppers",
          "lopper", "garden tools", "gardening tools", "garden tool", "gardening tool", "hedge trimmer*", "trowel*",
          "spade", "spades", "shovel", "shovels", "hoe", "hoes", "rake", "rakes", "hand tools", "pruning saw*",
          "shears", "snips", "garden fork*", "digging fork*", "clippers", "garden clippers", "hedge clippers",
          "pruning tools", "garden scissors"]

_NOT = ["kitchen", "hair", "haircut*", "fabric", "sewing", "pinking", "dog*", "grooming", "nail*", "knife",
        "knives", "lawn mower*", "lawnmower*", "mower", "mower blade*", "chainsaw*", "chisel*", "drill*", "snow",
        "shovel snow", "snow shovel*", "sheep", "wool", "beard", "poker", "rake in", "car", "bike"]

ENTRIES = [
    {"id": "hobbies.garden_tools.sharpen",
     "any": ["sharpen*", "dull", "blunt", "not cutting", "will not cut", "does not cut", "crushing", "sap", "sticky",
             "gummed", "gunk", "gunked", "resin", "clean my", "clean the", "clean them", "clean these", "clean off",
             "cleaning my", "cleaning the", "cleaning them", "hone", "honing", "whetstone", "file"],
     "also": [_TOOLS],
     "not": _NOT + ["store", "storing", "storage", "winter*", "wash my hands", "leaves", "leaf", "yard", "gutter*",
                    "debris", "beds", "clean up", "cleanup"],
     "answers": ["Dissolve the sap first with rubbing alcohol on a rag, or warm soapy water, and scrub stubborn gunk "
                 "or rust with steel wool. Then hone only the angled side of each blade with a whetstone, diamond "
                 "file or small carbide sharpener, keeping to its angle until the edge shines, and remove the burr "
                 "on the flat side with one light pass. Oil the pivot and blades lightly so they open smoothly and "
                 "resist rust."],
     "ask": ""},
    {"id": "hobbies.garden_tools.store",
     "any": ["rust", "rusty", "rusting", "rusted", "rust proof", "store", "storing", "storage", "over winter",
             "for winter", "for the winter", "in winter", "winterize*", "winterise*", "last longer", "last for years",
             "maintain*", "maintenance", "look after", "take care of", "care for", "keep them", "keep my"],
     "also": [_TOOLS],
     "not": _NOT + ["sharpen*", "dull", "blunt", "sap", "buy", "need", "best", "which", "brand*", "plants",
                    "bulbs", "seeds", "potatoes", "vegetables", "harvest"],
     "answers": ["Knock the soil off and dry tools after each use, since damp dirt is what rusts them. Before winter, "
                 "scrub off any rust with steel wool or a wire brush, sharpen the edges, wipe the metal with "
                 "linseed or vegetable oil and hang them in a dry shed or garage. A bucket of sand mixed with a "
                 "little oil is a handy place to plunge spades and trowels to clean and protect them."],
     "ask": ""},

    {"id": "hobbies.garden_tools.spade_shovel",
     "any": ["spade and a shovel", "spade and shovel", "shovel and a spade", "shovel and spade", "spade or a shovel",
             "spade or shovel", "shovel or a spade", "shovel or spade", "spade vs shovel", "shovel vs spade",
             "spade versus shovel", "shovel versus spade", "spade vs a shovel", "shovel vs a spade"],
     "not": ["card*", "poker", "suit*", "snow"],
     "answers": ["A spade has a flat, straight-edged blade and a short handle, made for digging neat holes, edging beds "
                 "and cutting through turf and roots. A shovel has a curved, pointed scoop and usually a longer handle, "
                 "made for scooping and moving loose material like soil, gravel or mulch. For most gardens it's "
                 "worth having one of each."],
     "ask": "",
     "weight": 0.2},
]
