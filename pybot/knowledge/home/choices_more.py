"""Choosing materials, styles and types for the home where the examples module has no row or the ask names
a facet it can not see ("I'm thinking of new kitchen countertops. What are some popular materials?"):
countertops, kitchen sinks, cabinets, coffee table styles, towels, shower curtains, comforters, mattress
toppers, carpet, driveways, patios, pergolas, kitchen faucets, space heaters, light bulbs and hot tubs.
Each needs a choosing word, so cleaning, repair and how-to asks about the same thing stay elsewhere."""

from .choices import _KINDS

_FIX = ["clean*", "wash*", "stain*", "smell*", "fix*", "repair*", "broken", "leak*", "clog*", "install*",
        "replace*", "how do i", "how to", "organiz*", "declutter*"]

ENTRIES = [
    {"id": "home.choose.countertops",
     "any": ["countertop", "countertops", "counter top", "counter tops", "worktop", "worktops", "kitchen counters",
             "kitchen counter"],
     "also": [_KINDS + ["durable", "pros and cons"]],
     "not": _FIX + ["appliance*", "decor*", "height", "seal*", "etch*", "scratch*", "chip*", "crumbs", "ants",
                    "come from", "comes from", "formed", "mined", "where does", "where do"],
     "answers": ["Quartz is the most popular countertop: engineered stone that resists stains and never needs "
                 "sealing. Granite is natural stone that handles hot pans and needs sealing about once a year, "
                 "marble looks stunning but etches and stains, butcher block brings warm wood but needs regular "
                 "oiling, and laminate is the budget pick. Solid surface like Corian hides seams well."]},
    {"id": "home.choose.kitchen_sink",
     "any": ["kitchen sink", "kitchen sinks", "farmhouse sink*", "undermount sink*", "apron sink*", "apron front sink*",
             "drop in sink*", "composite sink*", "stainless steel sink*", "stainless sink*", "new sink"],
     "also": [["material", "materials", "type", "types", "kind", "kinds", "style", "styles", "options", "best",
               "popular", "undermount", "farmhouse", "stainless", "composite", "fireclay", "which", "choose",
               "made of", "durable"]],
     "not": _FIX + ["drain*", "unclog*", "garbage disposal*", "faucet*", "dishes", "bathroom", "vanity", "sinking",
                    "heat sink*"],
     "answers": ["Stainless steel is the most popular kitchen sink: affordable, tough and heat-proof, ideally 16 or "
                 "18 gauge. Granite composite resists scratches and comes in colors, fireclay and enameled cast iron "
                 "give the classic farmhouse look but can chip, and copper ages to a warm patina. Undermount sinks "
                 "make wiping crumbs off the counter easiest, while drop-in sinks are cheaper to fit."]},
    {"id": "home.choose.cabinets",
     "any": ["kitchen cabinet", "kitchen cabinets", "cabinet", "cabinets", "cabinetry", "cabinet doors"],
     "also": [["style", "styles", "type", "types", "kind", "kinds", "material", "materials", "door style*",
               "popular", "options", "best", "shaker", "made of", "durable", "trend*"]],
     "not": _FIX + ["paint*", "greasy", "hinge*", "medicine cabinet*", "filing cabinet*", "file cabinet*",
                    "cabinet minister*", "government", "president*", "liquor", "gun", "pantry pest*", "bugs",
                    "color*", "colour*", "hardware", "knobs", "pulls"],
     "answers": ["Shaker cabinets, with a simple recessed-panel door, are the most popular style because they suit "
                 "both modern and traditional kitchens. Flat-panel or slab doors give a sleek modern look, "
                 "raised-panel doors a traditional one, and glass-front uppers show off dishes. For the boxes, "
                 "solid wood or plywood lasts longest, MDF takes paint smoothly, and laminate is the budget pick."]},
    {"id": "home.choose.coffee_table_styles",
     "any": ["coffee table", "coffee tables", "cocktail table*"],
     "also": [["style", "styles", "design", "designs", "look", "looks", "shape", "shapes", "popular", "trend*",
               "trendy", "ideas", "modern"]],
     "not": _FIX + ["decorat*", "style my", "style a", "style the", "styling", "what to put", "put on",
                    "centerpiece*", "tray", "books", "material*"],
     "answers": ["Popular coffee table styles are mid-century modern (walnut with tapered legs), round or oval "
                 "tables that are easy to walk around, lift-top tables with hidden storage, nesting tables for small "
                 "rooms, glass or acrylic tops that keep a space feeling open, and industrial wood-and-metal or "
                 "rustic farmhouse designs. Aim for about two-thirds the length of your sofa."]},
    {"id": "home.choose.towels",
     "any": ["towel", "towels", "bath towel*", "bath sheet*", "hand towel*"],
     "also": [_KINDS + ["fabric*", "cotton", "egyptian", "turkish", "pima", "bamboo", "gsm", "softest", "soft",
                        "absorbent", "fluffy", "quick dry*", "quality", "buy*", "new towels"]],
     "not": _FIX + ["musty", "stiff", "scratchy", "fold*", "paper towel*", "tea towel*", "dish towel*",
                    "kitchen towel*", "towel rack*", "towel bar*", "towel rail*", "hook*", "throw in the towel",
                    "beach", "baby", "dog", "cat", "hair", "fabric softener", "dry", "drying", "dryer"],
     "answers": ["Cotton is the standard: Egyptian and Pima cotton have long fibers that feel soft and soak up a "
                 "lot, while Turkish cotton dries faster and gets softer with washing. Bamboo blends feel silky and "
                 "resist odors, microfiber is light and quick-drying for the gym or travel, and linen or waffle "
                 "weave dries fastest of all. For plush bath towels, look for 500 to 700 GSM."]},
    {"id": "home.choose.shower_curtain",
     "any": ["shower curtain", "shower curtains", "shower liner*", "shower curtain liner*", "curtain liner*"],
     "also": [_KINDS + ["fabric*", "vinyl", "peva", "hookless", "liner", "weighted", "waterproof",
                        "mildew resistant", "mold resistant", "buy*", "new"]],
     "not": _FIX + ["moldy", "mold on", "mildew on", "rod", "rods", "pink"],
     "answers": ["Fabric shower curtains in polyester, cotton or linen look nicest and go in the washing machine, "
                 "paired with a liner. PEVA or EVA liners are the better plastic, without the chemical smell of "
                 "vinyl, and a weighted hem or magnets stops them blowing in. Hookless curtains with a snap-in liner "
                 "are the easiest to take down and wash, and a 72 by 84 inch size suits a high rod."]},
    {"id": "home.choose.comforter",
     "any": ["comforter", "comforters", "duvet", "duvets", "duvet insert*", "down comforter*", "quilt", "quilts"],
     "also": [_KINDS + ["fill", "fills", "filling", "down", "down alternative", "warm", "warmest", "warmer", "cool",
                        "cooling", "lightweight", "all season", "summer", "winter", "tog", "hot sleeper*", "buy*",
                        "new"]],
     "not": _FIX + ["dry", "dryer", "how often", "fold*", "duvet cover on", "put on", "crib", "baby", "toddler",
                    "quilting", "sew*", "make a quilt", "quilt pattern*", "fabric for", "dog", "cat"],
     "answers": ["Down comforters are the warmest for their weight and last 10 years or more: look for a fill power "
                 "of 600 to 700 for most people, 800 and up for luxury loft. Down alternative (polyester microfiber) "
                 "is cheaper, hypoallergenic and machine washable, wool regulates temperature well for hot sleepers, "
                 "and silk is light and breathable. An insert with a duvet cover is easiest to keep clean."]},
    {"id": "home.choose.mattress_topper",
     "any": ["mattress topper", "mattress toppers", "topper", "toppers", "mattress pad", "mattress pads"],
     "also": [_KINDS + ["memory foam", "latex", "feather", "down", "firm", "firmer", "soft", "softer", "back pain",
                        "worth it", "thick*", "cooling", "hot sleeper*", "buy*", "new"]],
     "not": _FIX + ["pizza", "cake", "salad", "dessert", "pie", "crib", "baby", "dog", "truck", "pickup", "camper"],
     "answers": ["Memory foam toppers are the most popular: they soften a firm mattress and ease pressure on hips "
                 "and shoulders, though basic foam sleeps warm, so look for gel or open-cell foam. Latex is bouncier, "
                 "cooler and lasts longer, feather or down toppers add plush softness, and wool keeps you at an even "
                 "temperature. For most people 5 to 8 cm (2 to 3 inches) is the right thickness."]},
    {"id": "home.choose.carpet",
     "any": ["carpet", "carpets", "carpeting", "wall to wall", "wall-to-wall"],
     "also": [_KINDS + ["pile", "plush", "berber", "nylon", "polyester", "wool", "frieze", "softest", "durable",
                        "stairs", "install*", "new carpet", "buy*"]],
     "not": ["clean*", "wash*", "stain*", "smell*", "fix*", "repair*", "how do i", "how to", "spill*", "vacuum*",
             "shampoo*", "red carpet", "magic carpet", "rug", "rugs", "carpet beetle*",
                         "pee", "urine", "mold*", "flea*", "remove carpet", "pull up", "rip up"],
     "answers": ["Cut-pile carpet is the most common: plush or Saxony feels soft and suits bedrooms, while twisted "
                 "frieze hides footprints in busy rooms. Loop pile like Berber is tough and good for stairs and "
                 "hallways, though pet claws can snag it. Nylon is the most durable fiber, polyester is soft and "
                 "stain-resistant for less, and wool is the long-lasting natural choice."]},
    {"id": "home.choose.driveway",
     "any": ["driveway", "driveways"],
     "also": [_KINDS + ["asphalt", "concrete", "gravel", "pavers", "cheapest", "cheap", "last longest", "durable",
                        "new driveway", "resurfac*", "pave*", "paving"]],
     "not": _FIX + ["oil", "crack*", "seal*", "snow", "shovel*", "plow*", "park*", "weeds", "basketball", "chalk"],
     "answers": ["Asphalt is the most common driveway: cheaper to lay and fine in cold climates, but it needs "
                 "resealing every few years and lasts about 20 years. Concrete costs more but lasts 30 years or "
                 "longer with little upkeep, pavers or brick look the best and can be fixed one piece at a time, and "
                 "gravel is the cheapest choice for long or rural driveways, though it needs topping up."]},
    {"id": "home.choose.patio_materials",
     "any": ["patio", "patios"],
     "also": [["material", "materials", "surface*", "pavers", "flagstone", "concrete", "stone", "brick", "gravel",
               "made of", "new patio", "type", "types", "kinds", "options", "cheapest", "cheap", "durable",
               "best material*"]],
     "not": _FIX + ["furniture", "chair*", "table*", "umbrella*", "cushion*", "heater*", "door*", "decor*",
                    "plant*", "light*", "pressure wash*", "weeds", "cover*", "shade*", "rug*", "ideas", "party",
                    "bugs", "mosquito*", "flies", "pergola*"],
     "answers": ["Poured concrete is the most affordable patio and can be stamped or stained to look like stone, "
                 "while concrete pavers cost a little more but drain well and are easy to repair. Natural flagstone "
                 "or bluestone looks the most beautiful and lasts for decades, brick gives a classic look, and "
                 "gravel is the cheapest, quickest DIY patio. Slope it slightly away from the house for drainage."],
     "weight": 0.05},
    {"id": "home.choose.pergola",
     "any": ["pergola", "pergolas", "gazebo", "gazebos", "arbor", "arbors"],
     "also": [["material", "materials", "wood", "vinyl", "aluminum", "aluminium", "metal", "cedar", "type", "types",
               "kind", "kinds", "best", "options", "durable", "made of", "kit", "kits", "build*", "choose"]],
     "not": _FIX + ["plant*", "climbing", "vine*", "flowers", "lights", "lighting", "decor*", "curtain*"],
     "answers": ["Cedar and redwood are the classic pergola woods because they resist rot and insects naturally, "
                 "while pressure-treated pine is cheaper but needs staining every few years. Vinyl and fiberglass "
                 "never need painting, and aluminum or steel kits are strong and low-maintenance, often with a "
                 "louvered roof for shade. Check permit rules and set the posts on concrete footings."],
     "weight": 0.05},
    {"id": "home.choose.kitchen_faucet",
     "any": ["kitchen faucet", "kitchen faucets", "kitchen tap", "kitchen taps", "faucet", "faucets"],
     "also": [["feature*", "look for", "type", "types", "kind", "kinds", "style", "styles", "best", "popular",
               "options", "which", "choose", "pull down", "pull out", "touchless", "new faucet", "buy*",
               "shopping for"]],
     "not": _FIX[:-3] + ["drip*", "aerator", "pressure", "bathroom", "shower", "tub", "outdoor", "spigot*", "hose",
                         "frozen", "freez*", "dripping", "turn", "shut off", "turn off", "hot water", "cold water"],
     "answers": ["A single-handle pull-down faucet is the most popular kitchen choice: one lever for temperature and "
                 "a spray head that reaches every corner of the sink. Look for a high-arc spout if you wash big "
                 "pots, ceramic disc valves, which rarely drip, a spot-resistant finish like brushed nickel or "
                 "stainless, and a touchless sensor for messy hands. Count your sink's holes before you buy."],
     "weight": 0.05},
    {"id": "home.choose.space_heater",
     "any": ["space heater", "space heaters", "portable heater*", "electric heater*", "room heater*", "oil heater*",
             "oil filled heater*", "ceramic heater*", "infrared heater*"],
     "also": [_KINDS + ["efficient", "cheapest to run", "bedroom", "small room", "office", "buy*", "new"]],
     "not": _FIX + ["safe", "safety", "fire", "leave on", "leave it on", "overnight", "unattended", "car", "garage",
                    "tent", "camping", "outdoor*", "patio"],
     "answers": ["Ceramic fan heaters warm a small room fast and cost little, oil-filled radiators heat slowly but "
                 "quietly and evenly, which suits bedrooms, and infrared heaters warm people and objects directly, "
                 "so they work in drafty spaces. Every electric heater turns power into heat about equally well, so "
                 "choose by room and noise, and look for tip-over and overheat shut-off."],
     "weight": 0.06},
    {"id": "home.choose.light_bulbs",
     "any": ["light bulb", "light bulbs", "lightbulb", "lightbulbs", "bulb", "bulbs", "led bulb*", "smart bulb*"],
     "also": [_KINDS + ["led", "leds", "warm white", "daylight", "soft white", "kelvin", "bright*", "lumens",
                        "color temperature", "colour temperature", "which bulb*", "what bulb*", "bedroom",
                        "living room", "kitchen", "bathroom", "office", "buy*", "energy saving", "efficient"]],
     "not": _FIX + ["change", "changing", "unscrew*", "stuck", "burn out", "burning out", "burned out", "burnt out", "flicker*",
                    "flower bulb*", "tulip*", "daffodil*", "plant*", "garden*", "invent*", "edison", "how does",
                    "how do", "work", "car", "headlight*", "brake light*", "christmas", "lizard", "reptile*",
                    "aquarium", "grow light*", "uv"],
     "answers": ["LED bulbs are the best choice for almost every fixture: they use about 75% less energy than old "
                 "incandescents and last for years. Choose brightness by lumens (800 lumens matches a classic "
                 "60-watt bulb) and color by kelvin: 2700K warm white for living rooms and bedrooms, 3000 to 4000K "
                 "for kitchens and bathrooms, and 5000K daylight for a workspace. Smart bulbs add dimming and color."]},
    {"id": "home.choose.hot_tub",
     "any": ["hot tub", "hot tubs", "jacuzzi", "jacuzzis", "inflatable hot tub*", "home spa"],
     "also": [["know", "consider", "worth it", "worth", "cost", "costs", "cost to run", "maintenance", "maintain",
               "buy", "buying", "get one", "getting", "thinking", "types", "kinds", "options", "best", "inflatable",
               "pros and cons", "should i", "planning", "install*", "add"]],
     "not": ["clean*", "drain*", "chemical balance", "ph", "cloudy", "foam*", "green water", "pregnan*", "time machine",
             "hotel", "resort", "cruise", "baby", "kids", "children", "heart", "blood pressure"],
     "answers": ["Budget for more than the tub: a good acrylic hot tub costs about $4,000 to $10,000, most need a "
                 "240-volt circuit put in by an electrician, and it has to sit on a level concrete pad or a "
                 "reinforced deck. Running it adds roughly $20 to $50 a month in power, plus weekly water testing, a "
                 "filter rinse every few weeks and a drain every 3 to 4 months. An inflatable tub is a cheap trial."]},
    {"id": "home.choose.blackout",
     "any": ["window covering*", "window treatment*", "curtains", "curtain", "blinds", "shades", "drapes", "drapery"],
     "also": [["block", "blocks", "blocking", "block out", "blackout", "darken*", "darkest", "keep light out",
               "keep the light out", "light out", "morning sun", "too much sun", "too much light", "too bright",
               "street light*", "streetlight*", "sleep in", "day sleep*", "night shift*", "light leak*",
               "light coming in", "pitch black", "completely dark"]],
     "not": ["clean*", "wash*", "hang*", "install*", "sun damage", "uv", "heat", "privacy only", "car", "baby", "nursery"],
     "answers": ["Blackout curtains or blackout cellular shades block the most light: look for 'blackout' rather than "
                 "'room darkening' on the label. Mount curtains on a rod 10 to 15 cm (4 to 6 inches) wider than the "
                 "frame on each side and close to the ceiling, or fit shades outside the frame, so less light leaks "
                 "around the edges; a shade layered under curtains gets a room almost fully dark."],
     "weight": 0.1},
    {"id": "home.choose.flooring_tough",
     "any": ["flooring", "floors", "floor", "floor type*", "type of floor*", "kind of floor*"],
     "also": [["dog", "dogs", "pet", "pets", "cat", "cats", "kids", "toddler", "toddlers", "children", "baby",
               "spills", "spill", "scratch*", "waterproof", "water resistant", "durable", "holds up", "hold up",
               "toughest", "tough", "busy", "high traffic", "heavy traffic", "mudroom"],
              ["best", "which", "type", "types", "kind", "kinds", "recommend*", "choose", "holds up", "hold up",
               "good", "options", "should i get", "should we get", "should i choose", "material*"]],
     "not": ["clean*", "mop*", "wash*", "dog scratch*", "scratching the floor", "scratches the floor", "pee*", "poop*",
             "urine", "sleep*", "exercise*", "workout*", "gymnast*", "pelvic floor", "ocean floor", "sea floor",
             "forest floor", "floor plan*", "first floor", "second floor", "ground floor", "top floor",
             "dance floor", "trading floor", "squeak*", "refinish*", "install*", "fix*", "repair*", "play on the floor",
             "sit on the floor", "food", "eat*", "slip*", "slide*", "paws", "nails", "crate"],
     "answers": ["Luxury vinyl plank is the best all-rounder for pets and kids: waterproof, scratch-resistant, easy to "
                 "clean, and softer and quieter underfoot than tile. Porcelain tile is the toughest of all but hard "
                 "and cold, laminate resists scratches but not standing water, and if you want real wood, engineered "
                 "hardwood with a matte finish hides scratches best."],
     "weight": 0.1},
]
