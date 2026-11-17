"""Grains, vegetables, fruit and dairy by aspect, for modules/cook_items.py (layout in that module's
docstring). Ingredient rows that a dish chooses (cheese, flour, butter) are not `dish` rows, so "which
cheese for lasagna" asks the lasagna row first."""

OVEN = r"bak(e|ed|ing)|oven|roast\w*"
AIR = r"air ?fr\w*"
PRESSURE = r"instant pot|pressure cook\w*"
GARDEN = [r"plants?", r"seedlings?", r"grow\w*", r"garden\w*", r"vines?", r"blight", r"harvest\w*", r"seeds?",
          r"soil", r"backyard", r"yard"]

ITEMS = [
    {"id": "rice", "keys": "rice", "dish": True,
     "names": [r"(white |brown |jasmine |basmati |long grain |short grain )?rice"],
     "not": [r"rice (cakes?|krispies|paper|noodles?|vinegar|milk|flour|wine|pudding|crackers?)", r"fried rice",
             r"wild rice", r"risotto", r"sushi", r"rice cooker (brand|recommend\w*)"],
     "time": [(r"rice cooker", "In a rice cooker, rinse the rice, add water to the line for the number of cups, about "
                               "1 to 1 1/4 cups of water per cup of white rice, and press start: white rice takes 20 "
                               "to 30 minutes and brown rice 45 to 60. Let it sit 10 minutes on warm before "
                               "fluffing."),
              (PRESSURE, "Pressure cook rinsed white rice with an equal volume of water on high for 4 minutes for "
                         "jasmine or 6 for basmati, then let the pressure release naturally for 10 minutes; brown "
                         "rice takes 22 to 24 minutes with 1 1/4 cups of water per cup."),
              (r"microwav\w*", "Microwave 1 cup of rinsed white rice with 2 cups of water in a large covered bowl on "
                               "high for 10 minutes, then at 50% power for 10 to 15 more, and let it stand 5 minutes "
                               "before fluffing."),
              (r"brown", "Simmer brown rice covered on low heat for 40 to 45 minutes with 2 to 2 1/2 cups of water per "
                         "cup of rice, then let it rest off the heat, still covered, for 10 minutes before fluffing."),
              ("", "Simmer white rice covered on low heat for 15 to 18 minutes with about 1 1/2 to 2 cups of water per "
                   "cup of rice, then let it sit off the heat, still covered, for 10 minutes before fluffing. Brown "
                   "rice takes 40 to 45 minutes with 2 to 2 1/2 cups of water.")],
     "amount": [(r"per person|per guest|people|guests|serving|servings|feed",
                 "Plan on about 1/2 cup (90 g) of uncooked rice per person for a main dish, or 1/3 cup (60 g) for a "
                 "side; 1 cup of raw rice makes about 3 cups cooked."),
                ("", "For white rice on the stove, use about 1 1/2 to 2 cups of water per cup of rice (1 1/4 to 1 1/2 "
                     "for jasmine or basmati), and for brown rice 2 to 2 1/2. Rinse the rice first and let it rest "
                     "covered for 10 minutes after cooking.")],
     "texture": [(r"fluff\w*|sticky|mushy|gummy|clump\w*|stick\w*|stuck|wet|soggy|hard|crunchy|burnt?",
                  "For fluffy rice, rinse it in cold water until the water runs almost clear, use the right amount of "
                  "water, about 1 1/2 cups per cup of long-grain white rice, and simmer it covered on low without "
                  "lifting the lid or stirring. Let it rest off the heat for 10 minutes, then fluff it with a fork.")],
     "use": [(r"fried rice", "Use cold, day-old cooked rice for fried rice: freshly cooked rice is too moist and turns "
                             "mushy. Long-grain jasmine is the classic choice."),
             (r"sushi", "Use Japanese short-grain sushi rice, like Calrose or Koshihikari, seasoned with rice vinegar, "
                        "sugar and salt while it's warm; its sticky texture holds the rolls together."),
             (r"risotto", "Use a short-grain, starchy Italian rice like arborio or carnaroli for risotto, and don't "
                          "rinse it: the surface starch makes it creamy."),
             (r"paella", "Use a short, round Spanish rice like bomba or Calasparra for paella: it soaks up lots of "
                         "broth while staying firm."),
             (r"curry|curries|indian", "Basmati is the classic rice for Indian curries and jasmine for Thai ones: both "
                                       "cook up fluffy and fragrant."),
             ("", "Long-grain white rice like jasmine or basmati cooks up fluffy and separate for most dishes; "
                  "short-grain rice is stickier, for sushi or rice pudding; arborio is for risotto; and brown rice "
                  "adds fiber and a nutty chew but takes about 45 minutes.")],
     "keeps": "Cooked rice keeps 3 to 4 days in the fridge, but cool it and refrigerate it within an hour or two of "
              "cooking, since bacteria in rice left out can cause food poisoning. Uncooked white rice keeps for years "
              "in an airtight container, and brown rice about 6 months.",
     "freeze": "Yes, cooked rice freezes very well for a month or two. Spread it out to cool quickly, pack it flat in "
               "freezer bags within an hour or two of cooking, and reheat it from frozen in the microwave with a "
               "splash of water until it's steaming hot.",
     "reheat": "Reheat rice in the microwave with a tablespoon of water per cup, covered, for 1 to 2 minutes until "
               "it's steaming hot all the way through, or stir-fry it in a hot pan. Reheat it only once, and only if "
               "it went into the fridge within an hour or two of cooking.",
     "wash": "Yes, rinse white rice in a sieve under cold water, or swirl it in a bowl and change the water 2 or 3 "
             "times, until the water runs almost clear. It washes off loose starch so the rice cooks up fluffy "
             "rather than gummy. Skip it for risotto, where the starch makes it creamy."},

    {"id": "pasta", "keys": "pasta spaghetti penne linguine fettuccine rigatoni fusilli farfalle tagliatelle "
                            "orzo rotini ziti noodles",
     "dish": True,
     "names": [r"pasta", r"spaghetti", r"penne", r"linguine", r"fettuccine", r"rigatoni", r"fusilli", r"farfalle",
               r"tagliatelle", r"orzo", r"rotini", r"ziti"],
     "not": [r"fresh pasta", r"(homemade|home made) pasta", r"pasta (dough|maker|machine|salad|sauce|sauces|bake)",
             r"baked ziti", r"spaghetti squash", r"pasta (and|with) sauce"],
     "words": "al dente water",
     "time": [(PRESSURE, "In an Instant Pot, cook pasta on high pressure for half the package time minus a minute, "
                         "with just enough water to cover it, then release the pressure right away."),
              ("", "Most dried pasta cooks in 8 to 12 minutes in a big pot of well-salted boiling water: spaghetti "
                   "takes about 9 to 10, penne 10 to 12, and angel hair just 3 to 5. Start tasting 2 minutes before "
                   "the package time and drain it al dente, tender with a slight bite.")],
     "done": "Pasta is done when it's al dente: tender, with a slight firm bite in the center. Start tasting a piece 2 "
             "minutes before the package time; if you see a thin white dot in the middle when you bite it, it needs "
             "about a minute more. It keeps softening in the sauce, so drain it slightly early.",
     "amount": [(r"salt", "Salt pasta water with about 1 to 2 tablespoons of salt per 4 to 6 quarts (4 to 6 liters), "
                          "so it tastes pleasantly salty; it's your only chance to season the pasta itself."),
                (r"water", "Use about 4 to 6 quarts (4 to 6 liters) of water per pound (450 g) of pasta so it has room "
                           "to move and doesn't stick, and salt it well, about 1 to 2 tablespoons."),
                ("", "Plan on about 2 oz (55 to 60 g) of dried pasta per person for a side or starter and 3 to 4 oz "
                     "(85 to 115 g) for a main course; a 1 lb (450 g) box feeds 4 to 6.")],
     "texture": [(r"stick\w*|stuck|clump\w*|gummy|mushy|soggy|sticky",
                  "To keep pasta from sticking, use plenty of water, about 4 quarts (4 liters) per pound, bring it to "
                  "a full rolling boil before the pasta goes in, and stir during the first 2 minutes. Skip the oil in "
                  "the water, and toss the drained pasta with the sauce right away.")],
     "keeps": "Cooked pasta keeps 3 to 5 days in the fridge in a sealed container; toss it with a little oil so it "
              "doesn't clump. Dried pasta keeps 1 to 2 years in the pantry.",
     "freeze": "Cooked pasta freezes well for 1 to 2 months, especially in sauce or a baked dish. Cook it a minute or "
               "two short of al dente so it isn't mushy after reheating, toss plain pasta with a little oil, and "
               "freeze it in portions.",
     "reheat": "Reheat pasta with a splash of water or sauce, covered, in the microwave for 1 to 2 minutes, stirring "
               "halfway, or in a pan over medium heat. Plain pasta can also go into boiling water for 30 to 60 "
               "seconds."},

    {"id": "quinoa", "keys": "quinoa", "dish": True,
     "names": [r"quinoa"],
     "time": "Simmer 1 cup of rinsed quinoa in 2 cups of water or broth, covered, for about 15 minutes, until the "
             "water is absorbed and little curly tails appear, then let it rest off the heat for 5 minutes and fluff "
             "it with a fork.",
     "amount": "Use 2 cups of water or broth per cup of quinoa, or 1 3/4 cups for a slightly firmer texture. 1 cup of "
               "dry quinoa makes about 3 cups cooked, enough for 4 side servings.",
     "texture": [(r"fluff\w*|mushy|soggy|bitter|wet|sticky|gummy",
                  "Rinse quinoa in a fine sieve to remove its bitter coating, toast it in the pot for a minute, use 1 "
                  "3/4 to 2 cups of liquid per cup, simmer it covered for 15 minutes and let it steam off the heat for "
                  "5 more before fluffing it with a fork.")],
     "keeps": "Cooked quinoa keeps 5 to 7 days in the fridge in a sealed container and freezes well for up to 2 "
              "months; uncooked quinoa keeps 2 to 3 years in the pantry."},

    {"id": "sweet_potatoes", "keys": "sweet potato potatoes yam yams", "dish": True,
     "names": [r"sweet potato(es)?", r"yams?"],
     "time": [(AIR, "Air-fry sweet potato cubes or fries at 400 F (200 C) for 15 to 20 minutes, shaking halfway; whole "
                    "sweet potatoes take 35 to 45 minutes."),
              (r"microwav\w*", "Microwave a whole sweet potato, pierced with a fork, on high for 5 to 8 minutes, "
                               "turning it halfway, until soft."),
              (r"boil\w*|mash\w*", "Boil sweet potato chunks for 10 to 15 minutes, or whole ones for 25 to 35, until "
                                   "a knife slides in easily."),
              (r"cub\w*|chunks?|cut|wedges?|fries|roast\w*", "Roast sweet potato cubes tossed in oil and salt at 425 F "
                                                            "(220 C) for 25 to 30 minutes, turning once, until "
                                                            "caramelized at the edges."),
              (OVEN, "Bake whole sweet potatoes at 400 F (200 C) for 45 to 60 minutes, on a lined tray since they ooze "
                     "sugary juice, until they're soft when squeezed."),
              ("", "Bake whole sweet potatoes at 400 F (200 C) for 45 to 60 minutes until they're soft when squeezed, "
                   "or roast 1 inch (2.5 cm) cubes at 425 F (220 C) for 25 to 30 minutes, turning once.")],
     "done": "Sweet potatoes are done when a knife slides in with no resistance; baked whole, they feel soft when "
             "squeezed and their syrupy juices start to bubble out, around 205 F (96 C) inside.",
     "store": "Store sweet potatoes in a cool, dark, dry, airy place, not the fridge, which hardens their centers. "
              "They keep 1 to 2 weeks at room temperature or up to a month somewhere cooler.",
     "season": "Sweet potatoes go well with cinnamon, nutmeg and a little brown sugar or maple syrup for a sweet side, "
               "or smoked paprika, cumin, chili powder, garlic and salt for a savory one. A squeeze of lime and some "
               "feta work nicely too.",
     "texture": [(r"crisp\w*|crunch\w*|soggy|mushy",
                  "For crispy sweet potato fries or cubes, cut them evenly, soak them in cold water for 30 minutes, "
                  "dry them well, toss them with a little oil and cornstarch, spread them out with space between, and "
                  "roast them at 425 F (220 C), turning once.")]},

    {"id": "potatoes", "keys": "potato potatoes spuds russet russets", "dish": True,
     "names": [r"(baked |mashed |roast |roasted |boiled |russet |red |new |baby |yukon gold )?potato(es)?", r"spuds?"],
     "not": [r"sweet potato\w*", r"couch potato", r"potato (chips?|salad|soup|bugs?|plants?)", r"hot potato"] + GARDEN,
     "time": [(AIR, "Air-fry potato cubes or wedges at 400 F (200 C) for 15 to 20 minutes, shaking halfway; whole "
                    "potatoes take 35 to 45 minutes."),
              (r"microwav\w*", "Microwave a medium potato, pierced a few times with a fork, on high for 5 to 7 "
                               "minutes, turning it halfway; add 2 to 3 minutes for each extra potato."),
              (PRESSURE, "Pressure cook potato chunks on high for 5 to 8 minutes, or whole medium potatoes for 12 to "
                         "15, with 1 cup (240 ml) of water, then release the pressure."),
              (r"bak(e|ed|ing)|jacket", "Bake whole potatoes at 400 to 425 F (200 to 220 C) for 45 to 60 minutes, "
                                        "until the skin is crisp and a knife slides in easily. Prick them with a fork "
                                        "and rub them with oil and salt first; skip the foil for crisp skin."),
              (r"roast\w*|oven", "Roast potato chunks tossed in oil and salt at 425 F (220 C) for 35 to 45 minutes, "
                                 "turning them halfway, until golden and crisp outside and soft inside."),
              (r"boil\w*|mash\w*|simmer\w*", "Boil potato chunks of about 1 1/2 inches (4 cm) for 15 to 20 minutes and "
                                            "whole medium potatoes for 20 to 25, until a knife slides in easily. "
                                            "Start them in cold, salted water so they cook evenly."),
              ("", "Boil potato chunks of about 1 1/2 inches (4 cm) for 15 to 20 minutes, or bake whole potatoes at 400 "
                   "to 425 F (200 to 220 C) for 45 to 60 minutes, until a knife slides in easily.")],
     "done": "Potatoes are done when a knife or fork slides into the center with no resistance; baked potatoes also "
             "feel soft when squeezed and read about 205 to 210 F (96 to 99 C) inside. For potato salad, stop when "
             "they're just tender so they hold their shape.",
     "use": [(r"mash\w*", "For mashed potatoes, use starchy russets for light, fluffy mash or Yukon Golds for a creamy, "
                          "buttery one; many cooks mix the two. Avoid waxy red potatoes, which turn gluey."),
             (r"roast\w*", "For roasting, Yukon Golds give creamy insides with crisp edges and russets get the "
                           "crunchiest outsides; small red or new potatoes roast well whole or halved."),
             (r"salad", "For potato salad, use waxy potatoes like red, new or fingerling potatoes, or Yukon Golds: they "
                        "hold their shape when boiled, where russets fall apart."),
             (r"fries|fry|fried|frying|chips", "For fries, use starchy russets: their low moisture makes fries crisp "
                                              "outside and fluffy inside. Soak the cut fries in cold water for 30 "
                                              "minutes and dry them well before frying."),
             (r"bak(e|ed|ing)|jacket", "For baked potatoes, use russets: their thick skin crisps up and their starchy "
                                       "flesh turns light and fluffy."),
             (r"soups?|stews?", "For soups and stews, use Yukon Golds or red potatoes, which hold their shape; russets "
                                "break down and thicken the broth.")],
     "texture": [(r"crisp\w*|crunch\w*",
                  "For crispy potatoes, cut them into chunks, parboil them in salted water for 8 to 10 minutes, drain "
                  "them and shake them in the pot to rough up the edges, then roast them in hot oil at 425 to 450 F "
                  "(220 to 230 C) for 40 to 50 minutes, turning once."),
                 (r"fluff\w*|creamy|creamier|smooth|lump\w*|gluey|gummy|watery|mash\w*",
                  "For smooth, fluffy mashed potatoes, use russets or Yukon Golds, start them in cold salted water, "
                  "drain them well and let them steam dry for a minute, then mash or rice them hot with warm butter "
                  "and milk. Never use a blender or food processor, which makes them gluey.")],
     "store": "Store raw potatoes in a cool, dark, dry place with some air flow, like a paper bag or basket in the "
              "pantry, away from onions, which make them sprout sooner. Don't refrigerate them, which turns their "
              "starch to sugar; they keep 2 to 3 weeks at room temperature, or months somewhere cooler.",
     "keeps": [(r"cooked|mashed|baked|boiled|roast\w*|leftover\w*",
                "Cooked potatoes keep 3 to 5 days in the fridge in a sealed container; refrigerate them within 2 "
                "hours, and don't leave baked potatoes wrapped in foil at room temperature."),
               ("", "Raw potatoes keep 2 to 3 weeks at room temperature, or 2 to 3 months in a cool, dark place around "
                    "45 to 50 F (7 to 10 C). Cooked potatoes keep 3 to 5 days in the fridge.")],
     "bad": "Throw out potatoes that are soft, wrinkled or mushy, smell bad, or have mold. Small sprouts and green spots "
            "can be cut away, but if a potato is mostly green or heavily sprouted, discard it: the green part contains "
            "solanine, which can make you sick.",
     "freeze": "Raw potatoes turn watery and grainy when frozen, but cooked ones freeze well: mashed potatoes made with "
               "plenty of butter or cream, blanched fries and roasted potatoes keep 10 to 12 months. Blanch raw cubes "
               "for 3 to 5 minutes before freezing.",
     "peel": "You don't have to peel potatoes: the skin holds fiber and nutrients and is great on roasted, baked and "
             "smashed potatoes; just scrub them well. Peel them for smooth mashed potatoes, using a Y-shaped peeler, "
             "or boil them whole and slip the skins off once they cool a little."},

    {"id": "broccoli", "keys": "broccoli broccolini", "dish": True,
     "names": [r"broccoli(ni)?"],
     "not": GARDEN,
     "time": [(AIR, "Air-fry broccoli florets tossed in a little oil and salt at 375 to 400 F (190 to 200 C) for 8 to "
                    "12 minutes, shaking halfway, until the edges are crisp."),
              (r"steam\w*", "Steam broccoli florets for 4 to 6 minutes, until bright green and just tender when pierced "
                            "with a knife."),
              (r"boil\w*|blanch\w*", "Boil broccoli florets in salted water for 2 to 4 minutes, until bright green and "
                                     "tender-crisp, then drain them right away."),
              (r"microwav\w*", "Microwave broccoli florets with 2 tablespoons of water in a covered bowl on high for 3 "
                               "to 4 minutes, until bright green and tender-crisp."),
              (r"saut\w*|stir ?fr\w*|pan|skillet", "Stir-fry broccoli florets over high heat with a little oil for 4 to "
                                                  "5 minutes, adding a splash of water and a lid for the last minute "
                                                  "if you like them more tender."),
              (OVEN, "Roast broccoli florets tossed in oil and salt at 425 F (220 C) for 18 to 25 minutes, turning "
                     "once, until the edges are crisp and browned."),
              ("", "Roast broccoli at 425 F (220 C) for 18 to 25 minutes, steam it for 4 to 6 minutes or boil it for 2 "
                   "to 4, until it's bright green and tender-crisp.")],
     "store": "Store broccoli unwashed in an open or perforated plastic bag in the crisper drawer and use it within 3 "
              "to 5 days; yellowing florets mean it's past its best.",
     "texture": [(r"mushy|soggy|crisp\w*|crunch\w*|limp",
                  "To keep broccoli from going mushy, cut it into even florets, cook it briefly, about 3 minutes "
                  "boiled or 5 steamed, and stop when it's bright green and still a little crisp. For crisp roasted "
                  "broccoli, dry it well and spread it out on the pan at 425 F (220 C).")]},

    {"id": "spinach", "keys": "spinach", "dish": True,
     "names": [r"(baby )?spinach"],
     "not": GARDEN,
     "store": "Store spinach unwashed in the fridge in its bag or a container lined with a paper towel to soak up "
              "moisture, and use it within 5 to 7 days; wash it just before using.",
     "time": "Spinach wilts in 1 to 2 minutes: toss it in a hot pan with a little oil and garlic, stirring, until just "
             "wilted, then season it with salt and a squeeze of lemon. A big bag cooks down to a small pile, about a "
             "tenth of its raw volume.",
     "freeze": "Yes, but blanch it first: dunk the spinach in boiling water for 1 to 2 minutes, cool it in ice water, "
               "squeeze out the water and freeze it in portions for up to a year. Frozen spinach is great in soups, "
               "sauces, smoothies and dips but too soft for salads."},

    {"id": "mushrooms", "keys": "mushroom mushrooms", "dish": True,
     "names": [r"mushrooms?"],
     "not": [r"wild", r"forag\w*", r"magic", r"poison\w*", r"psilocybin", r"toxic"] + GARDEN,
     "store": "Store mushrooms in the fridge in a paper bag or their original container loosely covered, not sealed "
              "plastic, which makes them slimy. Keep them unwashed and use them within 5 to 7 days.",
     "wash": "Wipe mushrooms with a damp paper towel, or give them a quick rinse right before cooking and pat them dry; "
             "a brief rinse won't make them soggy, but soaking them will.",
     "time": [(OVEN, "Roast sliced or halved mushrooms tossed in oil and salt at 400 to 425 F (200 to 220 C) for 20 to "
                     "25 minutes, until browned and their juices have cooked off."),
              (r"grill\w*", "Grill whole mushrooms or portobello caps over medium-high heat for 4 to 5 minutes per "
                            "side, brushed with oil, until tender."),
              ("", "Saute sliced mushrooms in a hot pan with a little oil over medium-high heat for 8 to 10 minutes: "
                   "they release their water first, then brown. Add butter, garlic and thyme for the last minute.")],
     "texture": [(r"soggy|slimy|rubbery|watery|brown\w*|crisp\w*",
                  "For browned, meaty mushrooms, cook them in a hot pan with a little oil, in a single layer without "
                  "crowding, and don't stir or salt them for the first few minutes; they release their water and then "
                  "brown. Add butter, garlic and thyme at the end.")],
     "bad": "Mushrooms have gone bad when they turn slimy, dark and wrinkled, smell sour or fishy, or show mold. A few "
            "dark spots are fine, but slime means it's time to throw them out."},

    {"id": "onions", "keys": "onion onions scallion scallions", "dish": True,
     "names": [r"(red |white |yellow |sweet |green |spring )?onions?", r"scallions?"],
     "not": [r"onion (rings?|dip|soup|powder|routing|browser|site|layers? of)", r"tor"] + GARDEN,
     "store": [(r"green onions?|spring onions?|scallions?",
                "Store green onions in the fridge wrapped in a damp paper towel inside a bag, or stand them roots down "
                "in a glass with an inch of water; they keep about a week and even regrow."),
               (r"cut|chopped|half|halves|leftover|sliced|diced",
                "Wrap cut onion tightly or keep it in a sealed container in the fridge and use it within 7 to 10 days; "
                "chopped onion freezes well for cooking."),
               ("", "Store whole onions in a cool, dry, dark place with good air flow, like a basket or mesh bag in the "
                    "pantry, where they keep 1 to 2 months. Keep them away from potatoes, which make both spoil "
                    "faster, and refrigerate them only once they're cut.")],
     "time": [(r"carameli\w*", "Caramelizing onions takes 30 to 45 minutes: slice them thinly and cook them in butter or "
                               "oil over medium-low heat, stirring every few minutes and adding a splash of water if "
                               "they stick. High heat burns them instead of turning them sweet and golden."),
              (r"saut\w*|soft\w*|fry|fried|frying|translucent|sweat\w*|cook", "Saute chopped onions over medium heat in "
                                                                           "a little oil for 5 to 7 minutes, until "
                                                                           "soft and translucent, or 10 to 15 for "
                                                                           "golden brown.")],
     "tears": "Use a very sharp knife, which crushes fewer cells, chill the onion for 30 minutes first, and cut the "
              "root end last, since it holds the most of the compounds that sting. Cutting near a running exhaust fan "
              "or wearing goggles also helps."},

    {"id": "garlic", "keys": "garlic",
     "names": [r"garlic"],
     "not": [r"garlic (bread|knots?|butter|salt|press|powder)", r"vampires?"] + GARDEN,
     "store": "Store whole garlic bulbs at room temperature in a dry, dark, airy spot, like a mesh bag or basket, where "
              "they keep 3 to 6 months. Once you break the bulb, use the cloves within about 10 days; peeled cloves "
              "keep about a week in the fridge in a sealed container.",
     "peel": "Crush a clove with the flat side of a knife and the skin slips right off. For a whole head, separate the "
             "cloves, put them in a jar or between two bowls and shake hard for 20 seconds, or microwave the cloves "
             "for 15 seconds.",
     "texture": [(r"burn\w*|burnt|bitter", "Garlic burns fast and turns bitter: add it to the pan after the onions or "
                                           "other vegetables have softened, over medium heat, and cook it only 30 "
                                           "to 60 seconds, until fragrant, before adding liquid.")]},

    {"id": "avocado", "keys": "avocado avocados", "dish": True,
     "names": [r"avocados?"],
     "not": [r"avocado (oil|toast|tree|trees|plant|seed|pit plant)"] + GARDEN,
     "ripe": "A ripe avocado yields slightly when you press it gently in your palm, and the little stem cap flicks off "
             "to show green underneath; brown under the cap means it's overripe. To ripen a hard one, keep it in a "
             "paper bag with a banana or apple at room temperature for 1 to 3 days.",
     "store": [(r"brown\w*|cut|half|halves|open\w*|leftover\w*|sliced|mashed",
                "To keep a cut avocado from browning, leave the pit in, brush the flesh with lemon or lime juice, "
                "press plastic wrap right onto the surface and refrigerate it; it keeps 1 to 2 days. Storing it in a "
                "sealed container with a slice of onion also helps."),
               ("", "Keep unripe avocados on the counter until they yield to gentle pressure, then move them to the "
                    "fridge, where they stay ripe for another 3 to 5 days. Once cut, brush them with lemon or lime "
                    "juice and wrap them tightly.")],
     "freeze": "Yes, avocado freezes well mashed or halved: mash it with a little lemon or lime juice, or brush cut "
               "halves with juice, and freeze it in an airtight bag with the air pressed out for up to 4 to 6 months. "
               "Thawed avocado is soft, so use it for guacamole, smoothies or toast rather than slices.",
     "bad": "An avocado has gone bad if it's mushy or caved in, the skin is very dark with dents, the flesh is brown or "
            "black throughout or stringy, or it smells sour or rancid. A few brown spots can be cut away."},

    {"id": "guacamole", "keys": "guacamole guac", "dish": True,
     "names": [r"guacamole", r"guac"],
     "store": "To keep guacamole from browning, add plenty of lime juice, smooth the top and press plastic wrap "
              "directly onto the surface so no air touches it, or cover it with a thin layer of water and pour it off "
              "before serving. It keeps 1 to 2 days in the fridge.",
     "ahead": "You can make guacamole a few hours ahead: mix in plenty of lime juice, press plastic wrap directly onto "
              "the surface and refrigerate it. Stir it before serving and scrape off any thin brown layer, which is "
              "harmless.",
     "keeps": "Homemade guacamole keeps 1 to 2 days in the fridge with plastic wrap pressed onto the surface; "
              "store-bought keeps until its date unopened and 3 to 5 days once open."},

    {"id": "bananas", "keys": "banana bananas", "dish": True,
     "names": [r"bananas?"],
     "not": [r"go(ing|es)? bananas", r"banana (bread|muffins?|pudding|split|splits|republic|boat|loaf|cake|pancakes?)",
             r"banana (plants?|trees?)"] + GARDEN,
     "store": "Keep bananas on the counter away from other fruit, ideally hanging, and wrap the stems in plastic wrap "
              "to slow ripening. Once they're ripe, move them to the fridge: the skin turns brown, but the fruit stays "
              "good for another 5 to 7 days.",
     "ripe": "To ripen bananas faster, put them in a paper bag with an apple or tomato, which give off ethylene gas, "
             "and they'll ripen in a day or two. For baking in a hurry, bake them unpeeled at 300 F (150 C) for 15 to "
             "20 minutes until the skins turn black.",
     "freeze": "Yes: peel ripe bananas, slice them or leave them whole, and freeze them in a freezer bag for 2 to 3 "
               "months. Frozen bananas are perfect for smoothies and banana bread, or blended on their own into a "
               "soft-serve.",
     "keeps": "Bananas keep 2 to 7 days on the counter depending on how ripe they are, and another 5 to 7 days in the "
              "fridge once ripe. Peeled and frozen, they last 2 to 3 months."},

    {"id": "berries", "keys": "berry berries strawberry strawberries blueberry blueberries raspberry raspberries "
                              "blackberry blackberries",
     "dish": True,
     "names": [r"(straw|blue|rasp|black|goose|cran|boysen)?berr(y|ies)"],
     "not": [r"blackberry (phone|device)"] + GARDEN,
     "store": "Store berries unwashed in the fridge in a container lined with paper towels, in a single layer if you "
              "can, and wash them only just before eating, since moisture makes them mold. Rinsing them in 1 part "
              "vinegar to 3 parts water and drying them well helps them last longer.",
     "keeps": "Fresh berries keep 3 to 7 days in the fridge: raspberries and blackberries 2 to 3 days, strawberries 3 "
              "to 5 and blueberries up to 1 to 2 weeks. Pick out any moldy ones right away so the mold doesn't "
              "spread.",
     "freeze": "Yes: wash and dry the berries, spread them on a lined tray and freeze them for 1 to 2 hours, then move "
               "them to a freezer bag so they don't clump. They keep 8 to 12 months and are great for smoothies, "
               "baking and sauces.",
     "wash": "Wash berries just before eating, not before storing: rinse them gently in a colander under cool water, "
             "or soak them for a minute in 1 part vinegar to 3 parts water, then rinse and pat them dry. Hull "
             "strawberries after washing so they don't soak up water."},

    {"id": "tomatoes", "keys": "tomato tomatoes", "dish": True,
     "names": [r"(cherry |grape |roma |heirloom |plum )?tomato(es)?"],
     "not": [r"tomato (sauce|soup|paste|ketchup|plants?|seedlings?|hornworms?)", r"sun dried", r"canned"] + GARDEN,
     "store": "Keep whole tomatoes at room temperature, stem side down and out of direct sun, until they're ripe; the "
              "fridge makes them mealy and dulls their flavor. Refrigerate them only once they're fully ripe and you "
              "can't eat them within a day or two, and let them warm up before eating.",
     "ripe": "Ripe tomatoes are fully colored, smell sweet at the stem end and give slightly when pressed. To ripen "
             "them faster, put them in a paper bag with a banana or apple at room temperature for a day or two.",
     "keeps": "Ripe tomatoes keep 2 to 3 days at room temperature or up to a week in the fridge; cut tomatoes keep 2 "
              "days refrigerated in a covered container.",
     "freeze": "Yes, tomatoes freeze well for sauces, soups and stews, though they turn soft when thawed, so not for "
               "salads. Freeze them whole on a tray, then bag them; the skins slip off when you run them under warm "
               "water."},

    {"id": "apples", "keys": "apple apples",
     "names": [r"(granny smith |honeycrisp |fuji |gala )?apples?"],
     "not": [r"apple (watch|tv|music|pay|id|store|pencil|airpods|account|card|support|stock|computer|laptop|phone|"
             r"device|devices|products?|cider|juice|sauce|pie|crisp|crumble|trees?)", r"iphones?", r"ipads?", r"mac ?book",
             r"\bmac\b", r"ios", r"applesauce", r"big apple"] + GARDEN,
     "store": "Store apples in the fridge crisper drawer, away from other produce since they give off ethylene, and "
              "they stay crisp for 1 to 2 months; on the counter they soften within a week or two. A squeeze of lemon "
              "juice or a quick soak in lightly salted water keeps cut apples from browning.",
     "use": [(r"pies?|bak(e|ed|ing)|crisp|crumble|tart",
              "For pies and baking, use firm apples that hold their shape and balance sweet and tart: Granny Smith, "
              "Honeycrisp, Braeburn, Jonagold and Pink Lady are favorites, and mixing two kinds gives the best flavor. "
              "Softer apples like McIntosh are better for applesauce.")]},

    {"id": "cheese", "keys": "cheese cheeses cheddar mozzarella parmesan brie",
     "names": [r"(cheddar|mozzarella|parmesan|brie|swiss|feta|goat|blue) cheeses?", r"cheeses?", r"cheddar",
               r"mozzarella", r"parmesan", r"brie"],
     "not": [r"say cheese", r"cream cheese", r"cheese ?cakes?", r"mac (and|n) cheese", r"macaroni", r"cheese (board|boards|platter|"
             r"sauce|grater|plate)", r"cheeseburgers?", r"grilled cheese"],
     "store": "Wrap cheese in wax or parchment paper, then loosely in plastic or a container, and keep it in the "
              "fridge's cheese or vegetable drawer; plastic wrap alone traps moisture and makes it slimy. Hard cheeses "
              "keep 3 to 4 weeks after opening, soft cheeses 1 to 2 weeks.",
     "keeps": "Hard cheeses like cheddar and Parmesan keep 3 to 4 weeks in the fridge once opened, and up to 6 months "
              "unopened; semi-soft ones like mozzarella keep 1 to 2 weeks, and soft fresh cheeses like ricotta, brie "
              "or goat cheese about a week.",
     "freeze": "Hard and semi-hard cheeses like cheddar, mozzarella and Parmesan freeze well for about 6 months, "
               "especially grated, though they turn crumbly, so use them for cooking. Soft cheeses like brie or cream "
               "cheese change texture more.",
     "bad": "On hard cheese like cheddar or Parmesan, you can cut away mold with at least 1 inch (2.5 cm) around it and "
            "eat the rest. Throw out soft, shredded or sliced cheese and fresh cheeses like ricotta if they get moldy, "
            "smell sour or like ammonia, or feel slimy.",
     "use": [(r"melt\w*", "The best melting cheeses are young, moist ones: mozzarella, Monterey Jack, fontina, Gruyere, "
                          "young cheddar, Gouda and American. Aged cheeses like Parmesan and feta don't melt smoothly, "
                          "so use them for flavor on top.")]},

    {"id": "butter", "keys": "butter",
     "names": [r"(salted |unsalted )?butter"],
     "not": [r"(peanut|almond|apple|nut|cocoa|shea|body|cashew|sunflower|seed|garlic|herb) butter", r"butter (knife|dish|"
             r"lettuce|chicken|beans?|bean|cream|cookies?|board)", r"butterfl\w*", r"buttermilk"],
     "store": "Butter keeps safely on the counter for 1 to 2 weeks in a covered butter dish, away from heat and light, "
              "so it stays spreadable; salted butter lasts longer out than unsalted. Keep the rest in the fridge, "
              "where it lasts 1 to 3 months, or freeze it for up to a year.",
     "keeps": "Butter keeps 1 to 3 months in the fridge, often past its date if it smells fine, about 1 to 2 weeks on "
              "the counter in a covered dish, and 6 to 12 months in the freezer.",
     "freeze": "Yes, butter freezes very well for 6 to 12 months in its original wrapping inside a freezer bag. Thaw it "
               "in the fridge overnight, or grate it frozen straight into pastry and scones.",
     "bad": "Butter that has gone rancid smells sour, cheesy or like old paint, tastes bitter, and may darken on the "
            "surface or show mold. A darker outer layer from air exposure can be scraped off, but throw it out if it "
            "smells off throughout.",
     "soften": "To soften butter fast, cut it into small cubes and leave it out for 15 to 20 minutes, grate it cold, or "
               "roll it thin between two sheets of parchment. Microwaving in 5 second bursts works but easily melts "
               "it; softened butter should dent when pressed but still hold its shape."},

    {"id": "milk", "keys": "milk",
     "names": [r"(whole |skim |2% |low fat )?milk"],
     "not": [r"breast ?milk", r"formula", r"pump\w*", r"(oat|almond|soy|coconut|rice|cashew|plant) milk", r"buttermilk",
             r"milk (teeth|thistle|chocolate|shake|shakes|tea|bath)", r"chocolate milk", r"lactose", r"milkshakes?",
             r"condensed", r"evaporated", r"cows?"],
     "keeps": "Opened milk keeps 5 to 7 days in the fridge, often a few days past its sell-by date if it's been kept "
              "cold, and unopened milk about a week past the date. Keep it at the back of a shelf, not in the door, "
              "where it stays colder.",
     "freeze": "Yes, milk freezes for up to 3 months: pour a little out to leave room for expansion, thaw it in the "
               "fridge and shake it well, since the fat separates. It's best for cooking, baking and smoothies "
               "afterward.",
     "bad": "Milk has gone bad when it smells sour, looks lumpy or curdled, or tastes tangy. Spoiled pasteurized milk "
            "rarely makes you very sick, but pour it away; slightly sour milk can still go into pancakes or baking."},

    {"id": "flour", "keys": "flour",
     "names": [r"(all purpose |bread |whole wheat |cake |self rising |almond |plain )?flour"],
     "not": [r"flowers?"],
     "store": "Store flour in an airtight container in a cool, dry pantry, where all-purpose keeps 6 to 12 months; "
              "whole-wheat and nut flours spoil faster, so keep those in the fridge or freezer. Freezing new flour "
              "for 48 hours also kills any pantry moth eggs.",
     "keeps": "All-purpose white flour keeps 6 to 12 months in an airtight container in the pantry and up to 2 years "
              "in the freezer; whole-wheat flour keeps about 3 months in the pantry or 6 to 12 in the fridge. Rancid "
              "flour smells sour or musty.",
     "use": "All-purpose flour works for most baking. Use bread flour, with more protein, for chewy yeast breads and "
            "pizza, cake flour for tender cakes, and pastry flour for flaky pie crusts and biscuits. Self-rising "
            "flour has baking powder and salt mixed in, so use it only when a recipe calls for it."},
]
