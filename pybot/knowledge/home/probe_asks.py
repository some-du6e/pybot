"""Home asks found by probing other aspects of the dev Home topics (task #693): curtain length, corded
blinds around kids, the 60-30-10 color rule, flooring costs, storing sweaters, getting ready for a
professional organizer, weathered teak, zoning a studio, storing holiday decorations, laundry left in the
washer, a leaking fridge, heat pump water heaters, and vinegar with baking soda. Triggers are word groups
rather than whole sentences, so other wordings of the same ask match too."""

_FRIDGE = ["fridge", "fridges", "refrigerator", "refrigerators", "freezer", "freezers"]
_KIDS = ["baby", "babies", "toddler", "toddlers", "kid", "kids", "child", "children", "little one", "little ones",
         "grandkid*", "grandchild*", "infant*", "crawling", "crawler"]
_COST = ["cost", "costs", "costing", "price", "prices", "pricing", "how much", "expensive", "cheap", "cheapest",
         "budget", "afford", "per square foot", "a square foot", "per sq ft", "quote", "quotes", "ballpark"]

ENTRIES = [
    {"id": "home.decor.curtain_length",
     "any": ["curtain", "curtains", "drapes", "drape", "draperies", "drapery", "curtain panel*"],
     "also": [["floor", "floors", "length", "lengths", "long", "longer", "short", "shorter", "touch", "touches",
               "touching", "puddle", "puddling", "puddled", "hem", "hemmed", "hemming", "graze", "sill", "84", "96",
               "108", "inches long"]],
     "not": ["shower", "curtain call", "behind the curtain", "iron curtain", "last", "lasts", "wash*", "clean*",
             "dry", "dryer", "steam*", "iron", "ironing", "wrinkl*", "mold*", "mildew*", "smell*", "stage", "theater",
             "theatre", "car", "blackout", "block light", "blocks light", "fire", "cat", "cats", "kitten*", "dog",
             "dogs"],
     "answers": ["Floor length looks best in most rooms: curtains should just brush the floor or stop about 1 cm "
                 "(half an inch) above it, while ones that end partway down the wall make the window look smaller. "
                 "If store panels come up short, mount the rod higher or buy the next length up (84, 96 or 108 "
                 "inches) and hem them. Sill length is fine in kitchens and over a radiator or window seat."],
     "ask": ""},
    {"id": "home.safety.blind_cords",
     "any": ["blind", "blinds", "shade", "shades", "window covering*", "window treatment*", "roman shade*",
             "roller shade*", "venetian*", "mini blind*"],
     "also": [["cord", "cords", "corded", "cordless", "string", "strings", "pull cord*", "loop", "loops", "looped"],
              _KIDS + ["safe", "safety", "safer", "danger*", "strangl*", "hazard*", "risk", "risky", "childproof*",
                       "baby proof*", "babyproof*"]],
     "not": ["color blind*", "colour blind*", "blind date*", "blind spot*", "legally blind", "going blind",
             "blind dog*", "blind cat*", "visually impaired", "sunglasses", "lamp shade*", "lampshade*", "eye shadow",
             "shades of", "shade of", "shade plants", "in the shade", "sunscreen", "sun shade", "car"],
     "answers": ["Yes, take them seriously: the looped cords on blinds and shades can strangle a small child in "
                 "seconds, and it happens without a sound. The safest choice is cordless or motorized blinds (look "
                 "for a 'Best for Kids' label). If you keep corded ones, cut the loops, wind the cords around a "
                 "cleat mounted high out of reach, and move cribs, beds and climbable furniture away from windows."],
     "ask": ""},
    {"id": "home.decor.rule_60_30_10",
     "any": ["60 30 10", "sixty thirty ten"],
     "answers": ["It's a simple way to balance color in a room: about 60% of what you see is the main color "
                 "(usually the walls and a large rug), 30% is a secondary color for furniture, curtains or bedding, "
                 "and 10% is an accent for small touches like cushions, art and vases. It keeps a room from "
                 "looking flat or busy, and the 10% is the easy part to change with the seasons."],
     "ask": ""},
    {"id": "home.flooring.cost",
     "any": ["hardwood", "hardwoods", "laminate", "vinyl plank*", "luxury vinyl", "lvp", "engineered wood",
             "engineered hardwood", "flooring", "new floor", "new floors", "carpet", "carpets", "carpeting",
             "tile floor*", "floor tile*", "tiled floor*", "wood floor*", "bamboo floor*", "cork floor*"],
     "also": [_COST],
     "not": ["clean*", "mop*", "scratch*", "repair*", "fix", "fixing", "squeak*", "stain", "stains", "stained",
             "vacuum*", "shampoo*", "steam*", "refinish*", "sand", "sanding", "dent*", "pet hair", "carpet beetle*",
             "red carpet", "magic carpet", "carpet bomb*", "countertop*", "counter top*", "cabinet*", "table*",
             "desk*", "furniture", "guitar", "laptop", "phone", "tile roof", "backsplash", "rug", "rugs"],
     "answers": ["Installed, US prices run roughly $3 to $7 per square foot for carpet, $4 to $8 for laminate, $4 to "
                 "$10 for luxury vinyl plank, $6 to $12 for engineered hardwood, $8 to $15 for solid hardwood and $8 "
                 "to $20 for tile, with labor often a third to half of the total. So hardwood in a 300 sq ft room "
                 "usually lands around $2,500 to $4,500. Get three quotes and order about 10% extra for cuts."],
     "ask": ""},
    {"id": "home.closet.sweater_storage",
     "any": ["sweater", "sweaters", "knit", "knits", "knitted", "knitwear", "cardigan*", "jumper", "jumpers",
             "wool", "woolens", "woollens", "cashmere", "pullover*"],
     "also": [["store", "storing", "storage", "hang", "hanging", "hang up", "hanger", "hangers", "fold", "folding",
               "folded", "shoulder bump*", "bumps", "stretch", "stretched", "stretching", "out of shape", "closet",
               "drawer", "drawers", "put away", "pack away", "packing away", "moth", "moths", "off season",
               "for the summer", "over the summer", "during the summer", "until winter", "until fall", "where should i keep",
               "where do i keep", "where to keep", "best way to keep"]],
     "not": ["knit a", "knit my", "knitting", "learn to knit", "pattern*", "yarn", "needle*", "crochet*", "wash*",
             "shrink*", "shrunk", "pill", "pilling", "pills", "itch*", "wear with", "outfit*", "style", "styling",
             "jumper cable*", "jump", "jumping", "dog", "dogs", "buy", "buying", "shop", "shopping", "brand*",
             "knit together", "tight knit", "close knit", "knit family"],
     "answers": ["Fold sweaters instead of hanging them: on a hanger the knit's own weight pulls it out of shape and "
                 "leaves those shoulder bumps. Stack them on a shelf or roll them in a drawer with the heaviest at "
                 "the bottom, and if one has to hang, fold it in half lengthwise and drape it over the hanger's bar. "
                 "For the off season, wash them first and pack them in breathable cotton bags with cedar against "
                 "moths."]},
    {"id": "home.declutter.organizer_prep",
     "any": ["organizer", "organizers", "organiser", "organisers"],
     "also": [["prepare", "prepared", "preparing", "prep", "get ready", "getting ready", "before she", "before he",
               "before they", "before the", "first session", "first visit", "first appointment", "expect",
               "beforehand", "clean up first", "tidy up first", "should i clean", "should i tidy", "coming over",
               "comes over", "booked", "scheduled"]],
     "not": ["closet organizer*", "drawer organizer*", "shoe organizer*", "desk organizer*", "cable organizer*",
             "app", "apps", "planner", "event organizer*", "wedding", "party", "parties", "conference", "tournament",
             "cost", "costs", "price", "how much", "charge", "become", "becoming", "career", "certified"],
     "answers": ["Don't tidy up first: the organizer needs to see how the space really works, mess and all. "
                 "Before the visit, jot down your goals and the two or three spots that bother you most, have trash "
                 "bags and a few boxes ready for donations, and keep the session free of other plans so you can make "
                 "decisions on the spot. Expect questions about your routines, then sorting into keep, donate and "
                 "toss together."]},
    {"id": "home.furniture.teak_care",
     "any": ["teak"],
     "also": [["gray", "grey", "graying", "greying", "turned gray", "turning gray", "silver", "silvery",
               "weather*", "faded", "fading", "oil", "oiling", "seal", "sealer", "sealing", "restore", "restoring",
               "clean", "cleaning", "look new", "looking new", "care", "care for", "maintain*", "protect*",
               "color", "colour", "brown", "honey", "mildew", "black spots", "treat", "treating"]],
     "not": ["steak", "buy", "buying", "price", "cost", "indoor", "dining room", "kitchen", "cutting board*",
             "boat deck", "flooring"],
     "answers": ["That silver-gray is normal: sun and rain wash out teak's surface oils, but the wood underneath "
                 "stays strong. To bring back the honey color, scrub it with a teak cleaner or mild soapy water and "
                 "a soft brush, let it dry, sand lightly with fine sandpaper, then apply a teak sealer, which lasts "
                 "longer outdoors than teak oil. Reseal once or twice a year, or if you like the gray, just wash it "
                 "each spring."]},
    {"id": "home.small_space.studio_zones",
     "any": ["studio", "studio apartment", "studio flat", "bedsit", "one room apartment", "one room flat",
             "open plan", "open concept", "loft apartment", "efficiency apartment"],
     "also": [["separate", "separating", "separation", "divide", "dividing", "divider", "dividers", "partition*",
               "zone", "zones", "zoning", "privacy", "private", "hide the bed", "hide my bed", "bed area",
               "sleeping area", "sleep area", "bedroom area", "feel like two rooms", "split", "section off",
               "separate rooms", "own room"]],
     "not": ["recording studio", "yoga studio", "dance studio", "art studio", "photo studio", "music studio",
             "studio ghibli", "film studio", "studio lighting", "pottery studio", "tattoo studio", "fitness studio",
             "pilates studio", "tv studio", "studio monitor*", "rent", "renting", "lease", "roommate*", "sound",
             "noise", "soundproof*", "kitchen smell*"],
     "answers": ["Zone it so the bed reads as its own room: an open bookcase or cube shelf set out from the wall "
                 "divides the space but still lets light through, and a ceiling-track curtain or folding screen can "
                 "hide the bed completely. Put a rug under the living area, back the sofa toward the bed, and give "
                 "each zone its own lamp so it feels like two rooms in the evening."]},
    {"id": "home.decor.store_holiday_decorations",
     "any": ["decorations", "decoration", "decor", "ornament", "ornaments", "christmas lights", "holiday lights",
             "fairy lights", "string lights", "wreath", "wreaths", "christmas tree", "artificial tree", "fake tree"],
     "also": [["store", "storing", "storage", "pack", "packing", "pack up", "pack away", "put away", "putting away",
               "organize", "organise", "organizing", "organising", "bins", "boxes", "tangl*", "take down",
               "taking down"],
              ["holiday", "holidays", "christmas", "xmas", "halloween", "seasonal", "season", "festive", "ornament",
               "ornaments", "christmas lights", "holiday lights", "wreath", "wreaths", "christmas tree",
               "artificial tree", "fake tree", "easter", "thanksgiving"]],
     "not": ["which store", "what store", "a store", "the store", "stores", "buy", "buying", "shop", "shopping",
             "sale", "sales", "ideas", "idea", "inspiration", "decorate", "decorating", "craft*", "diy", "make my own",
             "store bought", "when should", "when do", "when to", "how early", "too early", "real tree",
             "fresh tree", "water the tree"],
     "answers": ["Sort everything by holiday into clear, labeled plastic bins so you can see what's inside. Wrap "
                 "light strands around a piece of cardboard or a coat hanger so they come out untangled, keep "
                 "ornaments in egg cartons or divided ornament boxes, and hang wreaths in a bag. Store it all "
                 "somewhere cool and dry rather than a hot attic, and toss anything broken as you pack so next year "
                 "starts easy."]},
    {"id": "home.laundry.left_in_washer",
     "any": ["overnight", "left in the washer", "left in the washing machine", "sat in the washer",
             "sitting in the washer", "sat in the washing machine", "sitting in the washing machine",
             "forgot my laundry", "forgot the laundry", "forgot a load", "forgot my clothes", "forgot the clothes",
             "forgot about my laundry", "forgot about the laundry", "left my laundry", "left the laundry",
             "left my clothes", "left the clothes", "left wet clothes", "left a load", "all day in the washer",
             "too long in the washer"],
     "also": [["washer", "washing machine", "laundry", "load", "wet clothes", "wet laundry", "washed clothes",
               "clean clothes"]],
     "not": ["soak*", "run the dryer", "run my dryer", "run the washer", "run my washer", "running the washer",
             "dishwasher", "off peak", "electricity", "cheaper", "dry overnight", "dry clothes overnight",
             "hang dry", "air dry", "drying rack", "outside overnight", "line dry"],
     "answers": ["Usually it's fine: if the load still smells fresh, just dry it right away. If it smells sour or "
                 "musty, wash it again with your usual detergent plus a cup of white vinegar or an oxygen booster, "
                 "on the warmest setting the fabric allows, and dry it straight after. Damp clothes start to sour "
                 "after about 8 to 12 hours and can mildew within a day or two."],
     "ask": ""},
    {"id": "home.fridge.leaking",
     "any": ["leak", "leaks", "leaking", "leaked", "leaky", "puddle", "puddles", "water on the floor",
             "water under", "water underneath", "pooling", "water at the bottom", "water in the bottom",
             "dripping", "drips", "wet floor"],
     "also": [_FRIDGE],
     "not": ["car", "roof", "ceiling", "faucet", "sink", "toilet", "dishwasher", "washing machine", "washer",
             "air conditioner", "ac", "water heater", "gas", "refrigerant", "freon", "smell*", "milk", "juice",
             "container", "containers", "bag", "bags", "breast milk"],
     "answers": ["Most often the defrost drain is blocked: meltwater from the freezer backs up and spills under the "
                 "crisper drawers or onto the floor. Unplug the fridge, find the drain hole at the back of the "
                 "fridge or freezer, and flush it with warm water using a turkey baster. Also check that the fridge "
                 "tilts slightly back, that the drain pan underneath isn't cracked, and that the ice maker's water "
                 "line isn't loose or split."],
     "ask": ""},
    {"id": "home.appliance.heat_pump_water_heater",
     "any": ["heat pump water heater*", "hybrid water heater*", "heat pump hot water", "heat pump tank*",
             "heat pump boiler*"],
     "also": [["worth", "worth it", "cost", "costs", "save", "saves", "saving", "savings", "pay off", "pays off",
               "payback", "should i", "good idea", "expensive", "price", "efficient", "efficiency", "pros and cons",
               "better", "vs", "versus", "or", "difference", "work", "works", "how"]],
     "answers": ["Often, yes, if you heat water with electricity now: a heat pump water heater uses roughly 60 to 70% "
                 "less electricity than a standard electric tank, which saves a typical family a few hundred dollars "
                 "a year, so the extra $1,000 to $2,000 up front usually pays back in about 3 to 6 years. It needs a "
                 "roomy spot like a garage or basement, cools the air around it and hums a little, and utility "
                 "rebates often cut the price."],
     "ask": ""},
    {"id": "home.clean.vinegar_baking_soda",
     "any": ["vinegar and baking soda", "baking soda and vinegar", "baking soda with vinegar",
             "vinegar with baking soda", "baking soda vinegar", "vinegar baking soda", "vinegar or baking soda",
             "baking soda or vinegar", "mix baking soda", "mixing baking soda", "mix vinegar", "mixing vinegar"],
     "also": [["clean", "cleans", "cleaning", "cleaner", "cleaners", "work", "works", "effective", "actually",
               "really", "drain", "drains", "scrub*", "grime", "stain", "stains", "mold", "oven", "sink", "toilet",
               "tub", "shower", "grout", "everything", "house", "home"]],
     "not": ["volcano*", "experiment*", "science", "chemical reaction", "reaction", "bake", "baked", "cake*",
             "cookie*", "recipe*", "bleach", "ammonia", "hydrogen peroxide", "hair", "teeth", "skin", "face",
             "dog", "dogs", "cat", "cats", "pet", "pets", "garden", "plants", "weeds"],
     "answers": ["Each one works on its own: vinegar's acid dissolves limescale and soap scum, and baking soda is a "
                 "gentle scrub and deodorizer. Mixed together, though, they mostly cancel out into fizzy salty "
                 "water, so the bubbles look busy but clean no better than either alone (the fizz can help loosen a "
                 "slow drain). Use them one after the other, keep vinegar off marble and granite, and never mix "
                 "vinegar with bleach."],
     "ask": ""},
]
