"""Which cleaning product to buy: the popular brands for each kind of household cleaner (all-purpose,
eco-friendly, glass, bathroom, toilet, oven and cooktop, laundry and dish detergents, disinfectants,
floors, stains, carpets, drains, wood, stainless steel, stone, mold, odors), plus the one tip that
matters. Asks for options got a supplies list or a homemade recipe instead of names.

Every entry needs a shopping word (popular, best, brand, recommend, buy...), so how-to and safety
asks keep their own entries; homemade cleaners are in routines.py."""

_SHOP = ["popular", "best", "good", "great", "top", "recommend*", "suggest*", "brand", "brands", "option*",
         "which", "favorite*", "favourite*", "buy", "buying", "purchase", "store bought", "product", "products",
         "what kind", "what type", "what should i use", "should i get", "should i buy", "should i use",
         "do you use", "worth it", "effective", "strongest", "safest", "safe for", "alternative*", "looking for"]
_NOT = ["homemade", "home made", "diy", "make my own", "make your own", "make a", "recipe*", "best way",
        "how do", "how to", "how can", "how should", "how often", "how long", "how much", "swallow*", "ingest*",
        "poison*", "mix", "mixing", "spill*", "dispose", "disposal", "job*", "career*", "business"]
# Brand answers are specific to a clearly matched ask; without the weight a wrong-sense row
# ("need a new toilet" read as replacing one) outranked "a new toilet bowl cleaner".
_W = 0.1
_ECO = ["eco friendly", "environmentally friendly", "natural", "non toxic", "nontoxic", "plant based", "green",
        "chemical free", "sustainable", "biodegradable", "earth friendly", "planet friendly"]

ENTRIES = [
    {"id": "home.products.all_purpose",
     "any": ["all purpose cleaner*", "all purpose spray*", "all purpose cleaning spray*", "multi purpose cleaner*",
             "multipurpose cleaner*", "multi surface cleaner*", "multi surface spray*", "surface cleaner*",
             "surface spray*", "household cleaner*", "kitchen cleaner*", "kitchen spray*", "countertop cleaner*",
             "counter cleaner*", "degreaser*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Popular all-purpose cleaners are Clorox Clean-Up (it has bleach, so it disinfects too), Lysol "
                 "All-Purpose, Mr. Clean, Method, Mrs. Meyer's Clean Day and Seventh Generation, plus concentrates "
                 "like Simple Green and Pine-Sol that you dilute for big jobs. For a greasy stovetop or range hood, "
                 "a degreaser like Krud Kutter or Dawn Powerwash works faster. Check the label before using any of "
                 "them on marble, granite or wood."]},
    {"id": "home.products.eco_cleaners",
     "any": ["eco friendly clean*", "eco friendly cleaning product*", "eco friendly product*",
             "environmentally friendly clean*", "environmentally friendly product*", "green clean*",
             "green cleaning product*", "natural clean*", "natural cleaning product*", "non toxic clean*",
             "non toxic cleaning product*", "nontoxic clean*", "plant based clean*", "sustainable clean*",
             "sustainable cleaning product*", "biodegradable clean*", "chemical free clean*", "eco clean*",
             "earth friendly clean*", "safer cleaning product*", "eco friendly all purpose",
             "natural all purpose", "non toxic all purpose", "eco friendly laundry", "eco friendly dish soap",
             "eco friendly detergent*", "natural detergent*", "eco friendly brands", "zero waste cleaning"],
     "also": [_SHOP + ["suggestion*", "ideas", "swap*", "switch*", "any"]],
     "weight": _W,
     "not": _NOT,
     "answers": ["Good eco-friendly brands are Seventh Generation, Method, Ecover, Mrs. Meyer's Clean Day, Blueland "
                 "(refill tablets you dissolve in water at home), Branch Basics and Dr. Bronner's castile soap. Look "
                 "for the EPA Safer Choice label and refillable or concentrated bottles, and keep white vinegar, "
                 "baking soda and microfiber cloths around, since they handle a lot of jobs for very little."]},
    {"id": "home.products.glass",
     "any": ["glass cleaner*", "window cleaner*", "mirror cleaner*", "streak free cleaner*", "cleaner for windows",
             "cleaner for mirrors", "cleaner for glass", "window spray*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO + ["car", "cars", "windshield*", "screen*", "glasses", "eyeglasses", "lens*"],
     "answers": ["Windex is the classic glass cleaner, and Sprayway and Invisible Glass are favorites for streak-free "
                 "windows and mirrors; Method and Seventh Generation make plant-based versions. The cloth matters as "
                 "much as the spray: use a dry microfiber or waffle-weave cloth, and clean windows on a cloudy day "
                 "so the spray doesn't dry into streaks."]},
    {"id": "home.products.bathroom",
     "any": ["bathroom cleaner*", "shower cleaner*", "tub cleaner*", "bathtub cleaner*", "tile cleaner*",
             "soap scum remover*", "soap scum cleaner*", "cleaner for the shower", "cleaner for my shower",
             "cleaner for the bathroom", "cleaner for my bathroom", "limescale remover*", "hard water stain remover*",
             "hard water cleaner*", "shower spray*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Popular bathroom cleaners are Scrubbing Bubbles, Lysol Power Bathroom and Kaboom for soap scum, Clorox "
                 "Plus Tilex for mildew, Bar Keepers Friend for scrubbing tubs and sinks, and CLR or Lime-A-Way for "
                 "hard-water scale. A daily shower spray like Method's keeps scum from building up. Turn on the fan, "
                 "wear gloves, and never mix bleach cleaners with ammonia or acids."]},
    {"id": "home.products.toilet",
     "any": ["toilet cleaner*", "toilet bowl cleaner*", "toilet bowl tablet*", "toilet tablet*",
             "toilet cleaning product*", "cleaner for the toilet", "cleaner for my toilet"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Lysol Power Toilet Bowl Cleaner, Clorox Toilet Bowl Cleaner with Bleach and Scrubbing Bubbles are the "
                 "popular picks, and the Clorox ToiletWand uses throwaway scrub heads if you'd rather skip the brush. "
                 "For rust or hard-water rings, CLR or a wet pumice stone works better than more scrubbing. Bleach "
                 "tablets in the tank can wear out the rubber flapper, so use cleaners in the bowl instead."]},
    {"id": "home.products.oven",
     "any": ["oven cleaner*", "oven cleaning product*", "cleaner for the oven", "cleaner for my oven",
             "stovetop cleaner*", "stove top cleaner*", "stove cleaner*", "cooktop cleaner*", "glass top cleaner*",
             "glass cooktop cleaner*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Easy-Off is the go-to oven cleaner, and its Fume Free version is gentler to use indoors. For a glass "
                 "cooktop, Weiman Cooktop Cleaner or Cerama Bryte with a razor scraper lifts burnt-on spots without "
                 "scratching. A paste of baking soda and water left overnight is the fume-free option, and check the "
                 "manual before using any cleaner inside a self-cleaning oven."]},
    {"id": "home.products.laundry_detergent",
     "any": ["laundry detergent*", "washing detergent*", "laundry soap*", "laundry pod*", "detergent pod*",
             "washing powder*", "laundry powder*", "washing liquid*", "detergent for my clothes", "detergent for clothes",
             "detergent for my washer", "detergent for my washing machine", "laundry product*", "detergent brand*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO + ["dishwasher", "dish", "dishes"],
     "answers": ["Tide is the best-selling and usually top-rated laundry detergent in the US, with Persil, Gain, Arm & "
                 "Hammer and all as popular alternatives, and Persil and Ariel lead in the UK and Europe. For sensitive "
                 "skin or babies, pick a free-and-clear version like Tide Free & Clear or all free clear. Use an HE "
                 "detergent in high-efficiency machines and stick to the fill line, since extra soap doesn't clean "
                 "better."]},
    {"id": "home.products.dish_soap",
     "any": ["dish soap*", "dishwashing liquid*", "dish washing liquid*", "washing up liquid*", "dishwashing soap*",
             "dish liquid*", "dish detergent*", "soap for dishes", "soap for washing dishes"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO + ["dishwasher", "hand soap", "body", "dog", "dogs", "cat", "cats", "bugs", "plants",
                           "insect*", "weed*", "aphid*"],
     "answers": ["Dawn is the classic grease-cutting dish soap, and Dawn Powerwash spray is great on baked-on pans; "
                 "Palmolive, Seventh Generation, Mrs. Meyer's and Method are popular alternatives, and Fairy is the UK "
                 "favorite. A few drops in a sink of hot water is enough, and never put dish soap in the dishwasher, "
                 "because it foams over."]},
    {"id": "home.products.dishwasher_detergent",
     "any": ["dishwasher detergent*", "dishwasher pod*", "dishwasher tablet*", "dishwasher soap*", "dishwasher tab*",
             "dishwasher powder*", "dishwasher gel*", "rinse aid*", "detergent for my dishwasher",
             "detergent for the dishwasher"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Cascade Platinum and Finish Quantum pods are the top-rated dishwasher detergents, with Cascade Complete "
                 "and Finish Ultimate close behind, and Seventh Generation and Blueland are greener picks. Add a rinse "
                 "aid like Finish Jet-Dry or Cascade Power Dry if your glasses come out spotty, especially with hard "
                 "water, and put pods in the dispenser rather than loose in the tub."]},
    {"id": "home.products.disinfectant",
     "any": ["disinfectant*", "disinfecting wipe*", "disinfecting spray*", "sanitizing wipe*", "sanitizing spray*",
             "antibacterial spray*", "antibacterial wipe*", "surface sanitizer*", "surface disinfectant*",
             "sanitizer for surfaces"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + ["hand", "hands", "skin", "wound*", "cut", "cuts", "mouth*", "phone", "laptop", "keyboard", "pool",
                    "hot tub", "water"],
     "answers": ["Lysol Disinfectant Spray and Clorox Disinfecting Wipes are the most popular, and both kill 99.9% of "
                 "common germs if the surface stays wet for the time on the label, often 4 to 10 minutes. Seventh "
                 "Generation and CleanWell make thyme-oil disinfectants with a milder smell. Wipe off visible dirt "
                 "first, since disinfectants work best on clean surfaces."]},
    {"id": "home.products.floor_cleaner",
     "any": ["floor cleaner*", "hardwood floor cleaner*", "wood floor cleaner*", "tile floor cleaner*",
             "laminate floor cleaner*", "vinyl floor cleaner*", "mopping solution*", "mop solution*",
             "floor cleaning product*", "cleaner for my floors", "cleaner for hardwood", "cleaner for wood floors",
             "cleaner for laminate", "cleaner for tile floors", "cleaner for my hardwood"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Bona is the favorite for hardwood floors, and Bona Multi-Surface, Swiffer WetJet, Pine-Sol and Zep work "
                 "well on tile, vinyl and laminate. Mop with a damp, not wet, microfiber pad, and skip vinegar and "
                 "steam mops on hardwood, since they can dull or swell the finish."]},
    {"id": "home.products.stain_remover",
     "any": ["stain remover*", "stain spray*", "stain treatment*", "laundry stain remover*", "pre treat spray*",
             "pretreat spray*", "spot remover*", "stain fighter*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO + ["carpet*", "rug", "rugs", "upholster*", "couch", "sofa", "mattress", "teeth", "tooth",
                           "concrete", "driveway", "deck", "granite", "marble"],
     "answers": ["OxiClean MaxForce and Shout are the most popular laundry stain removers, Zout is great on tough stains "
                 "like grass and grease, and Carbona Stain Devils target one stain each, like ink or blood. Treat stains "
                 "as soon as you can, blot rather than rub, use cold water on blood, and check the stain is gone "
                 "before the dryer, since heat sets it."]},
    {"id": "home.products.carpet_cleaner",
     "any": ["carpet cleaner*", "carpet cleaning machine*", "carpet shampoo*", "carpet shampooer*", "rug cleaner*",
             "upholstery cleaner*", "carpet stain remover*", "carpet spot cleaner*", "spot cleaner*",
             "carpet cleaning product*", "carpet stain spray*", "stain remover for carpet*",
             "stain remover for my carpet*", "stain remover for rug*", "stain remover for upholstery"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO + ["service*", "company", "companies", "hire", "hiring", "professional*"],
     "answers": ["For a machine, the Bissell Big Green is the top-rated home carpet cleaner, the compact Bissell Little "
                 "Green handles spills and upholstery, and you can rent a Rug Doctor at many grocery and hardware "
                 "stores. For spot cleaning, Folex, Resolve and Bissell's Oxy sprays work well. Blot spills fast, and "
                 "dry the carpet fully with a fan running so it doesn't smell musty."]},
    {"id": "home.products.drain_cleaner",
     "any": ["drain cleaner*", "drain opener*", "drain unclogger*", "clog remover*", "unclogging product*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Drano Max Gel and Liquid-Plumr are the best-known drain cleaners, and enzyme cleaners like Green "
                 "Gobbler or Bio-Clean are gentler for slow drains and safe for septic systems. Try a plunger or a "
                 "cheap plastic drain snake first, which fixes most hair clogs, and never mix drain cleaners or plunge "
                 "after pouring one in."]},
    {"id": "home.products.wood_polish",
     "any": ["furniture polish*", "wood polish*", "wood cleaner*", "furniture cleaner*", "wood furniture cleaner*",
             "cleaner for wood furniture", "polish for wood", "wood conditioner*", "polish for my furniture"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO + ["floor", "floors", "deck*", "fence*", "leather"],
     "answers": ["Pledge is the classic furniture polish and Murphy Oil Soap cleans wood well, while Howard Feed-N-Wax "
                 "and Old English nourish dry wood and hide light scratches. Dust with a soft, barely damp microfiber "
                 "cloth first, polish only every month or two so it doesn't build up, and test any product on a "
                 "hidden spot."]},
    {"id": "home.products.stainless_steel",
     "any": ["stainless steel cleaner*", "stainless cleaner*", "stainless steel polish*", "cleaner for stainless steel",
             "cleaner for stainless", "cleaner for my stainless"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Weiman Stainless Steel Cleaner & Polish and Therapy are the favorites for fridges, dishwashers and "
                 "ovens, and Bar Keepers Friend handles tougher stains on sinks and pans. Wipe with the grain using a "
                 "microfiber cloth, and a drop of mineral or olive oil on a cloth adds shine and hides fingerprints."]},
    {"id": "home.products.stone",
     "any": ["granite cleaner*", "marble cleaner*", "quartz cleaner*", "stone cleaner*", "cleaner for granite",
             "cleaner for marble", "cleaner for quartz", "granite sealer*", "countertop cleaner for granite"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + _ECO,
     "answers": ["Granite Gold and Weiman Granite & Stone are the popular cleaners for granite, marble and quartz, or use "
                 "warm water with a drop of dish soap for everyday wipes. Avoid vinegar, lemon, bleach and gritty "
                 "powders on natural stone, since they etch or dull it, and reseal granite every year or two."]},
    {"id": "home.products.mold",
     "any": ["mold remover*", "mould remover*", "mildew remover*", "mold cleaner*", "mould cleaner*",
             "mildew cleaner*", "mold spray*", "mould spray*", "mold killer*", "mould killer*", "mildew spray*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + ["symptom*", "sick", "health", "allerg*", "exposure"],
     "answers": ["Popular mold and mildew removers are Clorox Plus Tilex Mold & Mildew, RMR-86 and Concrobium Mold "
                 "Control, which also works on wood and drywall. Undiluted white vinegar left for an hour is a "
                 "bleach-free option. Ventilate the room, wear gloves and a mask, and call a pro for patches larger "
                 "than about 10 square feet."]},
    {"id": "home.products.air_freshener",
     "any": ["air freshener*", "room spray*", "odor eliminator*", "odour eliminator*", "odor remover*",
             "odour remover*", "smell eliminator*", "plug in freshener*", "plug in air freshener*", "fabric freshener*",
             "fabric refresher*", "room freshener*", "home fragrance*"],
     "also": [_SHOP],
     "weight": _W,
     "not": _NOT + ["car", "cars", "skunk"],
     "answers": ["Febreze and Glade are the best-known air fresheners, Febreze Fabric refreshes couches and curtains, and "
                 "Air Wick plug-ins or a reed diffuser keep a room scented. To remove smells rather than cover them, try "
                 "Zero Odor, an enzyme spray like Nature's Miracle for pet accidents, activated charcoal bags or an open "
                 "box of baking soda."]},
]
