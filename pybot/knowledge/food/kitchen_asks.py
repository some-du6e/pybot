"""Drink, sweet and cooking asks that fell back or got a neighbouring topic: a smoothie without
banana, smoothies made ahead, juicer combinations, tea from fresh garden herbs, snickerdoodles,
cobbler versus crisp, tender meat and no wok for a stir-fry, burger times, grill flare-ups,
homemade croissants, Korean rice cakes (tteokbokki), hot chocolate from scratch, soggy French toast,
waffles without a waffle iron, a Spanish tortilla, and cutting a mango, pineapple, watermelon or
pomegranate (cook_items has no cutting aspect).

Each entry needs the food word plus a word for the ask (an exclusion, a fix, a comparison, a
time), so the general smoothie, tea, dessert and grilling answers keep their plain asks.
"""

_NO_BANANA = ["without banana*", "no banana*", "not banana*", "instead of banana*", "replace banana*",
              "replace the banana*", "substitute for banana*", "banana substitute*", "swap the banana*",
              "other than banana*", "do not like banana*", "hate banana*", "allergic to banana*", "banana free",
              "not a fan of banana*", "without the banana*", "skip the banana*", "can not stand banana*",
              "cannot stand banana*", "except banana*", "besides banana*"]
_STIR_FRY = ["stir fry", "stir fries", "stir fried", "stir frying", "stirfry"]
_CUT = ["cut", "cutting", "slice", "slicing", "dice", "dicing", "peel", "peeling", "cube", "cubing", "open",
        "opening", "prep", "prepare", "carve", "carving"]
_NOT_CUT = ["tree*", "plant*", "grow*", "garden*", "prune", "pruning", "dog*", "cat*", "calorie*", "cut back",
            "cut down", "cut out", "cut sugar", "juice", "smoothie*"]

ENTRIES = [
    {"id": "food.smoothie.no_banana",
     "any": ["smoothie", "smoothies"],
     "also": [_NO_BANANA],
     "answers": ["Yes, easily. Frozen mango or peaches give the same thick, sweet body, and half an avocado, a few "
                 "spoonfuls of Greek yogurt or a quarter cup of rolled oats bring the creaminess banana usually "
                 "adds. Use frozen fruit and a little less liquid, and a pitted date or a spoonful of honey makes "
                 "up the sweetness."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.smoothie.make_ahead",
     "any": ["smoothie", "smoothies", "smoothie pack*", "smoothie bag*", "smoothie kit*", "freezer pack*"],
     "also": [["ahead", "in advance", "night before", "the night before", "prep", "prepping", "prepped",
               "meal prep", "meal prepping", "freezer", "freeze", "freezing", "packs", "batch", "batches", "store",
               "storing", "keep", "last", "leftover"]],
     "not": ["thick*", "thin", "thinner", "watery", "runny", "creamy", "creamier", "ice cube*", "brain freeze"]
            + _NO_BANANA,
     "answers": ["Yes. Bag up single portions of fruit, greens and add-ins like oats, nut butter or seeds, squeeze "
                 "out the air and freeze them for up to 3 months; in the morning, tip one into the blender with your "
                 "milk or yogurt. A smoothie blended the night before keeps for about a day in a full, sealed jar in "
                 "the fridge, so give it a good shake, since it separates."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.juicing.combos",
     "any": ["juicer", "juicers", "juicing", "juice recipe*", "juice combo*", "juice combination*"],
     "also": [["combo", "combos", "combination", "combinations", "recipe", "recipes", "mix", "mixes",
               "what to juice", "what should i juice", "what can i juice", "beginner", "beginners", "first",
               "start", "starting", "ideas", "idea", "fruit", "fruits", "veggie", "veggies", "vegetable",
               "vegetables", "tasty", "good"]],
     "not": ["cleanse*", "detox*", "fasting", "which juicer", "buy", "buying", "expensive", "worth it", "clean*",
             "brand*"],
     "answers": ["Start with a mild, sweet base and add one green: apple, carrot and ginger; orange, carrot and a "
                 "little turmeric; or apple, cucumber, celery, spinach and lemon. Watermelon with mint and pineapple "
                 "with cucumber are easy wins too. Apples and cucumbers give lots of juice, and a squeeze of lemon "
                 "tames the grassy taste of greens."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.tea.fresh_herbs",
     "any": ["mint", "mint leaves", "fresh mint", "peppermint", "spearmint", "lemon balm", "lemongrass",
             "lemon verbena", "fresh herbs", "fresh herb", "garden herbs"],
     "also": [["tea", "teas", "infusion", "tisane", "steep", "steeping", "brew", "brewing"],
              ["fresh", "garden", "grow", "grew", "growing", "plant", "plants", "leaves", "picked", "homegrown",
               "home grown", "backyard", "balcony"]],
     "not": ["gum", "toothpaste", "pest*", "dying", "dead", "propagat*", "cat*", "dog*"],
     "answers": ["Yes, fresh mint makes a lovely tea. Rinse a small handful of leaves, about 10 to 15, bruise them "
                 "gently to release the oils, pour just-boiled water over them and steep, covered, for 5 to 10 "
                 "minutes. Add honey or a slice of lemon if you like; lemon balm, lemon verbena and lemongrass from "
                 "the garden work the same way."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.cookies.snickerdoodle",
     "any": ["snickerdoodle", "snickerdoodles"],
     "not": ["recipe*", "how do i make", "how to make", "how do you make", "how can i make"],
     "answers": ["A snickerdoodle is a soft sugar cookie rolled in cinnamon sugar before baking, and its dough uses "
                 "cream of tartar with the baking soda, which gives it a slight tang and a chewy, crackly top. A "
                 "plain sugar cookie skips the cinnamon coating and the cream of tartar, so it tastes of butter and "
                 "vanilla and is often rolled out and cut into shapes for decorating."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.desserts.cobbler_crisp",
     "any": ["cobbler", "cobblers", "crumble", "crumbles", "apple crisp", "fruit crisp", "peach crisp",
             "berry crisp"],
     "also": [["difference", "different", "vs", "versus", "same thing", "same as", "compare", "compared"]],
     "not": ["shoe*", "boot*", "leather", "repair*", "cheese", "feta"],
     "answers": ["Both are baked fruit desserts; the topping is the difference. A cobbler has spoonfuls of biscuit "
                 "dough or batter dropped over the fruit, so it bakes up soft and cakey, while a crisp is covered "
                 "with a crumbly mix of flour, butter, sugar and oats that turns crunchy. A crumble is the British "
                 "version of a crisp, usually made without oats."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.stir_fry.tender_meat",
     "any": _STIR_FRY + ["wok"],
     "also": [["tender", "tough", "chewy", "rubbery", "dry", "juicy", "velvet", "velveting", "soft", "silky"],
              ["chicken", "beef", "pork", "meat", "steak", "shrimp", "lamb"]],
     "answers": ["Slice the meat thinly across the grain, then velvet it: toss each pound with a tablespoon of "
                 "cornstarch, a tablespoon of soy sauce and a splash of oil (plus an egg white, if you like) and let "
                 "it sit for 15 to 30 minutes. Sear it in a very hot pan in a single layer for a couple of minutes, "
                 "take it out while you cook the vegetables, and return it at the end so it doesn't overcook."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.stir_fry.no_wok",
     "any": ["wok", "woks"],
     "also": [["need", "without", "do not have", "do not own", "no wok", "regular pan", "skillet", "frying pan",
               "cast iron", "instead", "substitute", "alternative", "nonstick", "non stick", "regular",
               "normal pan", "flat pan"]],
     "not": ["season*", "clean*", "rust*", "wash*", "buy", "buying", "which wok", "best wok", "carbon steel wok",
             "electric wok", "induction"],
     "answers": ["You don't need one. A large 12 inch (30 cm) cast-iron or stainless skillet does the job: heat it "
                 "until it's smoking hot, use a high-smoke-point oil like peanut or canola, and cook in small "
                 "batches, since a flat pan holds less food at high heat than a wok and crowding makes everything "
                 "steam. Skip nonstick, which isn't meant for that much heat."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.burgers.grill_time",
     "any": ["burger", "burgers", "hamburger", "hamburgers", "patty", "patties", "cheeseburger", "cheeseburgers"],
     "also": [["how long", "how many minutes", "minutes", "minute", "time", "timing", "medium", "medium rare",
               "medium well", "well done", "rare"]],
     "not": ["veggie burger*", "bean burger*", "black bean*", "turkey burger*", "salmon burger*", "chicken burger*",
             "frozen", "oven", "air fryer", "stove", "pan", "skillet", "rest", "thaw*", "defrost*", "fridge",
             "leftover*", "keep", "last", "dog*", "cat*", "first time", "this time", "every time"],
     "answers": ["For 3/4 inch (2 cm) patties over medium-high heat, grill about 3 to 4 minutes per side for "
                 "medium-rare, 4 to 5 for medium and 5 to 6 for well done, flipping once with the lid down. An "
                 "instant-read thermometer is the surest check: 130 to 135 F (55 to 57 C) is medium-rare, 140 to "
                 "145 F (60 to 63 C) medium, and 160 F (71 C) is the safe mark for ground beef."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.grill.flare_ups",
     "any": ["flare up", "flare ups", "flares up", "flaring up", "flaring", "flareup", "flareups", "flames",
             "flame up", "flames up", "catching fire", "catches fire", "caught fire", "grease fire*"],
     "also": [["grill", "grills", "grilling", "bbq", "barbecue", "barbecuing", "charcoal", "burgers", "steak",
               "chicken"]],
     "not": ["kitchen fire", "oven", "stove", "pan", "fryer", "candle*", "fireplace", "campfire", "fire pit"],
     "answers": ["Flare-ups come from fat dripping onto the heat. Trim excess fat, let marinades drip off before "
                 "the food goes on, and keep one side of the grill cooler so you can move food away from the flames "
                 "until they die down, rather than spraying water on them. Closing the lid starves the fire of air, "
                 "and cleaning the grease tray and grates regularly prevents most of them."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.croissants.homemade",
     "any": ["croissant", "croissants"],
     "also": [["make", "making", "bake", "baking", "homemade", "home made", "from scratch", "at home", "recipe"]],
     "not": ["buy", "where", "calorie*", "healthy", "frozen", "store bought", "reheat*", "dog*", "cat*",
             "sandwich*"],
     "answers": ["Croissants take patience more than skill: make a yeasted dough with a little sugar and butter, "
                 "chill it, then wrap it around a flat slab of cold butter and roll and fold it three times, "
                 "chilling 30 minutes between turns, to build the layers. Roll it out, cut long triangles, roll "
                 "them up, let them rise until puffy (2 to 3 hours) and bake at 400 F (200 C) for 15 to 20 "
                 "minutes. Spreading it over two days makes it easier."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.korean.tteokbokki",
     "any": ["tteok", "tteokbokki", "topokki", "ddukbokki", "dukbokki", "korean rice cake*", "garaetteok"],
     "answers": ["Korean rice cakes (tteok) are chewy cylinders or ovals of pounded rice; soak hard or frozen ones "
                 "in warm water for 10 to 20 minutes first. For classic tteokbokki, simmer them in about 2 cups of "
                 "water or anchovy stock with 2 tablespoons of gochujang, a spoonful each of sugar and soy sauce "
                 "and a little gochugaru for 8 to 10 minutes, stirring, until they're soft and the sauce turns "
                 "thick and glossy."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.cut.mango",
     "any": ["mango", "mangos", "mangoes"],
     "also": [_CUT],
     "not": _NOT_CUT + ["lassi", "salsa", "sticky rice"],
     "answers": ["Stand the mango on its stem end and slice down on both sides of the flat pit, about 1/4 inch "
                 "(6 mm) from the center, to get two cheeks. Score each cheek in a grid without cutting through the "
                 "skin, push the skin up so the cubes pop out, and slice them off, then trim the fruit left around "
                 "the pit."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.cut.pineapple",
     "any": ["pineapple", "pineapples"],
     "also": [_CUT],
     "not": _NOT_CUT + ["pizza", "upside down"],
     "answers": ["Cut off the leafy crown and the base so it stands flat, then slice the skin away in strips from top "
                 "to bottom, following the curve. Remove the brown eyes with the tip of a knife, quarter the fruit "
                 "lengthwise, cut the tough core off each quarter, and slice the rest into chunks or spears."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.cut.watermelon",
     "any": ["watermelon", "watermelons"],
     "also": [_CUT],
     "not": _NOT_CUT,
     "answers": ["Wash the rind, slice off both ends so it sits flat and cut it in half crosswise. Set each half cut "
                 "side down and slice it into 1 inch (2.5 cm) slabs, then cut those into a grid for sticks; for "
                 "cubes, cut the rind off each slab first and dice the flesh."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.cut.avocado",
     "any": ["avocado", "avocados"],
     "also": [_CUT + ["pit", "pits", "stone"]],
     "not": _NOT_CUT + ["toast", "oil", "brown*", "store", "storing", "keep", "ripe", "ripen*"],
     "answers": ["Run a knife lengthwise around the pit, twist the halves apart, and scoop the pit out with a spoon, "
                 "which is safer than stabbing it with the knife. Then score the flesh into slices or cubes right in "
                 "the skin and scoop them out, or peel the skin away with your fingers if the avocado is ripe."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.cut.pomegranate",
     "any": ["pomegranate", "pomegranates"],
     "also": [_CUT + ["seed", "seeds", "arils", "deseed", "de seed", "get the seeds out"]],
     "not": _NOT_CUT,
     "answers": ["Score a shallow circle around the top and lift off the crown, then cut shallow lines down the skin "
                 "along the white ridges and pull it apart into sections. Hold each section in a bowl of water and "
                 "push the seeds out with your thumbs: the seeds sink and the white pith floats, so skim it off and "
                 "drain them."],
     "ask": "",
     "weight": 0.15},

    # The shared recipe entry skips "instead" and "without", so "from scratch instead of a mix" lands here.
    {"id": "food.hot_chocolate.from_scratch",
     "any": ["hot chocolate", "hot cocoa", "drinking chocolate"],
     "also": [["from scratch", "without a mix", "without the mix", "no mix", "instead of a mix",
               "instead of using a mix", "instead of the mix", "instead of mix", "instead of packets",
               "instead of a packet", "instead of the packets", "without packets", "without a packet",
               "without the packet", "real chocolate", "the real way", "proper", "not from a packet",
               "not from a mix", "powdered mix", "store bought mix"]],
     "not": ["dog*", "cat*", "calorie*", "vegan", "dairy free", "without milk"],
     "answers": ["For one mug, whisk 2 tablespoons each of unsweetened cocoa and sugar with a splash of milk into a "
                 "smooth paste in a small pan, then whisk in a cup (240 ml) of milk and heat it until steaming, "
                 "not boiling. Stir in an ounce (30 g) of chopped dark chocolate until melted, plus a pinch of salt "
                 "and a drop of vanilla; it's richer than any packet."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.french_toast.soggy",
     "any": ["french toast"],
     "also": [["soggy", "mushy", "wet", "custardy", "falls apart", "falling apart", "fall apart", "undercooked",
               "raw in the middle", "eggy", "limp", "too soft"]],
     "answers": ["Use thick slices of day-old bread, such as brioche or challah, or dry fresh slices in a low oven "
                 "for 10 minutes so they soak without collapsing. Dip each slice for about 15 seconds a side in a "
                 "custard of 1 egg per 1/4 cup (60 ml) of milk, then cook it in butter over medium, not high, heat "
                 "for 3 to 4 minutes a side so the center sets before the outside burns."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.waffles.no_iron",
     # Not "waffle iron": senses.py hides "iron" after "waffle" from food entries (it is not the nutrient).
     "any": ["waffle", "waffles", "waffle maker", "waffle makers"],
     "also": [["without a waffle", "without one", "no waffle", "do not have a waffle", "do not own a waffle",
               "instead of a waffle", "substitute for a waffle", "alternative to a waffle", "need a waffle",
               "other than a waffle"]],
     "not": ["buy", "which", "best", "clean*", "stick*", "brand*", "recommend*", "worth"],
     "answers": ["Not true waffles, since the grid is what makes them crisp, but close: press the batter in a hot, "
                 "greased panini press or sandwich maker for 3 to 5 minutes, or bake it in a silicone waffle mold at "
                 "400 F (200 C) for 12 to 15 minutes, flipping halfway. Otherwise, cook the batter as pancakes; "
                 "waffle batter makes rich, slightly crisp ones."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.spanish.tortilla",
     "any": ["spanish tortilla", "spanish tortillas", "tortilla espanola", "tortilla española", "spanish omelet",
             "spanish omelette", "tortilla de patatas", "potato omelet", "potato omelette"],
     "not": ["calorie*"],
     "answers": ["Thinly slice about 1 1/2 pounds (700 g) of waxy potatoes and an onion and cook them gently in a "
                 "generous cup of olive oil over medium-low heat for 15 to 20 minutes, until soft but not brown. "
                 "Drain them (save the oil), fold them into 6 beaten eggs with salt and let it sit 10 minutes, then "
                 "cook it in an oiled nonstick pan over low heat until nearly set, flip it onto a plate and slide it "
                 "back to cook 2 to 3 minutes more."],
     "ask": "",
     "weight": 0.2},
]
