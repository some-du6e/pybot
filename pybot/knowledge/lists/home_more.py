"""More Home list rows (task #49): appliances, climate, furniture, lighting, fixtures, building parts, safety
gear, textiles, storage and outdoor things that lists/home.py has no row for. They answer "I'm looking for a
new X. What types are available?" and "What are some popular X?". Each row names other senses in `not`."""

LISTS = [
    # ---- kitchen and laundry appliances ----
    {"id": "home.microwaves",
     "any": ["microwave*", "microwave oven*"],
     "not": ["microwave popcorn", "reheat*", "clean*", "smell*", "safe to", "is it safe", "radiation", "how do microwaves",
             "how does a microwave", "microwaves work", "spark*", "not heating", "broken", "recipe*", "mug cake",
             "electromagnetic", "spectrum", "wavelength*", "radio", "infrared", "waves"],
     "answers": ["The main types of microwave are countertop models (the cheapest, no installation), over-the-range "
                 "models that double as a vent hood above the stove, built-in and drawer microwaves for a seamless "
                 "kitchen, and convection or combination microwaves that can also bake and roast. For most homes, a "
                 "1,000 to 1,200-watt countertop model with a 1.2 to 1.6 cubic foot capacity is plenty."],
     "pick": "For most kitchens, a 1,000-watt or stronger countertop microwave is the simplest buy; get an over-the-range one only if you also need a vent hood."},
    {"id": "home.air_conditioners",
     "any": ["air conditioner*", "air conditioning unit*", "ac unit*", "aircon*", "air con unit*", "cooling system*"],
     "not": ["car", "not cooling", "not working", "broken", "leak*", "freez*", "smell*", "noise*", "noisy", "filter*",
             "service", "clean*", "temperature", "thermostat", "set it", "bill*"],
     "answers": ["The main types of air conditioner are central air (ducted, cools the whole house), ductless "
                 "mini-splits (an outdoor unit feeding quiet wall units, very efficient and good for homes without "
                 "ducts), window units (cheap and right for one room), portable units (easy to move but less "
                 "efficient) and heat pumps, which cool in summer and heat in winter. Size it to the room: roughly "
                 "20 BTU per square foot."],
     "pick": "For one or two rooms, a window unit or a mini-split is the best value; for a whole house with ducts, a heat pump does cooling and heating in one."},
    {"id": "home.water_heaters",
     "any": ["water heater*", "hot water heater*", "hot water system*", "hot water tank*"],
     "not": ["not working", "no hot water", "not hot", "leak*", "noise*", "noisy", "popping", "temperature", "flush*",
             "drain*", "pilot", "smell*", "broken", "reset", "how long", "last"],
     "answers": ["The main types of water heater are gas or electric tank heaters (the cheapest to buy), tankless "
                 "on-demand heaters that never run out, heat pump water heaters that use a third to half the electricity "
                 "of an electric tank, solar water heaters, and combi boilers that heat both the house and the water. A "
                 "tank lasts about 8 to 12 years, a tankless unit about 20."],
     "pick": "If you're replacing an electric tank, a heat pump water heater saves the most money; with gas and a big household, a tankless unit is a good upgrade."},
    {"id": "home.stoves",
     "any": ["stove*", "range", "ranges", "cooktop*", "cook top*", "hob", "hobs", "stovetop*", "stove top*"],
     "not": ["price range", "range of", "a range", "wide range", "age range", "range from", "range between",
             "ranges from", "home on the range", "driving range", "shooting range", "free range", "mountain range*",
             "range rover", "camp stove*", "camping stove*", "wood stove*", "wood burning stove*", "clean*",
             "not working", "will not light", "burner is not", "gas or electric", "vs", "versus", "safety",
             "keep the stove", "left the stove", "fire", "recipe*", "pot", "pan", "pans"],
     "answers": ["Stoves come as gas ranges (instant flame control), electric coil ranges (the cheapest), smooth-top "
                 "electric ranges (easy to wipe), induction ranges (the fastest and most efficient, with a cooktop that "
                 "stays cool, but they need magnetic pans) and dual-fuel ranges with a gas top and electric oven. Separate "
                 "cooktops and wall ovens suit kitchen islands."],
     "pick": "If you're choosing fresh, induction is the best all-round cooktop today; a gas range is the pick if you already have a gas line and love a flame."},
    {"id": "home.ovens",
     "any": ["oven", "ovens", "wall oven*", "toaster oven*", "countertop oven*"],
     "not": ["microwave*", "dutch oven*", "pizza oven*", "clean*", "self clean*", "not heating", "not working",
             "temperature", "preheat*", "recipe*", "bake*", "baking", "roast*", "cook*", "convection or", "or convection",
             "vs", "versus", "oven mitt*", "light"],
     "answers": ["The main types of oven are conventional ovens, convection ovens with a fan that cooks faster and "
                 "more evenly, steam and combi-steam ovens for moist bread, fish and reheating, single and double "
                 "wall ovens built into cabinets, and countertop toaster or air-fryer ovens for small kitchens. "
                 "Most ranges now include convection, which is worth having."],
     "pick": "A convection oven is the best everyday choice; add a double wall oven only if you bake or host a lot."},
    {"id": "home.dryers",
     "any": ["dryer*", "clothes dryer*", "tumble dryer*", "tumble drier*"],
     "not": ["hair dryer*", "hairdryer*", "blow dryer*", "dryer sheet*", "dryer vent*", "lint", "not drying",
             "takes forever", "taking forever", "too long", "not heating", "noise*", "noisy", "squeak*", "smell*",
             "shrink*", "shrank", "broken", "fire", "clean*", "salad", "dish", "dishes", "hand dryer*"],
     "answers": ["The main types of clothes dryer are vented electric dryers (the most common and affordable), gas "
                 "dryers (cheaper to run if you have a gas line), heat pump dryers (ventless and the most efficient, "
                 "using up to half the energy, but slower), condenser dryers (ventless, good for apartments) and washer-"
                 "dryer combos that do both in one machine. Sensor drying, which stops when clothes are dry, saves "
                 "the most energy."],
     "pick": "With a vent and a gas line, a gas dryer is cheapest to run; without a vent, a heat pump dryer is the best choice."},
    {"id": "home.freezers",
     "any": ["freezer*", "deep freeze*", "deep freezer*", "chest freezer*", "upright freezer*"],
     "not": ["fridge", "refrigerator*", "frost*", "ice maker*", "not freezing", "too cold", "noise*", "noisy",
             "freezer burn", "how long", "food*", "meal*", "leftover*", "store", "storing", "defrost*", "power outage",
             "organiz*"],
     "answers": ["The main types of freezer are chest freezers (the most efficient and roomy, and they stay cold "
                 "longest in a power cut), upright freezers (shelves and doors make food easy to find, and many are "
                 "frost-free), drawer freezers that fit under a counter, and garage-ready models built for unheated "
                 "spaces. A 5 to 7 cubic foot chest freezer suits most families."],
     "pick": "A chest freezer gives the most space and efficiency for the money; choose an upright if you want to see and reach everything."},
    {"id": "home.range_hoods",
     "any": ["range hood*", "cooker hood*", "kitchen hood*", "vent hood*", "extractor fan*", "extractor hood*",
             "kitchen exhaust*", "stove hood*"],
     "not": ["clean*", "filter*", "grease", "noise*", "noisy", "not working", "light"],
     "answers": ["The main types of range hood are under-cabinet hoods (the most common), wall-mounted chimney "
                 "hoods, island hoods that hang from the ceiling, insert hoods hidden in custom cabinetry, "
                 "downdraft vents that rise from the cooktop, and ductless (recirculating) hoods that filter air "
                 "when you can't vent outside. Ducted hoods remove smoke and moisture far better; aim for about "
                 "100 CFM per 10 inches of cooktop width."],
     "pick": "If you can vent it outside, a ducted under-cabinet or chimney hood is the best choice."},
    {"id": "home.coffee_makers",
     "any": ["coffee maker*", "coffee machine*", "espresso machine*", "coffeemaker*", "coffee brewer*"],
     "not": ["clean*", "descal*", "not working", "broken", "leak*", "vinegar", "how much coffee", "ratio", "beans"],
     "answers": ["The main types of coffee maker are drip machines (easy pots for several people), single-serve "
                 "pod machines like Keurig and Nespresso, French presses (rich, full-bodied coffee), pour-over "
                 "drippers like the Hario V60 and Chemex, espresso machines, from manual to super-automatic, and "
                 "cold brew makers. A burr grinder improves any of them more than a pricier machine does."],
     "pick": "For most homes, a good drip machine such as a Technivorm Moccamaster or an OXO Brew 8-cup is the easiest great cup; choose espresso only if you love lattes."},
    {"id": "home.toasters",
     "any": ["toaster", "toasters"],
     "not": ["toaster oven*", "pastry", "pastries", "clean*", "crumb*", "not working", "fire", "strudel"],
     "answers": ["The main types of toaster are 2-slice and 4-slice pop-up toasters, long-slot toasters for "
                 "artisan bread, toaster ovens that also bake, broil and reheat, and air-fryer toaster ovens. Look "
                 "for wide slots for bagels, a bagel setting that toasts one side, and a lift lever for small "
                 "slices."],
     "pick": "For just toast, a 2-slice toaster with wide slots and a bagel setting is enough; a toaster oven is better if you'd use it for small meals too."},
    {"id": "home.kettles",
     "any": ["kettle", "kettles", "electric kettle*", "tea kettle*"],
     "not": ["kettlebell*", "kettle bell*", "kettle chips", "kettle corn", "descal*", "limescale", "clean*", "scale"],
     "answers": ["The main types of kettle are standard electric kettles (the fastest way to boil water), "
                 "variable-temperature kettles for green tea and coffee, gooseneck kettles for pour-over coffee, "
                 "stovetop kettles in stainless steel or enamel, and cordless travel kettles. Electric kettles "
                 "with an auto shut-off and a stainless or glass body are the safest everyday choice."],
     "pick": "An electric kettle with temperature settings, like the Cosori or Fellow Corvo, suits both tea and coffee."},
    {"id": "home.irons",
     "any": ["iron", "irons", "steam iron*", "clothes iron*", "garment steamer*", "clothes steamer*", "steamer for clothes",
             "ironing board*"],
     "not": ["iron deficien*", "iron rich", "iron levels", "iron supplement*", "iron intake", "anemi*", "anaemi*",
             "vitamin*", "diet", "food*", "eat*", "nutrient*", "spinach", "golf", "club*", "wrought iron", "cast iron",
             "iron man", "ironman", "iron age", "iron out", "curling iron*", "flat iron*", "hair", "metal", "rust*",
             "magnet*", "element", "steel", "how to iron", "how do i iron", "wrinkl*", "yard*", "shot*", "swing*", "hit*",
             "distance", "wedge*", "putter*", "driver*", "pumping iron", "blood", "doctor"],
     "answers": ["The main types are standard steam irons (the everyday choice), steam generator irons with a "
                 "separate water tank for big piles of shirts, cordless irons, compact travel irons, and garment "
                 "steamers, handheld or upright, which smooth wrinkles on hanging clothes without a board. Look for "
                 "a stainless or ceramic soleplate and an anti-drip setting."],
     "pick": "A good steam iron like a Rowenta or Philips covers most needs; add a handheld steamer if you mostly freshen up shirts and dresses."},
    # ---- air and climate ----
    {"id": "home.air_purifiers",
     "any": ["air purifier*", "air cleaner*", "air filter* for my", "air purification"],
     "not": ["car", "hvac", "furnace", "change the filter", "filter change", "how often", "clean*", "noise*", "smell*",
             "do air purifiers work", "worth it", "really work", "help with", "will an air purifier"],
     "answers": ["The main types of air purifier are true HEPA purifiers, which trap 99.97% of particles like dust, "
                 "pollen and pet dander; activated carbon filters for smoke and odors (most good units combine "
                 "both); UV-C models that target germs; and ionizers, which can give off ozone and are best "
                 "avoided. Match the CADR rating to the room size; Coway, Levoit, Blueair and Winix make reliable "
                 "ones."],
     "pick": "For most homes, a true HEPA purifier with a carbon pre-filter sized for the room, like a Coway Airmega or Levoit Core, is the right pick."},
    {"id": "home.humidifiers",
     "any": ["humidifier*"],
     "not": ["dehumidifier*", "clean*", "mold", "mould", "white dust", "how often", "filter*", "vinegar", "smell*",
             "humidity level*", "too humid", "worth it", "do i need", "should i get"],
     "answers": ["The main types of humidifier are cool-mist evaporative models (a wick and fan, self-regulating and "
                 "safe around kids), ultrasonic humidifiers (quiet, but use distilled water to avoid white dust), "
                 "warm-mist steam humidifiers (they kill germs but the water gets hot), and whole-house units that "
                 "attach to the furnace. Aim for 30 to 50 percent humidity indoors."],
     "pick": "For a bedroom, a quiet cool-mist humidifier, evaporative or ultrasonic, is the safest choice, especially with kids or pets."},
    {"id": "home.dehumidifiers",
     "any": ["dehumidifier*"],
     "not": ["clean*", "not working", "not collecting", "noise*", "noisy", "smell*", "how often", "empty*", "bucket",
             "setting", "humidifier or", "or a humidifier"],
     "answers": ["The main types of dehumidifier are compressor (refrigerant) models, the most common and best for "
                 "warm, damp basements; desiccant models, which work better in cold garages and are quieter; "
                 "whole-house units connected to the HVAC system; and small thermoelectric units for closets. Size "
                 "it by the pints-per-day rating: about 35 for most damp basements, 50 for big or very wet ones."],
     "pick": "For most basements, a 35 to 50-pint Energy Star compressor dehumidifier with a hose outlet to a drain is the easiest choice."},
    {"id": "home.fans",
     "any": ["fan", "fans", "electric fan*", "tower fan*", "box fan*", "pedestal fan*", "floor fan*", "desk fan*",
             "standing fan*", "bladeless fan*", "window fan*"],
     "not": ["fan of", "fans of", "big fan", "huge fan", "sports fan*", "football fan*", "soccer fan*", "music fan*",
             "fan club", "fan base", "fanbase", "fan fiction", "fanfic*", "fan art", "fan mail", "fan page", "fan favorite",
             "fan favourite", "fans love", "i am a fan", "laptop", "computer", "cpu", "pc", "ceiling fan*", "exhaust fan*",
             "extractor fan*", "bathroom fan*", "noise*", "noisy", "squeak*", "wobbl*", "clean*", "direction", "car",
             "team", "game", "concert", "stadium", "celebrity", "band", "singer", "nfl", "nba", "mlb", "nhl", "league",
             "followers", "most fans", "loyal", "fans are"],
     "answers": ["The main types of fan are tower fans (slim and quiet, good for bedrooms), pedestal or standing fans "
                 "(adjustable height and strong airflow), box fans (cheap and powerful, great in windows), desk and "
                 "clip fans for personal cooling, air circulators like Vornado that move air across a whole room, "
                 "and bladeless fans (quiet and easy to clean, but pricey). A fan cools you, not the room, so point "
                 "it at where you sit."],
     "pick": "For a bedroom, a quiet tower fan or an air circulator like a Vornado 660 is the best everyday pick."},
    {"id": "home.ceiling_fans",
     "any": ["ceiling fan*"],
     "not": ["direction", "clockwise", "counterclockwise", "wobbl*", "noise*", "noisy", "click*", "hum*", "squeak*",
             "clean*", "dust*", "install*", "not working", "remote", "light not", "speed"],
     "answers": ["The main types of ceiling fan are standard downrod fans, low-profile (flush or hugger) fans for "
                 "ceilings under 8 feet, fans with built-in lights, smart fans you control from your phone or voice "
                 "assistant, and damp- or wet-rated outdoor fans for porches. Size by room: a 42 to 48-inch fan for "
                 "a bedroom up to about 14 by 14 feet, 52 inches or more for living rooms. A DC motor is quieter and "
                 "more efficient."],
     "pick": "For most bedrooms, a 52-inch fan with a DC motor and an LED light kit is the best all-rounder."},
    # ---- furniture ----
    {"id": "home.desks",
     "any": ["desk", "desks", "standing desk*", "computer desk*", "writing desk*", "office desk*", "corner desk*"],
     "not": ["help desk", "front desk", "service desk", "reception desk", "desk job*", "desk clerk", "news desk",
             "organiz*", "declutter*", "tidy", "cable*", "posture", "back pain", "stretch*", "exercise*", "lunch",
             "snack*", "plant*", "decor*", "chair*", "ergonomic setup", "set up my desk", "desktop"],
     "answers": ["The main types of desk are writing desks (simple and slim), computer desks with cable holes, L-shaped "
                 "and corner desks with two work surfaces, standing or sit-stand desks that raise with a motor or crank, "
                 "floating wall-mounted desks for tiny spaces, and secretary desks that fold away. For a laptop and "
                 "monitor, aim for at least 120 cm (48 inches) wide."],
     "pick": "If you work at it all day, an electric sit-stand desk like the Uplift V2 or Flexispot E7 is worth it; otherwise a simple 120 cm writing desk is plenty."},
    {"id": "home.office_chairs",
     "any": ["office chair*", "desk chair*", "computer chair*", "ergonomic chair*", "task chair*", "gaming chair*"],
     "not": ["back pain", "posture", "how high", "height", "adjust*", "squeak*", "broken", "clean*"],
     "answers": ["The main types of office chair are ergonomic task chairs with adjustable lumbar support, seat "
                 "depth and armrests (the best for long days), mesh chairs that stay cool, executive chairs with "
                 "padded leather, kneeling and saddle chairs that tilt your hips, and gaming chairs, which look "
                 "supportive but are often less adjustable. Herman Miller Aeron, Steelcase Leap and the cheaper "
                 "Branch Ergonomic are standouts."],
     "pick": "For daily work, an adjustable ergonomic task chair such as the Steelcase Leap or Branch Ergonomic is the best investment."},
    {"id": "home.bookshelves",
     "any": ["bookshelf", "bookshelves", "bookcase*", "book shelf", "book shelves", "shelving unit*", "shelving",
             "wall shelves", "floating shelves"],
     "not": ["organiz*", "arrang*", "style my", "styling", "decorat*", "dust*", "anchor*", "tip over", "hang*",
             "mount*", "install*", "put up", "read", "books to", "library", "school", "classroom"],
     "answers": ["The main types of shelving are standard bookcases, ladder or leaning shelves, cube organizers like "
                 "IKEA's Kallax, floating wall shelves, corner shelves, wire or metal utility shelving for garages "
                 "and pantries, built-ins, and glass-door barrister bookcases that keep dust off. Anchor any tall "
                 "bookcase to the wall, especially with kids around."],
     "pick": "For most rooms, a sturdy solid-wood or IKEA Billy-style bookcase anchored to the wall is the simplest choice; cube units are best if you want bins too."},
    {"id": "home.dressers",
     "any": ["dresser", "dressers", "chest of drawers", "chests of drawers", "tallboy*", "highboy*", "lowboy*",
             "bureau*", "armoire*", "wardrobe closet*"],
     "not": ["capsule wardrobe*", "my wardrobe", "wardrobe essentials", "wardrobe staples", "build a wardrobe",
             "clothes", "outfit*", "fashion", "style", "organiz*", "fold*", "anchor*", "tip over", "paint*",
             "refinish*", "drag", "dresser drawer is stuck", "stuck", "sticky", "smell*", "credit bureau",
             "travel bureau", "bureau of", "federal bureau", "work wardrobe", "winter wardrobe", "summer wardrobe",
             "wardrobe malfunction"],
     "answers": ["The main types are standard dressers (wide and low, often with a mirror), tall chests or tallboys with "
                 "five or six drawers for small rooms, double dressers with two columns of drawers, media dressers that "
                 "hold a TV, and armoires with hanging space. Solid wood or plywood with dovetail joints lasts longest, "
                 "and anchor any tall dresser to the wall."],
     "pick": "In a small bedroom, a tall five-drawer chest saves floor space; in a bigger room, a double dresser gives the most storage."},
    {"id": "home.nightstands",
     "any": ["nightstand*", "night stand*", "bedside table*", "bedside cabinet*", "end table*", "side table*"],
     "not": ["organiz*", "declutter*", "how tall", "height", "lamp*", "decor*", "style my", "styling"],
     "answers": ["The main types of nightstand are classic ones with one or two drawers, open-shelf nightstands, "
                 "small chests of drawers for extra storage, floating wall-mounted shelves for small rooms, round "
                 "pedestal tables, and smart nightstands with charging ports. Pick one about the same height as "
                 "your mattress top, give or take 5 cm (2 inches)."],
     "pick": "A two-drawer nightstand about as tall as your mattress is the most practical choice."},
    {"id": "home.recliners",
     "any": ["recliner*", "reclining chair*", "reclining sofa*", "lift chair*", "lazy boy", "la z boy", "lazboy"],
     "not": ["fix", "broken", "stuck", "squeak*", "clean*", "repair*"],
     "answers": ["The main types of recliner are manual push-back and lever recliners, power recliners with a "
                 "button (many add a power headrest and lumbar), wall-hugger recliners that need only a few "
                 "centimeters behind them, rocker and glider recliners, swivel recliners, and lift chairs that help "
                 "you stand up. La-Z-Boy and Ekornes Stressless are the best-known brands."],
     "pick": "In a small room, a wall-hugger power recliner saves space; for anyone with mobility problems, a lift chair is worth it."},
    {"id": "home.ottomans",
     "any": ["ottoman", "ottomans", "pouf", "poufs", "pouffe*", "footstool*", "foot stool*"],
     "not": ["ottoman empire", "empire", "turk*", "sultan*", "history", "historical", "byzant*", "constantinople",
             "istanbul", "war", "wwi", "world war"],
     "answers": ["The main types of ottoman are storage ottomans with a lift-up lid, cocktail ottomans big enough to "
                 "replace a coffee table (add a tray for drinks), tufted upholstered ottomans, poufs in leather, "
                 "knit or jute, cube ottomans, and footstools sold with a matching chair. A storage ottoman is the "
                 "most useful in a small living room."],
     "pick": "A storage ottoman is the most useful choice: footrest, extra seat and hidden storage in one."},
    {"id": "home.bar_stools",
     "any": ["bar stool*", "barstool*", "counter stool*", "kitchen stool*", "island stool*"],
     "not": ["bar for", "pub", "drink*", "cocktail*"],
     "answers": ["Stools come in counter height (seat about 61 to 66 cm, 24 to 26 inches, for a 91 cm or 36-inch "
                 "kitchen counter) and bar height (seat about 71 to 76 cm, 28 to 30 inches, for a 107 cm or 42-inch "
                 "bar). Styles include backless stools that tuck away, low-back and full-back stools for comfort, "
                 "swivel stools, adjustable gas-lift stools, and saddle seats. Allow about 60 cm (24 inches) per "
                 "stool."],
     "pick": "Measure your counter first: a 36-inch counter needs 24 to 26-inch counter stools, and stools with low backs are the comfiest everyday choice."},
    {"id": "home.dining_chairs",
     "any": ["dining chair*", "kitchen chair*", "dining room chair*", "dining bench*"],
     "not": ["fix", "wobbl*", "broken", "clean*", "reupholster*", "paint*", "refinish*"],
     "answers": ["Popular dining chairs include solid wood side chairs, upholstered Parsons chairs, Windsor and "
                 "ladder-back chairs for a farmhouse look, the curved wishbone chair, molded plastic Eames-style "
                 "chairs, cane or rattan chairs, and a bench on one side for a casual table. Allow about 60 cm "
                 "(24 inches) of table width per chair and 25 to 30 cm (10 to 12 inches) between seat and table "
                 "top."],
     "pick": "Upholstered or solid wood chairs with a curved back are the most comfortable for long dinners."},
    {"id": "home.headboards",
     "any": ["headboard*", "head board*"],
     "not": ["clean*", "squeak*", "bang*", "attach*", "install*", "fix", "loose"],
     "answers": ["The main types of headboard are upholstered (soft to lean on, often tufted or channel-stitched), "
                 "solid wood panels, metal and wrought-iron frames, wingback headboards, cane or rattan, storage "
                 "headboards with shelves, and wall-mounted or DIY options like a painted arch, wallpaper panel or "
                 "fabric-covered board. An upholstered headboard is the comfiest if you read in bed."],
     "pick": "If you read or watch TV in bed, an upholstered headboard is the most comfortable choice."},
    {"id": "home.bunk_beds",
     "any": ["bunk bed*", "bunkbed*", "loft bed*", "trundle bed*"],
     "not": ["fall*", "safe age", "what age", "how old", "safety rail", "sleepover"],
     "answers": ["The main types are twin-over-twin bunk beds (the most compact), twin-over-full for an older child "
                 "or guest, L-shaped bunks, triple bunks, loft beds with a desk or play space underneath, futon "
                 "bunks with a sofa below, and trundle beds that pull out from under a single. Pick a model with "
                 "guardrails on all sides of the top bunk; the top bunk isn't recommended for children under 6."],
     "pick": "For two kids in a small room, a twin-over-twin bunk with stairs instead of a ladder is the safest, most flexible choice."},
    {"id": "home.futons",
     "any": ["futon*", "sleeper sofa*", "sofa bed*", "sleeper couch*", "pull out couch*", "pull out sofa*",
             "daybed*", "day bed*"],
     "not": ["clean*", "stain*", "fix", "broken", "squeak*"],
     "answers": ["For a sofa that sleeps guests, the main types are futons (a frame that folds flat, the cheapest), "
                 "sleeper sofas with a pull-out mattress, click-clack sofas whose backrest drops flat, daybeds with "
                 "a trundle underneath, and sofa beds with a memory foam mattress. If guests often stay, a sleeper "
                 "sofa with a 12 to 15 cm (5 to 6-inch) memory foam mattress is far more comfortable than a futon."],
     "pick": "If guests stay often, a sleeper sofa with a memory foam mattress; for occasional use in a small room, a daybed with a trundle."},
    {"id": "home.cribs",
     "any": ["crib", "cribs", "cot for my baby", "baby cot*", "bassinet*", "moses basket*", "play yard*", "pack n play",
             "pack and play"],
     "not": ["crib sheet*", "crib notes", "my crib", "mtv", "bumper*", "blanket*", "sleep training", "sleep in",
             "transition*", "climb*", "move to", "when to"],
     "answers": ["The main options are standard cribs, convertible cribs that turn into a toddler and then a full-size "
                 "bed, mini cribs for small rooms, portable cribs and play yards like the Graco Pack 'n Play, and "
                 "bassinets for the first months. Any crib should have fixed sides, slats no more than 6 cm (2 3/8 inches) "
                 "apart, and a firm, snug mattress with nothing else in it."],
     "pick": "A convertible crib is the best value, since it grows into a toddler bed; add a bassinet for the first months if you want the baby beside your bed."},
    {"id": "home.mirrors",
     "any": ["mirror", "mirrors", "wall mirror*", "floor mirror*", "full length mirror*"],
     "not": ["fog*", "steam*", "clean*", "streak*", "hang*", "mount*", "break*", "broken", "selfie*", "mirror image",
             "mirror neuron*", "rearview", "rear view", "side mirror*", "car", "telescope*", "reflect*", "light*",
             "physics", "science", "plane mirror", "concave", "convex", "mirrorless", "camera*", "screen mirror*",
             "mirroring"],
     "answers": ["Popular types of mirror are large round wall mirrors (the most versatile), arched mirrors, "
                 "full-length floor or leaning mirrors for bedrooms and entryways, sunburst and decorative framed "
                 "mirrors as wall art, bathroom vanity mirrors with built-in lights or medicine cabinets, and "
                 "mirrored panels to make a small room feel bigger. Hang a mirror opposite or beside a window to "
                 "bounce in the most light."],
     "pick": "A large round or arched wall mirror suits almost any room; in a bedroom, a full-length leaning mirror is the most useful."},
    # ---- lighting ----
    {"id": "home.lamps",
     "any": ["lamp", "lamps", "floor lamp*", "table lamp*", "desk lamp*", "reading lamp*", "arc lamp*", "torchiere*"],
     "not": ["lava lamp*", "salt lamp*", "uv lamp*", "heat lamp*", "sun lamp*", "sad lamp*", "light therapy",
             "nail*", "reptile*", "lizard*", "chick*", "aladdin", "genie", "magic lamp", "oil lamp*", "bulb*", "fix",
             "broken", "flicker*", "not working", "wiring", "shade*", "how tall", "height"],
     "answers": ["The main types of lamp are table lamps for side tables and nightstands, floor lamps (including arc "
                 "lamps that reach over a sofa and torchieres that bounce light off the ceiling), desk and task "
                 "lamps with adjustable arms, reading lamps aimed over your shoulder, swing-arm wall lamps, and "
                 "smart lamps you control by phone. Use warm white bulbs around 2700 K in living rooms and bedrooms."],
     "pick": "For a living room, one arc or torchiere floor lamp plus a table lamp or two gives the most flexible, cozy light."},
    {"id": "home.light_fixtures",
     "any": ["light fixture*", "lighting fixture*", "ceiling light*", "ceiling fixture*", "chandelier*",
             "pendant light*", "pendant lamp*", "flush mount*", "recessed light*", "can light*", "pot light*",
             "track light*", "wall sconce*", "sconce*"],
     "not": ["install*", "wire", "wiring", "replace*", "flicker*", "not working", "broken", "buzz*", "clean*", "dust*",
             "sia", "song", "lyrics", "how high", "height", "how many", "spacing", "bulb*"],
     "answers": ["The main types of light fixture are flush-mount and semi-flush ceiling lights (good for low "
                 "ceilings), pendants over islands and tables, chandeliers for dining rooms and entryways, recessed "
                 "or can lights for even background light, track lighting you can aim, wall sconces beside beds and "
                 "mirrors, and under-cabinet strips for kitchens. Hang a pendant or chandelier about 76 to 91 cm "
                 "(30 to 36 inches) above a table."],
     "pick": "For most rooms, layer a flush-mount or recessed ceiling light with lamps or sconces; over a dining table, a chandelier or pendant hung 30 to 36 inches above the top."},
    # ---- doors, windows and the outside of the house ----
    {"id": "home.front_doors",
     "any": ["front door*", "entry door*", "exterior door*", "entrance door*"],
     "not": ["color*", "colour*", "paint*", "lock*", "deadbolt*", "camera*", "doorbell*", "wreath*", "decor*", "mat",
             "mats", "knock*", "draft*", "stick*", "squeak*", "secur*", "answer the door", "package*", "porch"],
     "answers": ["Front doors come in three main materials: fiberglass (energy-efficient, low-maintenance, and it can "
                 "look like wood; the best all-rounder), steel (the cheapest and strongest, with an insulated core, "
                 "but it dents and can rust if scratched) and solid wood (beautiful and heavy, but it needs "
                 "refinishing every few years and can warp). Look for an ENERGY STAR label and good weatherstripping."],
     "pick": "A fiberglass door is the best all-round choice: it doesn't rot, dent or rust and insulates well."},
    {"id": "home.garage_doors",
     "any": ["garage door*", "garage door opener*"],
     "not": ["fix", "broken", "stuck", "noise*", "noisy", "squeak*", "will not open", "will not close", "remote*",
             "spring*", "track*", "secur*", "lock*", "hack*", "off track", "reset", "sensor*", "left open", "paint*"],
     "answers": ["Garage doors come in steel (the most popular: strong, low-maintenance and affordable, best with an "
                 "insulated core), wood or wood composite (carriage-house looks but more upkeep), aluminum and glass "
                 "(modern but less insulated), and fiberglass or vinyl (dent-resistant, good near the sea). For openers, "
                 "belt drives are the quietest and chain drives the cheapest."],
     "pick": "An insulated steel door with a belt-drive opener is the best value for most homes, especially with a room above the garage."},
    {"id": "home.windows",
     "any": ["window", "windows", "replacement windows", "new windows", "window type*", "double glazing",
             "double glazed", "triple glazing", "triple glazed"],
     "not": ["microsoft", "windows 10", "windows 11", "windows 7", "windows pc", "laptop*", "computer*", "pc", "update*",
             "install windows", "operating system", "os", "software", "app*", "window seat", "airplane", "plane",
             "flight", "aisle", "clean*", "streak*", "wash*", "drafty", "draft*", "fog*", "condensation", "leak*",
             "stuck", "curtain*", "blind*", "shade*", "treatment*", "decor*", "plant*", "garden*", "herb*", "box*",
             "film", "tint*", "car", "time window", "window of", "window shopping", "break*", "broken", "crack*",
             "lock*", "secur*", "open the window", "keep the window", "screen*", "seal*", "caulk*", "insulat*",
             "energy efficient", "energy-efficient", "replace my windows", "replacing my windows", "worth it", "cost*",
             "how much"],
     "answers": ["The main types of window are double-hung (the classic, both sashes slide), single-hung, casement windows "
                 "that crank open and seal tightly, sliding windows, awning windows hinged at the top, fixed picture "
                 "windows, and bay or bow windows. Vinyl frames are the cheapest and low-maintenance, fiberglass the most "
                 "durable, and wood the most traditional."],
     "pick": "For most homes, double-hung or casement windows in vinyl or fiberglass with low-E double glazing are the best value."},
    {"id": "home.siding",
     "any": ["siding", "sidings", "cladding", "exterior wall material*"],
     "not": ["siding with", "side with", "take sides", "argument*", "fight*", "clean*", "wash*", "power wash*",
             "pressure wash*", "paint*", "mold", "repair*", "fix", "damage*", "train*", "rail*", "track*"],
     "answers": ["The main types of house siding are vinyl (the cheapest and most popular), fiber cement such as James "
                 "Hardie (tough, fire-resistant and wood-like), wood and cedar shakes (beautiful but needs regular "
                 "staining), engineered wood like LP SmartSide, brick and stone veneer (long-lasting and pricey), stucco, "
                 "and metal. Fiber cement is the best all-round choice."],
     "pick": "Fiber cement is the best long-term choice for most homes; vinyl if the budget is tight."},
    {"id": "home.sheds",
     "any": ["shed", "sheds", "garden shed*", "storage shed*", "backyard shed*", "tool shed*"],
     "not": ["shed weight", "shed pounds", "shed fat", "shed hair", "shedding", "sheds a lot", "sheds hair", "dog*",
             "cat*", "skin", "snake*", "lizard*", "tears", "light on", "organiz*", "declutter*", "permit*", "build*",
             "foundation", "base", "lock*", "secur*", "smell*", "mice", "rats", "mold"],
     "answers": ["Garden sheds come in wood (sturdy, easy to customize and insulate, but needs staining every few "
                 "years), metal (cheap and fire-resistant, but it can dent, rust and get hot), resin or plastic "
                 "like Lifetime, Keter and Suncast (low-maintenance and easy to assemble), and pre-built or custom "
                 "sheds delivered on a truck. Whatever you pick, set it on a level gravel or paver base and check "
                 "local permit rules for size."],
     "pick": "For low upkeep, a resin shed from Lifetime or Keter is easiest; for a workshop or bigger storage, a wood shed lasts longest."},
    {"id": "home.insulation",
     "any": ["insulation", "insulating material*", "types of insulation"],
     "not": ["electrical", "wire", "wires", "wiring", "pipe insulation", "cup*", "bottle*", "mug*", "jacket*", "coat*",
             "clothes", "clothing", "sleeping bag*", "tent*", "conductor*", "science", "experiment", "worth it",
             "how much", "cost*", "do i need", "should i add", "should i insulate", "is it worth"],
     "answers": ["The main types of home insulation are fiberglass batts and rolls (the cheapest and easiest DIY "
                 "option), blown-in loose fill in fiberglass or cellulose (great for topping up attics), spray foam "
                 "(the best air seal, but pricey and best left to pros), rigid foam boards for basements and "
                 "exterior walls, and mineral wool (fire- and sound-resistant). Compare them by R-value: higher "
                 "insulates better."],
     "pick": "For an attic, blown-in cellulose or fiberglass gives the most R-value for the money; spray foam is worth it for rim joists and hard-to-seal spots."},
    # ---- kitchen and bathroom fixtures ----
    {"id": "home.toilets",
     "any": ["toilet", "toilets", "new toilet*"],
     "not": ["running", "clog*", "unclog*", "overflow*", "flush* by itself", "leak*", "noise*", "noisy", "clean*",
             "stain*", "ring", "train*", "potty", "smell*", "seat up", "public toilet*", "toilet paper", "paper",
             "bidet*", "fix", "broken", "wobbl*", "rock*", "install*", "camping", "travel*", "airport", "abroad",
             "japan*", "how often", "brush*", "tank is", "fill valve", "flapper"],
     "answers": ["The main types of toilet are two-piece toilets (the most common and affordable), one-piece toilets "
                 "(easier to clean), wall-hung toilets with a hidden tank, dual-flush models with a half flush for "
                 "liquids, and pressure-assisted toilets with a powerful flush. Choose an elongated, comfort-height bowl "
                 "and a WaterSense label (1.28 gallons per flush or less)."],
     "pick": "A WaterSense one-piece or two-piece toilet from TOTO or American Standard with an elongated, comfort-height bowl suits most homes."},
    {"id": "home.shower_heads",
     "any": ["shower head*", "showerhead*", "rain shower*", "handheld shower*", "hand held shower*"],
     "not": ["clean*", "clog*", "vinegar", "limescale", "low pressure", "pressure is low", "leak*", "drip*", "install*",
             "remove", "fix", "mold", "pink"],
     "answers": ["The main types of shower head are fixed wall-mount heads, rain shower heads (wide and gentle, "
                 "best mounted overhead), handheld shower heads on a hose (great for rinsing kids, pets and the tub), "
                 "dual or combo heads that pair a fixed and a handheld, high-pressure and low-flow WaterSense heads "
                 "(2.0 gallons a minute or less), and filtered heads that reduce chlorine. A combo head gives you "
                 "the most flexibility."],
     "pick": "A WaterSense combo of a fixed and a handheld head, such as the Moen Engage or Delta In2ition, suits most bathrooms."},
    {"id": "home.bathtubs",
     "any": ["bathtub*", "bath tub*", "tub", "tubs", "soaking tub*", "clawfoot*", "claw foot*", "freestanding tub*",
             "walk in tub*", "walk-in tub*"],
     "not": ["clean*", "stain*", "drain*", "clog*", "caulk*", "mold", "ring", "refinish*", "reglaz*", "hot tub*",
             "ice cream", "tub of", "butter", "yogurt", "storage tub*", "bath time", "baby", "toddler", "kids", "child*",
             "dog", "cat", "bath bomb*", "bubble bath", "relax*", "temperature", "how long", "fill"],
     "answers": ["The main types of bathtub are alcove tubs set between three walls (the standard, space-saving "
                 "choice), freestanding and clawfoot tubs, drop-in tubs set into a deck, corner tubs, deep Japanese "
                 "soaking tubs, whirlpool and air tubs with jets, and walk-in tubs with a door for people with "
                 "limited mobility. Acrylic is light, warm and affordable; enameled cast iron is heavy but lasts a "
                 "lifetime."],
     "pick": "For most bathrooms, a 60-inch acrylic alcove tub is the practical choice; a freestanding soaking tub if you have the space and love baths."},
    {"id": "home.vanities",
     "any": ["bathroom vanity", "bathroom vanities", "vanity", "vanities", "vanity unit*", "vanity cabinet*"],
     "not": ["vanity fair", "vanity sizing", "vanity number", "vanity plate*", "vanity mirror*", "vanity light*",
             "makeup", "pride", "ego", "narciss*", "vain", "clean*", "organiz*", "declutter*", "paint*"],
     "answers": ["The main types of bathroom vanity are freestanding vanities that look like furniture, wall-mounted "
                 "floating vanities that make small bathrooms look bigger, corner vanities, pedestal sinks with no "
                 "cabinet, and double vanities with two sinks for shared bathrooms (they need about 60 inches or "
                 "150 cm). Tops come in quartz, marble, granite or solid-surface, with undermount, vessel or "
                 "integrated sinks."],
     "pick": "In a small bathroom, a 24 to 30-inch floating vanity saves space; for a shared main bath, a 60-inch double vanity."},
    {"id": "home.kitchen_sinks",
     "any": ["kitchen sink*", "sink", "sinks"],
     "not": ["clog*", "unclog*", "drain*", "slow", "smell*", "stink*", "leak*", "drip*", "faucet*", "tap*", "disposal*",
             "clean*", "stain*", "dish*", "under the sink", "under my sink", "under sink", "organiz*", "bathroom",
             "vanity", "pedestal", "sink or swim", "heat sink", "everything but the kitchen sink", "sink in", "sinks in",
             "float", "floats", "density", "boat*", "ship*", "titanic", "water", "install*"],
     "answers": ["The main types of kitchen sink are undermount sinks (easy to wipe crumbs into), drop-in or top-mount "
                 "sinks (cheaper and easy to install), and farmhouse or apron-front sinks, with single or double bowls. "
                 "Stainless steel (16 or 18 gauge) is affordable and tough, granite composite is quiet and "
                 "stain-resistant, and fireclay and cast iron look classic."],
     "pick": "A large single-bowl undermount sink in 16 or 18-gauge stainless steel or granite composite is the most practical choice."},
    {"id": "home.backsplashes",
     "any": ["backsplash*", "back splash*", "splashback*"],
     "not": ["clean*", "grout*", "install*", "seal*", "stain*", "grease", "cost*", "how much"],
     "answers": ["Popular kitchen backsplashes are white or colored subway tile (classic and cheap), handmade-look "
                 "zellige and glazed ceramic, porcelain, glass tile and mosaics, marble or quartz slabs that run up "
                 "from the counter for a seamless look, herringbone or vertical stacked layouts, and peel-and-stick "
                 "tile for renters. Matching the backsplash to the countertop slab is a big trend."],
     "pick": "White or soft-colored subway tile is the safest choice; a slab that matches the countertop if you want a high-end look."},
    {"id": "home.tiles",
     "any": ["tile", "tiles", "floor tile*", "wall tile*", "bathroom tile*", "tile flooring"],
     "not": ["mahjong", "scrabble", "game*", "puzzle", "rummikub", "domino*", "roof tile*", "ceiling tile*",
             "tile and grout", "grout*", "clean*", "crack*", "broken", "loose", "regrout*", "seal*", "install*",
             "lay", "laying", "tiling", "how to tile", "diy", "myself", "app", "apps", "windows", "screen", "tracker*",
             "bluetooth", "airtag*", "keys", "wallet"],
     "answers": ["The main types of tile are porcelain (dense and water-resistant, the best for floors and showers), "
                 "ceramic (cheaper and easy to cut, good for walls), natural stone like marble, travertine and slate "
                 "(beautiful but needs sealing), glass and mosaic tiles for accents, patterned cement tiles, and luxury "
                 "vinyl tile (warm and waterproof)."],
     "pick": "Porcelain is the best all-round tile for floors and bathrooms; ceramic is fine for walls."},
    {"id": "home.wallpapers",
     "any": ["wallpaper*", "wall paper*", "peel and stick wallpaper", "wallcovering*", "wall covering*"],
     "not": ["phone", "iphone", "android", "lock screen", "home screen", "desktop", "computer", "laptop", "screen",
             "background", "app*", "remove", "removing", "strip*", "peel off", "take off", "steam*", "glue", "paste",
             "bubble*", "hang*", "install*", "rental", "renting", "landlord"],
     "answers": ["The main types of wallpaper are peel-and-stick (renter-friendly and easy to remove), non-woven "
                 "paste-the-wall paper (easy to hang and strips off in one piece), traditional pre-pasted and "
                 "unpasted paper, washable vinyl wallpaper for kitchens and bathrooms, natural grasscloth for "
                 "texture, and textured or flocked papers. Order 10 to 15 percent extra for pattern matching."],
     "pick": "For a first project or a rental, peel-and-stick; for a long-lasting accent wall, non-woven paste-the-wall paper."},
    # ---- safety and tech ----
    {"id": "home.smoke_alarms",
     "any": ["smoke detector*", "smoke alarm*", "fire alarm*", "co detector*", "carbon monoxide detector*",
             "carbon monoxide alarm*", "co alarm*"],
     "not": ["beep*", "chirp*", "going off", "keeps going off", "false alarm*", "battery", "batteries", "test*",
             "how often", "where should", "where to put", "placement", "how many", "replace*", "expire*", "old",
             "cooking", "shower", "steam", "school", "work"],
     "answers": ["The main types of smoke alarm are photoelectric (best at slow, smoldering fires, with fewer false alarms "
                 "from cooking), ionization (quicker with fast, flaming fires), dual-sensor alarms that do both, "
                 "combination smoke and carbon monoxide alarms, interconnected hardwired alarms that all sound together, "
                 "and smart alarms like Google Nest Protect."],
     "pick": "Interconnected photoelectric or dual-sensor alarms with a 10-year sealed battery, plus a CO alarm on every floor, cover most homes."},
    {"id": "home.doorbells",
     "any": ["doorbell*", "door bell*", "video doorbell*", "doorbell camera*", "smart doorbell*"],
     "not": ["not working", "broken", "fix", "install*", "wire", "wiring", "chime not", "battery", "batteries",
             "privacy", "worth it", "hack*", "ring the doorbell", "rang the doorbell", "answer*", "dog bark*", "barks"],
     "answers": ["The main types are traditional wired doorbells with a chime, wireless plug-in doorbells, and video "
                 "doorbells, which come wired (powered by the old doorbell wires, so never need charging) or "
                 "battery-powered (easy for renters). Popular video doorbells are Ring, Google Nest Doorbell, Arlo, "
                 "and Eufy, which stores video locally without a monthly fee. A head-to-toe view helps you see "
                 "packages on the step."],
     "pick": "If you have doorbell wiring, a wired video doorbell like the Ring Wired or Nest Doorbell (wired); if not, a battery Eufy or Ring."},
    {"id": "home.smart_locks",
     "any": ["smart lock*", "keyless lock*", "keypad lock*", "keyless entry", "electronic lock*", "digital lock*"],
     "not": ["car", "phone", "hack*", "safe", "safety", "secure", "battery", "batteries", "not working", "fix",
             "install*", "locked out"],
     "answers": ["The main types of smart lock are keypad deadbolts that open with a code, Wi-Fi locks you can control "
                 "from anywhere, Bluetooth locks that unlock as you approach, fingerprint locks, and retrofit locks "
                 "like August or Wyze that fit over your existing deadbolt, which suits renters. Popular models "
                 "are the Schlage Encode, Yale Assure Lock 2, Level Lock and Ultraloq. Choose one with a physical "
                 "key or a backup power option."],
     "pick": "The Schlage Encode Plus or Yale Assure Lock 2 with a keypad is a reliable, secure choice; a retrofit August lock if you rent."},
    {"id": "home.generators",
     "any": ["generator*", "backup power", "power station*", "portable power"],
     "not": ["password*", "name generator", "random*", "ai", "image*", "text", "qr", "code", "van de graaff",
             "electric generator* work", "how do generators", "how does a generator", "science", "physics",
             "magnet*", "turbine*", "wind", "hydro", "nuclear", "power plant*", "content", "idea*", "lead generat*",
             "two types", "alternating", "direct current", "ac generator*", "dc generator*", "electromagnet*"],
     "answers": ["The main types of home generator are portable gas generators (affordable power for a few appliances), "
                 "inverter generators (quieter and safe for electronics), standby generators on natural gas or propane "
                 "that switch on automatically, and battery power stations like EcoFlow or Jackery that run indoors. Never "
                 "run a fuel generator indoors or in a garage."],
     "pick": "For occasional outages, an inverter generator or a battery power station; for frequent long outages, a standby generator."},
    {"id": "home.water_filters",
     "any": ["water filter*", "water filtration", "water purifier*", "filtered water", "filter my water",
             "filter water"],
     "not": ["fridge", "refrigerator", "change the filter", "replace the filter", "how often", "fish", "aquarium",
             "tank", "pool", "camping", "hiking", "backpack*", "travel*", "straw", "lifestraw"],
     "answers": ["The main types of home water filter are pitcher filters like Brita and ZeroWater (cheap and easy), "
                 "faucet-mounted filters, countertop filters such as Berkey, under-sink carbon filters, reverse "
                 "osmosis systems (the most thorough, removing lead, fluoride and most dissolved solids), and "
                 "whole-house filters that treat every tap. Look for NSF/ANSI certification for what you want "
                 "removed."],
     "pick": "An NSF-certified under-sink filter is the best balance of cost and quality; a pitcher works well for a start or for renters."},
    # ---- textiles ----
    {"id": "home.towels",
     "any": ["towel", "towels", "bath towel*", "hand towel*", "bath sheet*"],
     "not": ["beach towel*", "paper towel*", "tea towel*", "kitchen towel*", "dish towel*", "microfiber cloth*", "smell*",
             "musty", "stink*", "wash*", "soft again", "fluffy again", "stiff", "rough", "fold*", "how often",
             "hair", "gym", "camping", "travel*", "pack*"],
     "answers": ["Popular bath towels are Egyptian and Pima or Supima cotton (long fibers, soft and absorbent), "
                 "Turkish cotton (lighter and quick-drying), bamboo or bamboo-cotton blends (silky and soft), "
                 "waffle-weave towels (thin, fast-drying and great for small bathrooms), and microfiber (light, "
                 "best for the gym or travel). Weight matters: 500 to 700 GSM is plush, 300 to 500 dries faster."],
     "pick": "A 600 GSM Supima or Turkish cotton towel, like those from Brooklinen or Parachute, is the best everyday mix of soft and quick-drying."},
    {"id": "home.duvets",
     "any": ["duvet*", "comforter*", "quilt", "quilts", "doona*", "down comforter*", "duvet insert*"],
     "not": ["duvet cover*", "wash*", "clean*", "fold*", "how often", "quilting", "quilter*", "patchwork", "sew*",
             "make a quilt", "can i make", "to make", "beginner*",
             "quilt pattern*", "crib", "baby", "infant*", "fluff*", "dry*", "dryer"],
     "answers": ["The main types of duvet or comforter are down (the lightest and warmest), down alternative "
                 "polyester (hypoallergenic and machine-washable), wool (temperature-regulating, good for hot and "
                 "cold sleepers), silk (light and breathable for warm climates), and cotton or bamboo-filled ones "
                 "for summer. Pick by warmth: lightweight or all-season for most homes, heavyweight for cold rooms."],
     "pick": "An all-season down or down-alternative duvet suits most people; wool if you get hot at night."},
    {"id": "home.throw_pillows",
     "any": ["throw pillow*", "decorative pillow*", "accent pillow*", "sofa pillow*", "couch pillow*", "cushions",
             "cushion", "scatter cushion*", "throw cushion*"],
     "not": ["clean*", "wash*", "stain*", "fluff*", "flat", "sleep*", "neck", "back pain", "pregnan*", "chair cushion*",
             "seat cushion*", "outdoor cushion*", "patio cushion*", "car", "wheelchair", "shoe*", "sneaker*", "running",
             "insole*", "mattress*", "foam", "cushioning"],
     "answers": ["For throw pillows, mix two or three sizes, usually 50 cm (20-inch) squares at the sofa ends plus a "
                 "smaller 45 cm (18-inch) square or a lumbar pillow, and combine one solid, one pattern and one "
                 "texture like velvet, linen, boucle or knit in a shared color palette. Odd numbers look relaxed, "
                 "pairs look formal, and feather or down-alternative inserts one size larger than the cover look full "
                 "and plump."],
     "pick": "Start with two 20-inch feather-filled pillows and one lumbar pillow in your accent color."},
    # ---- storage, cleaning tools and outdoor ----
    {"id": "home.storage_bins",
     "any": ["storage bin*", "storage box*", "storage container*", "storage basket*", "storage tote*",
             "plastic bin*", "plastic tub*", "under bed storage", "underbed storage"],
     "not": ["food storage", "food", "leftover*", "meal prep", "lunch", "freezer", "fridge", "glass container*",
             "cloud", "phone", "data", "how to organize", "organiz*"],
     "answers": ["Useful storage containers are clear plastic bins with lids, like Sterilite or IRIS (stackable and "
                 "easy to see into), fabric bins and woven baskets for shelves and cube units, under-bed boxes on "
                 "wheels, stackable drawer units, vacuum-seal bags for bulky bedding and winter clothes, and heavy-"
                 "duty totes for garages and attics. Label every bin, and choose one size so they stack."],
     "pick": "Clear, latching plastic bins in one or two sizes are the most versatile; label them so you never have to open them to find things."},
    {"id": "home.mops",
     "any": ["mop", "mops", "spin mop*", "steam mop*", "spray mop*", "flat mop*", "string mop*", "floor cleaner*"],
     "not": ["how often", "how to mop", "how do i mop", "mop the", "mopping", "streak*", "smell*", "clean the mop",
             "wash the mop", "robot*", "shark tank", "hair"],
     "answers": ["The main types of mop are flat microfiber mops with washable pads (great for most hard floors), "
                 "spray mops like the Swiffer PowerMop or Bona that dispense cleaner, spin mops with a bucket that "
                 "wrings for you, steam mops for sealed tile and vinyl (not for unsealed wood or laminate), "
                 "traditional string mops for big jobs, and robot mops. Microfiber needs less water and cleaner."],
     "pick": "A flat microfiber spray mop such as the Bona or O-Cedar ProMist is the best all-round choice for wood, laminate and tile."},
    {"id": "home.trash_cans",
     "any": ["trash can*", "garbage can*", "rubbish bin*", "waste bin*", "kitchen bin*", "trash bin*",
             "garbage bin*", "wastebasket*"],
     "not": ["smell*", "stink*", "clean*", "maggot*", "flies", "raccoon*", "animal*", "bear*", "collection", "pick up",
             "pickup", "day", "recycl* rules", "what goes in", "which bin"],
     "answers": ["The main types of kitchen trash can are step cans with a foot pedal (hands-free and the most "
                 "popular), motion-sensor touchless cans, pull-out cans hidden in a cabinet, dual-compartment cans "
                 "for trash and recycling, open-top and swing-lid cans, and small bathroom bins. A 13-gallon (50 L) "
                 "can fits standard kitchen bags; simplehuman is known for cans that last."],
     "pick": "A 13-gallon stainless steel step can, like the simplehuman rectangular one, is the easiest everyday choice."},
    {"id": "home.ladders",
     "any": ["ladder", "ladders", "step ladder*", "stepladder*", "step stool*", "extension ladder*"],
     "not": ["career ladder", "corporate ladder", "social ladder", "ladder workout*", "agility ladder*", "drill*",
             "fitness", "training", "speed ladder*", "ladder desk*", "ladder shelf*", "safety", "safe", "fall*",
             "chutes", "snakes and ladders", "game*", "fish ladder*", "dna"],
     "answers": ["The main types of household ladder are folding step stools for reaching high shelves, A-frame step "
                 "ladders (a 6-foot one handles most indoor jobs and 8-foot ceilings), multi-position ladders that "
                 "convert into stairs, extensions and scaffolds, telescoping ladders that pack small, and extension "
                 "ladders for gutters and roofs. Fiberglass is safest near electricity; aluminum is lighter."],
     "pick": "A 6-foot fiberglass step ladder plus a two-step stool covers almost every job inside the house."},
    {"id": "home.patio_umbrellas",
     "any": ["patio umbrella*", "outdoor umbrella*", "market umbrella*", "cantilever umbrella*", "offset umbrella*",
             "garden umbrella*", "parasol*", "shade sail*"],
     "not": ["rain", "travel", "compact umbrella", "beach umbrella*", "clean*", "mold", "wind"],
     "answers": ["The main types of patio umbrella are market umbrellas with a center pole (the classic, often fitting "
                 "through a table), cantilever or offset umbrellas with the pole to one side so the shade is "
                 "unobstructed, tilting umbrellas that follow the sun, wall-mounted and half umbrellas for small "
                 "balconies, and shade sails stretched between posts. Solution-dyed acrylic fabric like Sunbrella "
                 "fades the least."],
     "pick": "For a dining table, a 9-foot market umbrella with a heavy base; for a lounge area, a cantilever umbrella."},
    {"id": "home.fire_pits",
     "any": ["fire pit*", "firepit*", "chiminea*", "fire bowl*", "fire table*", "outdoor fireplace*"],
     "not": ["build*", "make a fire", "start a fire", "light a fire", "safe*", "smoke in", "neighbor*", "legal",
             "allowed", "ban", "burn ban", "s'mores", "smores", "recipe*", "cook*"],
     "answers": ["The main types of fire pit are wood-burning pits (the cheapest, with real crackle), smokeless wood pits "
                 "like Solo Stove and Breeo, propane fire pits and fire tables you light with a knob, natural gas pits "
                 "plumbed into your line, tabletop gel or bioethanol bowls, and clay or cast iron chimineas. Keep any fire "
                 "pit at least 3 m (10 feet) from the house."],
     "pick": "For wood fires with less smoke, a Solo Stove or Breeo; for easy, clean evenings on a deck, a propane fire table."},
    {"id": "home.hot_tubs",
     "any": ["hot tub*", "jacuzzi*", "spa pool*", "swim spa*", "inflatable hot tub*", "home spa"],
     "not": ["clean*", "chemical*", "chlorine", "bromine", "ph", "cloudy", "foam*", "drain*", "temperature", "pregnan*",
             "safe", "safety", "how long", "rash", "hotel", "resort", "vacation", "cruise"],
     "answers": ["The main types of hot tub are acrylic hard-shell tubs (the most durable and comfortable, with the "
                 "best jets and insulation), plug-and-play models that run on a standard 120-volt outlet, inflatable "
                 "tubs like Intex and Lay-Z-Spa (cheap and portable, but they lose heat), rotomolded plastic tubs, "
                 "in-ground spas, and swim spas long enough to swim against a current. Budget for about $20 to $50 "
                 "a month in electricity."],
     "pick": "For most backyards, a well-insulated acrylic 4 to 6-person hard-shell tub is worth the extra cost; try an inflatable first if you're not sure you'll use it."},
    {"id": "home.planters",
     "any": ["planter*", "plant pot*", "flower pot*", "flowerpot*", "garden pot*", "grow bag*", "self watering pot*",
             "self watering planter*"],
     "not": ["planters peanuts", "peanut*", "nuts", "planter fasciitis", "plantar", "repot*", "drainage hole*",
             "how to drill", "mold", "fungus", "gnats"],
     "answers": ["The main types of planter are plastic and resin pots (light and cheap, they hold moisture well), "
                 "terracotta (breathable, good for herbs and succulents, but dries fast), glazed ceramic (heavy and "
                 "decorative), fabric grow bags (great root health for vegetables), self-watering planters with a "
                 "reservoir, hanging baskets, window boxes, and wood or metal raised planter boxes. Always pick one "
                 "with drainage holes."],
     "pick": "For vegetables, fabric grow bags or a self-watering planter; for houseplants, a plastic nursery pot inside a decorative ceramic one."},
]
