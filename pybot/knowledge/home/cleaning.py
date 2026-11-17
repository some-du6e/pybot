"""Cleaning by room and season: spring cleaning, bathrooms, grout, hard water and soap scum, glass,
stainless steel, carpets and rugs, wood floors, the microwave, ceiling fans, dust, mattresses, sofas and
keeping a busy house clean. Kitchen-cleaning depth (ovens, pans, stovetops) is task #70's."""

from .words import CLEAN

ENTRIES = [
    {"id": "home.clean.spring_cleaning",
     "any": ["spring clean*", "deep clean my house", "deep clean the house", "deep clean my home",
             "deep clean my apartment", "deep clean the whole house", "deep cleaning my house",
             "deep cleaning the house", "deep clean checklist", "deep cleaning checklist", "clean the whole house",
             "clean my whole house", "thorough clean*", "big clean", "top to bottom", "seasonal clean*",
             "fall clean*", "autumn clean*"],
     "not": ["car", "computer", "laptop", "phone", "inbox", "closet", "wardrobe", "fridge", "oven", "carpet*"],
     "answers": ["Work top to bottom, one room at a time: dust ceiling fans, light fixtures and the tops of cabinets "
                 "first, then wash windows and curtains, wipe walls, baseboards, doors and switches, and finish with "
                 "the floors. Add the jobs you skip all year, like cleaning behind the fridge and stove, vacuuming "
                 "the mattress and descaling the showerhead, and clear out a closet or two as you go."]},
    {"id": "home.clean.bathroom",
     "any": ["clean the bathroom", "clean my bathroom", "clean a bathroom", "clean our bathroom", "clean bathrooms",
             "cleaning the bathroom", "cleaning my bathroom", "cleaning bathrooms", "bathroom clean*",
             "clean the toilet", "clean my toilet", "clean a toilet", "cleaning the toilet", "clean toilets",
             "toilet bowl*", "toilet ring", "ring in the toilet", "clean the bathtub", "clean my bathtub",
             "clean the tub", "clean my tub", "clean the shower", "clean my shower", "cleaning the shower"],
     "not": ["mold", "mould", "mildew", "grout", "hard water", "scum", "limescale", "lime scale", "public",
             "bathroom break", "door", "glass", "showerhead", "shower head", "drain", "clog*", "toilet paper",
             "cat", "litter"],
     "answers": ["Spray the tub, shower, sink and toilet with a bathroom cleaner first and let it sit 5 to 10 minutes "
                 "while you tidy and take out the trash, so it does the scrubbing for you. Then wipe from top to "
                 "bottom and cleanest to dirtiest: mirror, counters and sink, tub and shower, toilet last, and finish "
                 "with the floor. A quick daily wipe of the sink and a squeegee after showers keep the weekly clean "
                 "to about 15 minutes."]},
    {"id": "home.clean.grout",
     "any": ["grout", "grouting"],
     "not": ["regrout*", "re grout*", "apply grout", "install*", "lay tile", "laying tile", "tiling a", "tile a",
             "grout color", "grout colour", "seal grout", "sealing grout"],
     "answers": ["Make a paste of baking soda and hydrogen peroxide, scrub it into the grout with a stiff toothbrush "
                 "or grout brush, leave it 10 minutes and rinse. For stubborn stains on white grout, an oxygen bleach "
                 "paste (like OxiClean) works well; skip vinegar, which wears grout down over time. Once it's clean and "
                 "dry, brush on a grout sealer so it stays white longer."]},
    {"id": "home.clean.hard_water",
     "any": ["hard water", "water spots", "water stains", "water marks", "limescale", "lime scale", "lime buildup",
             "mineral deposit*", "mineral buildup", "calcium buildup", "calcium deposit*", "soap scum", "scum",
             "chalky", "white residue", "white film", "cloudy", "shower door", "shower doors", "glass shower door*",
             "shower screen*", "shower glass"],
     "also": [["shower", "shower door", "shower doors", "shower screen", "glass", "tub", "bathtub", "bath", "faucet",
               "faucets", "tap", "taps", "sink", "tiles", "tile", "toilet", "shower head", "showerhead", "kettle",
               "glasses", "fixtures", "chrome", "doors", "screen"]],
     "not": ["hair", "skin", "drink*", "drinking", "dishwasher", "softener", "filter", "is hard water", "health"],
     "answers": ["Spray soap scum and hard water spots with equal parts warm white vinegar and water, plus a squirt of "
                 "dish soap so it clings, leave it 15 minutes, then scrub with a non-scratch sponge and rinse. For "
                 "thick buildup, use a paste of baking soda and vinegar or a limescale remover, but keep vinegar off "
                 "marble and natural stone. A squeegee after every shower keeps it from coming back."]},
    {"id": "home.clean.stainless_steel",
     "any": ["stainless steel", "stainless", "fingerprints", "finger marks", "smudges", "smudgy", "streaks",
             "streaky"],
     "also": [["fridge", "refrigerator", "appliance", "appliances", "dishwasher", "oven", "stove", "microwave",
               "sink", "range hood", "freezer", "range", "cooktop"]],
     "not": ["pan", "pans", "pot", "pots", "cookware", "skillet", "water bottle", "jewelry", "watch", "knife",
             "knives", "rust*", "burnt", "scratch*", "buy", "vs", "versus", "or white", "or black"],
     "answers": ["Wipe it with a microfiber cloth dampened with warm water and a drop of dish soap, always going with "
                 "the grain, then dry it right away. For fingerprints and streaks, a little white vinegar on the cloth "
                 "or a stainless steel cleaner works, and a few drops of mineral or baby oil buffed in afterward makes "
                 "new prints less visible. Skip bleach, abrasive pads and steel wool."]},
    {"id": "home.clean.windows",
     "any": ["clean windows", "clean the windows", "clean my windows", "cleaning windows", "cleaning the windows",
             "window clean*", "wash windows", "wash the windows", "wash my windows", "washing windows",
             "streak free", "without streaks", "no streaks", "without leaving streaks", "streaks on",
             "clean glass", "cleaning glass", "clean mirrors", "clean a mirror", "clean the mirror",
             "clean my mirror", "glass cleaner"],
     "not": ["car", "windshield", "windscreen", "computer", "screen", "laptop", "phone", "glasses", "eyeglasses",
             "lens*", "install*", "windows 10", "windows 11", "pc", "registry", "update", "stainless", "fridge",
             "oven", "shower", "glass top", "stove", "cooktop"],
     "answers": ["Mix equal parts white vinegar and warm water with a drop of dish soap, spray it on, then wipe with "
                 "a squeegee or a lint-free microfiber cloth in an S pattern, drying the blade after each pass. "
                 "Crumpled newspaper works too. Clean on a cloudy day or when the windows are in shade, because sun "
                 "dries the spray before you wipe and leaves streaks."]},
    {"id": "home.clean.carpet_deep",
     "any": ["deep clean*", "steam clean*", "shampoo*", "carpet cleaner*", "carpet cleaning", "clean the carpet*",
             "clean my carpet*", "clean carpets", "clean our carpet*", "cleaning carpets", "cleaning the carpet*",
             "clean the rug*", "clean my rug*", "clean rugs", "clean a rug", "wash a rug", "wash my rug*",
             "carpet shampooer*", "rug doctor"],
     "also": [["carpet", "carpets", "carpeting", "rug", "rugs", "area rug*"]],
     "not": ["stain*", "spill*", "spilled", "red carpet", "magic carpet", "car", "hair"],
     "answers": ["Vacuum slowly first, then use a rented or bought carpet cleaner (a Rug Doctor or Bissell rental is "
                 "about $30 to $40 a day plus solution), working in overlapping passes and finishing with a rinse pass "
                 "of plain water so no soapy residue attracts dirt. A professional hot-water extraction costs more but "
                 "gets deeper. Either way, do it every 12 to 18 months and dry it fast with fans and open windows."]},
    {"id": "home.clean.carpet_stain",
     "any": ["stain", "stains", "stained", "spill*", "spilled", "spilt", "spots"],
     "also": [["carpet", "carpets", "carpeting", "rug", "rugs", "area rug*", "upholstery"]],
     "not": ["red carpet", "magic carpet", "car", "buy", "size", "choose", "grout"],
     "answers": ["Blot, don't rub: soak up as much as you can with a white cloth, working from the outside in. Mix a "
                 "teaspoon of clear dish soap into a cup of warm water (add a tablespoon of white vinegar for coffee, "
                 "wine or pet accidents), dab it on, blot, then rinse with plain water and blot dry. Test on a hidden "
                 "spot first, and use an enzyme cleaner for pet urine."]},
    {"id": "home.clean.wood_floors",
     "any": ["hardwood floor*", "wood floor*", "wooden floor*", "hardwood", "laminate floor*", "laminate",
             "engineered wood", "parquet", "floorboards"],
     "also": [CLEAN + ["mop", "mopping", "shine", "shiny", "dull", "care", "care for", "scratch*", "protect",
                       "maintain", "polish", "look new"]],
     "not": ["buy", "install*", "cost", "vs", "versus", "or carpet", "carpet or", "tile or", "or tile", "which is better",
             "choose", "squeak*", "creak*", "refinish*", "sand", "sanding", "furniture", "table", "countertop*"],
     "answers": ["Sweep or vacuum (on the hard-floor setting) every few days so grit doesn't scratch, then damp-mop "
                 "with a well-wrung microfiber mop and a pH-neutral wood floor cleaner like Bona. Avoid soaking the "
                 "floor, steam mops, vinegar and oil soaps, which dull or damage the finish. Felt pads under furniture "
                 "and mats at the doors prevent most scratches."]},
    {"id": "home.clean.microwave",
     "any": ["microwave", "microwaves"],
     "also": [["clean", "cleaning", "clean out", "dirty", "grime", "gunk", "splatter*", "stain*", "smell*", "stink*",
               "odor*", "odour*", "wipe", "steam clean*", "caked", "baked on", "crusty", "gross"]],
     "not": ["microwave safe", "microwavable", "microwaveable", "reheat*", "defrost*", "recipe*", "popcorn",
             "buy", "best", "radiation", "vs", "versus"],
     "answers": ["Heat a microwave-safe bowl of water with a few lemon slices or two tablespoons of vinegar on high for "
                 "3 to 5 minutes, then leave the door shut for 5 more so the steam loosens the grime. Carefully take "
                 "the bowl out and wipe everything down with a sponge; the turntable can go in the sink or "
                 "dishwasher."]},
    {"id": "home.clean.ceiling_fan",
     "any": ["ceiling fan*", "fan blades", "fan blade"],
     "also": [["dust", "dusty", "dusting", "clean", "cleaning", "dirty", "wipe", "grime", "grease"]],
     "answers": ["Turn the fan off, slide an old pillowcase over each blade and pull it back toward you, so the dust "
                 "falls inside the case instead of on you. Then wipe the blades with a damp microfiber cloth. Use a "
                 "sturdy step stool or an extendable duster for high ceilings, and do it every month or two."]},
    {"id": "home.clean.dust",
     "any": ["dust", "dusty", "dusting", "so much dust", "dust everywhere"],
     "also": [["house", "home", "apartment", "flat", "room", "bedroom", "furniture", "shelves", "surfaces",
               "everything", "reduce", "less", "keep"]],
     "not": ["dust mite*", "dust jacket", "dust off", "dust storm*", "sawdust", "stardust", "bite the dust",
             "pollen", "ceiling fan*", "fan blade*", "space", "moon", "comet*", "construction", "drywall",
             "blinds", "computer", "pc", "laptop", "camera", "sensor", "vacuum", "allergy", "allergies"],
     "answers": ["Dust from the top down with a damp microfiber cloth rather than a feather duster, which just moves it "
                 "around, then vacuum with a HEPA-filter vacuum. Change your HVAC filter every one to three months, "
                 "wash bedding weekly, leave shoes at the door and keep open surfaces clear, and an air purifier in "
                 "the bedroom helps if you have allergies."]},
    {"id": "home.clean.mattress",
     "any": ["mattress", "mattresses"],
     "also": [["clean", "cleaning", "stain*", "smell*", "freshen*", "vacuum*", "deodoriz*", "pee", "urine", "sweat",
               "dust mites", "wash", "dirty", "spill*"]],
     "not": ["buy", "best", "type*", "kinds", "firm", "soft", "foam vs", "replace", "size"],
     "answers": ["Strip the bed and vacuum the mattress with the upholstery tool, then sprinkle baking soda all over it "
                 "and leave it for a few hours, or all day in a sunny room, before vacuuming again. Spot-clean stains "
                 "with a little dish soap or an enzyme cleaner on a damp cloth, blotting rather than soaking it. A "
                 "waterproof mattress protector keeps it clean from then on."]},
    {"id": "home.clean.sofa",
     "any": ["couch", "couches", "sofa", "sofas", "upholstery", "upholstered", "sectional", "armchair*",
             "cushions"],
     "also": [["clean", "cleaning", "stain*", "smell*", "smelly", "freshen*", "odor*", "odour*", "dirty",
               "deodoriz*", "spill*", "wash", "grimy", "gross"]],
     "not": ["buy", "type*", "kinds", "style*", "color*", "colour*", "fabric for", "best fabric", "cat scratch*",
             "scratching", "potato", "sleep on the couch", "sleeping on the couch"],
     "answers": ["Check the cleaning code on the tag first: W means water-based cleaners are fine, S means solvent only, "
                 "W/S either, and X vacuum only. Vacuum it thoroughly, sprinkle baking soda to pull out odors and "
                 "vacuum again after an hour, then spot-clean with a few drops of dish soap in warm water on a "
                 "microfiber cloth, blotting rather than scrubbing. Zip-off cushion covers can usually go in a cold "
                 "wash."]},
    {"id": "home.clean.busy_house",
     "any": ["keep the house clean", "keep my house clean", "keep our house clean", "keep my home clean",
             "keep the home clean", "keep our home clean", "keep my apartment clean", "keep the apartment clean",
             "keep the house tidy", "keep my house tidy", "keep our house tidy", "keep my home tidy",
             "keep the place clean", "keep things clean", "keep the house neat", "keep on top of",
             "stay on top of the cleaning", "stay on top of housework", "house is always messy",
             "house is always a mess", "home is always a mess", "house always looks messy", "house is a mess",
             "home is a mess", "apartment is a mess", "apartment is always messy", "keeping the house clean",
             "keeping my house clean", "keeping the house tidy", "clean house with", "messy house"],
     "not": ["organiz*", "organis*", "declutter*", "schedule", "chores for kids", "chore chart", "products", "supplies",
             "cleaners", "cleaner", "tools", "gadget*", "vacuum*", "mop", "mops", "brands", "what should i buy"],
     "answers": ["Do a 10 to 15 minute reset every evening, where everyone puts things back, dishes go in the "
                 "dishwasher and counters get wiped, and tackle one bigger job a day, like bathrooms Monday and floors "
                 "Thursday. With kids and pets, washable mats at every door, a basket in each room for quick toy "
                 "pickups and a robot vacuum on daily duty make the biggest difference."]},
    {"id": "home.clean.pet_hair",
     "any": ["pet hair", "dog hair", "cat hair", "pet fur", "dog fur", "cat fur", "fur everywhere",
             "hair everywhere", "shedding everywhere"],
     "also": [["couch", "couches", "sofa", "sofas", "furniture", "carpet", "carpets", "rug", "rugs", "bed", "house",
               "home", "apartment", "everywhere", "floor", "floors", "upholstery", "blanket*", "chair*"]],
     "not": ["stop shedding", "shed less", "groom*", "brush*", "diet", "food", "allerg*", "car", "clothes",
             "sweater", "black pants", "laundry"],
     "answers": ["Swipe a damp rubber glove or a rubber squeegee across the fabric: the hair balls up and lifts right "
                 "off. Then vacuum with an upholstery or pet-hair tool, and keep a lint roller handy for touch-ups. "
                 "A washable throw over your pet's favorite spot and brushing them a few times a week cut down how "
                 "much ends up on the furniture."]},

    {"id": "home.clean.towels",
     "any": ["towel", "towels", "bath towels", "bath towel"],
     "also": [["fluffy", "soft", "softer", "stiff", "crunchy", "scratchy", "rough", "hard", "absorbent", "smell*",
               "musty", "mildew*", "stink*", "sour", "wash", "washing", "launder*", "clean"]],
     "not": ["paper towel*", "towel rack", "towel bar", "towel rail", "guest*", "beach", "pool", "gym", "travel*",
             "camping", "cooling towel*", "baby", "dog", "cat", "tea towel*", "dish towel*", "kitchen towel*"],
     "answers": ["Use about half the detergent you think you need and skip fabric softener, which coats the fibers so "
                 "towels go stiff and absorb less. Every few washes, add half a cup of white vinegar to the rinse to "
                 "strip buildup, wash in warm water and dry on medium with a few dryer balls, without over-drying. If "
                 "they smell musty, run a hot wash with a cup of vinegar, then another with half a cup of baking soda."]},
    {"id": "home.clean.blinds",
     "any": ["blinds", "venetian blinds", "mini blinds", "wooden blinds", "faux wood blinds", "vertical blinds",
             "shutters", "plantation shutters", "window blinds"],
     "also": [["clean", "cleaning", "dust", "dusty", "dusting", "dirty", "wash", "washing", "grime", "grimy", "wipe",
               "greasy"]],
     "not": ["buy", "type*", "kinds", "choose", "install*", "camera", "shutter speed", "photography"],
     "answers": ["Close the blinds flat and dust them top to bottom with a microfiber cloth, or vacuum with the brush "
                 "attachment, then flip the slats and do the other side. For grime, wipe each slat with a cloth dipped "
                 "in warm water and a drop of dish soap, or slip an old sock over your hand. Vinyl and metal blinds can "
                 "soak in a tub of soapy water; wood blinds only get a barely damp cloth."]},
    {"id": "home.clean.oven_racks",
     "any": ["oven rack*", "oven shelves", "oven grates", "stove grates", "burner grates", "grill grates", "bbq grates"],
     "also": [["clean", "cleaning", "dirty", "grime", "grease", "greasy", "burnt", "baked on", "soak", "scrub", "gunk"]],
     "answers": ["Lay the racks in the bathtub on an old towel so they don't scratch it, cover them with hot water, add "
                 "half a cup of dish soap or a few dishwasher tablets, and leave them overnight. In the morning, scrub "
                 "with a stiff brush or steel wool, rinse and dry. For baked-on spots, a paste of baking soda and a "
                 "little water left on for an hour helps."]},
]
