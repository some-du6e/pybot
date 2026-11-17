"""Cleaning by room and season: spring cleaning, bathrooms, grout, hard water and soap scum, glass,
stainless steel, carpets and rugs, wood floors, the microwave, ceiling fans, dust, mattresses, sofas and
keeping a busy house clean. Kitchen-cleaning depth (ovens, pans, stovetops) is task #70's."""

import re

from .words import CLEAN

# "How often should I clean X?": the first thing named in the ask picks the answer.
_HOW_OFTEN = (
    (("vacuum", "vacuuming", "hoover", "hoovering"),
     "Vacuum busy areas and rooms with pets about twice a week and the rest of the house once a week. Rooms that "
     "see little use can go every week or two, and get under the furniture and along the baseboards about once a "
     "month."),
    (("mop", "mopping"),
     "Mop kitchen and bathroom floors about once a week, and other hard floors every week or two, or whenever "
     "spills and footprints show. Always vacuum or sweep first so you're not pushing grit around."),
    (("bathroom", "bathrooms", "toilet", "toilets", "shower", "tub", "bathtub"),
     "Give the bathroom a full clean (toilet, sink, shower or tub, mirror and floor) once a week. Wipe the sink and "
     "counter every day or two, swap the hand towel every few days, and deep clean the grout, shower curtain and "
     "fan once a month."),
    (("kitchen",),
     "Wipe the counters, stovetop and sink and do the dishes every day. Each week, clean the microwave and the "
     "outside of the appliances and mop the floor; each month, clear out the fridge and wipe the cabinet fronts; "
     "and every few months, do the oven and the range hood filter."),
    (("oven",),
     "Wipe up spills once the oven has cooled, and give it a full clean every 3 to 6 months, or monthly if you "
     "roast and bake a lot. If it smokes when you preheat, it's overdue."),
    (("fridge", "refrigerator"),
     "Wipe up spills right away and clear out old leftovers each week before you shop. Give the fridge a full "
     "clean, shelves and drawers included, every 3 to 4 months, and vacuum the condenser coils once or twice a "
     "year."),
    (("microwave",),
     "Wipe the microwave out once a week and clean splatters as they happen, before they bake on. A bowl of "
     "water with lemon or vinegar heated for 3 minutes makes it easy."),
    (("sheets", "bedding", "bed sheets", "pillowcases", "bed linen"),
     "Wash sheets and pillowcases once a week, or every two weeks at most, in warm water. Wash pillows and duvets "
     "every 3 to 6 months and the mattress protector every month or two."),
    (("towels", "towel", "bath towels"),
     "Wash bath towels after about three uses, and hand and kitchen towels every day or two. Hang them to dry "
     "fully between uses, since damp towels grow mildew and smell."),
    (("dust", "dusting"),
     "Dust most rooms once a week, or twice a week if you have allergies or pets. High spots like ceiling fans, "
     "light fixtures and the tops of cabinets can be done monthly."),
    (("windows", "window"),
     "Clean the inside of the windows every month or two and the outside two to four times a year, more often "
     "near a busy road or the sea. Wipe the sills and tracks while you're at it."),
    (("carpet", "carpets", "rugs", "rug"),
     "Vacuum carpets once or twice a week and deep clean them every 12 to 18 months, or every 6 to 12 months with "
     "kids or pets."),
    (("dishwasher",),
     "Clean the dishwasher filter every month or so, more often if you don't scrape plates, and run an empty hot "
     "cycle with a cup of vinegar on the top rack monthly."),
    (("washing machine", "washer"),
     "Run an empty hot cleaning cycle once a month, wipe the door seal weekly on a front-loader, and clean the "
     "detergent drawer every month or two."),
    (("curtains", "drapes", "blinds"),
     "Dust or vacuum curtains and blinds every month or two, and wash or deep clean them every 6 to 12 months, "
     "more often in a kitchen."),
    (("pillows", "pillow"),
     "Wash pillows every 3 to 6 months and replace them every 1 to 2 years, or when they stay flat after you "
     "fluff them."),
    (("baseboards", "skirting boards"),
     "Dust the baseboards every couple of weeks when you vacuum, and wipe them with soapy water every month or "
     "two."),
    (("house", "home", "apartment", "flat", "place", "condo"),
     "Most homes stay in good shape with a quick daily tidy (dishes, counters, clutter), a weekly clean of the "
     "bathrooms, floors, dusting and sheets, and one bigger job a month, like the fridge, oven or windows. A deep "
     "clean of the whole place once or twice a year covers the rest."),
)
_HOW_OFTEN_RX = re.compile(r"(?:^| )(" + "|".join(sorted((re.escape(w) for keys, _ in _HOW_OFTEN for w in keys),
                                                         key=len, reverse=True)) + r")(?= |$|\?)")
_HOW_OFTEN_TEXT = dict((w, text) for keys, text in _HOW_OFTEN for w in keys)


def _how_often(turn, ctx):
    m = _HOW_OFTEN_RX.search(turn.focus or turn.text) or _HOW_OFTEN_RX.search(turn.text)
    return _HOW_OFTEN_TEXT[m.group(1)] if m else _HOW_OFTEN[-1][1]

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
     "not": ["buy", "to install", "installing new", "install new", "should i install", "how to install", "cost", "vs",
             "versus", "or carpet", "carpet or", "tile or", "or tile", "which is better",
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
    {"id": "home.clean.how_often",
     "any": ["how often", "how frequently", "how many times a week", "how many times a month", "how regularly"],
     "also": [["clean", "cleaning", "clean out", "wash", "washing", "vacuum", "vacuuming", "hoover", "mop", "mopping",
               "dust", "dusting", "deep clean", "scrub", "change my sheets", "change the sheets", "wipe"],
              [w for keys, _ in _HOW_OFTEN for w in keys]],
     "not": ["filter*", "gutter*", "dryer vent*", "smoke*", "hvac", "furnace", "car", "teeth", "hair", "face", "dog",
             "cat", "litter", "fish tank", "aquarium", "hands", "bottle*", "pump*", "baby", "jeans", "bra", "bras",
             "clothes", "jacket*", "coat*", "sweater*", "makeup", "brushes", "retainer", "contact*", "piercing",
             "replace", "replacing", "flip", "rotate"],
     "answers": [_how_often]},
    {"id": "home.clean.showerhead",
     "any": ["shower head", "showerhead", "shower heads", "showerheads"],
     "also": [["clean", "cleaning", "descale", "descaling", "clogged", "clog", "limescale", "lime scale", "buildup",
               "build up", "mineral*", "white stuff", "spraying sideways", "blocked", "crusty", "gunk"]],
     "not": ["buy", "best", "replace", "install*", "filter*", "rain shower"],
     "answers": ["Fill a plastic bag with white vinegar, slip it over the showerhead so the nozzles sit in it, fasten it "
                 "with a rubber band or zip tie and leave it a few hours or overnight. Then take the bag off, run hot "
                 "water for a minute and rub the rubber nozzles with your thumb or an old toothbrush to clear the last "
                 "of the scale. On brass or nickel finishes, use a gentle limescale remover instead."]},
    {"id": "home.clean.glass_stovetop",
     "any": ["glass stovetop*", "glass stove top*", "glass cooktop*", "ceramic cooktop*", "ceramic hob*",
             "induction hob*", "induction cooktop*", "smooth top", "glass top stove*", "glass top", "flat top stove*",
             "stovetop", "stove top", "cooktop", "hob", "electric stove"],
     "also": [["clean", "cleaning", "burnt", "burned", "burnt on", "stains", "stain", "stained", "residue", "grime",
               "grease", "greasy", "rings", "marks", "dirty", "spills", "spilled", "boil over", "boiled over"]],
     "not": ["oven", "pan", "pans", "pot", "pots", "cast iron", "kettle", "recipe*", "gas burner*", "burner grates",
             "gas stove", "gas hob", "scratch*", "crack*"],
     "answers": ["Let it cool, spray it with white vinegar, sprinkle baking soda over the top and lay a hot, damp towel on "
                 "it for 15 minutes. Wipe it all off with the towel, scrape any burnt-on spots with a razor scraper held "
                 "almost flat, and finish with a cooktop cream like Weiman or Cerama Bryte and a microfiber cloth. Skip "
                 "steel wool and gritty powders, which scratch the glass."]},
    {"id": "home.clean.gas_burners",
     "any": ["gas burner*", "stove burner*", "burner cap*", "burner head*", "gas hob*", "gas stove*", "gas stovetop*",
             "gas cooktop*", "burners", "burner"],
     "also": [["clean", "cleaning", "dirty", "clogged", "grease", "greasy", "burnt", "grime", "uneven flame",
               "yellow flame", "orange flame", "not lighting", "will not light", "does not light", "clicking",
               "keeps clicking"]],
     "not": ["camping", "camp stove", "bunsen", "grill", "bbq", "fat burner*", "calorie*", "phone", "burner phone"],
     "answers": ["With the stove off and cool, lift off the grates, burner caps and heads and soak them in hot soapy water "
                 "for 20 minutes, then scrub with a non-scratch brush and a baking soda paste. Clear clogged burner "
                 "holes with a straightened paper clip or a needle, not a toothpick that can snap off, and dry "
                 "everything fully before putting it back, since a wet or crooked cap is why a burner clicks without "
                 "lighting."]},
    {"id": "home.clean.sink",
     "any": ["kitchen sink", "sink", "sinks", "stainless steel sink", "porcelain sink", "farmhouse sink"],
     "also": [["clean", "cleaning", "shine", "shiny", "stains", "stained", "dirty", "grime", "disinfect*", "sanitiz*",
               "scrub", "sparkl*", "germs", "gross"]],
     "not": ["drain", "drains", "clog*", "smell*", "stink*", "odor*", "odour*", "dish", "dishes", "pile", "leak*",
             "faucet*", "tap", "taps", "under the sink", "under my sink", "under the kitchen sink", "disposal",
             "unclog*", "slow"],
     "answers": ["Rinse it, sprinkle baking soda over the whole basin and scrub with a damp sponge, going with the grain "
                 "on stainless steel. Spray with white vinegar to rinse away the paste, then wipe the faucet and drain "
                 "area, which hold the most germs, and dry it with a cloth; a few drops of olive oil buffed in add "
                 "shine. For a white porcelain sink, a paste of baking soda and hydrogen peroxide lifts stains."]},
    {"id": "home.clean.baseboards",
     "any": ["baseboard*", "skirting board*", "skirting boards", "skirtings"],
     "also": [["clean", "cleaning", "dust", "dusty", "dusting", "dirty", "wipe", "wiping", "grime", "scuff*", "quick*",
               "fast", "easy", "easiest"]],
     "not": ["paint*", "install*", "cut", "caulk*", "nail*", "heater*", "heating"],
     "answers": ["Vacuum along them first with the brush attachment, then wipe with a microfiber cloth dipped in warm water "
                 "and a few drops of dish soap; a melamine sponge (Magic Eraser) takes off scuffs. A flat mop on a long "
                 "handle saves your knees, and a dryer sheet wiped over them afterward helps keep dust off."]},
    {"id": "home.clean.walls",
     "any": ["walls", "painted walls", "wall"],
     "also": [["clean", "cleaning", "wash", "washing", "dirty", "grime", "grimy", "marks", "scuff*", "fingerprints",
               "crayon", "marker", "grease", "greasy", "smudge*", "stains", "stained", "wipe", "wipe down"]],
     "not": ["mold", "mould", "mildew", "paint the", "painting", "before painting", "prep*", "patch*", "hole*", "smoke",
             "cigarette*", "shower", "tile*", "grout", "brick", "stone", "climbing", "fence", "garden", "great wall",
             "wall street", "facebook", "drawing on the walls", "draws on the walls", "draw on the walls"],
     "answers": ["Dust the walls first with a microfiber mop or cloth, then wash with warm water and a few drops of dish "
                 "soap on a well-wrung soft sponge, working from the bottom up so drips don't streak. Rinse with a clean "
                 "damp cloth and dry. For scuffs and crayon, a melamine sponge works on most paint, but test a hidden "
                 "spot first on flat or matte finishes."]},
    {"id": "home.clean.weekly_tasks",
     "any": ["every week", "each week", "weekly", "every day", "daily", "each day", "every month", "monthly"],
     "also": [["cleaning tasks", "cleaning jobs", "chores", "cleaning routine", "cleaning list", "cleaning checklist",
               "housework", "house work", "what should i clean", "what to clean", "things to clean",
               "household tasks"]],
     "not": ["kids", "child*", "chore chart", "allowance", "pay", "roommate*", "partner", "husband", "wife", "split",
             "share", "dog", "cat", "pet", "office", "work", "school", "skin*", "face"],
     "answers": ["Every day: dishes, a wipe of the counters and stovetop, and a 10-minute tidy. Every week: clean the "
                 "bathrooms, vacuum and mop the floors, dust, change the sheets, wipe the microwave and appliance "
                 "fronts, empty all the trash cans and clear out the fridge before you shop. Every month: the oven, "
                 "windows, baseboards and a closet or drawer."]},
    {"id": "home.clean.while_cooking",
     "any": ["while cooking", "while i cook", "as i cook", "as you cook", "clean as you go", "while i am cooking",
             "when i cook", "mess when cooking", "mess while cooking", "mess when i cook", "after cooking",
             "after i cook", "cooking mess"],
     "also": [["clean", "cleaning", "tidy", "mess", "messy", "kitchen", "clean up", "cleanup", "dishes"]],
     "not": ["smoke alarm*", "smell*", "fire", "grease fire", "burn*", "recipe*", "kids"],
     "answers": ["Clean as you go: start with an empty dishwasher and sink, keep a bowl on the counter for scraps and a "
                 "damp cloth nearby, and put ingredients away as soon as you've used them. Wash or load bowls and "
                 "tools while things simmer or bake, wipe spills before they set, and leave pans to soak in hot soapy "
                 "water while you eat."]},
    {"id": "home.clean.move_in",
     "any": ["clean first", "clean before", "cleaning before", "move in clean*", "clean a new", "clean my new",
             "clean the new", "clean before unpacking", "clean before moving in", "clean before we move in",
             "deep clean before", "clean when i move", "clean when we move", "cleaning a new", "move out clean*",
             "clean when moving out", "clean before moving out", "clean before i move out"],
     "also": [["new apartment", "new house", "new home", "new place", "new flat", "move in", "moving in", "moved in",
               "move into", "moving into", "move out", "moving out", "apartment", "house"]],
     "answers": ["Start with the kitchen and bathrooms, which matter most for hygiene: wipe inside every cabinet and "
                 "drawer, the fridge, oven and microwave, then scrub the toilet, tub and sink. Then work top to bottom "
                 "through each room, light fixtures, vents, windows and sills, baseboards and doors, and finish with "
                 "the floors, ideally before the boxes come in."]},
]
