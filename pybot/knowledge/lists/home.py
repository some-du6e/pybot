"""Home: furniture, appliances, decor, safety, plants and garden."""

LISTS = [
    {"id": "home.mattresses",
     "any": ["mattress*"],
     "answers": ["The main types of mattresses are memory foam (contours to your body and absorbs motion), "
                 "innerspring (bouncy and cooler, the traditional kind), hybrid (coils topped with foam, a mix "
                 "of both), latex (responsive and durable) and adjustable airbeds. Side sleepers usually like a "
                 "softer foam or hybrid; back and stomach sleepers do better on medium-firm."],
     "pick": "If you're unsure, a medium-firm hybrid suits most sleepers, and buying from a brand with a 100-night trial takes the risk out."},
    {"id": "home.pillows",
     "any": ["pillow*"],
     "not": ["throw pillow*", "decor*"],
     "answers": ["The main pillow types are memory foam (supportive and contouring), down and feather (soft and "
                 "squishable), down alternative (hypoallergenic), latex (bouncy and cool), buckwheat (firm and "
                 "adjustable) and contour or cervical pillows for neck pain. Side sleepers need a thicker "
                 "pillow, stomach sleepers a thin one."]},
    {"id": "home.beds",
     "any": ["bed frame*", "types of bed*", "kinds of bed*", "bed type*", "beds"],
     "not": ["flower bed*", "garden bed*", "raised bed*", "dog bed*", "cat bed*", "pet bed*", "bed bug*"],
     "answers": ["Common bed types are platform beds (no box spring needed), panel and sleigh beds, canopy and "
                 "four-poster beds, upholstered beds, storage beds with drawers, daybeds, bunk and loft beds for "
                 "small rooms, and adjustable beds. A storage or platform bed is a great pick for small "
                 "bedrooms."]},
    {"id": "home.washing_machines",
     "any": ["washing machine*", "washer*", "clothes washer*", "laundry machine*"],
     "not": ["dishwasher*", "pressure washer*", "window washer*", "car wash*"],
     "answers": ["There are two main types: front-loaders, which use less water and energy and are gentler on "
                 "clothes, and top-loaders, which cost less and are easier on your back. Top-loaders come with "
                 "an agitator (faster, rougher on fabric) or a high-efficiency impeller, and compact or "
                 "washer-dryer combos suit small spaces."],
     "pick": "If you have the space, a front-loader is usually the better long-term buy because it cleans well and saves water and energy."},
    {"id": "home.dishwashers",
     "any": ["dishwasher*"],
     "answers": ["The main dishwasher types are built-in models (the standard 24-inch size under the counter), "
                 "compact 18-inch models for small kitchens, drawer dishwashers, and portable or countertop "
                 "units for rentals. Bosch, Miele and KitchenAid are known for quiet, reliable machines."]},
    {"id": "home.refrigerators",
     "any": ["refrigerator*", "fridge*"],
     "not": ["magnet*", "food*", "leftover*", "store*"],
     "answers": ["The main refrigerator styles are top-freezer (cheapest and most efficient), bottom-freezer, "
                 "side-by-side, French door (the most popular, with a bottom freezer drawer), counter-depth "
                 "and compact mini fridges. French door models give the best access to fresh food."],
     "pick": "A French door model is the most popular all-rounder; top-freezer models are the cheapest and most efficient."},
    {"id": "home.vacuums",
     "any": ["vacuum*", "hoover*"],
     "not": ["space", "physics", "flask*", "tube*"],
     "answers": ["The main types of vacuum cleaners are uprights (powerful, great for carpets), canisters "
                 "(flexible for stairs and hard floors), cordless stick vacuums (light and handy, like Dyson or "
                 "Shark), robot vacuums (Roomba, Roborock) and handhelds for quick cleanups. A cordless stick "
                 "suits most apartments."],
     "pick": "For most homes a cordless stick vacuum is the handiest pick, with a robot vacuum as a nice extra for daily upkeep."},
    {"id": "home.kitchen_appliances",
     "any": ["kitchen appliance*", "small appliance*", "kitchen gadget*", "countertop appliance*"],
     "answers": ["Popular kitchen appliances are an air fryer, a slow cooker or Instant Pot, a blender, a food "
                 "processor, a stand mixer for bakers, a toaster oven, a coffee maker and an electric kettle. "
                 "An air fryer and an Instant Pot save the most time on weeknights."]},
    {"id": "home.energy_upgrades",
     "any": ["energy efficien*", "energy saving*", "save energy", "energy upgrade*", "efficiency upgrade*",
             "eco friendly upgrade*", "green upgrade*", "lower my energy bill*", "reduce energy*"],
     "not": ["appliance*", "car*", "vehicle*", "dog*", "cat*"],
     "answers": ["Good energy upgrades are LED bulbs, a smart thermostat, sealing drafts around doors and "
                 "windows, more attic insulation, Energy Star appliances and low-flow showerheads, and for "
                 "bigger budgets a heat pump or solar panels. Insulation and air sealing usually give the "
                 "biggest savings for the money."]},
    {"id": "home.efficient_appliances",
     "any": ["appliance*"],
     "also": [["energy*", "efficien*", "eco friendly", "electricity", "save money", "power bill*"]],
     "answers": ["The best energy-efficient choices are Energy Star appliances: a heat pump water heater, a "
                 "heat pump dryer, an induction cooktop, an efficient fridge, a front-load washer and a "
                 "dishwasher with an eco mode. Replacing an old fridge or water heater usually saves the most."]},
    {"id": "home.outdoor_furniture_materials",
     "any": ["material*"],
     "also": [["outdoor furniture", "patio furniture", "garden furniture", "outdoor", "patio", "deck",
               "backyard", "yard"]],
     "answers": ["Common outdoor furniture materials are teak and other hardwoods (beautiful and "
                 "weather-resistant), aluminum (light and rust-proof), wrought iron (heavy and sturdy), "
                 "all-weather resin wicker, and recycled plastic or HDPE (very low maintenance). In rainy "
                 "climates, aluminum or HDPE is easiest to care for."]},
    {"id": "home.outdoor_furniture",
     "any": ["outdoor furniture", "patio furniture", "garden furniture", "backyard furniture", "deck furniture"],
     "answers": ["Popular outdoor furniture includes a dining set for meals outside, a sectional or loveseat "
                 "with weather-resistant cushions, Adirondack chairs, chaise lounges, a hammock, a fire pit "
                 "with seating, and an umbrella or pergola for shade. Aluminum and teak pieces last for "
                 "years."]},
    {"id": "home.security",
     "any": ["security system*", "home security", "alarm system*", "security camera*", "security device*",
             "security option*", "home alarm*"],
     "answers": ["Common home security options are professionally monitored systems like ADT, self-monitored "
                 "DIY kits such as SimpliSafe or Ring Alarm, video doorbells (Ring, Google Nest, Arlo), smart "
                 "locks, motion-sensor lights and indoor or outdoor cameras. A DIY kit plus a video doorbell is "
                 "an affordable start."]},
    {"id": "home.wall_art",
     "any": ["wall art", "wall decor*", "art for the wall*", "art for my wall*", "wall hanging*", "artwork",
             "art for my living room", "art for the living room", "things to hang"],
     "answers": ["Popular types of wall art are framed prints and photography, canvas paintings, gallery walls "
                 "that mix several frames, large mirrors, woven tapestries, metal wall sculptures, and "
                 "botanical or abstract prints. In a living room, one large piece above the sofa or a gallery "
                 "wall makes the biggest impact."]},
    {"id": "home.decor_styles",
     "any": ["interior design style*", "decorating style*", "design style*", "decor style*", "home decor style*",
             "interior style*", "styles of decor*", "home style*", "decor idea*", "decorating idea*",
             "interior design trend*", "decor trend*", "home decor"],
     "answers": ["Popular interior styles include modern, mid-century modern, Scandinavian (light wood, white "
                 "walls, cozy textiles), farmhouse, industrial (exposed brick and metal), bohemian, minimalist, "
                 "coastal and traditional. Scandinavian and mid-century modern are especially easy to mix."]},
    {"id": "home.color_schemes",
     "any": ["color scheme*", "colour scheme*", "paint color*", "paint colour*", "wall color*", "color*",
             "colour*"],
     "also": [["room", "rooms", "bedroom*", "living room*", "kitchen*", "bathroom*", "wall*", "paint*", "home",
               "house", "decor*"]],
     "not": ["hair", "car*", "fashion", "wear*", "outfit*"],
     "answers": ["Popular color schemes for a home are warm whites with natural wood, soft sage green with "
                 "cream, navy with crisp white and brass, greige and taupe neutrals, terracotta with blush, and "
                 "moody charcoal or deep green for a cozy den. Calm blues and greens work well in bedrooms."]},
    {"id": "home.houseplants",
     "any": ["houseplant*", "house plant*", "indoor plant*", "plants for my home", "plants for the house",
             "plants for my apartment", "low light plant*", "office plant*", "plants for beginners",
             "easy plant*", "plants that are easy", "plants to grow indoors"],
     "answers": ["Easy houseplants include the snake plant, pothos, ZZ plant, spider plant, peace lily, "
                 "philodendron and rubber plant, all forgiving if you forget to water. Succulents and cacti "
                 "love a sunny window but need very little water."]},
    {"id": "home.flowers_to_grow",
     "any": ["flower*", "bloom*", "perennial*", "annuals"],
     "also": [["grow*", "garden*", "plant*", "easy", "beginner*", "yard", "backyard", "balcony"]],
     "not": ["bouquet*", "wedding*", "valentine*", "deliver*", "part*", "pollinat*"],
     "answers": ["Easy flowers to grow from seed are marigolds, zinnias, sunflowers, cosmos, nasturtiums and "
                 "sweet peas, and reliable perennials are black-eyed Susans, coneflowers, daylilies, lavender "
                 "and hostas for shade. Most just need sun and regular watering."]},
    {"id": "home.flowers",
     "any": ["flower", "flowers"],
     "not": ["grow*", "garden*", "plant*", "part*", "pollinat*", "science", "biology"],
     "answers": ["Popular flowers include roses, tulips, sunflowers, lilies, daisies, orchids, peonies, "
                 "hydrangeas and carnations. Roses and peonies are favorites for bouquets, and sunflowers bring "
                 "instant cheer to a room."]},
    {"id": "home.vegetables_to_grow",
     "any": ["vegetable*", "veggie*", "crop*", "produce"],
     "also": [["grow*", "garden*", "plant*", "beginner*", "balcony", "raised bed*"]],
     "not": ["shade", "shady", "pest*", "bug*"],
     "answers": ["Easy vegetables for beginners are lettuce and salad greens, radishes, zucchini, cherry "
                 "tomatoes, green beans, peas, spinach and kale, plus herbs like basil and mint. Radishes and "
                 "lettuce are ready in about a month, which keeps you motivated."]},
    {"id": "home.garden_tools",
     "any": ["garden tool*", "gardening tool*", "tool*", "equipment", "supplies", "gardening supplies",
             "gardening equipment", "things i need", "things i will need"],
     "also": [["garden*", "yard work", "lawn", "plant*"]],
     "not": ["photo*", "camera*"],
     "answers": ["Basic garden tools are a hand trowel, pruning shears, a spade or shovel, a garden fork, a "
                 "rake, a hoe, sturdy gloves, a watering can or hose with a spray nozzle, and a wheelbarrow for "
                 "bigger jobs. A trowel, pruners and gloves are enough to get started."]},
    {"id": "home.toolkit",
     "any": ["tool", "tools", "toolkit", "tool kit", "tool box", "toolbox"],
     "also": [["home", "house", "homeowner*", "apartment", "basic", "every", "diy", "repair*", "fix"]],
     "not": ["garden*", "lawn", "kitchen", "cooking", "online", "software", "app*", "ai", "digital",
             "marketing", "study", "learning"],
     "answers": ["A basic home toolkit has a hammer, a set of screwdrivers (flat and Phillips), an adjustable "
                 "wrench, pliers, a tape measure, a utility knife, a level, an Allen key set, a stud finder and "
                 "a cordless drill. With those you can handle most small repairs and furniture assembly."]},
    {"id": "home.flooring",
     "any": ["flooring*", "floors", "floor type*", "types of floor*", "floor option*"],
     "answers": ["Common flooring types are hardwood, engineered wood, laminate, luxury vinyl plank (waterproof "
                 "and affordable), ceramic or porcelain tile, carpet and natural stone. Luxury vinyl is popular "
                 "for kitchens and bathrooms, while hardwood adds the most value to a home."],
     "pick": "For busy homes and kitchens, luxury vinyl plank is the best value: waterproof, tough and affordable."},
    {"id": "home.countertops",
     "any": ["countertop*", "counter top*", "worktop*"],
     "not": ["appliance*"],
     "answers": ["Popular countertop materials are quartz (durable and low maintenance), granite, marble "
                 "(beautiful but stains easily), butcher block wood, laminate (the budget choice), solid "
                 "surface, concrete and stainless steel. Quartz is the most popular all-rounder for kitchens."]},
    {"id": "home.cleaning_supplies",
     "any": ["cleaning supplies", "cleaning product*", "cleaning tool*", "cleaning essential*", "cleaning item*",
             "cleaners", "cleaning stuff"],
     "answers": ["Basic cleaning supplies are an all-purpose spray, dish soap, glass cleaner, a disinfectant, "
                 "baking soda and white vinegar, microfiber cloths, sponges, a toilet brush, a mop and bucket, "
                 "a vacuum and rubber gloves. Microfiber cloths with warm water and a drop of dish soap handle "
                 "most jobs."]},
    {"id": "home.rooms_to_remodel",
     "any": ["room*", "area*", "part* of the house", "part* of my home", "projects"],
     "also": [["remodel*", "renovat*", "upgrade*", "redo", "makeover", "resale"]],
     "answers": ["Kitchens and bathrooms usually give the best return when you remodel, followed by adding or "
                 "updating a home office, finishing the basement as extra living space, and refreshing the "
                 "main living area. Smaller jobs like paint, lighting and new flooring also make a big "
                 "difference for less money."]},
    {"id": "home.hvac_maintenance",
     "any": ["thing*", "task*", "step*", "maintenance", "check*", "basic*"],
     "also": [["hvac", "heating and cooling", "air condition*", "furnace", "heat pump", "ac unit", "heating system",
               "cooling system"]],
     "answers": ["Basic HVAC maintenance: change or clean the air filter every one to three months, keep the "
                 "outdoor unit clear of leaves and debris, keep vents and returns unblocked, check the "
                 "thermostat and its batteries, flush the condensate drain line, and book a professional "
                 "tune-up once a year before the heavy-use season."]},
    {"id": "home.water_hazards",
     "any": ["hazard*", "danger*", "risk*"],
     "also": [["water", "pool", "bathtub*", "drown*", "bath"]],
     "answers": ["Common water hazards at home are bathtubs, pools and hot tubs, and even buckets and toilets "
                 "for toddlers, since a child can drown in a few inches of water. Slippery bathroom floors and "
                 "scalding tap water are risks too: never leave young kids alone near water, fence pools, and "
                 "set the water heater to 120F (49C)."]},
    {"id": "home.hazards",
     "any": ["hazard*", "danger*", "safety risk*", "risks"],
     "also": [["home", "house", "household", "kitchen", "apartment"]],
     "not": ["water", "pool", "bathtub*", "drown*", "bath", "pet*", "dog*", "cat*"],
     "answers": ["Common home hazards are falls (stairs, loose rugs, wet floors), fires from cooking, candles "
                 "or faulty wiring, carbon monoxide, poisoning from cleaning products and medicines, electrical "
                 "shocks, and sharp or heavy objects within kids' reach. Smoke and CO alarms on every floor are "
                 "the most important fix."]},
    {"id": "home.pet_hazards",
     "any": ["hazard*", "danger*", "toxic*", "poison*", "risks"],
     "also": [["pet*", "dog*", "cat*", "puppy", "puppies", "kitten*"]],
     "answers": ["Common household dangers for pets are chocolate, grapes and raisins, onions and garlic, "
                 "xylitol (in sugar-free gum), lilies (deadly for cats), human medicines, cleaning products, "
                 "antifreeze, electrical cords and small objects they can swallow. Keep the pet poison hotline "
                 "number handy."]},
    {"id": "home.window_treatments",
     "any": ["window treatment*", "curtain*", "blind", "blinds", "drape*", "window covering*", "shades"],
     "also": [["window*", "room", "home", "house", "curtain*", "blind*", "bedroom", "living room"]],
     "not": ["shower curtain*", "bath curtain*", "shower liner*"],
     "answers": ["Common window treatments are curtains and drapes, roller blinds, Roman shades, wooden or faux "
                 "wood blinds, cellular (honeycomb) shades for insulation, shutters and sheer panels. Blackout "
                 "curtains or cellular shades are best for bedrooms."]},
    {"id": "home.lighting",
     "any": ["lighting", "light fixture*", "lamps", "types of light*", "lights"],
     "also": [["home", "house", "room", "living room", "bedroom", "kitchen", "decor*", "ceiling"]],
     "not": ["natural light", "sun", "christmas", "physics"],
     "answers": ["A well-lit room mixes three kinds of lighting: ambient (ceiling lights, recessed lights or "
                 "a pendant), task (desk lamps, under-cabinet lights, reading lamps) and accent (wall sconces, "
                 "LED strips, picture lights). Warm white bulbs around 2700K feel cozy in living spaces."]},
    {"id": "home.backyard_ideas",
     "any": ["backyard idea*", "yard idea*", "patio idea*", "garden idea*", "outdoor space idea*",
             "backyard project*", "landscaping idea*"],
     "answers": ["Popular backyard ideas are a fire pit with seating, string lights, a small patio or deck, "
                 "raised vegetable beds, a pergola for shade, native flower borders, a hammock and an outdoor "
                 "dining area. A fire pit and string lights transform a yard for very little money."]},
    {"id": "home.heating_types",
     "any": ["heating system*", "heating option*", "types of heating", "ways to heat", "heater*"],
     "not": ["water heater*", "maint*", "fix*", "repair*"],
     "answers": ["Common home heating systems are gas or oil furnaces (forced air), heat pumps (very efficient, "
                 "and they cool too), boilers with radiators, electric baseboard heaters, radiant floor "
                 "heating, and wood or pellet stoves. Heat pumps are the most efficient option in most "
                 "climates."]},
    {"id": "home.garden_pests",
     "any": ["pest*", "bug*", "insect*", "critter*"],
     "also": [["garden*", "plant*", "vegetable*", "yard", "crop*", "tomato*", "rose*"]],
     "answers": ["Common garden pests are aphids, slugs and snails, Japanese beetles, caterpillars like tomato "
                 "hornworms, spider mites, whiteflies, cutworms and squash bugs. Ladybugs and lacewings eat "
                 "aphids, and handpicking plus a spray of mild soapy water handles most small outbreaks."]},
    {"id": "home.shade_plants",
     "any": ["plant*", "vegetable*", "veggie*", "flower*", "crop*", "herb*"],
     "also": [["shade", "shady", "little sun", "no sun", "not much sun", "partial sun", "north facing"]],
     "answers": ["Vegetables that cope with shade are leafy greens like lettuce, spinach, kale, chard and arugula, "
                 "plus peas, radishes, beets and herbs like parsley, mint and chives; they need about 3 to 4 hours "
                 "of sun. For flowers, try hostas, ferns, impatiens, begonias, astilbe and bleeding hearts."]},
    {"id": "home.diy_projects",
     "any": ["diy project*", "diy idea*", "home project*", "home improvement project*", "weekend project*",
             "easy projects", "upgrades"],
     "also": [["diy", "home", "house", "apartment", "weekend", "easy", "cheap", "budget"]],
     "not": ["energy*", "efficien*", "remodel*", "renovat*", "kid*", "craft*"],
     "answers": ["Easy DIY home projects are painting an accent wall, swapping cabinet handles and light "
                 "fixtures, adding peel-and-stick backsplash or wallpaper, putting up floating shelves, re-caulking "
                 "the tub, installing a smart thermostat and building raised garden beds. Paint gives the biggest "
                 "change for the money."]},
    {"id": "home.office_essentials",
     "any": ["essential*", "things i need", "items", "setup", "must haves", "equipment", "furniture", "gear"],
     "also": [["home office", "work from home", "working from home", "desk setup", "remote work"]],
     "answers": ["Home office essentials are a comfortable adjustable chair, a desk at elbow height, a monitor at "
                 "eye level (or a laptop stand with a separate keyboard and mouse), good lighting, noise-cancelling "
                 "headphones, a reliable router and cable organizers. Sitting near a window helps your mood "
                 "too."]},
    {"id": "home.storage_ideas",
     "any": ["storage idea*", "storage solution*", "organizing product*", "organization idea*", "storage option*",
             "ways to store", "storage"],
     "also": [["home", "small", "apartment", "closet*", "kitchen*", "bedroom*", "space", "garage", "bathroom*"]],
     "not": ["cloud", "data", "food storage", "online"],
     "answers": ["Smart storage ideas are under-bed boxes, over-the-door organizers, floating shelves, a storage "
                 "ottoman or bed with drawers, clear stackable bins with labels, drawer dividers, hooks and "
                 "pegboards on walls, and vertical shelving inside cupboards. Decluttering first means you need "
                 "less storage."]},
    {"id": "home.sofas",
     "any": ["sofa*", "couch*", "sectional*", "loveseat*"],
     "not": ["clean*", "stain*", "scratch*", "cat*", "dog*", "potato*"],
     "answers": ["Popular sofa styles are the sectional (great for families and movie nights), the classic "
                 "three-seater, the loveseat for small spaces, the sleeper sofa for guests, the Chesterfield, the "
                 "mid-century modern sofa with slim legs, and the modular sofa you can rearrange. Performance "
                 "fabrics resist stains."]},
    {"id": "home.paint_finishes",
     "any": ["paint finish*", "finish*", "sheen*", "types of paint", "kinds of paint", "paint type*"],
     "also": [["paint*", "wall*", "room*", "trim", "ceiling*"]],
     "not": ["art", "canvas", "acrylic*", "watercolor*", "nail*", "car"],
     "answers": ["The main paint finishes are flat or matte (hides flaws, best for ceilings and low-traffic rooms), "
                 "eggshell (a soft glow, good for living rooms and bedrooms), satin (wipeable, great for kitchens, "
                 "bathrooms and kids' rooms), semi-gloss (trim, doors and cabinets) and high-gloss for a shiny "
                 "statement."]},
    {"id": "home.rugs",
     "any": ["rug", "rugs", "carpet*"],
     "not": ["clean*", "stain*", "red carpet", "carpet cleaner*", "flooring"],
     "answers": ["Popular rug types are wool rugs (soft and durable), jute and sisal (natural texture, great for "
                 "living rooms), washable rugs like Ruggable (perfect with kids or pets), Persian and Oriental "
                 "rugs, shaggy rugs for cozy bedrooms and flat-weave or kilim rugs for busy areas. A rug should "
                 "be big enough for the front legs of the furniture to sit on it."]},
    {"id": "home.household_pests",
     "any": ["pest*", "bug*", "insect*", "critter*", "infestation*"],
     "also": [["home", "house", "kitchen", "apartment", "household", "basement", "indoors", "inside"]],
     "not": ["garden*", "plant*", "vegetable*", "yard"],
     "answers": ["Common household pests are ants, cockroaches, mice and rats, bed bugs, termites, fruit flies, "
                 "spiders, silverfish and moths. Sealing cracks, storing food in airtight containers, fixing leaks "
                 "and taking out trash often prevent most of them; call a pro for termites and bed bugs."]},
    {"id": "home.bathroom_upgrades",
     "any": ["upgrade*", "idea*", "improvement*", "makeover", "update*"],
     "also": [["bathroom*"]],
     "answers": ["Popular bathroom upgrades are a new vanity and mirror, better lighting, a rainfall shower head, "
                 "fresh grout or new tile, a heated towel rail, open shelving for storage, a modern toilet and "
                 "new fixtures in brushed brass or matte black. Paint and hardware alone can make it feel new."]},
    {"id": "home.kitchen_upgrades",
     "any": ["upgrade*", "idea*", "improvement*", "makeover", "update*"],
     "also": [["kitchen*"]],
     "not": ["gadget*", "tool*", "appliance*", "utensil*"],
     "answers": ["Popular kitchen upgrades are painting or refacing cabinets, new hardware, a tile backsplash, "
                 "under-cabinet lighting, a new faucet, quartz countertops, an island or rolling cart for extra "
                 "workspace, and open shelving. Lighting and hardware are the cheapest big changes."]},
    {"id": "home.outdoor_plants",
     "any": ["plant*", "shrub*", "bush*", "trees", "landscaping plant*"],
     "also": [["yard", "backyard", "front yard", "garden", "landscap*", "outdoor*", "patio", "balcony"]],
     "not": ["vegetable*", "veggie*", "pest*", "bug*", "shade", "shady", "indoor*", "houseplant*", "part*",
             "flower*"],
     "weight": -0.02,
     "answers": ["Easy outdoor plants are lavender, hydrangeas, boxwood shrubs, hostas for shade, ornamental "
                 "grasses, daylilies, black-eyed Susans, coneflowers and Japanese maples. Native plants for your "
                 "area need the least water and care and attract bees and butterflies."]},
]
