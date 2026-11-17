"""Odors, damp and mold: musty rooms, mold patches, condensation, making a home smell nice, smoke and pet
smells, washer, fridge and trash can odors. A gas smell is safety (safety.py), a drain smell is plumbing."""

from .words import SMELL

_DAMP_NOT = ["washing machine", "washer", "towels", "towel", "clothes", "laundry", "car", "dog", "cat", "breath",
             "shoes", "feet", "water bottle", "dishwasher", "fridge", "refrigerator", "drain", "sink", "gas"]

ENTRIES = [
    {"id": "home.odor.musty",
     "any": ["musty", "mildew smell*", "damp smell*", "smells damp", "smell damp", "smelling damp", "smells musty",
             "smell musty", "moldy smell*", "mouldy smell*", "smells moldy", "smells mouldy", "smells like mildew",
             "smell of mildew", "smells like mold", "smells like mould", "smell of damp", "smells of damp",
             "earthy smell", "damp", "dampness", "humid basement", "basement is humid", "wet basement"],
     "also": [["basement", "cellar", "closet", "closets", "wardrobe", "room", "house", "home", "apartment", "flat",
               "bedroom", "attic", "crawl space", "cabin", "cupboard", "garage", "bathroom", "walls", "carpet"]],
     "not": _DAMP_NOT + ["kinds of dehumidifier*", "types of dehumidifier*", "which dehumidifier", "what dehumidifier",
                        "mold on", "mould on", "black mold", "black mould", "condensation", "leak*", "damp cloth",
                         "damp rag", "damp towel", "damp sponge", "damp mop"],
     "answers": ["A musty smell means damp air, so deal with the moisture first: run a dehumidifier to keep humidity "
                 "under 50%, fix any leaks, point downspouts away from the house and air the room when it's dry "
                 "outside. Wash hard surfaces with soapy water or white vinegar, set out bowls of baking soda or "
                 "activated charcoal, and put moisture absorbers like DampRid in closets."]},
    {"id": "home.mold.remove",
     "any": ["mold", "mould", "moldy", "mouldy", "mildew", "black spots", "black mold", "black mould"],
     "also": [["clean", "cleaning", "remove", "removing", "get rid", "kill", "killing", "growing", "grows",
               "spots", "ceiling", "wall", "walls", "shower", "bathroom", "window", "windows", "window sill*",
               "windowsill*", "caulk", "silicone", "basement", "closet", "corner*", "tiles", "curtain*"]],
     "not": ["bread", "cheese", "food", "fruit", "jam", "yogurt", "leftovers", "soil", "houseplant*", "plant", "plants",
             "jello", "cake", "silicone mold*", "candle", "ice cube*", "chocolate", "soap making", "resin",
             "allerg*", "symptoms", "sick", "health", "mold or mildew", "mildew or mold", "difference",
             "smell*", "towel*", "clothes", "washing machine", "washer", "grout"],
     "answers": ["For a small patch (under about 1 square meter, or 10 square feet) on a hard surface, spray it with "
                 "undiluted white vinegar, leave it an hour, then scrub and wipe it dry, wearing gloves and a mask "
                 "with the window open. Never mix bleach with vinegar or ammonia. Then fix the damp behind it: run the "
                 "bathroom fan for 20 minutes after showers or use a dehumidifier. Bigger areas or mold that keeps "
                 "coming back need a professional."]},
    {"id": "home.mold.condensation",
     "any": ["condensation", "windows are wet", "wet windows", "windows fog up", "foggy windows", "water on windows",
             "water on my windows", "water on the windows", "water on the inside", "sweating windows",
             "windows sweat*", "moisture on windows", "moisture on my windows", "moisture on the windows",
             "steamy windows", "windows steam up", "windows are steamy", "dripping windows", "windows drip"],
     "also": [["window", "windows", "glass", "house", "home", "bedroom", "inside", "walls", "ceiling", "morning",
               "every morning", "mold", "mould", "damp", "apartment", "flat", "winter"]],
     "not": ["water cycle", "what is condensation", "define", "evaporation", "precipitation", "cloud", "clouds",
             "cold drink", "can of", "bottle", "car", "windshield", "windscreen", "science", "school"],
     "answers": ["A little in cold weather is normal, but condensation every day means the air inside is too humid, "
                 "and that leads to mold on frames and walls. Wipe the windows dry in the morning, run the bathroom "
                 "and kitchen fans when you shower and cook, open windows for a few minutes a day, dry laundry "
                 "outside or in the dryer, and use a dehumidifier to keep humidity under 50%."]},
    {"id": "home.odor.smell_nice",
     "any": ["smell nice", "smell good", "smell fresh", "smell better", "smell amazing", "smell great",
             "smell clean", "smell nicer", "smells nice", "smells good", "smells fresh", "smells great",
             "smells clean", "smelling nice", "smelling good", "smelling fresh", "freshen up the house",
             "freshen my house", "freshen the house", "freshen my home", "freshen up my home",
             "freshen up my house", "freshen the air", "air freshener*", "natural air freshener*", "nice scent*",
             "home fragrance*", "scent my home", "scent my house", "house scent*"],
     "also": [["house", "home", "apartment", "flat", "room", "rooms", "place", "bedroom", "living room", "air",
               "naturally", "natural", "air freshener*", "home fragrance*", "house scent*"]],
     "not": ["dog", "dogs", "cat", "cats", "litter", "breath", "hair", "body", "car", "laundry", "clothes", "towels",
             "fridge", "trash", "garbage", "bin", "smoke", "cigarette*", "shoes", "feet", "drain", "musty",
             "damp"],
     "answers": ["Start by removing odors rather than covering them: open the windows for 10 minutes a day, take out the "
                 "trash, clear old food from the fridge, wash throws and cushion covers, and sprinkle baking soda on "
                 "carpets before you vacuum. Then add scent naturally by simmering orange peels, cinnamon sticks and "
                 "cloves in a pot of water, or use a reed or essential-oil diffuser and keep fresh herbs or flowers "
                 "around."]},
    {"id": "home.odor.smoke",
     "any": ["smoke smell*", "smell of smoke", "smells like smoke", "smells of smoke", "cigarette smell*",
             "cigarette smoke", "smoke odor*", "smoke odour*", "tobacco smell*", "smell of cigarette*",
             "smells like cigarette*", "smells of cigarette*", "smoker lived", "smokers lived", "smoke damage",
             "smoky smell", "smells smoky", "weed smell", "smoke residue"],
     "also": [["house", "home", "apartment", "flat", "room", "rooms", "walls", "furniture", "carpet", "carpets",
               "curtains", "place", "condo", "get rid", "remove", "out of", "rid of"]],
     "not": ["clothes", "hair", "car", "jacket", "breath", "fingers", "hands", "quit", "quitting", "wildfire*",
             "campfire", "bbq", "grill"],
     "answers": ["Air the place out with fans, then wash every hard surface, walls and ceilings included, with warm "
                 "water and white vinegar or a degreaser, since the smell lives in that sticky residue. Replace the "
                 "HVAC filter, wash or dry-clean curtains and fabrics, sprinkle baking soda on carpets, and set out "
                 "bowls of activated charcoal. If it lingers, a stain-blocking primer like Kilz before repainting "
                 "seals it in."]},
    {"id": "home.odor.pet",
     "any": ["smells like dog", "smells like cat", "smell like dog", "smell like cat", "smells of dog", "dog smell*",
             "cat smell*", "pet smell*", "pet odor*", "pet odour*", "dog odor*", "dog odour*", "cat odor*",
             "smell of dog", "doggy smell", "wet dog smell", "litter box smell*", "litter smell*", "cat pee smell",
             "dog pee smell", "urine smell*", "smells like pee", "smells like urine", "pee smell", "smell of pee",
             "smell of urine", "smells like wet dog"],
     "also": [["house", "home", "apartment", "flat", "room", "couch", "sofa", "carpet", "carpets", "rug", "furniture",
               "bed", "place", "everything", "living room", "bedroom", "smells", "smell", "get rid", "rid of"]],
     "not": ["breath", "ears", "ear", "skin", "car", "dog food", "mouth", "teeth"],
     "answers": ["Wash everything washable, like pet beds, throws and cushion covers, in hot water with half a cup of "
                 "white vinegar or baking soda added. Sprinkle baking soda on the couch and carpets, leave it 30 "
                 "minutes and vacuum, and treat any urine spots with an enzyme cleaner like Nature's Miracle, which "
                 "breaks down what causes the smell. Regular baths and brushing plus a HEPA air purifier keep it "
                 "away."]},
    {"id": "home.odor.washer",
     "any": ["smell*", "stink*", "odor*", "odour*", "musty", "mildew*", "mold*", "mould*", "gunk", "slime", "slimy"],
     "also": [["washing machine*", "washer", "front loader", "front load washer", "washer drum", "gasket",
               "detergent drawer", "door seal", "rubber seal"]],
     "not": ["dishwasher", "pressure washer", "window washer", "dish washer", "car"],
     "answers": ["Moisture trapped in the door seal and drum feeds mildew. Once a month, run an empty hot cycle with a "
                 "washer-cleaning tablet like Affresh or a cup of bleach, wipe inside the rubber gasket and pull out "
                 "and scrub the detergent drawer. After each wash, take clothes out promptly, leave the door and "
                 "drawer open to dry, and use only the recommended amount of HE detergent."]},
    {"id": "home.odor.fridge",
     "any": ["smell*", "stink*", "odor*", "odour*"],
     "also": [["fridge", "refrigerator", "freezer", "fridges", "refrigerators"]],
     "not": ["food is", "spoiled food", "is it safe", "gas", "burning"],
     "answers": ["Throw out anything old, then take out the shelves and drawers and wash them in warm soapy water. Wipe "
                 "the inside with 2 tablespoons of baking soda dissolved in a liter (or quart) of warm water, dry it, "
                 "and leave an open box of baking soda or a bowl of coffee grounds or activated charcoal inside to "
                 "soak up new odors. Check the drip pan underneath too."]},
    {"id": "home.odor.trash_can",
     "any": ["trash can*", "garbage can*", "bin", "bins", "wheelie bin*", "trash bin*", "garbage bin*",
             "rubbish bin*", "kitchen bin*", "dustbin*", "trash", "garbage", "rubbish", "compost bin*",
             "compost caddy", "diaper pail"],
     "also": [SMELL + ["smelly", "maggot*", "flies", "fruit flies"]],
     "not": ["garbage disposal*", "disposal", "drain", "sink", "talk*", "tv", "show", "movie"],
     "answers": ["Wash the can with hot soapy water or a vinegar spray, let it dry completely, ideally in the sun, then "
                 "sprinkle a little baking soda in the bottom before the new bag goes in. A folded paper towel or "
                 "newspaper under the bag soaks up leaks. Bag and tie food scraps, especially meat and fish, keep "
                 "the lid closed and take it out before it's overfull."]},
]
