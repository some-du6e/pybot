"""Caring for furniture: white water rings and heat marks on wood, scratches, whether to use
polish, greasy cabinets, leather sofas, sticky residue, sun fading, refinishing an old piece,
antiques, outdoor furniture through the seasons, and moving furniture without marking floors.
Everyday dusting and cleaning of a wooden table is the fallback row home.wood_care; fabric sofas,
mattresses and wood floors are in cleaning.py (#141). Pets scratching furniture belong to Pets,
so animal words are in the `not` lists."""

WOOD = ["wood", "wooden", "hardwood furniture", "table", "tables", "coffee table*", "dining table*", "side table*",
        "end table*", "desk", "desks", "dresser*", "nightstand*", "night stand*", "furniture", "chair", "chairs",
        "tabletop*", "table top*", "bookshelf", "bookcase*", "headboard*", "sideboard*", "cabinet", "cabinets",
        "oak", "walnut", "mahogany", "pine", "teak", "cherry wood", "veneer"]
PETS = ["cat", "cats", "cat's", "kitten*", "dog*", "puppy", "puppies", "pet", "pets", "pet's", "claw*"]
FLOORS = ["floor", "floors", "flooring", "hardwood floor*", "laminate", "floorboard*"]

ENTRIES = [
    {"id": "home.furniture.water_ring",
     "any": ["water ring*", "white ring*", "white mark*", "white stain*", "white spot*", "heat mark*", "heat stain*",
             "cup ring*", "glass ring*", "mug ring*", "ring mark*", "water mark*", "water stain*", "cloudy mark*",
             "white haze", "hazy mark*", "a ring on", "left a ring", "ring on my"],
     "also": [WOOD],
     "not": ["shower", "faucet", "tap", "carpet", "clothes", "shirt", "jeans", "ceiling", "toilet", "bathtub", "sink",
             "glass table*", "marble", "granite", "wedding ring*", "engagement ring*", "finger"] + FLOORS,
     "weight": 0.05,
     "answers": ["A white ring means moisture is trapped in the finish, and it usually comes out. Lay a cotton cloth "
                 "over it and press with a dry iron on low (no steam) for a few seconds at a time, or blow a hair "
                 "dryer on low over it, checking often. For a faint mark left behind, rub along the grain with a dab "
                 "of non-gel toothpaste or mayonnaise, then wipe and buff. A dark ring means water reached the wood "
                 "itself and needs refinishing."]},

    {"id": "home.furniture.scratches",
     "any": ["scratch", "scratches", "scratched", "scuff", "scuffs", "scuffed", "gouge*", "nick", "nicks", "dent",
             "dents", "dented"],
     "also": [WOOD, ["fix", "fixing", "repair*", "remove", "get rid", "hide", "cover", "touch up", "get out",
                     "get off", "buff", "how do i", "how can i", "what can i"]],
     "not": PETS + FLOORS + ["car", "car's", "phone", "screen", "glasses", "lens", "pan", "pans", "skin", "itch*", "record*",
                             "vinyl", "dvd", "stainless", "glass", "leather", "baby", "toddler*"],
     "answers": ["For light scratches, rub the meat of a walnut or pecan along the scratch, let the oil sit a few "
                 "minutes and buff, or use a touch-up marker or wax filler stick that matches the stain. A "
                 "scratch-covering polish such as Old English hides fine wear on darker woods. Deep gouges need wood "
                 "filler, light sanding and matching stain, or a furniture refinisher for a valuable piece."]},

    {"id": "home.furniture.polish",
     "any": ["polish", "polishes", "polishing", "furniture polish", "wax", "waxing", "furniture spray*", "pledge",
             "lemon oil", "orange oil", "furniture oil", "teak oil", "linseed oil", "danish oil"],
     "also": [WOOD],
     "not": FLOORS + ["nail*", "shoe*", "silver", "car", "car's", "cutting board*", "cast iron", "butcher block*", "outdoor",
                      "patio", "garden", "candle*", "ski*", "surfboard*", "hair", "brows", "legs", "wax off",
                      "get wax", "remove wax", "crayon*"],
     "answers": ["Skip everyday silicone polish sprays: they build up a cloudy, sticky film and attract dust. Dust "
                 "weekly with a dry or barely damp microfiber cloth instead, and once or twice a year rub in a paste "
                 "wax, like Briwax or Minwax, on sealed wood for protection and shine. Oiled finishes, common on teak "
                 "and Danish-modern pieces, get a thin coat of the matching furniture oil instead."]},

    {"id": "home.furniture.greasy_cabinets",
     "any": ["cabinet", "cabinets", "cupboard", "cupboards", "kitchen cabinet*", "cabinet doors"],
     "also": [["grease", "greasy", "grime", "grimy", "sticky", "clean", "cleaning", "degrease*", "gunk", "residue",
               "wipe", "wash"]],
     "not": ["organiz*", "paint*", "refinish*", "install*", "hinge*", "door will not close", "medicine cabinet*",
             "filing cabinet*", "cabinet minister*", "government", "president", "under the sink", "under sink",
             "inside", "shelf liner*", "pantry", "declutter*", "mold", "mould", "smell*"],
     "answers": ["Mix warm water with a few drops of dish soap, which cuts grease without harming the finish, and wipe "
                 "the doors with a soft cloth wrung almost dry, paying extra attention around the handles. For sticky "
                 "buildup, rub on a paste of baking soda and a little water or vegetable oil, then wipe clean and dry "
                 "right away; avoid soaking wood, abrasive pads and ammonia. A monthly wipe keeps grease from baking "
                 "on."]},

    {"id": "home.furniture.leather",
     "any": ["leather"],
     "also": [["sofa", "sofas", "couch", "couches", "chair", "chairs", "armchair*", "recliner*", "furniture",
               "sectional*", "ottoman*", "loveseat*", "love seat*", "upholstery", "headboard*"]],
     "not": ["car seat*", "jacket*", "shoe*", "boot*", "bag*", "purse*", "wallet*", "belt*", "vegan leather",
             "faux leather", "buy", "buying", "vs", "versus", "or fabric", "cat*", "dog*", "kitten*", "puppy",
             "scratch*", "pen", "ink", "stain*"],
     "weight": 0.05,
     "answers": ["Dust or vacuum it weekly with a soft brush, wipe it every few weeks with a cloth barely dampened with "
                 "water or a drop of mild soap, and condition it every 6 to 12 months so it doesn't dry out and "
                 "crack. Keep it out of direct sun and at least 60 cm (2 feet) from radiators, blot spills right away "
                 "instead of rubbing, and skip baby wipes, vinegar and all-purpose sprays, which strip the finish."]},

    {"id": "home.furniture.candle_wax",
     "any": ["candle wax", "wax drips", "dripped wax", "wax spill*", "spilled wax", "melted wax", "wax off",
             "get wax", "remove wax", "wax stain*", "wax on my"],
     "also": [WOOD + ["tablecloth", "table cloth"]],
     "not": FLOORS + ["carpet*", "rug*", "clothes", "shirt", "jeans", "car", "car's", "skin", "hair", "ear*", "legs",
                      "ski*", "surfboard*"],
     "answers": ["Let the wax harden, or hold an ice cube in a bag on it for a minute, then lift it off gently with a "
                 "plastic scraper or an old card, never a knife. Warm any thin film left behind with a hair dryer on "
                 "low and wipe it up with a soft cloth as it melts, then clean the spot with a little furniture "
                 "polish or a damp cloth and a drop of dish soap to bring the shine back."]},

    {"id": "home.furniture.sticky_residue",
     "any": ["sticky residue", "sticker residue", "tape residue", "label residue", "glue residue", "adhesive residue",
             "sticky", "residue", "adhesive", "glue", "goo", "sticker", "stickers"],
     "also": [WOOD],
     "not": FLOORS + ["cabinet", "cabinets", "grease", "greasy", "kitchen", "kid*", "craft*", "wallpaper",
                      "label maker", "buy", "printing"],
     "answers": ["Rub a little cooking oil, olive oil or mayonnaise into the residue, let it sit about 10 minutes, then "
                 "lift it gently with a plastic scraper or an old card and wipe the spot with warm, soapy water. A "
                 "hair dryer on low softens stubborn label glue first. Avoid acetone, nail polish remover and heavy "
                 "scrubbing, which can strip a wood finish, and test anything new on a hidden spot."]},

    {"id": "home.furniture.sun_fading",
     "any": ["fade", "fades", "fading", "faded", "sun damage", "sun damaged", "sunlight", "uv", "uv rays",
             "bleached", "discolor*", "discolour*"],
     "also": [WOOD + ["sofa", "couch", "upholstery"]],
     "not": ["hair", "clothes", "jeans", "tattoo*", "skin", "paint job", "car", "car's", "photos", "plant*", "dog*", "cat*",
             "sunscreen", "spf"],
     "answers": ["Keep wood out of direct sun where you can, and filter the light with sheer curtains, blinds or "
                 "UV-blocking window film, which stops most of the rays that fade finishes and fabrics. Rotate "
                 "pieces and move lamps, vases and rugs every few months so the color changes evenly instead of "
                 "leaving outlines, and use a furniture wax or finish with UV protection on exposed pieces."]},

    {"id": "home.furniture.refinish",
     "any": ["refinish*", "restore", "restoring", "restored", "strip", "stripping", "stripped", "sand", "sanding",
             "sanded", "sandpaper", "re stain*", "restain*", "redo", "makeover", "upcycl*", "revive", "reviving"],
     "also": [["dresser*", "table", "tables", "chair", "chairs", "furniture", "desk", "desks", "nightstand*",
               "chest of drawers", "sideboard*", "bookshelf", "bookcase*", "armoire*", "wardrobe*", "headboard*",
               "cabinet", "cabinets", "coffee table*", "dining table*"]],
     "not": FLOORS + ["deck", "decks", "car", "car's", "phone", "data", "database", "sql", "backup", "photo*", "trust",
                      "relationship*", "factory", "beach", "playground", "sand table", "kitchen cabinet*",
                      "excel", "spreadsheet", "periodic table", "times table*", "table manners", "poker",
                      "pool table", "ping pong", "table tennis", "sleep", "energy", "leather", "upholster*", "fabric",
                      "cushion*"],
     "answers": ["Take off the hardware, clean off grease with soapy water or a degreaser, then remove the old finish "
                 "with a chemical stripper or by sanding with 120-grit and then 220-grit paper, always along the "
                 "grain. Wipe the dust off with a tack cloth, stain if you want a new color, and finish with two or "
                 "three thin coats of polyurethane or wipe-on oil, sanding lightly between coats. To paint instead, a "
                 "bonding primer lets you skip most of the stripping."]},

    {"id": "home.furniture.antique",
     "any": ["antique", "antiques", "vintage furniture", "heirloom furniture", "old furniture", "inherited furniture",
             "grandmother's", "grandma's", "grandfather's"],
     "also": [["furniture", "dresser*", "table", "tables", "chair", "chairs", "desk", "cabinet", "cabinets", "wood",
               "wooden", "clock", "chest", "armoire*", "sideboard*"]],
     "not": ["sell", "selling", "worth", "value", "appraise*", "appraisal", "shop", "shops", "store", "stores",
             "market", "car", "car's", "cars", "jewelry", "jewellery", "ring", "recipe*", "buy", "buying", "decor*",
             "style", "mix"],
     "weight": 0.05,
     "answers": ["Dust antiques with a soft, dry cloth, keep them out of direct sun and away from radiators and vents, "
                 "and aim for steady humidity of about 40 to 55%, since swings make old wood crack and joints loosen. "
                 "Feed the finish with a good paste wax once or twice a year, never silicone sprays, and lift pieces "
                 "by their frame rather than arms or tops. Don't refinish a valuable piece yourself, which can cut "
                 "its value sharply."]},

    {"id": "home.furniture.outdoor_care",
     "any": ["outdoor furniture", "patio furniture", "garden furniture", "lawn furniture", "deck furniture",
             "patio set*", "patio chair*", "patio table*", "outdoor cushion*", "patio cushion*", "teak furniture",
             "wicker furniture", "garden chair*", "outdoor chair*", "outdoor table*"],
     "also": [["clean*", "care", "maintain*", "protect*", "winter*", "store", "storing", "storage", "cover*", "mold*",
               "mildew*", "rust*", "weather*", "last longer", "dirty", "wash*", "fade*", "fading", "rain*",
               "wet", "soaked", "soggy", "waterproof*"]],
     "not": ["buy", "buying", "material*", "which", "types", "best outdoor", "best patio", "best garden",
             "best furniture", "best brand*", "best kind", "better", "vs", "versus"],
     "answers": ["Wash it a few times a season with warm water and a little dish soap, using a soft brush on wicker "
                 "and plastic and a 1-to-1 vinegar and water spray on mildew spots. Treat rust on metal with a wire "
                 "brush and rust-resistant paint, oil teak once a year if you want to keep its honey color, and "
                 "cover the pieces or move them and the cushions into a shed or garage for the winter."]},

    {"id": "home.furniture.protect_floors",
     "any": ["felt pad*", "furniture pad*", "furniture slider*", "move furniture", "moving furniture",
             "drag furniture", "dragging furniture", "slide furniture", "sliding furniture", "chair legs",
             "furniture legs", "furniture marks", "furniture dents"],
     "also": [FLOORS + ["scratch*", "dent*", "mark*", "carpet", "protect*"]],
     "not": PETS + ["moving company", "movers", "moving house", "move house", "pack*"],
     "answers": ["Stick felt pads under every chair and table leg and replace them when they wear thin or pick up "
                 "grit. To move heavy pieces, slide them on furniture sliders or a folded moving blanket instead of "
                 "dragging, lift anything with legs, and use hard plastic sliders on carpet. A rug under the dining "
                 "table and a chair mat under a rolling desk chair stop most wear."]},
]
