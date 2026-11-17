"""Choosing things for the home when the examples module has no row: sheets, furniture and kitchen styles,
table, fence and rug materials, door locks, sofa sizes, porch and small-yard ideas, a guest room, a
winter-ready home, keeping bugs out, garage sales, birds and fruit trees. Each needs a choosing word
(types, materials, ideas, best) so a care or repair ask about the same thing stays elsewhere."""

_KINDS = ["type", "types", "kind", "kinds", "option", "options", "material", "materials", "best", "popular",
          "which", "choose", "choosing", "pick", "good", "recommend*", "suggest*", "available", "different",
          "common", "styles", "varieties", "what should i get", "what should i buy", "made of"]

ENTRIES = [
    {"id": "home.choose.sheets",
     "any": ["sheets", "bed sheets", "bedsheets", "sheet set*", "bedding", "bed linen*", "linens"],
     "also": [_KINDS + ["fabric*", "thread count", "softest", "coolest", "cool", "hot sleeper*", "cotton", "linen",
                        "percale", "sateen", "bamboo"]],
     "not": ["baking sheet*", "cookie sheet*", "spreadsheet*", "sheet music", "sheet pan*", "cheat sheet*",
             "balance sheet*", "dryer sheet*", "paper", "wash*", "how often", "stain*", "fold*", "ice", "rain",
             "fitted sheet fold*", "crib", "baby", "dog", "cat", "hamster*", "guinea pig*", "rabbit*", "bird*", "reptile*",
             "chicken*", "horse*", "pet", "pets"],
     "answers": ["The main sheet fabrics are cotton percale (crisp and cool, good for hot sleepers), cotton sateen (silky "
                 "and a little warmer), linen (breathable and softer with every wash), flannel (warm for winter), "
                 "bamboo or Tencel lyocell (smooth and cool) and microfiber (cheap and soft but less breathable). A "
                 "thread count of 200 to 400 is plenty; higher numbers are mostly marketing."]},
    {"id": "home.choose.furniture_styles",
     "any": ["furniture style*", "styles of furniture", "style of furniture", "furniture"],
     "also": [["style", "styles", "look", "looks", "design", "designs", "trend*", "popular", "types", "aesthetic*"]],
     "not": ["outdoor", "patio", "garden", "office chair", "clean*", "polish*", "scratch*", "paint*", "refinish*",
             "assemble", "move", "moving", "sell", "donate", "arrange", "arranging", "layout", "baby", "kids", "dog",
             "cat", "materials"],
     "answers": ["Popular furniture styles are mid-century modern (tapered legs, warm wood, clean curves), modern "
                 "farmhouse (painted wood, linen and black metal), Scandinavian (light wood and simple shapes), "
                 "industrial (metal and reclaimed wood), traditional (rolled arms and rich woods), coastal (white, "
                 "rattan and soft blues) and boho (rattan, layered textiles and plants). Mixing two, like mid-century "
                 "and Scandinavian, keeps a room from looking like a catalog."]},
    {"id": "home.choose.kitchen_styles",
     "any": ["kitchen style*", "kitchen design*", "kitchen decor", "styles of kitchen*", "kitchen look*",
             "kitchen trend*", "kitchen aesthetic*", "style of kitchen", "kitchen ideas", "kitchen inspiration"],
     "also": [["popular", "style", "styles", "types", "kinds", "trend*", "ideas", "design*", "modern", "look"]],
     "not": ["gadget*", "appliance*", "tool*", "recipe*", "knife", "knives", "pots", "pans", "small kitchen"],
     "answers": ["Popular kitchen styles are modern (flat-panel cabinets and minimal hardware), modern farmhouse (white "
                 "Shaker cabinets, wood open shelves and an apron sink), Scandinavian (light wood and white), industrial "
                 "(dark metal, concrete and brick) and traditional (raised-panel cabinets and warm wood). Transitional, "
                 "Shaker cabinets with simple modern finishes, is the safest choice for resale."]},
    {"id": "home.choose.table_materials",
     "any": ["dining table*", "kitchen table*", "dinner table*", "coffee table*", "dining room table*", "table top*",
             "tabletop*"],
     "also": [["material*", "wood", "wooden", "made of", "glass", "marble", "type*", "kind*", "best", "durable",
               "options", "choose", "choosing", "pick"]],
     "not": ["clean*", "polish*", "scratch*", "stain*", "water ring*", "refinish*", "paint*", "decor*", "centerpiece*",
             "set the table", "setting", "manners", "etiquette", "size", "how big", "seats", "game*"],
     "answers": ["Solid wood, like oak, walnut, maple or acacia, is the classic: durable and refinishable, though it can "
                 "dent and scratch. Glass makes a small room feel open but shows fingerprints, marble and stone look "
                 "luxe but stain and chip, metal suits an industrial look, and veneer or laminate over MDF is the "
                 "budget pick. With kids, a solid hardwood or laminate top holds up best."]},
    {"id": "home.choose.fence",
     "any": ["fence", "fences", "fencing"],
     "also": [_KINDS + ["wood", "vinyl", "cheap", "cheapest", "affordable", "privacy", "durable", "last longest",
                        "build", "building", "install*", "new fence"]],
     "not": ["fencing class*", "fencing lesson*", "epee", "foil", "sabre", "saber", "sword*", "olympic*", "sport",
             "on the fence", "sit on the fence", "paint*", "stain*", "repair*", "fix*", "neighbor*", "neighbour*",
             "dog jump*", "electric fence", "invisible fence", "permit*"],
     "answers": ["Common fence materials are wood (cedar or pressure-treated pine, classic and affordable but needing a "
                 "stain every few years), vinyl (almost no upkeep, more upfront), chain link (cheapest and tough, but "
                 "no privacy), aluminum or wrought iron (decorative, good around pools) and composite (a wood look with "
                 "little care). For privacy on a budget, a 6-foot wood fence is the usual pick."]},
    {"id": "home.choose.door_lock",
     "any": ["lock", "locks", "deadbolt", "deadbolts", "door lock*", "smart lock*", "keypad lock*"],
     "also": [["door", "doors", "front door", "back door", "home", "house", "apartment"],
              _KINDS + ["secure", "secure*", "safest", "safe", "upgrade", "change", "replace", "new"]],
     "not": ["locked out", "locksmith", "lock screen", "phone", "car", "bike", "padlock", "suitcase", "luggage",
             "locker", "kids", "child", "toddler", "baby", "dog", "cat", "pet door", "hair", "bathroom door"],
     "answers": ["The main types are deadbolts (a key outside and a thumb turn inside, the best basic security), knob or "
                 "lever locks (convenient but easy to force on their own), keypad locks (no keys to lose), smart locks "
                 "like August, Yale or Schlage Encode (app control and guest codes) and mortise locks on older, heavy "
                 "doors. For a front door, pair a Grade 1 or 2 deadbolt with a reinforced strike plate and 3-inch "
                 "screws."]},
    {"id": "home.choose.rug_material",
     "any": ["rug", "rugs", "area rug*", "carpet", "carpets", "runner", "runners"],
     "also": [["material*", "fiber*", "fibre*", "wool", "synthetic", "made of", "durable", "high traffic",
               "hallway", "entryway", "wear", "last", "which", "type*", "kind*", "best rug*", "best carpet*"],
              ["traffic", "kids", "pets", "dog", "dogs", "cat", "cats", "hallway", "entryway", "durable", "living room",
               "kitchen", "dining", "family", "busy", "material*", "wool", "fiber*"]],
     "not": ["clean*", "stain*", "smell*", "size", "how big", "red carpet", "magic carpet", "runner up", "runners up",
             "running", "race", "marathon", "slide*", "slip*", "pad", "cat pee", "dog pee"],
     "answers": ["For busy areas, wool is the most durable natural fiber and hides dirt well, while polypropylene "
                 "(olefin) and nylon are tough, stain-resistant and cheaper, and indoor-outdoor rugs wipe clean. A low, "
                 "tight pile or flat weave wears better than shag, and darker or patterned designs hide wear. Skip silk, "
                 "viscose and jute in high-traffic spots, and add a non-slip pad."]},
    {"id": "home.choose.sofa_size",
     "any": ["couch", "couches", "sofa", "sofas", "loveseat", "love seat", "sectional"],
     "also": [["small apartment", "small living room", "small space", "small room", "tiny apartment", "studio",
               "small flat", "small house", "tiny living room", "narrow living room"],
              ["size", "how big", "what size", "how long", "fit", "dimensions", "choose", "pick", "best", "which",
               "looking for", "buy", "buying", "need", "get"]],
     "not": ["clean*", "stain*", "smell*", "color*", "colour*", "sleep*"],
     "answers": ["For a small living room, look at apartment-size sofas about 175 to 200 cm (70 to 80 inches) long, or a "
                 "loveseat of 130 to 150 cm (50 to 60 inches), with a shallow depth of 80 to 90 cm (32 to 36 inches). "
                 "Raised legs, slim arms and a light color make it look smaller. Leave about 45 cm (18 inches) to the "
                 "coffee table and 75 to 90 cm (30 to 36 inches) for walkways, and measure doors and stairs first."]},
    {"id": "home.choose.porch",
     "any": ["porch", "porches", "front porch", "stoop", "front step*", "veranda", "front entrance", "front entry"],
     "also": [["decorat*", "decor", "ideas", "look nice", "look nicer", "look better", "spruce up", "style", "styling",
               "welcoming", "inviting", "curb appeal", "makeover", "update"]],
     "not": ["light fixture*", "repair*", "rot*", "paint the porch floor", "package*", "theft", "christmas lights",
             "halloween", "pumpkin*"],
     "answers": ["Start with a new doormat and a fresh coat of paint on the front door, then frame it with a pair of "
                 "planters or pots of seasonal flowers. Add a bench or two chairs with outdoor cushions, a lantern or "
                 "string lights, new house numbers and a seasonal wreath, and keep it uncluttered so it feels "
                 "welcoming rather than busy."]},
    {"id": "home.choose.small_yard",
     "any": ["small backyard", "small back yard", "small yard", "tiny backyard", "tiny yard", "small garden",
             "tiny garden", "small patio", "small outdoor space", "little backyard", "little yard", "small terrace",
             "small courtyard"],
     "also": [["ideas", "idea", "make the most", "design", "designing", "decorat*", "landscap*", "what can i do",
               "use", "look bigger", "tips", "transform", "makeover", "plan", "planning", "layout"]],
     "not": ["vegetable*", "veg", "tomato*", "herb*", "dog", "pool", "trampoline", "shed"],
     "answers": ["Pick one main use, like dining, lounging or growing food, and zone the space around it. Go vertical "
                 "with trellises, wall planters and climbers, use a compact bistro set or a built-in bench with "
                 "storage, and add string lights and an outdoor rug so it feels like a room. Pots and raised beds keep "
                 "plants tidy, and a light-colored fence or an outdoor mirror makes it feel bigger."]},
    {"id": "home.choose.guest_room",
     "any": ["guest room", "guest bedroom", "spare room", "spare bedroom", "guest suite"],
     "also": [["furniture", "set up", "setting up", "need", "essentials", "furnish*", "what to put", "should i put",
               "ideas", "make", "turn", "convert*", "design*", "decorat*"]],
     "not": ["in laws", "mother in law", "father in law", "parents", "mom", "mum", "dad", "grandparent*", "grandma",
             "grandpa", "family", "relatives", "office", "nursery", "gym", "rent it out", "renting it out", "airbnb",
             "roommate", "lodger"],
     "answers": ["The basics are a comfortable bed with a mattress protector, two pillows per person, fresh sheets and an "
                 "extra blanket, a nightstand with a lamp and a charger, and somewhere for a suitcase, like a luggage "
                 "rack or a cleared dresser, plus empty hangers in the closet. A mirror, tissues, a small fan and "
                 "blackout curtains make it feel like a good hotel."]},
    {"id": "home.choose.winter_comfort",
     "any": ["comfortable in the winter", "comfortable in winter", "comfortable during winter", "comfortable this winter",
             "cozy in winter", "cozy in the winter", "cosy in winter", "cosy in the winter", "cozy this winter",
             "cosy this winter", "warmer in winter", "warmer in the winter", "warmer this winter", "winter comfort",
             "cozy for winter", "cosy for winter", "ready for the cold", "warm and cozy", "warm and cosy",
             "snug in winter"],
     "also": [["home", "house", "apartment", "flat", "room", "bedroom", "living room", "place", "condo"]],
     "not": ["dog", "cat", "pet", "baby", "outfit", "clothes", "wear", "car", "bills", "bill", "save money", "cheap",
             "garden", "yard", "chicken*"],
     "answers": ["Seal drafts around doors and windows and hang heavy lined curtains, then layer the floors with rugs and "
                 "the beds and sofa with flannel sheets, throws and blankets. Run a humidifier, since dry air feels "
                 "colder, set ceiling fans to clockwise, and switch to warm lamps and candles. Open the curtains on "
                 "sunny days and close them at dusk to hold in the heat."]},
    {"id": "home.choose.keep_bugs_out",
     "any": ["bugs", "bug", "insects", "pests", "spiders", "ants", "flies", "mosquitoes", "roaches", "cockroaches",
             "critters", "earwigs", "silverfish", "stink bugs"],
     "also": [["keep out", "keep bugs out", "keep them out", "keep insects out", "keep pests out", "out of my house",
               "out of the house", "out of my home", "out of our house", "out of our home", "out of my apartment",
               "getting in", "coming in", "get in", "come in", "prevent", "preventing", "stop", "keep away",
               "bug proof", "pest proof", "keep from coming"]],
     "not": ["garden", "plants", "vegetable*", "tomato*", "lawn", "dog", "cat", "pet", "bites", "bite", "camping",
             "tent", "hotel", "bed bug*", "computer", "software", "code", "car", "food", "picnic", "outdoor*", "patio",
             "deck", "porch", "biting", "horse*", "chicken*", "livestock"],
     "answers": ["Seal the ways in: caulk cracks around windows, doors and pipes, add door sweeps and fix torn screens. "
                 "Then take away food and water, with food in sealed containers, crumbs and spills wiped up, the trash "
                 "emptied often, leaks fixed and a dehumidifier in damp spots. Outside, keep firewood, mulch and "
                 "plants a little away from the walls."]},
    {"id": "home.choose.garage_sale",
     "any": ["garage sale*", "yard sale*", "tag sale*", "moving sale*", "rummage sale*", "estate sale*",
             "stoop sale*", "car boot sale*"],
     "not": ["find a", "near me", "where are", "where can i", "shopping at", "buy at", "finds", "deals at",
             "go to", "going to"],
     "answers": ["Pick a Saturday morning, post it on Facebook Marketplace, Nextdoor and Craigslist with photos of the big "
                 "items, and put bright signs at nearby corners the day before. Price everything with stickers, group "
                 "similar things on tables, keep small bills and change ready, and take payment apps too. Expect early "
                 "birds and haggling, and book a donation pickup for whatever's left."]},
    {"id": "home.choose.attract_birds",
     "any": ["birds", "songbirds", "hummingbirds", "wildlife"],  # pollinators: home.garden.pollinators
     "also": [["attract", "attracts", "attracting", "bring in", "draw", "more", "encourage", "invite", "welcome",
               "friendly"],
              ["garden", "yard", "backyard", "plant", "plants", "flowers", "balcony", "patio", "lawn"]],
     "not": ["keep away", "get rid", "scare", "deter", "stop", "pest*", "allerg*", "sting*", "chicken*", "pet bird*",
             "parrot*", "cat"],
     "answers": ["Plant native flowers and shrubs with seeds and berries, like coneflowers, sunflowers, serviceberry and "
                 "holly, and leave some seed heads standing over winter. Add a bird bath with fresh, shallow water, "
                 "a feeder or two with black-oil sunflower seed, and dense shrubs or a small tree for cover and "
                 "nesting. Skip pesticides so there are insects for the chicks."]},
    {"id": "home.choose.fruit_trees",
     "any": ["fruit tree*", "fruit trees", "apple tree*", "fruit in my yard", "fruit in my garden", "grow fruit",
             "growing fruit"],
     "also": [["easy", "easiest", "grow", "growing", "plant", "planting", "beginner*", "which", "best", "backyard",
               "yard", "garden", "good"]],
     "not": ["prune*", "pruning", "disease*", "pest*", "not fruiting", "no fruit", "dropping", "water*", "fertiliz*",
             "indoor*", "bonsai"],
     "answers": ["Easy fruit trees for beginners are figs, which need little care in warm climates, sour cherries, plums "
                 "and pears, plus apples on dwarf rootstock and, in mild areas, citrus like a Meyer lemon, which also "
                 "grows in a pot. Choose self-fertile varieties so one tree is enough, pick kinds suited to your "
                 "climate zone, and plant in full sun with good drainage."]},
    {"id": "home.choose.garden_water",
     "any": ["save water", "saving water", "conserve water", "use less water", "less water", "water wisely",
             "drought", "water efficient", "water-wise", "waterwise", "dry spell", "hosepipe ban"],
     "also": [["garden", "yard", "lawn", "plants", "flower beds", "flowerbeds", "vegetable garden", "veggie garden",
               "landscap*", "backyard"]],
     "not": ["house", "home", "shower", "toilet", "dishwasher", "washing machine", "bill", "bills", "drink*"],
     "answers": ["Water early in the morning at the roots with a soaker hose or drip line instead of a sprinkler, and "
                 "spread 5 to 8 cm (2 to 3 inches) of mulch to hold moisture in. Collect rainwater in a barrel, group "
                 "plants by how thirsty they are, and choose drought-tolerant ones like lavender, sedum and ornamental "
                 "grasses. Water deeply but less often so roots grow deep."]},
    {"id": "home.choose.feel_like_home",
     "any": ["feel like a home", "feel more like a home", "feel more like home", "feel like home", "feel homey",
             "feel more homey", "feel more lived in", "feel lived in", "more personal", "personal touch*",
             "make it my own", "make it ours", "more homely", "feel homely", "add personality", "more personality",
             "more character"],
     "also": [["house", "home", "apartment", "flat", "place", "room", "new place", "condo", "space"]],
     "not": ["rental", "renting", "landlord", "lease", "deposit", "guest*", "visitor*", "in laws", "parents", "cat",
             "dog", "pet", "kids", "child*", "dorm", "college", "school", "hotel", "office", "work"],
     "answers": ["Fill it with things that mean something to you: framed photos, art you love, books, souvenirs from "
                 "trips and a few plants. Then make it comfortable with lamps instead of overhead lights, a rug, throws "
                 "and cushions, and a signature scent from a candle or diffuser. Small rituals help too, like music "
                 "while you cook or fresh flowers on the table."]},
]
