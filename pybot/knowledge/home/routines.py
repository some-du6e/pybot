"""Cleaning routines and methods that cleaning.py (task #141) leaves out: how often to wash,
replace or service the things its home.clean.how_often table lacks (bedding extras, soft
furnishings, fixtures and upkeep, in HOW_OFTEN below, answered by one entry), the supplies a home
needs, vinegar and homemade sprays, the order to clean a room, staying motivated, and single jobs:
shower curtains, bathtubs, toilets and mirrors. Rooms, floors, sheets, towels and appliances on a
schedule are rows in cleaning.py's table, so add those there; rows that answer "replace", "flip"
or "service", which that table skips, belong here."""

import re

# (words that name the thing, the answer). Checked in order, so narrower things go first:
# "shower curtain" before "curtain", "air purifier" before "vent".
HOW_OFTEN = [
    (["shower curtain*", "shower liner*", "curtain liner*"],
     "Wash a fabric shower curtain or plastic liner about once a month: put it in the machine on warm with a couple of "
     "towels and a cup of white vinegar in the rinse, then hang it straight back up to dry. Replace a liner once mold "
     "spots won't wash out."),
    (["bath mat*", "bathmat*", "bathroom rug*", "bath rug*"],
     "Wash bath mats once a week, or twice a week in a busy family bathroom, and let them dry fully between showers "
     "so they don't turn musty."),
    (["duvet*", "comforter*", "quilt*", "mattress protector*", "mattress cover*", "mattress pad*"],
     "Wash a duvet cover weekly with your sheets, a mattress protector about once a month, and the duvet or "
     "comforter itself only 2 to 4 times a year, since a cover keeps it clean in between."),
    (["mattress", "mattresses"],
     "Vacuum the mattress and rotate it head to foot every 3 to 6 months, and wash its protector monthly; most "
     "modern one-sided mattresses shouldn't be flipped. Expect to replace it every 7 to 10 years, or sooner if it "
     "sags or you wake up sore."),
    (["pillow", "pillows"],
     "Wash the pillows themselves every 3 to 6 months, since most down, feather and polyester ones can go in the "
     "machine, and change pillowcases weekly. Replace pillows every 1 to 2 years, or when one stays folded in half."),
    (["curtain", "curtains", "drapes", "draperies"],
     "Vacuum curtains monthly with the brush attachment and wash or dry-clean them every 3 to 6 months, more often "
     "in a kitchen, near a busy street or with smokers in the house."),
    (["sponge", "sponges", "dish brush*"],
     "Replace a kitchen sponge every week or two. In between, wring it out and let it dry after each use, and run it "
     "through the dishwasher or microwave it damp for a minute every few days."),
    (["blinds", "shutters"],
     "Dust blinds every week or two with a microfiber cloth or the vacuum brush, and give them a full wipe-down "
     "every few months."),
    (["baseboard*", "skirting board*"],
     "Dust baseboards every couple of weeks and wash them with warm soapy water every few months."),
    (["chimney*", "fireplace*", "wood stove*", "wood burning stove*", "flue"],
     "Have a certified chimney sweep inspect the chimney once a year, ideally before the heating season, and clean "
     "it whenever soot or creosote builds up, which for a fireplace or wood stove used regularly usually means "
     "yearly too."),
    (["water heater*", "hot water heater*", "hot water tank*"],
     "Flush a tank water heater once a year, or every 6 months with hard water, to clear the sediment, and test the "
     "pressure relief valve at the same time. A tankless heater needs descaling about once a year."),
    (["humidifier*"],
     "Empty and rinse a humidifier every day and refill it with fresh water, distilled if yours is hard, and clean "
     "the tank with white vinegar every few days to once a week so mold and bacteria can't grow."),
    (["air purifier*", "purifier filter*", "hepa filter*"],
     "Replace a true HEPA filter every 6 to 12 months and vacuum or rinse the pre-filter monthly; most purifiers "
     "have an indicator light, and pets, smoke or heavy use shorten the interval."),
    (["vent", "vents", "register*", "air return*"],
     "Vacuum vent covers and air returns every month or two, and wash them in soapy water once or twice a year."),
    (["couch", "couches", "sofa", "sofas", "upholstery", "cushions"],
     "Vacuum the couch weekly, cushions and crevices included, and deep clean the upholstery once or twice a year, "
     "more often with pets."),
    (["trash can*", "garbage can*", "bin", "bins", "trash", "garbage"],
     "Take the trash out whenever it's full or smells, and wash the can itself once a month with hot soapy water, "
     "drying it before you put in a new bag."),
    (["range hood*", "hood filter*", "extractor fan*", "cooker hood*"],
     "Clean the range hood filter every month or two: soak metal filters in very hot water with dish soap and "
     "baking soda for 15 minutes, then scrub and rinse."),
    (["light switch*", "door handle*", "doorknob*", "door knob*", "remote*", "high touch"],
     "Wipe light switches, door handles and remotes once a week, and every day while someone in the house is sick."),
    (["garbage disposal*", "disposal"],
     "Freshen the garbage disposal about once a week by grinding a handful of ice cubes and a few citrus peels with "
     "cold water running."),
    (["pet bed*", "dog bed*", "cat bed*", "dog's bed", "cat's bed"],
     "Wash pet beds every week or two on the hottest setting the label allows, and vacuum them in between."),
    (["roof", "roofs", "shingles"],
     "Have the roof inspected once a year, in spring or fall, and after any big storm. In between, check from the "
     "ground for missing or curling shingles and look in the attic for daylight or water stains; asphalt shingles "
     "usually last 20 to 30 years, metal and tile much longer."),
    (["water filter*", "brita", "filter pitcher*", "pitcher filter*"],
     "Change a pitcher filter like a Brita about every 2 months or 40 gallons (150 liters), and a fridge water "
     "filter about every 6 months."),
]

HOUSE_ROUTINE = ("Most homes stay on top of things with a few daily habits (dishes, wiping counters, a 10-minute "
                 "tidy), a weekly round of bathrooms, floors, dusting and sheets, and a monthly deeper pass on "
                 "appliances, baseboards and vents.")


def _compile(words):
    parts = []
    for w in words:
        w = w.lower()
        if w.endswith("*"):
            parts.append(re.escape(w[:-1]) + r"[a-z']*")
        else:
            parts.append(re.escape(w))
    return re.compile(r"(?:^| )(?:" + "|".join(parts) + r")(?= |$)")


_HOW_OFTEN = [(_compile(words), answer) for words, answer in HOW_OFTEN]
HOW_OFTEN_THINGS = [w for words, _ in HOW_OFTEN for w in words]


def how_often(turn, ctx):
    """The first HOW_OFTEN row whose thing is named in the ask clause, else in the message."""
    for text in (turn.focus, turn.text):
        for rx, answer in _HOW_OFTEN:
            if rx.search(text or ""):
                return answer
    return HOUSE_ROUTINE


HOW_OFTEN_ASK = ["how often", "how frequently", "how regularly", "how many times a", "how many times per",
                 "how many times should", "how many times do", "how frequent", "every how many"]
HOW_OFTEN_DO = ["wash", "washing", "clean", "cleaning", "change", "changing", "replace", "replacing", "vacuum*",
                "mop", "mopping", "dust", "dusting", "wipe", "wiping", "launder*", "rotate", "flip", "deep clean*",
                "shampoo", "strip", "freshen", "hoover*", "disinfect*", "sanitize*", "scrub*", "empty", "take out",
                "flush", "drain", "descale", "service", "serviced", "swept", "sweep", "sweeping", "cleaned", "washed",
                "changed", "replaced", "vacuumed", "dusted", "wiped", "flushed", "descaled", "rotated", "flipped",
                "emptied", "sanitized", "disinfected", "laundered", "inspected"]
NOT_HOW_OFTEN = ["hair", "face", "hands", "body", "teeth", "toothbrush*", "makeup", "brushes", "car", "car's", "jeans",
                 "bra", "bras", "clothes", "fish tank*", "aquarium",
                 "cage*", "litter", "contact lens*", "bottle*", "pump parts", "baby", "oil change*", "tires", "tyres",
                 "air filter*", "furnace filter*", "hvac filter*", "ac filter*", "gutter*", "smoke alarm*",
                 "smoke detector*", "co alarm*", "co detector*", "battery", "batteries", "pool", "hot tub*",
                 "computer", "laptop", "keyboard", "pc", "phone"]
CLEAN = ["clean", "cleaning", "cleaned", "chore", "chores", "tidy", "tidying", "housework", "housekeeping",
         "cleaning routine*", "cleaning list*", "cleaning checklist*", "cleaning schedule*"]

ENTRIES = [
    # The weight lets a narrower thing here ("shower curtain") beat a broader row of home.clean.how_often
    # ("shower") when both fire; the two tables share no things, so it decides nothing else.
    {"id": "home.routine.how_often",
     "any": HOW_OFTEN_ASK,
     "also": [HOW_OFTEN_DO, HOW_OFTEN_THINGS],
     "not": NOT_HOW_OFTEN,
     "weight": 0.02,
     "answers": [how_often]},

    {"id": "home.routine.how_often_house",
     "any": HOW_OFTEN_ASK,
     "also": [[v + " " + o for v in ("clean", "clean my", "clean the", "clean our", "deep clean", "deep clean my",
                                      "deep clean the", "deep clean our", "tidy", "tidy my", "tidy the")
               for o in ("house", "home", "apartment", "flat", "place", "whole house", "entire house")]],
     "not": NOT_HOW_OFTEN,
     "answers": [HOUSE_ROUTINE]},

    {"id": "home.routine.supplies",
     "any": ["cleaning supplies", "cleaning products", "cleaning tools", "cleaning kit", "cleaning essentials",
             "cleaning stuff", "cleaning equipment", "cleaning things"],
     "also": [["need", "essential*", "basic*", "must have*", "starter", "first apartment", "first home",
               "first place", "buy", "what do i", "list", "should i have", "should i get", "stock", "actually"]],
     "not": ["store", "storing", "storage", "organiz*", "where to keep", "where should i keep", "where do i keep",
             "under the sink", "kids", "child*", "toxic", "natural", "homemade", "diy", "eco", "green"],
     "answers": ["A short kit covers almost everything: an all-purpose spray, dish soap, glass cleaner (or vinegar and "
                 "water), a disinfectant for the toilet and kitchen, baking soda for scrubbing, a pack of microfiber "
                 "cloths, sponges and a scrub brush, a toilet brush, rubber gloves, and a vacuum plus a mop with "
                 "washable pads. Specialty cleaners can wait until a real need comes up."]},

    {"id": "home.routine.vinegar",
     "any": ["vinegar"],
     "also": [["clean*", "cleaner", "disinfect*", "surfaces", "should not", "never use", "not use", "safe on",
               "safe to use", "can i use", "damage", "ruin", "good for", "work"]],
     "not": ["cook*", "recipe*", "salad", "pickl*", "drink*", "apple cider vinegar", "acv", "hair", "weight", "bleach",
             "baking soda volcano", "volcano", "science", "experiment", "egg*", "dog*", "cat*", "skin", "sunburn",
             "laundry", "clothes", "washing machine", "dishwasher", "shower head*", "showerhead*", "coffee maker*",
             "kettle", "windows", "mirror*", "marinade*", "dressing", "sauce*", "food", "baking"],
     "answers": ["Diluted white vinegar (half vinegar, half water) is a cheap, good cleaner for glass, mirrors, shower "
                 "heads, kettles, hard-water spots and soap scum, though it isn't a registered disinfectant. Keep it "
                 "off natural stone like marble and granite, waxed or oiled wood, cast iron, rubber seals and "
                 "electronic screens, since the acid etches or dulls them, and never mix it with bleach, which "
                 "releases toxic chlorine gas."]},

    {"id": "home.routine.homemade_cleaner",
     "any": ["natural cleaner*", "homemade cleaner*", "diy cleaner*", "make my own cleaner*", "make my own cleaning",
             "natural cleaning", "homemade cleaning", "diy cleaning", "all purpose cleaner*", "all purpose spray",
             "green cleaning", "eco friendly cleaning", "non toxic cleaning", "nontoxic cleaning",
             "chemical free cleaning", "natural cleaning products", "make a cleaner", "make cleaner",
             "natural products to clean", "clean naturally"],
     "not": ["oven", "microwave", "stovetop", "pan", "pans", "pot", "pots", "grill", "carpet*", "mattress", "couch",
             "sofa", "grout", "toilet", "dog*", "cat*", "pet*", "jewelry", "silver", "car", "car's", "face", "skin"],
     "answers": ["For an all-purpose spray, mix equal parts white vinegar and water in a spray bottle with a few drops "
                 "of dish soap and, if you like, about 10 drops of lemon or tea tree oil for scent. For scrubbing "
                 "sinks and tubs, use a paste of baking soda and a little water. Skip the vinegar spray on marble, "
                 "granite and waxed wood, and use plain warm water with a drop of dish soap there instead."]},

    {"id": "home.routine.shower_curtain",
     "any": ["shower curtain*", "shower liner*", "curtain liner*"],
     "also": [["clean*", "wash*", "mold*", "mould*", "mildew*", "pink", "dirty", "gross", "spots", "slimy"]],
     "not": ["how often", "buy", "hang*", "rod"],
     "answers": ["Most fabric curtains and plastic liners can go in the washing machine: wash on warm with a couple of "
                 "bath towels to scrub them, your usual detergent and half a cup of baking soda, adding a cup of "
                 "white vinegar to the rinse. Hang it straight back up to dry, keep it spread open after showers so "
                 "mildew can't settle in the folds, and replace a liner once the spots won't come out."]},

    {"id": "home.routine.bathtub",
     "any": ["bathtub", "bathtubs", "bath tub*", "tub"],
     "also": [["clean*", "scrub*", "stain*", "ring", "dirty", "grime", "grimy", "yellow*", "dingy", "gross"]],
     "not": ["hot tub*", "kid*", "baby", "toddler*", "drain*", "clog*", "caulk*", "refinish*", "reglaz*",
             "hard water", "limescale", "soap scum", "how often", "tub of", "ice cream", "butter", "dog*", "cat*"],
     "answers": ["Wet the tub, sprinkle baking soda over it and scrub with a sponge and a little dish soap, then rinse; "
                 "for a ring or stains, spray white vinegar over the baking soda, let it fizz for 15 minutes and "
                 "scrub again. Acrylic and fiberglass tubs need non-scratch sponges, never abrasive powders or steel "
                 "wool, and a weekly wipe stops soap scum building up."]},

    {"id": "home.routine.toilet",
     "any": ["toilet", "toilets", "toilet bowl*"],
     "also": [["clean", "cleaning", "scrub*", "ring", "rings", "stain*", "dirty", "disinfect*", "limescale", "brown",
               "build up", "buildup", "grime", "gross"]],
     "not": ["clog*", "blocked", "running", "runs", "overflow*", "train*", "potty", "flush*", "leak*", "seat replac*",
             "install*", "toilet paper", "public toilet*", "camping", "how often", "dog*", "cat*", "drink*"],
     "answers": ["Squirt toilet bowl cleaner under the rim, let it sit for 10 minutes, then scrub the bowl and under "
                 "the rim with a brush and flush. For hard-water rings, rub with a wet pumice stone or a paste of "
                 "baking soda and vinegar. Finish by spraying disinfectant on the handle, seat, lid, hinges and "
                 "base, and wipe from the top down so the dirtiest parts come last."]},

    {"id": "home.routine.mirrors",
     "any": ["mirror", "mirrors", "glass table*", "glass tabletop*", "glass top*", "glass coffee table*"],
     "also": [["clean*", "streak*", "smudge*", "spots", "wipe", "wiping", "cloudy", "foggy"]],
     "not": ["car", "car's", "side mirror*", "rearview", "rear view", "phone", "camera", "lens", "glasses", "telescope",
             "makeup", "dslr", "selfie*", "decor*", "hang*", "buy", "placement", "where", "fog up", "fogging up",
             "steam", "shower", "bathroom fan"],
     "answers": ["Spray equal parts white vinegar and water, or a glass cleaner, onto a clean, dry microfiber cloth "
                 "rather than the glass, wipe in an S pattern from top to bottom, then buff with a second dry cloth. "
                 "Skip paper towels, which leave lint, and don't spray mirrors directly, since liquid that seeps "
                 "behind the edges can damage the silver backing."]},

    {"id": "home.routine.order",
     "any": ["what order", "which order", "right order", "best order", "order should i clean", "order to clean",
             "order of cleaning", "where to start cleaning", "where do i start cleaning", "top to bottom",
             "speed clean*", "clean faster", "clean more efficiently"] + [
                 p + " " + o for p in ("fastest way to clean my", "quickest way to clean my",
                                       "most efficient way to clean my", "fastest way to clean the",
                                       "quickest way to clean the")
                 for o in ("house", "home", "apartment", "room", "place", "flat")],
     "not": ["teeth", "car", "car's", "face", "skin", "hair", "dog*", "cat*", "computer", "laptop", "phone", "fish tank*",
             "data", "inbox", "paint*", "read", "book"],
     "answers": ["Clean top to bottom and dry to wet: declutter first, then dust high spots like fans, shelves and "
                 "frames, wipe surfaces and mirrors, clean the kitchen or bathroom fixtures, and vacuum, then mop, the "
                 "floor last so falling dust gets picked up. Spray cleaners on the tub, toilet or stove first and let "
                 "them sit while you dust, so they do the hard work for you."]},

    {"id": "home.routine.motivation",
     "any": ["hate cleaning", "hate to clean", "hate doing chores", "hate housework", "motivat*", "lazy",
             "procrastinat*", "dread*", "boring", "less of a chore", "make cleaning fun", "make it fun",
             "enjoy cleaning", "can not keep up", "cannot keep up", "never feel like", "get myself to"],
     "also": [CLEAN],
     "not": ["clutter*", "declutter*", "kid*", "child*", "son", "daughter", "teen*", "roommate*", "partner",
             "husband", "wife", "boyfriend", "girlfriend", "family", "work", "job", "office", "study*", "school",
             "homework", "gym", "exercise*", "workout*"],
     "answers": ["Set a timer for 10 or 15 minutes and stop when it rings; starting is the hard part, and short "
                 "bursts add up. Pair chores with a podcast or playlist, tie small jobs to habits you already have "
                 "(wipe the sink after brushing your teeth, unload the dishwasher while the coffee brews), and do a "
                 "quick reset before bed so mornings start clean."]},
]
