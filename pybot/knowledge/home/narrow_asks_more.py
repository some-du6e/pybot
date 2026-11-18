"""More narrow asks inside common home topics (task #588), found by probing other aspects of each topic:
outdoor furniture for a wet climate and rusty metal, art size, cutting in a paint line, jobs to leave to a
pro, hardwood in a kitchen, privacy at the window, accent colors, fridge styles and sizes, heat pump dryers,
a dishwasher's cloudy film, lead in tap water, flickering lights, panel upgrades, closet systems, mattresses
for back pain and hot memory foam, granite, CO alarm lifespan, long-blooming flowers, file names, cleaning
cloths instead of paper towels and organizing cleaning supplies."""

_OUTDOOR = ["patio", "outdoor", "outside", "garden", "deck", "porch", "balcony", "backyard", "yard", "poolside"]
_FRIDGE = ["fridge", "fridges", "refrigerator", "refrigerators"]
_ART = ["art", "artwork", "painting", "paintings", "canvas", "print", "prints", "picture", "pictures", "poster",
        "posters", "photo", "photos", "frame", "frames", "mirror", "tapestry"]

ENTRIES = [
    {"id": "home.furniture.outdoor_materials_weather",
     "any": ["teak", "aluminum", "aluminium", "wicker", "rattan", "resin", "wrought iron", "steel", "hdpe", "polywood",
             "recycled plastic", "acacia", "eucalyptus", "cedar", "plastic", "metal or wood", "wood or metal",
             "material", "materials"],
     "also": [_OUTDOOR,
              ["furniture", "chair", "chairs", "table", "tables", "set", "sets", "bench", "benches", "lounger*",
               "dining set", "sofa", "sectional"],
              ["rain", "rainy", "rains", "wet", "humid", "humidity", "coast", "coastal", "salt", "beach", "sun", "sunny",
               "hot", "heat", "climate", "weather", "winter", "winters", "snow", "last", "lasts", "longest", "durable",
               "hold up", "holds up", "low maintenance", "better", "best", "rust", "rot"]],
     "not": ["cushion*", "clean*", "wash*", "paint", "painting", "repaint*", "fix", "repair*", "rusty", "rusting",
             "rusted", "kitchen", "indoor", "bike", "car", "roof", "fence", "siding", "deck boards", "decking",
             "pavers", "concrete", "flooring", "surface"],
     "answers": ["For a wet climate, powder-coated aluminum and HDPE lumber (like Polywood) are the safest bets: neither "
                 "rusts nor rots, and a hose-down is all they need. Teak also holds up to rain thanks to its natural "
                 "oils, though it weathers to silver unless you oil it, while steel and wrought iron rust once the "
                 "coating chips and acacia or eucalyptus need sealing every year."]},
    {"id": "home.furniture.rusty_metal",
     "any": ["rust", "rusty", "rusting", "rusted"],
     "also": [_OUTDOOR + ["wrought iron", "metal"],
              ["chair", "chairs", "table", "tables", "furniture", "bench", "benches", "set", "swing", "glider",
               "frame", "frames", "legs"]],
     "not": ["car", "bike", "bicycle", "tools", "knife", "knives", "pan", "pans", "cast iron", "skillet", "grill",
             "water", "pipes", "sink", "toilet", "screws", "nails", "gutters", "shed roof", "trampoline", "stain on",
             "stains", "clothes", "concrete", "door", "doors", "hinge*", "lock", "locks"],
     "answers": ["Usually, yes. Scrub off the loose rust with a wire brush or coarse sandpaper, wipe away the dust, and "
                 "brush a rust converter or rust-inhibiting primer onto any bare spots. Then give it two light coats of "
                 "spray paint made for outdoor metal, such as Rust-Oleum, and touch up chips each spring so water can't "
                 "get under the paint again."]},
    {"id": "home.decor.art_size",
     "any": ["what size", "how big", "how large", "how wide", "size of", "big enough", "too small", "too big",
             "right size", "scale"],
     "also": [_ART, ["bed", "king bed", "queen bed", "sofa", "couch", "headboard", "mantel", "console", "dresser",
                     "fireplace", "sideboard", "wall", "over the", "above the", "above my", "over my"]],
     "not": ["rug", "rugs", "tv", "television", "curtain*", "frame size", "print size", "resolution", "pixels", "dpi",
             "photo paper", "paper size", "file", "camera", "mirror for the bathroom"],
     "answers": ["Aim for art about two-thirds the width of the furniture under it. A king bed is about 193 cm (76 "
                 "inches) wide, so look for a piece around 120 to 130 cm (48 to 52 inches) across, or a pair or row of "
                 "three with 5 to 10 cm (2 to 4 inches) between them. Hang it 20 to 25 cm (8 to 10 inches) above the "
                 "headboard or sofa back."]},
    {"id": "home.paint.cutting_in",
     "any": ["cut in", "cutting in", "straight line", "straight lines", "clean line", "clean lines", "crisp line",
             "crisp lines", "sharp line", "neat line", "edges", "edge", "where the wall meets", "meets the ceiling",
             "along the ceiling", "without tape", "painters tape", "painter's tape", "bleed*"],
     "also": [["paint", "painting", "painted", "repaint*", "brush", "roller"]],
     "not": ["car", "canvas", "nails", "nail polish", "makeup", "eyeliner", "lips", "hair", "fence", "cabinet*",
             "furniture", "watercolor*", "acrylic*", "art", "drawing", "lawn", "garden"],
     "answers": ["Use a good 5 to 6 cm (2 to 2.5 inch) angled brush, dip only the bottom third of the bristles, and "
                 "start a finger's width from the line, then push the paint toward it in one slow, steady pull. If you "
                 "use painter's tape, press the edge down hard and seal it with a thin coat of the wall color first, so "
                 "any bleed is invisible, then peel it off while the last coat is still slightly wet."]},
    {"id": "home.improve.leave_to_a_pro",
     "any": ["never try", "never do", "should not try", "should not do", "should i not do", "not diy", "never diy",
             "leave to a pro", "leave to the pros", "leave to a professional", "leave to professionals",
             "too dangerous", "need a professional", "need a pro", "call a professional", "call a pro",
             "hire a professional for", "hire a pro for"],
     "also": [["repair", "repairs", "fix", "fixes", "job", "jobs", "project", "projects", "work", "home", "house",
               "myself", "diy", "renovation*", "improvement*"]],
     "not": ["car", "hair", "taxes", "lawyer", "computer", "website", "wedding", "moving", "makeup"],
     "answers": ["Leave anything that can kill you or cost a fortune if it goes wrong to a licensed pro: electrical "
                 "panel work and new circuits, gas lines and gas appliances, main water and sewer lines, roofing, "
                 "removing or cutting into walls that might be load-bearing, and disturbing asbestos or lead paint. "
                 "Painting, patching drywall, swapping a faucet and laying click flooring are fair game."]},
    {"id": "home.flooring.hardwood_kitchen",
     "any": ["hardwood", "wood floor", "wood floors", "wooden floor", "wooden floors", "engineered wood"],
     "also": [["kitchen", "kitchens", "bathroom", "bathrooms", "laundry", "mudroom", "entryway"]],
     "not": ["clean*", "scratch*", "refinish*", "squeak*", "cabinet*", "countertop*", "table", "cutting board*",
             "spoon*", "utensil*"],
     "answers": ["Hardwood works in a kitchen if you treat it kindly: a factory-finished or well-sealed floor handles "
                 "everyday spills as long as you wipe them up quickly, and rugs at the sink and dishwasher catch the "
                 "drips. A dishwasher or sink leak is what ruins it, so if you'd rather not worry, luxury vinyl plank "
                 "or tile look like wood and are fully waterproof. Skip solid hardwood in bathrooms."]},
    {"id": "home.window.privacy",
     "any": ["privacy", "private", "neighbors can see", "people can see in", "see into", "see in", "see inside",
             "faces the street", "facing the street", "street facing"],
     "also": [["blind", "blinds", "curtain", "curtains", "drapes", "shade", "shades", "shutters", "window", "windows",
               "window film"]],
     "not": ["fence", "hedge", "yard", "backyard", "garden", "deck", "patio", "online", "phone", "app", "settings",
             "camera", "data", "hot tub", "pool"],
     "answers": ["For a street-facing room, top-down, bottom-up cellular shades are hard to beat: lower the top for "
                 "daylight while the bottom stays covered. Blinds give more control than curtains alone, and layering "
                 "sheer curtains for daytime with lined or blackout ones for night covers both. Frosted window film is "
                 "a cheap, renter-friendly fix for a bathroom or front door."]},
    {"id": "home.decor.accent_colors",
     "any": ["accent color*", "accent colour*", "pop of color", "pop of colour", "pops of color", "add color",
             "add colour", "add some color", "add some colour", "bring in color", "bring in colour", "color accents"],
     "also": [["room", "living room", "bedroom", "neutral", "beige", "gray", "grey", "white", "sofa", "couch", "decor",
               "space", "home", "apartment", "pick", "choose"]],
     "not": ["outfit*", "wardrobe", "clothes", "dress", "nails", "hair", "makeup", "website", "logo", "garden", "car",
             "accent wall"],
     "answers": ["Pick one or two accent colors from something you already love in the room, like a rug, a painting or "
                 "a throw, and use the 60-30-10 rule: 60% your main neutral, 30% a secondary shade, 10% accent. Repeat "
                 "each accent in at least three places, such as cushions, a vase and a print, so it looks planned. "
                 "Rust, olive, navy and mustard all sit well with neutrals."]},
    {"id": "home.appliance.fridge_styles",
     "any": ["french door", "side by side", "top freezer", "bottom freezer", "counter depth", "top mount",
             "bottom mount"],
     "also": [_FRIDGE + ["freezer", "freezers"]],
     "not": ["repair", "fix", "leak*", "noise*", "broken", "patio door", "closet door"],
     "answers": ["A French door fridge gives you a wide fresh-food shelf for platters and pizza boxes, with the freezer "
                 "in a pull-out drawer below. A side-by-side has narrow doors that suit a tight galley kitchen and a "
                 "taller freezer, but its shelves are too narrow for wide dishes. Top-freezer models are the cheapest "
                 "and most reliable, and counter-depth versions of any style sit flush with the cabinets but hold less."]},
    {"id": "home.appliance.fridge_size",
     "any": ["what size", "how big", "how large", "how many cubic feet", "cubic feet", "cu ft", "capacity",
             "size fridge", "size refrigerator", "big enough"],
     "also": [_FRIDGE],
     "not": ["mini fridge", "dorm", "office", "rv", "camper", "wine", "beer", "repair", "fix"],
     "answers": ["Plan on about 4 to 6 cubic feet (110 to 170 liters) of fridge space per adult, so a family of four is "
                 "well served by about 20 to 25 cubic feet. Before you buy, measure the opening's width, height and "
                 "depth, leave about 2.5 cm (1 inch) at the top and back for airflow, and check that the doors can swing "
                 "fully open past walls and the counter."]},
    {"id": "home.appliance.heat_pump_dryer",
     "any": ["heat pump dryer*", "heat pump tumble dryer*", "ventless dryer*", "condenser dryer*", "heat pump clothes"],
     "ask": "",
     "answers": ["A heat pump dryer uses about half the energy of a standard one and is gentler on clothes, and it needs "
                 "no outside vent. The catches are a higher price, often $1,000 or more, and longer drying times, so "
                 "it pays back fastest if you run a lot of loads or have nowhere to vent. Clean its lint filter every "
                 "load and the condenser filter every few weeks."]},
    {"id": "home.appliance.dishwasher_film",
     "any": ["cloudy", "film", "filmy", "residue", "white spots", "spots", "chalky", "hazy", "gritty", "streaky"],
     "also": [["dishwasher", "dishes", "glassware", "wine glasses", "drinking glasses", "plates"]],
     "not": ["by hand", "hand wash*", "movie*", "camera", "contact lens*", "eye glasses", "eyeglasses", "sunglasses",
             "reading glasses", "lens", "lenses", "windows", "window", "mirror", "car", "shower", "drinking glasses of"],
     "ask": "Do you have hard water where you live?",
     "answers": ["That haze is usually hard-water scale if vinegar wipes it off. Top up the rinse aid, switch to a "
                 "detergent with a built-in rinse agent, and once a month run the machine empty on its hottest setting "
                 "with a bowl of white vinegar or a citric acid cleaner standing upright on the top rack. If the haze "
                 "won't come off, it's etching from too much detergent in soft water, which is permanent, so cut back."]},
    {"id": "home.hazard.lead_water",
     "any": ["lead"],
     "also": [["water", "tap", "taps", "pipes", "pipe", "plumbing", "faucet", "drinking water"]],
     "not": ["lead to", "leads to", "leading to", "led to", "take the lead", "lead role", "lead singer", "dog lead",
             "pencil", "lead the", "lead a", "lead my", "lead in the play", "lead paint"],
     "weight": 0.1,  # above health.hydration.enough (0.63), which takes "how can I tell if ... water"
     "ask": "",
     "answers": ["You can't see, smell or taste lead, so test: many water utilities test for free, and a state-certified "
                 "lab kit costs about $20 to $50. Homes built before 1986 are most at risk from lead pipes and solder. "
                 "Until you know, run the cold tap for 1 to 2 minutes when water has sat for hours, use only cold water "
                 "for drinking and cooking, and use a filter certified to NSF/ANSI 53 for lead."]},
    {"id": "home.electrical.flickering_lights",
     "any": ["flicker", "flickers", "flickering", "flickered", "dimming", "dim when", "lights dim", "lights go dim",
             "brighten and dim"],
     "also": [["light", "lights", "lighting", "bulb", "bulbs", "lamp", "lamps", "fixture", "fixtures"]],
     "not": ["tv", "screen", "monitor", "phone", "laptop", "candle*", "eye*", "migraine*", "car", "headlight*",
             "christmas lights", "fairy lights", "string lights", "fluorescent tube"],
     "answers": ["One flickering light is usually a loose bulb or an LED on a dimmer that isn't LED-compatible, so "
                 "tighten or swap the bulb first. If several lights flicker or dim when the fridge, AC or microwave "
                 "kicks on, there's likely a loose connection or an overloaded circuit, and that needs an electrician. "
                 "A buzzing switch, a warm outlet or a burning smell means call one today."]},
    {"id": "home.electrical.panel_upgrade",
     "any": ["electrical panel", "breaker panel", "breaker box", "fuse box", "service panel", "panel upgrade",
             "upgrade my panel", "upgrade the panel", "100 amp", "60 amp", "200 amp"],
     "also": [["upgrade", "upgraded", "upgrading", "replace", "replaced", "replacing", "old", "outdated", "need",
               "signs", "enough", "too small", "safe"]],
     "not": ["solar", "battery", "generator"],
     "answers": ["Signs it's time: breakers that trip often, lights that dim when big appliances start, a warm, "
                 "buzzing or rusty panel, an old fuse box, or a 60 to 100 amp service when you're adding an EV "
                 "charger, a heat pump or a hot tub. Panels from Federal Pacific and Zinsco have a history of failing "
                 "and are worth replacing outright. An upgrade to 200 amps typically runs $1,500 to $4,000."]},
    {"id": "home.organize.closet_systems",
     "any": ["closet system*", "closet organizer*", "closet organiser*", "closet kit*", "elfa", "california closets",
             "custom closet*", "closet built in*", "built in closet*"],
     "also": [["worth", "worth it", "cost", "price", "expensive", "money", "should i", "good idea", "best", "vs",
               "or"]],
     "answers": ["For a reach-in closet you use every day, usually yes: a basic wire or laminate kit from IKEA, Elfa or "
                 "a hardware store costs about $100 to $400 to put in yourself and roughly doubles the usable space "
                 "with a second rod and shelves. Custom built-ins at $1,000 to $3,000 or more pay off mainly in a "
                 "walk-in closet or a home you'll stay in for years."]},
    {"id": "home.mattress.back_pain",
     "any": ["back pain", "bad back", "sore back", "back hurts", "back problems", "lower back", "back ache",
             "backache"],
     "also": [["mattress", "mattresses", "mattress topper", "firmness", "new bed", "best bed", "bed for"]],
     "not": ["pregnan*", "sciatica surgery"],
     "answers": ["Most people with back pain do best on a medium-firm mattress, about 6 to 7 on the 10-point firmness "
                 "scale, which keeps the spine straight without pressure points. Side sleepers usually want a bit "
                 "softer, back and stomach sleepers a bit firmer, and hybrids or latex give more support than "
                 "all-foam. Buy one with at least a 100-night trial, since your back is the only real test."]},
    {"id": "home.mattress.sleeps_hot",
     "any": ["sleeps hot", "sleeps really hot", "sleeps so hot", "too hot", "so hot", "really hot", "very hot",
             "hot at night", "traps heat", "trapping heat", "retains heat", "holds heat", "sweaty", "sweating"],
     "also": [["memory foam", "foam mattress", "mattress", "mattress topper", "foam topper"]],
     "not": ["menopause", "hot flash*", "fever", "baby", "dog", "cat"],
     "ask": "",
     "answers": ["Memory foam holds body heat, so let air in around it: put it on a slatted base instead of a solid "
                 "platform, add a breathable latex or gel-infused topper, and switch to cotton percale, linen or "
                 "bamboo sheets with a breathable mattress protector. A fan at the foot of the bed helps on warm "
                 "nights, and a hybrid with coils is the cooler choice next time."]},
    {"id": "home.clean.granite",
     "any": ["granite", "quartz countertop*", "quartz counter*", "marble countertop*", "marble counter*",
             "stone countertop*", "stone counter*"],
     "also": [["clean", "cleaning", "cleaner", "cleaners", "wipe", "safe", "use on", "disinfect*", "stain*", "seal",
               "sealing", "sealed", "care"]],
     "not": ["school", "rock", "rocks", "igneous", "geology", "formed", "how is granite made", "cost", "price",
             "install*"],
     "answers": ["Wipe granite with warm water and a few drops of dish soap, or a pH-neutral stone cleaner, and dry it "
                 "with a soft cloth. Skip vinegar, lemon, bleach, ammonia and scouring powders, which dull the finish "
                 "and wear down the sealer. Test the seal once a year by leaving a few drops of water on it: if they "
                 "soak in within a few minutes, it's time to reseal."]},
    {"id": "home.safety.co_alarm_lifespan",
     "any": ["carbon monoxide detector*", "carbon monoxide alarm*", "co detector*", "co alarm*"],
     "also": [["replace", "replacing", "replaced", "how long", "last", "lifespan", "expire*", "old", "years",
               "end of life", "how often"]],
     "not": ["going off", "goes off", "beeping", "sounding", "alarm went off"],
     "weight": 0.05,
     "answers": ["Replace carbon monoxide alarms every 5 to 7 years, or 10 for sealed long-life models: the date is on "
                 "the back, and many start chirping in a set pattern when they reach end of life. Test them monthly "
                 "with the button, change replaceable batteries once a year, and keep one on every level and outside "
                 "each sleeping area."]},
    {"id": "home.garden.long_blooming",
     "any": ["bloom all summer", "blooms all summer", "flower all summer", "flowers all summer", "all summer long",
             "bloom all season", "blooms all season", "long blooming", "long flowering", "bloom the longest",
             "bloom longest", "keep blooming", "flower for months", "bloom from spring", "continuous bloom",
             "repeat bloom*", "rebloom*"],
     "also": [["flower", "flowers", "plant", "plants", "bloom", "blooms", "perennial*", "annual*", "garden"]],
     "not": ["rose", "roses", "orchid*", "houseplant*", "indoor", "hydrangea*"],
     "answers": ["For flowers all summer, annuals are the workhorses: zinnias, cosmos, marigolds, petunias, salvia and "
                 "geraniums bloom from early summer to frost. Long-blooming perennials include black-eyed Susans, "
                 "coneflowers, catmint, coreopsis and Stella de Oro daylilies. Deadhead spent flowers and feed every "
                 "few weeks, and most will keep going."]},
    {"id": "home.digital.file_names",
     "any": ["name my files", "name files", "naming files", "naming my files", "file names", "file naming",
             "filenames", "naming convention*", "name my documents", "name documents", "rename files",
             "renaming files"],
     "answers": ["Use one pattern everywhere: date first as YYYY-MM-DD, then the project and what it is, like "
                 "2025-03-14_taxes_receipts. Dates written that way sort in order on their own. Skip spaces and "
                 "symbols (use hyphens or underscores), add v1, v2 instead of 'final', and keep the same few words for "
                 "the same things so search finds them."]},
    {"id": "home.clean.paper_towel_swap",
     "any": ["paper towel*", "paper napkins", "kitchen roll"],
     "also": [["instead", "instead of", "replace", "replacement", "alternative*", "stop using", "stop buying",
               "less", "reusable", "swap", "without"]],
     "not": ["hands", "drying hands", "craft*", "bacon", "microwave"],
     "answers": ["Microfiber cloths are the best swap: they grab dust and grease with just water and last hundreds of "
                 "washes. Keep a stack in a drawer, use Swedish dishcloths for wiping counters and spills, cut old "
                 "T-shirts and towels into rags for the messy jobs, and wash them all together in a hot load without "
                 "fabric softener, which stops microfiber from absorbing."]},
    {"id": "home.organize.cleaning_supplies",
     "any": ["cleaning supplies", "cleaning products", "cleaning stuff", "cleaning things", "cleaners"],
     "also": [["organiz*", "organis*", "store", "storing", "storage", "where should i keep", "where do i keep",
               "where to keep", "spread", "all over", "everywhere", "mess", "messy", "clutter*"]],
     "not": ["kid", "kids", "child", "children", "toddler*", "baby", "babies", "grandkids", "pet", "pets", "dog",
             "cat", "garage", "car", "vacuum*", "dry clean*"],
     "answers": ["Keep a cleaning caddy with the everyday basics (all-purpose spray, glass cleaner, microfiber cloths and "
                 "a scrub brush) in each bathroom or one per floor, so you carry it room to room. Store backups and big "
                 "bottles together in one spot, like a pull-out bin under the kitchen sink with a tension rod to hang "
                 "spray bottles, and keep bleach and anything toxic up high."]},
    {"id": "home.clean.roommate_chores",
     "any": ["roommate", "roommates", "flatmate", "flatmates", "housemate", "housemates", "roomie", "roomies"],
     "also": [["chore", "chores", "cleaning", "clean", "dishes", "tidy", "mess", "messy", "rota", "cleaning schedule",
               "fair", "fairly", "split", "share the", "bathroom", "trash", "garbage"]],
     "not": ["rent", "bills", "utilities", "groceries", "lease", "deposit", "move out", "moving out", "noise", "loud",
             "boyfriend", "girlfriend", "party", "parties", "guests", "food", "steal*", "find a roommate",
             # Mixed cleaners and a sick roommate are safety and germ asks, not who cleans when.
             "mixed", "mixing", "bleach", "ammonia", "chlorine", "fumes", "toxic", "poison*", "coughing", "flu",
             "sick", "covid", "contagious", "stomach bug", "catch it"],
     "ask": "How many of you share the place?",
     "answers": ["Write down every job and how often it needs doing, then take turns: each week everyone moves one row "
                 "down the list, tracked on a whiteboard on the fridge or an app like Tody or OurHome, so the worst "
                 "jobs come round to each person equally. Agree on what done means up front, like dishes washed by "
                 "bedtime and trash out the night before pickup, and hold a five-minute check-in each month to swap "
                 "jobs that aren't working."]},
    {"id": "home.furnish.dim_at_night",
     "any": ["at night", "in the evening", "in the evenings", "evenings", "after dark", "overhead light",
             "ceiling light", "one light", "only light", "main light", "the overhead"],
     "also": [["dim", "dark", "gloomy", "dull", "not bright enough", "not enough light", "brighten", "brighter",
               "too dark"],
              ["living room", "room", "bedroom", "lounge", "den", "family room", "apartment", "flat", "kitchen",
               "basement", "home"]],
     "not": ["sleep", "sleeping", "melatonin", "screen", "phone", "outside", "outdoor", "outdoors", "yard", "garden",
             "street", "porch", "driveway", "car", "driving", "plants", "eyes", "migraine", "scared", "afraid",
             "fear", "baby", "nursery", "night light"],
     "answers": ["One ceiling light leaves the edges of a room in shadow, so light it at several heights: a floor lamp "
                 "tucked into the darkest corner (an uplighter that throws light at the ceiling spreads it best), one "
                 "or two table lamps beside the seating, and warm bulbs of about 2700 K and at least 800 lumens each. "
                 "A brighter ceiling fixture on a dimmer gives you both bright and cozy."]},
]
