"""Kitchen equipment: pan materials compared, which pan to buy, non-stick safety, cast iron and wok
care, induction, grills compared, knives and sharpening, small tools (pastry brush, bench scraper,
Dutch oven, mandoline, Microplane, rolling pin, thermometer, scale), blenders, mixers, slow cookers,
pressure cookers, and starter kits for cooking and baking.

Air fryers live in frying.py.
"""

from ._shared import has, is_yesno

PAN_WORDS = ["pan", "pans", "skillet", "skillets", "pot", "pots", "cookware", "frying pan", "frying pans",
             "saucepan", "saucepans", "wok", "woks", "dutch oven"]
NOT_PLANT = ["plant", "plants", "planter", "flower", "flowers", "soil", "succulent", "succulents", "garden"]

KITCHEN_KIT = ("Start with a good chef's knife, a paring knife and a large cutting board, then a 10 to 12 inch skillet "
               "(stainless steel or cast iron), a small non-stick pan for eggs, a 3 quart saucepan, a big pot for "
               "pasta and soup, and a rimmed sheet pan. Add a few wooden spoons, a spatula, tongs, a whisk, "
               "measuring cups and spoons, a colander, a box grater and an instant-read thermometer, and you can "
               "cook almost anything.")
NOT_KITCHEN_KIT = ["baking", "bake", "renovate", "renovating", "renovation", "remodel", "remodeling", "cabinet",
                   "cabinets", "countertop", "countertops", "appliances", "design", "layout", "paint", "gift",
                   "gifts", "present", "organize", "organizing", "storage", "clean", "cleaning"]

# (key, trigger phrases, one-sentence summary) for the pan-materials comparison, in a fixed order.
MATERIALS = [
    ("stainless", ("stainless steel", "stainless"),
     "Stainless steel is nearly indestructible, takes high heat, metal utensils and the oven, and browns food "
     "beautifully for pan sauces, but food sticks unless you preheat it with a little oil."),
    ("nonstick", ("non stick", "nonstick", "teflon"),
     "Non-stick lets eggs, pancakes and fish slide out with little oil and cleans up easily, but it needs low to "
     "medium heat and soft utensils, and the coating wears out in 3 to 5 years."),
    ("cast", ("cast iron",),
     "Cast iron holds heat brilliantly for searing and frying, goes from stove to oven and lasts for generations, "
     "but it's heavy, heats slowly and has to be kept seasoned and dry."),
    ("carbon", ("carbon steel",),
     "Carbon steel is like a lighter cast iron: it heats fast, handles searing and stir-fries, and turns naturally "
     "non-stick as it seasons, but it rusts if left wet."),
    ("ceramic", ("ceramic",),
     "Ceramic-coated pans are non-stick without PTFE, but the coating usually loses its slickness within a year "
     "or two."),
    ("copper", ("copper",),
     "Copper heats and cools the fastest, which is great for delicate sauces, but it's expensive and needs "
     "polishing."),
    ("aluminum", ("aluminum", "aluminium", "anodized"),
     "Aluminum is light, cheap and heats evenly, but bare aluminum can warp and reacts with acidic food, so "
     "hard-anodized is the better buy."),
]


def _pan_materials(turn, ctx):
    found = [m for m in MATERIALS if any(turn.has(p) for p in m[1])]
    parts = [m[2] for m in found[:3]]
    keys = set(m[0] for m in found)
    if "nonstick" in keys and keys & {"stainless", "cast", "carbon"}:
        parts.append("Many cooks keep both: a non-stick pan for eggs and a stainless or cast iron one for everything "
                     "else.")
    elif len(found) == 1:
        parts.append("A 10 or 12 inch (25 to 30 cm) skillet is the most useful size to start with.")
    return " ".join(parts)


def _pan_choice(turn, ctx):
    if has(turn, ("brand", "brands", "company", "companies", "manufacturer")):
        return ("Reliable names: Lodge for cast iron, which is cheap and nearly indestructible; All-Clad for top-end "
                "stainless steel, with Tramontina and Cuisinart tri-ply as great-value alternatives; and OXO, T-fal or "
                "Tramontina for non-stick. Made In and Misen are solid direct-to-consumer options for stainless and "
                "carbon steel. Whatever the brand, look for a heavy, flat base and a sturdy riveted handle.")
    if has(turn, ("egg", "eggs", "omelet", "omelette", "omelettes", "pancake", "pancakes", "crepe", "crepes")):
        return ("A non-stick pan is the easiest choice for eggs and pancakes: they release with just a little butter. "
                "An 8 inch (20 cm) pan suits omelettes for one or two and a 10 inch (25 cm) pan suits pancakes; keep "
                "it on medium heat and use a silicone or wooden spatula so the coating lasts. A well-seasoned cast "
                "iron or carbon steel pan works too once it's slick.")
    if has(turn, ("steak", "steaks", "sear", "searing", "meat", "chicken", "burgers", "pork")):
        return ("For searing steak, chicken or chops, use a heavy cast iron or stainless steel skillet: both get very "
                "hot, hold their heat when the meat goes in, and build a deep brown crust. A 12 inch (30 cm) skillet "
                "gives two steaks room without crowding. Skip non-stick here, since high heat wears out the coating.")
    return ("A great starter kit is three pieces: a 10 to 12 inch (25 to 30 cm) stainless steel or cast iron skillet "
            "for searing and everyday cooking, an 8 to 10 inch non-stick pan for eggs and pancakes, and a 3 quart "
            "saucepan with a lid, plus a big pot for pasta and soup. Buy a few good pieces rather than a big set; "
            "heavy, flat bases heat more evenly and last for years.")


def _cast_iron(turn, ctx):
    if has(turn, ("wok", "woks")):
        return ("To season a carbon steel wok, scrub off the factory coating with hot soapy water, dry it on the burner, "
                "then heat it until the metal turns blue-gray. Rub in a thin film of high-smoke-point oil with a "
                "paper towel held in tongs and keep heating until it smokes, two or three times. After cooking, rinse "
                "it hot with water and a brush, dry it on the heat and wipe in a drop of oil.")
    if has(turn, ("rust", "rusty", "rusted", "rusting", "restore", "restoring")):
        return ("Rust on cast iron is easy to fix: scrub it off with steel wool and a little soapy water, rinse and dry "
                "the pan completely on the stove, then rub in a thin layer of oil, wipe off the excess and bake it "
                "upside down at 450 to 500 F (230 to 260 C) for an hour. Let it cool in the oven, and repeat once or "
                "twice for a solid, slick finish.")
    if has(turn, ("clean", "cleaning", "wash", "washing", "soap", "dishwasher", "care", "maintain", "maintaining")):
        return ("Clean cast iron while it's still warm: rinse with hot water and scrub with a brush or chain mail "
                "scrubber (a drop of soap is fine on modern seasoning), dry it completely on a burner, then wipe on a "
                "few drops of oil. Never soak it or put it in the dishwasher. For stuck-on food, simmer a little water "
                "in it for a minute or scour it with coarse salt.")
    return ("To season cast iron, wash and dry it completely (a few minutes on the burner helps), rub a very thin layer "
            "of vegetable, canola or flaxseed oil over every surface, then wipe it off as if you'd made a mistake. "
            "Bake it upside down at 450 to 500 F (230 to 260 C) for an hour and let it cool in the oven; two or three "
            "rounds build a slick, non-stick layer, and cooking with fat keeps building it.")


def _induction(turn, ctx):
    if has(turn, ("gas", "electric", "vs", "versus", "better", "worth", "difference")):
        return ("Induction heats faster than gas, responds instantly, wastes less energy and leaves a cool glass top that "
                "wipes clean, but it needs magnetic cookware. Gas gives a visible flame, works with any pan and is "
                "great for charring and wok cooking. If a fridge magnet sticks firmly to the bottom of your pans, "
                "they'll work on induction.")
    return ("Induction only works with magnetic cookware: cast iron, enameled cast iron, carbon steel and most "
            "stainless steel are fine, while plain aluminum, copper, glass and ceramic need an induction disk or a "
            "magnetic base. Quick test: if a fridge magnet sticks firmly to the bottom of the pan, it will work. "
            "Induction heats very fast, so start a notch lower than you would on gas.")


def _dutch_oven(turn, ctx):
    if has(turn, ("clean", "cleaning", "wash", "washing", "stain", "stains", "stained", "burnt", "burned")):
        return ("Let an enameled Dutch oven cool, then soak it in warm soapy water and scrub with a soft sponge. For "
                "stains or burnt-on bits, simmer water with 2 tablespoons of baking soda for a few minutes, then scrub "
                "again; avoid steel wool, which scratches the enamel. A bare cast iron one gets the cast iron "
                "treatment: no soaking, dry it on the heat and wipe on a thin coat of oil.")
    return ("A Dutch oven is a heavy pot with a tight-fitting lid, usually cast iron and often enameled. It holds "
            "steady heat on the stove and in the oven, which makes it perfect for pot roast and other braises, "
            "stews, chili, soups, deep-frying and crusty no-knead bread. A 5 to 6 quart (5 liter) size covers most "
            "family recipes.")


def _knives(turn, ctx):
    if has(turn, ("santoku",)):
        return ("A chef's knife has a curved, usually 8 inch (20 cm) blade that rocks back and forth for mincing herbs and "
                "chopping. A santoku is a shorter (about 7 inch), flatter Japanese knife with a rounded tip, made for "
                "straight up-and-down chopping and very thin slices of vegetables, fish and meat. Both are great "
                "all-rounders: pick the chef's knife if you like to rock the blade, the santoku if you mostly chop "
                "vegetables or have smaller hands.")
    return ("You really only need three: an 8 inch (20 cm) chef's knife for almost all chopping, slicing and dicing, a "
            "small paring knife for peeling and detail work, and a serrated bread knife for bread, tomatoes and cake. "
            "Put most of your budget into the chef's knife and hold it before you buy if you can; the Victorinox "
            "Fibrox is a well-loved budget pick, and German (heavier) or Japanese (lighter, harder steel) knives are "
            "the step up.")


def _rolling_pin(turn, ctx):
    return ("No rolling pin? A clean, dry wine bottle works well (chilled is even better for pastry), as do a tall "
            "straight glass, a smooth water bottle or a thick dowel. Flour it lightly and roll from the center "
            "outward, giving the dough a quarter turn every few passes so it stays round and doesn't stick.")


def _slow_cooker(turn, ctx):
    if has(turn, ("leave", "leaving", "overnight", "unattended", "safe", "work", "all day")):
        lead = "Yes. " if is_yesno(turn) else ""
        return lead + ("Slow cookers are designed to run unattended for 8 to 10 hours while you're at work or asleep: "
                       "set it on low, stand it on a heat-safe counter away from the wall, and make sure the lid "
                       "fits. Thaw meat first rather than starting it frozen, so it heats through quickly, and most "
                       "models switch to warm automatically when they're done.")
    return ("Most slow-cooker recipes take 7 to 8 hours on low or 3 to 4 on high: both reach the same temperature, low "
            "just gets there more slowly. Tough, cheaper cuts like chuck roast, pork shoulder and chicken thighs work "
            "best, while lean chicken breasts dry out after about 4 hours on low. Fill the pot half to two-thirds "
            "full, keep the lid on, and brown meat first for deeper flavor.")


def _pressure_cooker(turn, ctx):
    if has(turn, ("slow", "crock", "crockpot")):
        return ("A slow cooker cooks gently for 4 to 8 hours, so you load it in the morning and come home to dinner; a "
                "pressure cooker like the Instant Pot makes the same pot roast, chili or pulled pork in about an hour, "
                "and rice or beans in minutes. Most Instant Pots also have a slow-cook mode, so if you want one "
                "appliance, get the multicooker; if you like simple set-and-forget cooking, the slow cooker is "
                "cheaper.")
    return ("A pressure cooker like the Instant Pot cooks with trapped steam at about 250 F (120 C), so dishes that "
            "take hours are done in a fraction of the time: pot roast in about an hour, unsoaked dried beans in 25 to "
            "40 minutes, white rice in 4. Always add at least 1 cup (250 ml) of liquid, never fill it past two-thirds, "
            "and let meat release pressure naturally so it stays tender.")


ENTRIES = [
    {"id": "cooking.equip.pan_materials",
     "any": ["stainless steel", "stainless", "non stick", "nonstick", "teflon", "cast iron", "carbon steel",
             "ceramic", "copper", "aluminum", "aluminium", "anodized"],
     # Non-stick, cast iron and carbon steel only ever mean cookware here, so they count as the pan word.
     "also": [PAN_WORDS + ["non stick", "nonstick", "teflon", "cast iron", "carbon steel"]],
     "not": ["foil", "sink", "sinks", "spray", "cooking spray", "fence", "gate", "furniture", "bench", "stove",
             "wood stove", "fireplace", "season", "seasoning", "seasoned", "re season", "rust", "rusty", "rusted",
             "clean", "cleaning", "wash", "washing", "soap", "safe", "safety", "toxic", "harmful", "dangerous",
             "chemicals", "pfas", "pfoa", "cancer", "scratched", "peeling", "flaking", "induction", "tiles",
             "radiator", "bathtub", "pipes", "wire", "steak", "steaks", "how do i cook", "how to cook",
             "how should i cook"] + NOT_PLANT,
     "answers": [_pan_materials]},

    {"id": "cooking.equip.pan_choice",
     "any": ["pan", "pans", "frying pan", "frying pans", "skillet", "skillets", "cookware", "pots and pans",
             "cookware set"],
     "also": [["buy", "buying", "get", "need", "new", "best", "recommend", "recommendation", "recommendations",
               "which", "what kind", "what type", "good", "invest", "starter", "first", "essential", "set", "choose",
               "choosing", "should i"]],
     "not": ["stainless", "non stick", "nonstick", "teflon", "cast iron", "carbon steel", "ceramic", "copper",
             "aluminum", "aluminium", "peter pan", "pan flute", "panning", "pan out", "sheet pan", "cake pan",
             "cake pans", "baking pan", "loaf pan", "muffin pan", "pie pan", "pan pizza", "pan fry", "pan fried",
             "pan sear", "pan seared", "dust pan", "dustpan", "bed pan", "litter", "induction", "season",
             "seasoning", "clean", "cleaning", "burnt", "warped", "stain", "stains", "stuck", "remove", "scrub",
             "stir fry", "stir frying", "stir fried", "stir fries", "wok", "heat the pan", "heat a pan",
             "preheat"],
     "answers": [_pan_choice]},

    {"id": "cooking.equip.nonstick_safety",
     "any": ["non stick", "nonstick", "teflon", "ptfe"],
     "also": [["safe", "safety", "toxic", "harmful", "dangerous", "chemicals", "chemical", "pfas", "pfoa",
               "cancer", "healthy", "unhealthy", "scratched", "scratch", "scratches", "peeling", "flaking",
               "chipped", "replace", "fumes", "poisonous"]],
     "not": ["car", "paint", "teeth", "spray"],
     "weight": 0.05,
     "answers": ["Modern non-stick pans are considered safe for everyday cooking: PFOA, the chemical people worried "
                 "about, was phased out of US production by 2015. The main rule is to keep them below about 500 F "
                 "(260 C), so don't preheat one empty on high or put it under the broiler, since an overheated coating "
                 "can give off fumes. Use wooden or silicone utensils, and replace the pan once the coating is badly "
                 "scratched or flaking."]},

    {"id": "cooking.equip.cast_iron_care",
     "any": ["cast iron", "carbon steel", "wok", "woks"],
     "also": [["season", "seasoning", "seasoned", "re season", "reseason", "rust", "rusty", "rusted", "rusting",
               "clean", "cleaning", "wash", "washing", "soap", "care", "care for", "take care", "maintain",
               "maintaining", "sticky", "sticking", "restore", "restoring", "dishwasher", "new"]],
     "not": ["radiator", "radiators", "bathtub", "tub", "fence", "gate", "furniture", "sink", "stir fry sauce",
             "pipes", "bike", "bicycle"] + NOT_PLANT,
     "answers": [_cast_iron]},

    {"id": "cooking.equip.induction",
     "any": ["induction"],
     "also": [["pan", "pans", "pot", "pots", "cookware", "cast iron", "stainless", "work", "works", "compatible",
               "cooktop", "cooktops", "hob", "stove", "stovetop", "range", "cooking", "cook"]],
     "not": ["electromagnetic induction", "faraday", "physics", "science", "school", "new job", "onboarding",
             "hall of fame", "ceremony", "labor", "labour"],
     "answers": [_induction]},

    {"id": "cooking.equip.grill_types",
     "any": ["gas grill", "gas grills", "charcoal grill", "charcoal grills", "pellet grill", "pellet grills",
             "pellet smoker", "kamado", "big green egg", "electric grill", "charcoal", "propane", "type of grill",
             "types of grill", "types of grills", "kind of grill", "kinds of grills", "which grill", "what grill",
             "new grill", "buy a grill", "grill to use", "grill should i", "grill to buy", "grill to get"],
     "also": [["grill", "grills", "bbq", "barbecue", "barbecues", "barbeque", "cookout", "smoker", "smokers",
               "grilling"]],
     "not": ["grilled cheese", "grilling me", "grill me", "grilled me", "question", "questions", "interview",
             "clean", "cleaning", "light", "lighting", "start the", "lighter fluid", "chimney", "tank", "refill",
             "activated charcoal", "drawing", "sketch"],
     "answers": ["Gas grills are the easiest: they light with a button, heat up in about 10 minutes and let you dial "
                 "the temperature, which suits burgers, hot dogs and a crowd. Charcoal takes 20 to 30 minutes to get "
                 "going and more attention, but it gets hotter and gives a smokier flavor. Pellet grills sit in "
                 "between, holding a set temperature on their own, which makes them ideal for slow-smoked ribs and "
                 "brisket."]},

    {"id": "cooking.equip.pastry_brush",
     "any": ["pastry brush", "pastry brushes", "basting brush", "basting brushes", "silicone brush",
             "silicone brushes"],
     "weight": 0.05,
     "answers": ["A pastry brush is for painting thin, even coats of liquid onto food: egg wash on pie crusts and bread "
                 "for a golden shine, melted butter on phyllo, rolls and croissants, glaze on fruit tarts, or syrup on "
                 "cake layers. Basting meat with sauce or marinade works the same way. Silicone brushes are easiest "
                 "to clean and never shed bristles, while natural-bristle ones hold more liquid and are gentler on "
                 "delicate dough."]},

    {"id": "cooking.equip.bench_scraper",
     "any": ["bench scraper", "bench scrapers", "dough scraper", "dough scrapers", "pastry scraper", "bowl scraper",
             "bench knife"],
     "weight": 0.05,
     "answers": ["A bench scraper is a flat rectangle of steel with a handle along one edge. Bakers use it to divide and "
                 "lift sticky dough, shape loaves and clear flour off the counter in one sweep, and it's just as "
                 "handy for scooping chopped vegetables from the board into the pan. The flexible plastic version, a "
                 "bowl scraper, gets every last bit of dough or batter out of a bowl."]},

    {"id": "cooking.equip.dutch_oven",
     "any": ["dutch oven", "dutch ovens"],
     "weight": 0.05,
     "answers": [_dutch_oven]},

    {"id": "cooking.equip.mandoline",
     "any": ["mandoline", "mandolines", "mandoline slicer", "mandolin slicer", "vegetable slicer"],
     "weight": 0.05,
     "answers": ["A mandoline is a flat slicer with a very sharp, adjustable blade that cuts vegetables and fruit into "
                 "paper-thin, perfectly even slices or julienne strips in seconds: think potato gratin, homemade "
                 "chips, cucumber salad or coleslaw. Always use the hand guard or a cut-resistant glove, since the "
                 "blade is unforgiving, and stop before your fingers get close."]},

    {"id": "cooking.equip.microplane",
     "any": ["microplane", "microplanes", "zester", "zesters", "rasp grater"],
     "weight": 0.05,
     "answers": ["A Microplane (rasp grater) has tiny razor-sharp teeth that shave food into fine, fluffy shreds: citrus "
                 "zest without the bitter white pith, hard cheese like Parmesan, garlic, ginger, nutmeg and chocolate. "
                 "Run the food across it in one direction, and rinse it right away from the back so bits don't dry "
                 "in the teeth."]},

    {"id": "cooking.equip.rolling_pin_substitute",
     "any": ["rolling pin", "rolling pins"],
     "also": [["instead", "without", "do not have", "substitute", "alternative", "no", "replace", "use"]],
     "answers": [_rolling_pin]},

    {"id": "cooking.equip.thermometer",
     "any": ["meat thermometer", "meat thermometers", "instant read thermometer", "food thermometer",
             "probe thermometer", "kitchen thermometer", "cooking thermometer"],
     "not": ["internal temperature", "safe temperature", "how hot", "what temperature"],
     "answers": ["An instant-read digital thermometer is the single most useful tool for cooking meat, and good ones "
                 "aren't expensive. Push the tip into the thickest part, away from bone, and read it in a few "
                 "seconds: 165 F (74 C) for poultry, 160 F (71 C) for burgers and 145 F (63 C) for pork, fish and "
                 "steaks. For big roasts, a leave-in probe with an alarm saves opening the oven."]},

    {"id": "cooking.equip.kitchen_scale",
     "any": ["kitchen scale", "kitchen scales", "food scale", "food scales", "baking scale", "digital scale"],
     "also": [["kitchen", "baking", "bake", "cooking", "cook", "recipe", "recipes", "flour", "food", "grams",
               "measure", "measuring", "need", "worth", "buy"]],
     "not": ["weight loss", "lose weight", "body", "bathroom", "weigh myself", "calories", "diet", "portion",
             "portions"],
     "answers": ["A digital kitchen scale is the cheapest way to bake better: weighing flour is far more accurate than "
                 "cups, which can vary by 20 percent or more, and you wash fewer measuring cups. Look for one that "
                 "reads in 1 g steps up to at least 5 kg (11 lb), switches between grams and ounces, and has a tare "
                 "button so you can zero it with the bowl on and add each ingredient in turn."]},

    {"id": "cooking.equip.food_processor",
     "any": ["food processor", "food processors"],
     "answers": ["A food processor has a wide bowl and a flat S-shaped blade, plus slicing and shredding discs, so it "
                 "chops onions and nuts, shreds cheese and cabbage, slices vegetables and makes pesto, hummus, pie "
                 "dough and breadcrumbs with little or no liquid. A blender has a tall jar and needs liquid to keep "
                 "things moving, so it's better for smoothies, soups and sauces."]},

    {"id": "cooking.equip.immersion_blender",
     "any": ["immersion blender", "immersion blenders", "stick blender", "stick blenders", "hand blender",
             "hand blenders"],
     "answers": ["An immersion (stick) blender purees right in the pot, so you can blend soup without ladling hot "
                 "liquid into a jug. It's also great for smoothies in a cup, sauces, mayonnaise, baby food and "
                 "whipped cream. Keep the blade fully submerged to avoid splatters and unplug it before touching the "
                 "blade; it won't crush ice or grind nuts like a countertop blender."]},

    {"id": "cooking.equip.mixers",
     "any": ["stand mixer", "stand mixers", "hand mixer", "hand mixers", "kitchenaid", "kitchen aid",
             "electric mixer", "electric mixers"],
     "not": ["without", "do not have", "no mixer", "do not own"],
     "answers": ["A hand mixer is cheap, light and plenty for cake batter, cookie dough, whipped cream and mashed "
                 "potatoes. A stand mixer like a KitchenAid is worth it if you bake often: it works hands-free, kneads "
                 "stiff bread and pizza dough with the dough hook, whips egg whites and big batches faster, and takes "
                 "attachments like a pasta roller. If you bake once a month, start with the hand mixer."]},

    {"id": "cooking.equip.slow_cooker",
     "any": ["slow cooker", "slow cookers", "crock pot", "crockpot", "crock pots", "slow cooking", "slow cook"],
     "not": ["instant pot", "pressure cooker", "pressure cookers", "pressure cooking", "pot roast", "pulled pork"],
     "answers": [_slow_cooker]},

    {"id": "cooking.equip.pressure_cooker",
     "any": ["instant pot", "instant pots", "pressure cooker", "pressure cookers", "pressure cooking",
             "pressure cook", "multicooker", "multi cooker"],
     "answers": [_pressure_cooker]},

    {"id": "cooking.equip.knives",
     "any": ["knife", "knives", "chef's knife", "chefs knife", "chef knife", "knife set", "kitchen knife",
             "kitchen knives", "paring knife", "santoku"],
     "also": [["kitchen", "chef", "chef's", "chefs", "cooking", "cook", "need", "buy", "buying", "essential", "basic",
               "set", "best", "which", "type", "types", "kind", "kinds", "good", "recommend", "first", "beginner",
               "quality", "santoku", "paring", "bread knife", "serrated", "japanese", "german", "use",
               "what knife", "which knife"]],
     "not": ["sharpen", "sharpening", "sharpener", "sharp", "hone", "honing", "dull", "blunt", "pocket", "hunting",
             "camping", "survival", "folding", "fight", "fighting", "throwing", "throw", "butter knife", "hold",
             "holding", "grip", "chop faster", "cut faster", "dice faster", "cut myself", "cut my finger", "cut my thumb", "cut my hand",
             "sliced my", "nicked my",
             "cut my finger", "stab", "stabbing", "weapon", "carry", "self defense", "multi tool", "swiss army",
             "skills", "hold a knife", "grip", "onion", "onions", "dice", "fishing", "whittling", "carving",
             "organize", "organized", "organizing", "store", "storing", "storage", "block", "magnetic", "drawer",
             "dishwasher", "clean", "cleaning", "rust", "rusty"],
     # A bare "any recommendations?" otherwise takes a list category from the food named in the message.
     "weight": 0.1,
     "answers": [_knives]},

    {"id": "cooking.equip.blender",
     "any": ["blender", "blenders"],
     "also": [["buy", "buying", "new", "look for", "best", "recommend", "good", "which", "choose", "choosing", "worth",
               "get", "need", "powerful", "crush ice", "watts"]],
     "not": ["immersion", "stick", "hand blender", "food processor", "3d", "software", "animation", "model",
             "modeling", "modelling", "render", "rendering", "learn blender", "makeup", "beauty blender",
             "eyeshadow", "foundation", "sponge", "fruit", "fruits", "recipe", "recipes", "ideas", "ingredients",
             "combos", "combinations", "clean", "cleaning", "broke", "broken", "leaking"],
     "answers": ["For smoothies and frozen fruit, look for a full-size blender with at least 1000 watts, a sturdy 48 to 64 "
                 "oz (1.5 to 2 liter) jar and a pulse setting. Vitamix and Blendtec are the top tier and last for "
                 "years, Ninja is the best value for crushing ice, and a NutriBullet-style personal blender is enough "
                 "if you mostly make single smoothies right in the cup."]},

    {"id": "cooking.equip.knife_sharpening",
     "any": ["sharpen", "sharpening", "sharpener", "sharpeners", "hone", "honing", "honing steel", "honing rod",
             "whetstone", "whetstones", "dull", "blunt", "sharp"],
     "also": [["knife", "knives", "chef's knife", "blade", "blades"]],
     "not": ["pocket", "hunting", "lawn", "mower", "axe", "scissors", "pencil", "skates", "chainsaw", "machete",
             "sword", "razor", "razors", "shaving", "shave", "cut myself", "cut my", "bleeding", "stitches",
             "wound", "injury"],
     "answers": ["A honing steel doesn't sharpen; it straightens the edge, so give your knife 5 or 6 light strokes per "
                 "side at about a 15 to 20 degree angle every few uses. Real sharpening grinds a new edge and is "
                 "needed every few months: a whetstone (around 1000 grit, then 3000 to 6000 to polish) gives the "
                 "best edge, a pull-through sharpener is quick and easy, or a knife shop will do it cheaply. A sharp "
                 "knife is also safer, since it doesn't slip."]},

    {"id": "cooking.equip.kitchen_essentials",
     "any": ["kitchen tools", "kitchen essentials", "kitchen equipment", "kitchen gadgets", "kitchen utensils",
             "cooking tools", "cooking equipment", "cooking utensils", "cooking essentials", "kitchen basics",
             "first kitchen", "stock my kitchen", "stock a kitchen", "equip my kitchen", "equip a kitchen",
             "set up my kitchen", "set up a kitchen", "tools for cooking"],
     "not": NOT_KITCHEN_KIT,
     "weight": 0.1,
     "answers": [KITCHEN_KIT]},

    # Generic "what equipment do I need" only counts when the message is about cooking
    # ("...to start playing basketball" must not get a list of pans).
    {"id": "cooking.equip.kitchen_essentials_generic",
     "any": ["tools do i need", "equipment do i need", "what do i need", "what should i buy", "what should i get"],
     "also": [["kitchen", "learn to cook", "learning to cook", "start cooking", "started cooking", "new to cooking",
               "beginner cook"]],
     "not": NOT_KITCHEN_KIT + ["cookbook", "cookbooks", "recipe", "recipes", "ingredients"],
     "answers": [KITCHEN_KIT]},

    {"id": "cooking.equip.baking_essentials",
     "any": ["baking tools", "baking equipment", "baking essentials", "baking supplies", "baking gear",
             "start baking", "get into baking", "getting into baking", "new to baking", "beginner baker",
             "tools for baking", "need for baking", "need to start baking", "baking utensils"],
     "not": ["gift", "gifts", "present", "business", "sell", "selling", "used for", "what is a"],
     "answers": ["Start with measuring cups and spoons (or better, a digital kitchen scale), two mixing bowls, a whisk "
                 "and a rubber spatula, a hand mixer, two rimmed sheet pans with parchment paper, two 8 or 9 inch "
                 "round cake pans, a 9 x 13 inch pan, a muffin tin, a loaf pan and a wire cooling rack. An oven "
                 "thermometer is a cheap upgrade, since many ovens run hot or cold."]},
]
