"""Kitchen food safety: safe internal temperatures, telling when meat is done, cutting boards,
cross-contamination, thawing and refreezing, and why not to wash raw chicken.

Leftover storage times belong to the Food area (pybot/knowledge/food/).
"""

from ._shared import NOT_FOOD_FOR, has, is_yesno

MEATS = ["chicken", "pork", "beef", "meat", "meats", "turkey", "burger", "burgers", "hamburger", "hamburgers",
         "steak", "steaks", "fish", "salmon", "lamb", "poultry", "ground beef", "sausage", "sausages", "ham",
         "meatloaf", "meatballs", "duck", "pork chops", "roast", "shrimp", "seafood"]
NOT_ILLNESS = ["symptoms", "sick", "vomit", "vomiting", "diarrhea", "stomach", "hospital", "doctor", "fridge",
               "leftover", "leftovers", "days", "expired", "expiration", "smell", "smells", "coop", "backyard",
               "hens"]

DONENESS = ["medium rare", "medium well", "well done", "rare", "doneness"]

TEMPS = ("chicken and turkey are safe at 165 F (74 C), burgers and other ground meat at 160 F (71 C), and "
         "steaks, roasts, pork chops and fish at 145 F (63 C) with a 3 minute rest.")


def _boards(turn, ctx):
    if has(turn, ("clean", "cleaning", "wash", "washing", "sanitize", "sanitizing", "disinfect", "disinfecting",
                  "bleach", "smell", "smells", "stains", "stained")):
        return ("Scrub cutting boards with hot, soapy water right after use, especially after raw meat. Plastic boards "
                "can go through the dishwasher; wooden ones should be washed by hand, dried standing up and never "
                "soaked. To sanitize, wipe with 1 tablespoon of unscented bleach in a gallon (4 liters) of water or "
                "with white vinegar, and rub lemon and coarse salt into wood to lift smells. Oil wood monthly with "
                "food-grade mineral oil.")
    return ("Wood (maple or walnut) and rubber boards are the gentlest on knives, while plastic ones are cheap and "
            "dishwasher safe, so many cooks use plastic for raw meat and wood for everything else. Keep separate "
            "boards for raw meat and for ready-to-eat food, scrub them with hot soapy water after use, oil wooden "
            "boards with food-grade mineral oil now and then, and replace any board with deep grooves.")


def _handle_raw(turn, ctx):
    if has(turn, ("chicken", "poultry", "turkey")):
        return ("Keep raw chicken in the fridge until you cook it, sealed on the bottom shelf so juices can't drip. Wash "
                "your hands with soap for 20 seconds before and after touching it, use a separate cutting board and "
                "knife, and don't rinse it, which only splashes bacteria around the sink. Cook it until the thickest "
                "part reaches 165 F (74 C), and never put cooked chicken back on the plate that held it raw.")
    return ("Keep raw meat cold and sealed on the bottom shelf of the fridge, wash your hands with soap for 20 seconds "
            "before and after handling it, and give it its own cutting board and knife. Never put cooked food back on "
            "a plate that held raw meat, and cook it through: 165 F (74 C) for poultry, 160 F (71 C) for ground meat, "
            "and 145 F (63 C) for steaks, chops and fish.")


def _refreeze(turn, ctx):
    lead = "Yes, if it was thawed in the fridge. " if is_yesno(turn) else "If it was thawed in the fridge, "
    return lead + ("Raw or cooked meat thawed that way can go back in the freezer within a day or two, though the "
                   "texture may suffer a little. Meat thawed in cold water or the microwave should be cooked before "
                   "you refreeze it, and anything left at room temperature for more than 2 hours should be thrown "
                   "away.")


ENTRIES = [
    {"id": "cooking.safety.internal_temps",
     "any": ["internal temperature", "internal temperatures", "internal temp", "safe temperature",
             "safe temperatures", "safe temp", "safe internal", "cooked through", "fully cooked", "undercooked",
             "under cooked", "still pink", "pink inside", "pink in the middle", "cook it to", "cooked to",
             "minimum temperature", "what temperature", "what temp", "temperature should"],
     "also": [MEATS],
     "not": NOT_ILLNESS + ["grill", "grilling", "oven", "bake", "baking", "roast", "roasting", "smoker",
                           "air fryer", "slow cooker", "fry", "fried", "frying", "oil", "oils"] + DONENESS
            + NOT_FOOD_FOR,
     "answers": ["Go by an instant-read thermometer in the thickest part, not by color: " + TEMPS + " Many people "
                 "enjoy steak rarer, since bacteria sit mainly on the surface of whole cuts, but poultry and "
                 "ground meat should always be cooked all the way through."]},

    {"id": "cooking.safety.steak_doneness",
     "any": DONENESS,
     "also": [["steak", "steaks", "beef", "lamb", "burger", "burgers", "prime rib", "roast beef", "tenderloin",
               "ribeye", "sirloin", "filet mignon"]],
     "not": ["how do i cook", "how to cook", "how should i cook", "how do you cook", "best way to cook",
             "how long", "grill", "grilling", "order", "ordering", "restaurant"] + NOT_FOOD_FOR,
     "answers": ["Take the meat off the heat about 5 F (3 C) below your target, since it keeps rising as it rests: "
                 "rare is 120 to 125 F (49 to 52 C), medium-rare 130 to 135 F (54 to 57 C), medium 140 to 145 F "
                 "(60 to 63 C), medium-well 150 to 155 F (65 to 68 C) and well-done 160 F (71 C) and up. Check "
                 "with an instant-read thermometer in the thickest part; ground beef should always reach 160 F."]},

    {"id": "cooking.safety.done_check",
     "any": ["is done", "is cooked", "it is done", "it is cooked", "are done", "are cooked", "when it is done",
             "when it is ready", "if it is done", "if it is cooked", "know when", "tell when", "tell if", "know if",
             "how do i know", "how can i tell"],
     "also": [MEATS, ["done", "cooked", "ready", "cooked through"]],
     "not": NOT_ILLNESS + NOT_FOOD_FOR,
     "answers": ["The surest test is an instant-read thermometer in the thickest part: " + TEMPS + " Without one, "
                 "chicken juices should run clear and the meat shouldn't be pink at the bone, and fish should be "
                 "opaque and flake easily with a fork."]},

    {"id": "cooking.safety.handle_raw_meat",
     "any": ["handle", "handling", "safely", "food safety", "safety tips", "prevent food poisoning",
             "avoid food poisoning", "avoid getting sick", "salmonella", "bacteria", "germs", "hygiene", "hygienic"],
     "also": [["chicken", "raw chicken", "raw meat", "poultry", "meat", "turkey", "ground beef", "pork", "seafood",
               "raw fish"]],
     "not": NOT_ILLNESS + ["can not handle", "handle eating", "thaw", "thawing", "defrost", "defrosting", "wash",
                           "washing", "rinse", "cutting board", "cutting boards", "internal temperature",
                           "steak doneness", "medium rare", "grill", "grilling", "smoker", "raw diet", "vegan",
                           "vegetarian", "ethical", "farm", "farms", "factory"] + NOT_FOOD_FOR,
     "answers": [_handle_raw]},

    {"id": "cooking.safety.cutting_boards",
     "any": ["cutting board", "cutting boards", "chopping board", "chopping boards", "butcher block"],
     "not": ["countertop", "countertops", "counter", "counters", "island"],
     "answers": [_boards]},

    {"id": "cooking.safety.cross_contamination",
     "any": ["cross contamination", "cross contaminate", "cross contaminating", "cross contaminated",
             "raw meat juices", "raw chicken juice", "raw chicken juices"],
     "answers": ["Keep raw meat, poultry and seafood away from everything else: store it sealed on the bottom shelf "
                 "of the fridge, use a separate cutting board and knife for it, and wash your hands for 20 seconds "
                 "with soap after touching it. Never put cooked food back on a plate that held raw meat, and wipe "
                 "counters and handles with hot soapy water or a kitchen disinfectant afterwards."]},

    {"id": "cooking.safety.thaw",
     "any": ["thaw", "thaws", "thawed", "thawing", "defrost", "defrosting", "defrosted", "unfreeze"],
     "also": [MEATS + ["frozen", "ground turkey", "chops", "food", "dinner", "fillets"]],
     "not": ["defrost the freezer", "defrost my freezer", "defrosting the freezer", "defrosting my freezer",
             "defrost a freezer", "freezer defrost", "windshield", "pipes", "frozen pipes", "car", "refreeze",
             "refreezing", "re freeze", "freeze again", "freeze it again"] + NOT_FOOD_FOR,
     "answers": ["The safest way is in the fridge: allow about 24 hours for every 4 to 5 lb (2 kg), so overnight "
                 "for chicken breasts, ground meat or steaks and several days for a big turkey. For faster thawing, "
                 "seal it in a zip-top bag and submerge it in cold water, changing the water every 30 minutes "
                 "(about an hour per pound), or use the microwave's defrost setting and cook it right away. Never "
                 "thaw meat on the counter."]},

    {"id": "cooking.safety.refreeze",
     "any": ["refreeze", "refreezing", "re freeze", "freeze again", "freeze it again", "refrozen"],
     "also": [MEATS + ["thawed", "defrosted", "food"]],
     "not": NOT_FOOD_FOR,
     "answers": [_refreeze]},

    {"id": "cooking.safety.wash_chicken",
     "any": ["wash chicken", "washing chicken", "wash raw chicken", "rinse chicken", "rinsing chicken",
             "wash the chicken", "rinse the chicken", "wash my chicken", "wash meat", "washing meat", "rinse meat",
             "wash raw meat", "wash the meat", "rinse the meat", "wash turkey", "wash the turkey",
             "rinse the turkey", "wash poultry", "washing raw chicken", "rinse raw chicken"],
     "not": ["coop", "coops", "feathers", "hen", "hens", "pet chicken", "pet chickens", "backyard"],
     "answers": ["No, skip washing raw chicken or other meat. Rinsing doesn't remove the bacteria; it splashes them "
                 "onto your sink, counters and nearby food, while cooking to 165 F (74 C) kills them anyway. Just "
                 "pat the meat dry with paper towels, which also helps it brown, then wash your hands and anything "
                 "the raw meat touched with hot, soapy water."]},
]
