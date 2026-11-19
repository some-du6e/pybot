"""Fourth aspects of everyday cooking topics (task #972, round 4): follow-on questions about dishes and tools
the method entries already cover. Basic knife skills, slow-cooker meals to prep ahead and frozen meat in a slow
cooker, when to add vegetables to pot roast and gravy from its juices, heat control on a charcoal grill,
bamboo, glass and stone cutting boards and boards that slide, lentils and rice in one pot, gluten-free gravy
and appetizers, when to add herbs to soup, the oil temperature for frying, a blender instead of a mixer,
cleaning a pastry brush, poaching an egg in the microwave, old family recipe measurements, beef tenderloin
and where cooking shows stream.

Each entry needs the aspect words and the dish, tool or show, so the general method entries keep the plain
how-to asks.
"""

from ._shared import NOT_FOOD_FOR, has, is_yesno

SLOW_COOKER = ["slow cooker", "slow cookers", "crock pot", "crock pots", "crockpot", "crockpots"]
POT_ROAST = ["pot roast", "pot roasts", "chuck roast", "chuck roasts", "beef roast", "braised beef"]
GLUTEN_FREE = ["gluten free", "gluten", "celiac", "coeliac", "wheat free", "gf"]
def _says(turn, phrases):
    """True when any of the phrases appears in the message as whole words."""
    text = " %s " % turn.text
    return any(" %s " % p in text for p in phrases)


BLAND_SOUP = ("Bland soup almost always needs more salt first, so add it a pinch at a time and taste after each. "
              "Then brighten it with a squeeze of lemon or a splash of vinegar, and deepen it with a spoonful of "
              "bouillon paste or miso, a dash of soy or fish sauce, or a Parmesan rind simmered in for 15 minutes. "
              "Black pepper and fresh parsley or dill stirred in at the end finish it.")
BOARDS = ["cutting board", "cutting boards", "chopping board", "chopping boards", "carving board",
          "carving boards", "chopping block", "chopping blocks", "butcher block", "butcher blocks"]


def _boards(turn, ctx):
    soft = has(turn, ("bamboo",))
    hard = has(turn, ("glass", "marble", "granite", "slate", "stone", "acrylic"))
    if soft and hard:
        return ("Bamboo is the better of the two: it's cheap, light and sustainable, though a little harder on knives "
                "than maple or walnut. Skip glass, marble and granite for cutting: they're harder than steel, so they "
                "dull a knife edge in a few strokes and let the blade skid. Keep those for serving, and chop on "
                "wood, bamboo, rubber or plastic.")
    if hard:
        return ("They're best kept for serving cheese or rolling pastry. Glass, marble, granite and slate are harder "
                "than steel, so cutting on them dulls or chips a knife edge in a few strokes, and the blade skids on "
                "the slick surface, which makes slips more likely. Chop on wood, bamboo, rubber or plastic instead.")
    return ("Bamboo boards are a good budget pick: hard, light, sustainable and slow to soak up water. Their hardness "
            "and the glue between the strips dull knives a bit faster than maple or walnut, though. Wash bamboo by "
            "hand, dry it upright and rub it with food-grade mineral oil now and then, and keep it out of the "
            "dishwasher so it doesn't split.")


_OIL_TEMPS = [
    (("chicken", "wings", "drumsticks", "thighs", "tenders"),
     "Heat the oil to 350 F (175 C) and keep it between 325 and 350 F (165 to 175 C) as you fry: bone-in pieces take "
     "12 to 15 minutes and boneless tenders 5 to 7, until 165 F (74 C) inside. Fry a few pieces at a time, since "
     "cold chicken drops the temperature, and let the oil come back up between batches."),
    (("fish", "fish and chips", "cod", "haddock", "shrimp", "prawns", "calamari", "tempura"),
     "Heat the oil to 350 to 375 F (175 to 190 C): battered fish fillets take 4 to 6 minutes and shrimp 2 to 3, "
     "until golden. Fry in small batches so the oil stays hot, which keeps the batter light instead of greasy."),
    (("fries", "french fries", "chips", "potatoes", "potato"),
     "Fry them twice: first at 325 F (160 C) for 5 to 6 minutes, until soft but still pale, then drain and fry again "
     "at 375 F (190 C) for 2 to 3 minutes until golden and crisp. The first fry cooks the inside and the second "
     "makes the crust."),
    (("doughnut", "doughnuts", "donut", "donuts", "churros", "beignets", "fritters"),
     "Fry doughnuts at 350 to 360 F (175 to 180 C), about 1 to 2 minutes per side until deep golden. Any cooler and "
     "they soak up oil; any hotter and they brown before the middle cooks."),
]


def _oil_temp(turn, ctx):
    for words, ans in _OIL_TEMPS:
        if _says(turn, words):
            return ans
    return ("Most deep-frying happens at 350 to 375 F (175 to 190 C): the lower end for thick or raw-centered foods "
            "like chicken, the higher end for quick things like fries' second fry or shrimp. Use a clip-on "
            "thermometer, or dip the end of a wooden spoon in: steady bubbles around it mean the oil is ready.")


def _blender(turn, ctx):
    lead = "Yes, for thin, pourable batters" if is_yesno(turn) else "A blender handles thin, pourable batters"
    return lead + (": oil-based cakes, muffins, banana bread, pancakes and crepes all blend well if you add the flour "
                   "last and pulse just until it disappears, so the cake stays tender. A blender can't cream butter "
                   "and sugar or whip eggs into a foam, though, so for butter cakes and sponges use a food processor, "
                   "or soft butter and a wooden spoon.")


def _microwave_poach(turn, ctx):
    lead = "Yes. " if is_yesno(turn) else ""
    return lead + ("Pour about 1/2 cup (120 ml) of water and a splash of vinegar into a microwave-safe mug, crack in "
                   "the egg, prick the yolk once with a toothpick so it doesn't burst, and cover with a saucer. "
                   "Microwave on high for 45 to 60 seconds, until the white is just set; ovens vary, so check at 30 "
                   "seconds and go on 10 seconds at a time, then lift it out with a slotted spoon.")


# (show words, where it streams), first match answers.
_SHOWS = [
    (("great british bake off", "great british baking show", "bake off", "baking show"),
     "The Great British Bake Off airs on Channel 4 in the UK, with past series on the free Channel 4 app. In the US "
     "and many other countries it streams on Netflix as The Great British Baking Show: new episodes arrive weekly "
     "each fall, a few days after the UK broadcast, alongside older collections and the holiday specials."),
    (("masterchef junior", "masterchef", "master chef"),
     "In the US, MasterChef and MasterChef Junior air on Fox, and episodes stream the next day on Hulu and the Fox "
     "app. In the UK, MasterChef is on BBC One with episodes on BBC iPlayer, and MasterChef Australia streams on "
     "10Play there."),
    (("hell's kitchen", "hells kitchen", "kitchen nightmares"),
     "Gordon Ramsay's Hell's Kitchen and Kitchen Nightmares air on Fox in the US, and recent seasons stream on Hulu "
     "the day after they air; older seasons also turn up on free services like Tubi and Pluto TV."),
    (("top chef",),
     "Top Chef airs on Bravo in the US, and every season streams on Peacock, usually the day after broadcast."),
    (("chopped", "beat bobby flay", "diners drive ins and dives", "kids baking championship", "good eats",
      "guy's grocery games", "guys grocery games"),
     "That's a Food Network show: it airs on Food Network, and most seasons stream on Max and the Food Network app, "
     "or on live TV services like Sling and YouTube TV that carry the channel."),
    (("nailed it", "salt fat acid heat", "chef's table", "chefs table", "ugly delicious", "somebody feed phil",
      "street food"),
     "That one is a Netflix original, so it streams on Netflix in nearly every country, with every season "
     "available at once."),
]


def _where_show(turn, ctx):
    for words, ans in _SHOWS:
        if _says(turn, words):
            return ans
    return ""


ENTRIES = [
    {"id": "cooking.fourth.knife_skills",
     "any": ["knife skill*", "knife technique*", "knife cuts", "basic cuts", "cutting technique*",
             "chopping technique*", "cutting skill*", "chopping skill*"],
     "not": NOT_FOOD_FOR + ["class", "classes", "course", "courses", "sharpen", "sharpening", "store", "storage",
                           "carve", "carving", "whittl*", "self defense", "throw*"],
     "weight": 0.2,
     "answers": ["Start with the grip: pinch the blade just in front of the handle between your thumb and the side of "
                 "your index finger, and curl the fingertips of your other hand into a claw so your knuckles guide "
                 "the blade. Then practice the basic cuts on cheap vegetables: a rough chop, an even dice (an onion "
                 "is the classic drill), mincing garlic and herbs, and thin slices with a rocking motion. A sharp "
                 "knife is safer than a dull one, since it doesn't slip."],
     "ask": "What do you cook most often?"},

    {"id": "cooking.fourth.slow_cooker_ahead",
     "any": ["prep ahead", "prepped ahead", "prep it ahead", "prep the night before", "the night before",
             "make ahead", "ahead of time", "freezer meal*", "freezer pack*", "dump meal*", "dump bag*",
             "dump and go", "before work", "before i leave", "set it and forget it", "meal prep*", "batch cook*"],
     "also": [SLOW_COOKER,
              ["dinner", "dinners", "meal", "meals", "recipe", "recipes", "dish", "dishes", "idea", "ideas",
               "what can i", "what should i", "what to make", "things to make", "suggest*"]],
     "not": NOT_FOOD_FOR + ["chicken breast", "chicken breasts", "how long", "dessert*", "cake*"],
     "weight": 0.1,
     "answers": ["Chili, beef stew, pulled pork, carnitas, chicken tikka masala, white chicken chili, pot roast and "
                 "lentil curry all suit the slow cooker and taste even better the next day. Chop and measure "
                 "everything the night before and keep it covered in the fridge, then load it in the morning and "
                 "cook on low for 7 to 8 hours. For freezer meals, bag the raw meat, vegetables and sauce together, "
                 "freeze for up to 3 months and thaw in the fridge overnight before cooking."],
     "ask": "Who are you cooking for?"},

    {"id": "cooking.fourth.slow_cooker_frozen",
     "any": ["frozen", "from frozen", "still frozen", "without thawing", "not thawed", "unthawed", "thaw*",
             "defrost*"],
     "also": [SLOW_COOKER],
     "not": NOT_FOOD_FOR + ["instant pot", "pressure cooker", "freeze the leftovers", "freeze leftovers",
                           "freeze it after", "dump bag*", "freezer meal*"],
     "weight": 0.15,
     "answers": ["Thaw meat in the fridge before it goes in the slow cooker: frozen meat warms so slowly there that it "
                 "spends hours between 40 and 140 F (4 and 60 C), where bacteria multiply. A roast takes a day or "
                 "two to thaw in the fridge, so if you're short on time, a pressure cooker like an Instant Pot can "
                 "cook it straight from frozen with about half again the cooking time. Frozen vegetables are fine: "
                 "stir them in for the last 30 to 60 minutes."],
     "ask": ""},

    {"id": "cooking.fourth.pot_roast_veg",
     "any": ["vegetable", "vegetables", "veggie", "veggies", "veg", "potato", "potatoes", "carrot", "carrots",
             "onion", "onions", "parsnip", "parsnips", "celery"],
     "also": [POT_ROAST,
              ["when", "what time", "what point", "add", "adding", "put in", "go in", "at the start",
               "at the beginning", "mushy", "soggy", "which", "what", "best", "how long"]],
     "not": NOT_FOOD_FOR + ["side dish", "side dishes", "sides", "serve with", "serve it with", "alongside",
                           "leftover*", "gravy"],
     "weight": 0.1,
     "answers": ["Potatoes, carrots and onions are the classics, with celery, parsnips or mushrooms if you like. In the "
                 "oven at 300 F (150 C), braise the browned roast for about 2 hours, then add the vegetables in big "
                 "chunks for the last 1 to 1 1/2 hours so they turn tender without going mushy. In a slow cooker "
                 "they can go in at the start, under the meat, since they cook slowly there; add peas or green "
                 "beans in the last 30 minutes."],
     "ask": ""},

    {"id": "cooking.fourth.pot_roast_gravy",
     "any": ["gravy", "gravies", "thicken", "thickens", "thickened", "thickening", "thicker", "too thin",
             "watery", "runny", "drippings", "pan juices", "cooking liquid", "braising liquid", "cooking juices",
             "the juices"],
     "also": [POT_ROAST],
     "not": NOT_FOOD_FOR + ["gluten*", "celiac", "coeliac"],
     "weight": 0.1,
     "answers": ["Lift out the meat and vegetables, skim the fat off the juices and bring them to a simmer in a "
                 "saucepan. Whisk 1 tablespoon of cornstarch into 2 tablespoons of cold water for each cup (240 ml) "
                 "of liquid, stir it in and simmer for a minute or two until glossy and thick; for a richer gravy, "
                 "cook 2 tablespoons each of butter and flour together first, then whisk in the juices. Taste "
                 "before salting, since braising juices are already seasoned."],
     "ask": ""},

    {"id": "cooking.fourth.charcoal_heat",
     "any": ["temperature", "temperatures", "temp", "temps", "heat", "hotter", "cooler", "too hot", "vent", "vents",
             "damper", "dampers", "control*", "regulat*", "adjust*", "keep it hot", "stay hot", "cool it down",
             "cool down", "cool it", "too cold", "not hot enough", "hot enough", "burning out", "dies out", "steady",
             "consistent", "constant", "maintain", "hold the temperature"],
     "also": [["charcoal", "kettle grill", "kettle grills", "briquette", "briquettes", "coals", "lump charcoal"]],
     "not": NOT_FOOD_FOR + ["light", "lighting", "lighter", "start the", "starting", "chimney starter", "gas",
                           "propane", "pellet", "which grill", "what grill", "buy", "dispos*", "ash", "ashes",
                           "activated charcoal", "drawing", "sketch*", "teeth", "face mask"],
     "weight": 0.15,
     "answers": ["The vents are your thermostat: more air makes a hotter fire, so open the bottom vent to raise the "
                 "heat and close it partway to cool things down, keeping the lid vent at least half open so smoke "
                 "can escape. Pile the coals on one side for a two-zone fire, with a hot side for searing and a "
                 "cooler side to finish thicker food with the lid on, and add a handful of fresh briquettes every "
                 "45 to 60 minutes on long cooks."],
     "ask": "What are you planning to grill?"},

    {"id": "cooking.fourth.board_materials",
     "any": ["bamboo", "glass", "marble", "granite", "slate", "acrylic", "stone"],
     "also": [BOARDS],
     "not": NOT_FOOD_FOR + ["clean*", "wash*", "sanitiz*", "disinfect*", "smell*", "stain*", "mold*", "mould*",
                           "countertop*", "counter top*", "floor*", "cabinet*"],
     "weight": 0.1,
     "answers": [_boards],
     "ask": ""},

    {"id": "cooking.fourth.board_sliding",
     "any": ["slide", "slides", "sliding", "slip", "slips", "slipping", "slippery", "moves around", "moving around",
             "move around", "wobble*", "wobbly", "skid*", "stay put", "stay in place", "stays put"],
     "also": [BOARDS],
     "not": NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": ["Lay a damp paper towel or a thin, damp dish cloth flat under the board and it will stay put, or use a "
                 "piece of rubber shelf liner, which you can wash and reuse. If it rocks rather than slides, it has "
                 "warped: turn it to the flatter side, or replace it with a thicker board or one with rubber feet."],
     "ask": ""},

    {"id": "cooking.fourth.bland_soup",
     "any": ["bland", "tasteless", "flavorless", "flavourless", "no flavor", "no flavour", "no taste",
             "lacks flavor", "lacking flavor", "tastes like nothing", "tastes flat", "tastes watery", "boring",
             "needs something", "missing something"],
     "also": [["soup", "soups", "broth", "chowder", "bisque", "stew", "stews", "chili"]],
     "not": NOT_FOOD_FOR + ["too salty", "salty"],
     "weight": 0.15,
     "answers": [BLAND_SOUP],
     "ask": ""},

    {"id": "cooking.fourth.lentils_rice",
     "any": ["mujadara", "mujaddara", "mejadra", "khichdi", "kitchari", "khichri", "lentils and rice",
             "rice and lentils", "lentil and rice", "rice and lentil", "lentils with rice", "rice with lentils",
             "lentils together with rice", "rice together with lentils"],
     "also": [["cook", "cooking", "cooked", "make", "making", "together", "same pot", "one pot", "how", "recipe",
               "can i", "ratio", "time", "long", "water"]],
     "not": NOT_FOOD_FOR + ["protein", "complete protein", "amino*", "nutrition*", "calories", "healthy",
                           "diabetes", "diabetic"],
     "weight": 0.15,
     "answers": ["They cook happily in one pot if the lentils get a head start. For mujadara, simmer 1 cup (200 g) of "
                 "brown or green lentils in water for about 15 minutes, then add 1 cup of rinsed long-grain rice, a "
                 "teaspoon of cumin, salt and enough water to cover everything by about an inch (2.5 cm), and cook "
                 "covered on low for 15 to 20 minutes more; top it with deeply browned onions. Red lentils or split "
                 "mung dal cook in the same time as rice, so for Indian khichdi they simmer together from the start "
                 "with turmeric and cumin."],
     "ask": ""},

    {"id": "cooking.fourth.gf_gravy",
     "any": ["gravy", "gravies", "gluten free gravy", "roux", "thicken", "thickens", "thickened", "thickening",
             "thickener"],
     "also": [GLUTEN_FREE],
     "not": NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": ["Thicken it with cornstarch instead of flour: whisk 1 tablespoon of cornstarch into 2 tablespoons of "
                 "cold water for each cup (240 ml) of drippings or stock, stir it into the simmering liquid and cook "
                 "for a minute or two until glossy. Arrowroot and potato starch work the same way, and sweet rice "
                 "flour makes a good gluten-free roux. Check that the stock or bouillon is labeled gluten-free, "
                 "since many contain wheat."],
     "ask": ""},

    {"id": "cooking.fourth.gf_appetizers",
     "any": ["appetizer", "appetizers", "starters", "finger food", "finger foods", "hors d oeuvre", "hors d oeuvres",
             "canape", "canapes", "nibbles", "party food", "party foods", "party snack*", "small bites", "dips"],
     "also": [GLUTEN_FREE,
              ["idea", "ideas", "what", "some", "option", "options", "recipe", "recipes", "suggest*", "make",
               "serve", "bring", "good", "easy"]],
     "not": NOT_FOOD_FOR + ["sourdough", "yeast", "dessert*", "cake*", "cookie*", "brownie*"],
     "weight": 0.15,
     "answers": ["Lots of party food is naturally gluten-free: deviled eggs, caprese skewers, shrimp cocktail, "
                 "bacon-wrapped dates, prosciutto-wrapped melon, stuffed mini peppers, a cheese board with rice "
                 "crackers, and guacamole, hummus or salsa with corn chips and cut vegetables. Check labels on chips, "
                 "sausages and dips, and give the gluten-free food its own plates and serving spoons so crumbs don't "
                 "get in."],
     "ask": ""},

    {"id": "cooking.fourth.herb_timing",
     "any": ["when", "what point", "how early", "how late", "at the end", "at the start", "at the beginning",
             "beginning", "early", "before serving", "last minute", "last few minutes", "too early", "too soon",
             "right away"],
     "also": [["herb", "herbs", "parsley", "thyme", "basil", "dill", "cilantro", "coriander leaves", "rosemary",
               "bay leaf", "bay leaves", "oregano", "sage", "chives", "spices", "dried herbs", "fresh herbs"],
              ["soup", "soups", "stew", "stews", "broth", "stock", "chili", "sauce", "sauces", "curry", "curries",
               "braise", "pot", "simmer*"]],
     "not": NOT_FOOD_FOR + ["garden*", "grow*", "plant*", "harvest*", "pick*", "dry my", "drying"],
     "weight": 0.15,
     "answers": ["Add dried herbs, ground spices and hardy fresh herbs like bay leaves, thyme and rosemary early, "
                 "with the onions or the broth, so they have time to release their flavor; fish out the bay leaves "
                 "and woody stems before serving. Stir in tender herbs like parsley, basil, dill and cilantro in the "
                 "last few minutes, or scatter them on top, since long simmering dulls them."],
     "ask": ""},

    {"id": "cooking.fourth.fry_oil_temp",
     "any": ["how hot", "temperature", "temp", "degrees", "hot enough", "heat the oil", "oil temperature",
             "oil temp", "oil ready"],
     "also": [["oil", "oils", "fryer", "deep fryer", "frying oil", "grease", "lard"],
              ["fry", "fried", "frying", "deep fry", "deep frying", "deep fried", "fries", "french fries", "doughnut*",
               "donut*", "tempura", "fritter*", "fish and chips", "wings", "churros"]],
     "not": NOT_FOOD_FOR + ["air fry*", "air fried", "airfryer", "smoke point", "oven", "bake", "baking", "roast*",
                           "internal", "inside", "safe to eat", "stir fry", "stir frying"],
     "weight": 0.1,
     "answers": [_oil_temp],
     "ask": ""},

    {"id": "cooking.fourth.blender_batter",
     "any": ["blender", "blenders", "immersion blender", "stick blender", "hand blender", "nutribullet",
             "food processor"],
     "also": [["cake", "cakes", "batter", "batters", "cupcake*", "muffin*", "brownie*", "banana bread", "sponge"],
              ["instead", "instead of", "substitute", "replace", "without a mixer", "no mixer", "mixer",
               "can i use", "use", "work"]],
     "not": NOT_FOOD_FOR + ["smoothie*", "soup*", "frosting", "icing", "whipped cream"],
     "weight": 0.15,
     "answers": [_blender],
     "ask": ""},

    {"id": "cooking.fourth.clean_pastry_brush",
     "any": ["clean", "cleans", "cleaning", "wash", "washing", "dishwasher", "sanitize", "sanitizing", "dry it",
             "dry them", "smells", "sticky", "egg out"],
     "also": [["pastry brush", "pastry brushes", "basting brush", "basting brushes", "silicone brush",
               "silicone brushes", "bristle brush", "bristle brushes", "egg wash brush"]],
     "not": NOT_FOOD_FOR,
     "weight": 0.15,
     "answers": ["Rinse it in cold water first, since hot water cooks egg wash into the bristles, then wash it in warm "
                 "soapy water, working the soap into the base of the bristles with your fingers, and rinse well. "
                 "Shake it out and let it dry flat or bristles down so water doesn't pool in the handle. Silicone "
                 "brushes can go on the top rack of the dishwasher; natural bristles last longer washed by hand."],
     "ask": ""},

    {"id": "cooking.fourth.microwave_poach",
     "any": ["microwave", "microwaved", "microwaving", "in the microwave"],
     "also": [["poach", "poached", "poaching"], ["egg", "eggs"]],
     "not": NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": [_microwave_poach],
     "ask": ""},

    {"id": "cooking.fourth.old_measures",
     "any": ["convert*", "conversion*", "cups to grams", "grams to cups", "in grams", "into grams", "metric",
             "old measurement*", "old fashioned measurement*", "teacup", "teacups", "size of an egg",
             "size of a walnut", "knob of butter", "by weight", "weigh*"],
     "also": [["recipe", "recipes", "recipe card*", "cookbook", "cooking", "baking", "flour", "sugar", "butter"],
              ["grandma", "grandma's", "grandmother", "grandmother's", "nana", "nana's", "granny", "granny's",
               "mom's", "mother's", "family", "old", "handwritten", "vintage", "aunt", "aunt's"]],
     "not": NOT_FOOD_FOR + ["currency", "money", "dollars", "euros"],
     "weight": 0.1,
     "answers": ["Weigh it once: measure each ingredient the way the recipe says, set it on a kitchen scale and write "
                 "the grams beside it. As a guide, a cup of all-purpose flour is about 125 g, sugar 200 g, packed "
                 "brown sugar 220 g, butter 225 g and milk 240 ml; an old teacup holds about 3/4 cup (180 ml), "
                 "butter the size of an egg is about 1/4 cup (55 g), and a knob of butter about a tablespoon. Bake "
                 "it once from your notes to check."],
     "ask": ""},

    {"id": "cooking.fourth.beef_tenderloin",
     "any": ["tenderloin", "tenderloins", "beef tenderloin", "tenderloin roast", "whole tenderloin",
             "chateaubriand"],
     "not": NOT_FOOD_FOR + ["pork", "pig", "chicken", "turkey", "venison", "elk", "lamb", "steak", "steaks",
                           "filet mignon", "wellington"],
     "weight": 0.15,
     "answers": ["Trim off the silver skin, tuck the thin tail end under and tie the roast with string every couple of "
                 "inches so it cooks evenly. Season it well, sear it on all sides in a hot oiled pan, then roast at "
                 "425 F (220 C) until a thermometer in the center reads 125 to 130 F (52 to 54 C) for medium-rare, "
                 "about 20 to 30 minutes for a 2 to 3 pound (1 to 1.4 kg) roast. Rest it 10 to 15 minutes before "
                 "slicing it thick."],
     "ask": ""},

    {"id": "cooking.fourth.where_show",
     "any": ["great british bake off", "great british baking show", "bake off", "masterchef junior", "masterchef",
             "master chef", "hell's kitchen", "hells kitchen", "kitchen nightmares", "top chef", "chopped",
             "beat bobby flay", "diners drive ins and dives", "kids baking championship", "good eats",
             "guy's grocery games", "guys grocery games", "nailed it", "salt fat acid heat", "chef's table",
             "chefs table", "ugly delicious", "somebody feed phil"],
     "also": [["watch", "watching", "stream", "streams", "streaming", "streamed", "netflix", "hulu", "peacock",
               "channel", "app", "apps", "service", "air", "airs", "aired", "on tv"],
              ["where", "what channel", "which channel", "what app", "which app", "what service", "which service",
               "what platform", "which platform", "is it on", "available", "on netflix", "on hulu", "on peacock",
               "on max", "on prime", "on amazon", "on tv"]],
     "not": NOT_FOOD_FOR + ["chopped onion*", "chopped garlic", "chopped nuts", "chopped vegetables", "audition*",
                           "apply", "contestant*", "tickets", "audience"],
     "weight": 0.2,
     "answers": [_where_show],
     "ask": ""},
]
