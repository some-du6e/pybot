"""Kitchen tools you don't have: what to use instead of a rolling pin, whisk, sifter, piping bag, pastry
brush, cookie cutter, cooling rack, double boiler, steamer, meat mallet, mortar and pestle, food processor,
Dutch oven, roasting rack, zester, garlic press, potato masher, pizza stone, kitchen scale, muffin tin,
colander or rice cooker.

One entry answers them all: `any` holds every tool name and `also` a swap word ("instead", "do not have",
"use as"). When the message names two tools ("can I use a blender instead of a food processor?"), the one
after "instead of", "no" or "without" is the missing one. Pans and parchment are in basics.py
(cooking.basics.pan_swap, parchment_swap), a mixer for cake batter in baking.py.
"""

import re

from ._shared import NOT_FOOD_FOR

# (key, names, answer). The first name is the tool's usual name.
TOOLS = [
    ("rolling_pin", ("rolling pin", "rolling pins", "roll out dough", "roll out the dough", "roll out pie dough",
                     "roll out the pie dough", "roll out pastry", "roll out cookie dough", "roll out pizza dough",
                     "roll the dough"),
     "A clean wine bottle or a tall, smooth drinking glass works well: flour it lightly and roll from the center "
     "out. For pastry, a full water bottle chilled in the fridge keeps the butter cold, and a straight-sided jar "
     "does the job too."),
    ("whisk", ("a whisk", "my whisk", "the whisk", "no whisk", "balloon whisk", "wire whisk"),
     "Two forks held together work for eggs, batters and dressings: tilt the bowl and beat fast in small circles. "
     "For cream or a vinaigrette, shake it hard in a tightly sealed jar for a few minutes, or use a hand mixer or "
     "a blender on low."),
    ("sifter", ("sifter", "flour sifter", "a sifter"),
     "Push the flour through a fine-mesh strainer with a spoon, or just whisk the dry ingredients together in a "
     "bowl for 20 to 30 seconds. That breaks up lumps and aerates them about as well as sifting for most cakes, "
     "cookies and muffins."),
    ("piping_bag", ("piping bag", "piping bags", "pastry bag", "pastry bags", "icing bag", "icing bags",
                    "piping tip", "piping tips", "piping nozzle"),
     "A sturdy zip-top freezer bag works: fill it, push the frosting into one corner, twist the top and snip off a "
     "tiny piece of the corner, cutting more if you need a wider line. Drop a piping tip into the corner first for "
     "stars and swirls, and use a spoon or squeeze bottle for drizzles."),
    ("pastry_brush", ("pastry brush", "basting brush", "pastry brushes"),
     "Fold a paper towel into a small pad and dab with it, or spread the egg wash or butter with the back of a "
     "spoon or your clean fingertips. A new, unused small paintbrush works too, and for basting meat a few sprigs "
     "of rosemary tied together make a brush that adds flavor."),
    ("cookie_cutter", ("cookie cutter", "cookie cutters", "biscuit cutter", "biscuit cutters"),
     "Use the rim of a drinking glass or a jar lid dipped in flour, pressing straight down without twisting so the "
     "edges rise evenly. For other shapes, cut around a paper template with a small sharp knife, or pat the dough "
     "into a rectangle and slice it into squares, which leaves no scraps."),
    ("cooling_rack", ("cooling rack", "cooling racks", "wire rack", "wire racks"),
     "Rest the pan on a few upturned mugs or ramekins, on a cold stovetop grate, or on the oven rack pulled out "
     "onto the counter, so air can flow underneath. Moving cookies off the hot sheet onto parchment or a clean "
     "towel after a few minutes also stops them from overbaking."),
    ("double_boiler", ("double boiler", "bain marie"),
     "Set a heatproof glass or metal bowl over a saucepan with an inch or two of barely simmering water, making "
     "sure the bottom of the bowl doesn't touch the water, and stir as it melts. The microwave works too: heat in "
     "20-second bursts at half power, stirring between each."),
    ("steamer", ("steamer basket", "steamer", "vegetable steamer", "bamboo steamer"),
     "Set a metal colander or sieve over a pot of simmering water and cover it with a lid. Or put three balls of "
     "foil in a wide pan, add an inch of water, rest a heatproof plate on them and cover. Vegetables also steam in "
     "the microwave in a covered bowl with a splash of water, in 2 to 4 minutes."),
    ("meat_mallet", ("meat mallet", "meat tenderizer", "meat pounder", "mallet"),
     "Put the meat between two sheets of plastic wrap or in a zip-top bag and pound it with the bottom of a heavy "
     "skillet, a rolling pin or a sturdy wine bottle, working from the center out until it's an even thickness. "
     "Firm, flat strokes work better than hard smashing, which tears the meat."),
    ("mortar_pestle", ("mortar and pestle", "pestle", "spice grinder"),
     "Crush whole spices in a zip-top bag with a rolling pin or the bottom of a heavy pan, or pulse them in a "
     "clean coffee grinder. For garlic, ginger or herbs, sprinkle them with a pinch of salt and mash them into a "
     "paste on a cutting board with the flat side of a chef's knife."),
    ("food_processor", ("food processor",),
     "A blender handles sauces, pesto, hummus and purees if you add a little extra liquid and stop to scrape down "
     "the sides. For chopping, a sharp knife does fine, a box grater shreds cheese and vegetables, and two knives "
     "or your fingertips cut butter into flour for pastry."),
    ("dutch_oven", ("dutch oven", "dutch ovens"),
     "Any heavy, oven-safe pot with a tight lid works, like a stockpot with metal handles. For braises and stews, "
     "a deep baking dish covered tightly with two layers of foil does it too. For crusty bread, bake on a "
     "preheated baking sheet and pour a cup of hot water into a pan on the rack below for steam."),
    ("roasting_rack", ("roasting rack", "roast rack"),
     "Set the meat on a bed of thickly sliced onions, carrots and celery: it lifts the roast off the pan and "
     "flavors the drippings for gravy. Balls of crumpled foil or a wire cooling rack set inside a baking sheet "
     "work too."),
    ("zester", ("zester", "microplane"),
     "Use the smallest holes of a box grater, turning the fruit often so you only take the colored skin, or peel "
     "thin strips with a vegetable peeler and chop them very finely. Leave the white pith behind, since it's "
     "bitter."),
    ("garlic_press", ("garlic press",),
     "Smash the clove with the flat of a chef's knife, sprinkle on a pinch of salt and keep chopping and scraping "
     "until it turns into a paste. The fine side of a grater also turns garlic into a smooth puree in seconds."),
    ("potato_masher", ("potato masher", "masher"),
     "A sturdy fork, a whisk or a pastry cutter mashes potatoes well, and a ricer or a sieve gives the smoothest "
     "result. A hand mixer works for fluffy mash, but skip the blender or food processor, which turns potatoes "
     "gluey."),
    ("pizza_stone", ("pizza stone", "baking stone", "pizza steel"),
     "Preheat an upside-down heavy baking sheet or a cast-iron skillet in the oven at its hottest setting for 30 "
     "to 45 minutes, then slide the pizza onto it. The stored heat crisps the bottom almost as well as a stone."),
    ("kitchen_scale", ("kitchen scale", "food scale", "baking scale", "digital scale"),
     "Measure with cups and spoons, spooning flour into the cup and leveling it with a knife instead of scooping. "
     "A cup of all-purpose flour is about 125 g, granulated sugar 200 g, brown sugar 220 g and butter 225 g, and "
     "many packages show the weight, so you can split a known amount."),
    ("muffin_tin", ("muffin tin", "muffin tins", "muffin pan", "muffin pans", "cupcake pan", "cupcake tin",
                    "cupcake tray", "muffin tray"),
     "Stand sturdy foil or silicone cupcake liners close together on a baking sheet, or use greased oven-safe "
     "ramekins or small mugs. They bake a few minutes faster, so start checking early. Muffin batter can also go "
     "into a loaf pan for 50 to 60 minutes."),
    ("colander", ("colander", "strainer"),
     "Hold the pot lid slightly ajar and pour the water off slowly, or lift pasta and vegetables out with tongs, "
     "a slotted spoon or a spider. A clean sieve works for smaller amounts, and a clean tea towel or cheesecloth "
     "strains stock or yogurt."),
    ("rice_cooker", ("rice cooker",),
     "A heavy pot with a tight lid does the job: rinse the rice, add about 1 1/2 cups of water per cup of white "
     "rice, bring it to a boil, then cover, turn the heat to the lowest setting and cook 15 to 18 minutes. Let it "
     "rest covered for 10 minutes before fluffing."),
]

# "Use as", "improvise", "my rolling pin broke": the tool is missing, whatever words say so.
SWAP = ["instead", "instead of", "substitute", "substitutes", "substitution", "replace", "replacement",
        "alternative", "alternatives", "in place of", "do not have", "do not own", "did not have", "without",
        "out of", "no", "lost my", "broke", "broken", "use as", "use as a", "something like", "other than",
        "improvise", "makeshift", "hack", "stand in", "work as", "what else can i use", "what can i use"]

NOT_TOOLS = NOT_FOOD_FOR + ["buy", "buying", "brand", "brands", "clean", "cleaning",
                            "wash", "rust", "rusty", "garment", "clothes", "clothing", "wrinkles", "wrinkled",
                            "fabric", "shirt", "carpet", "upholstery", "facial", "face", "sauna", "gym", "mirror",
                            "sink", "drain", "tea strainer", "pool", "aquarium", "fish tank", "workshop", "hammer",
                            "nail", "nails", "court", "judge", "gavel", "croquet", "tent", "stakes", "camping",
                            # problem asks: "roll out dough without it sticking" is not a missing rolling pin
                            "sticking", "sticks", "stick to", "sticky", "cracking", "cracks", "tearing", "tears",
                            "shrinking", "shrinks", "thin enough", "too thin", "too thick", "evenly"]

_NAMES = [(key, name) for key, names, _ in TOOLS for name in names]
_ANSWER = {key: answer for key, _, answer in TOOLS}
_MISSING = re.compile(r"\b(?:instead of|in place of|substitute for|replacement for|alternative to|no|without|"
                      r"do not have|do not own|did not have|out of|lost|broke) (?:a |an |the |my |any )?(?:\w+ )?(" +
                      "|".join(sorted({re.escape(n) for _, n in _NAMES}, key=len, reverse=True)) + r")\b")


def _tool(turn):
    """The tool the user lacks: the one after a missing-word, else the first one named."""
    text = turn.text
    m = _MISSING.search(text)
    if m:
        for key, name in _NAMES:
            if name == m.group(1):
                return key
    best = None
    for key, name in _NAMES:
        i = (" " + text + " ").find(" " + name + " ")
        if i >= 0 and (best is None or i < best[0]):
            best = (i, key)
    return best[1] if best else TOOLS[0][0]


def _tool_swap(turn, ctx):
    return _ANSWER[_tool(turn)]


ENTRIES = [
    {"id": "cooking.tools.swap",
     "any": [name for _, name in _NAMES],
     "also": [SWAP],
     "not": NOT_TOOLS,
     "weight": 0.1,
     "answers": [_tool_swap]},
]
