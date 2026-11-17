"""Food and cooking terms: cooking techniques, kitchen tools, baking, ingredients, dishes
from around the world, drinks and eating styles."""

_COOK = ["cook", "cooking", "recipe", "recipes", "kitchen", "food", "meat", "vegetables", "dish", "chef", "pan",
         "bake", "baking", "sauce", "dinner", "technique", "techniques", "chicken", "fish", "eggs", "egg", "steak"]

TERMS = [
    # techniques
    {"term": "saute", "aka": ["sauté", "sauteing", "sautéing", "sauteed", "sautéed"],
     "def": "Sautéing is cooking food quickly in a little hot oil or butter over medium-high heat, stirring or tossing "
            "it, like softening onions or browning mushrooms. The name comes from the French for \"jump,\" because "
            "the food is tossed in the pan."},
    {"term": "braising", "aka": ["braise", "braised"],
     "def": "Braising is browning food, usually tough cuts of meat like short ribs or lamb shanks, then cooking it "
            "slowly in a covered pot with a little liquid until it's fall-apart tender, often 2 to 3 hours at a low "
            "heat."},
    {"term": "poaching", "aka": ["poach", "poached"],
     "sense": _COOK + ["water", "simmer", "simmering", "liquid"],
     "def": "Poaching is gently cooking food in liquid kept just below a simmer, about 70 to 80 °C (160 to 180 °F). "
            "It keeps delicate foods like eggs, fish and chicken breast tender and moist."},
    {"term": "simmering", "aka": ["simmer"],
     "def": "Simmering is cooking liquid just below boiling, with small bubbles gently breaking the surface, about 85 "
            "to 95 °C. Soups, stews, sauces and stocks are simmered so flavors blend without the food breaking "
            "apart."},
    {"term": "blanching", "aka": ["blanch", "blanched"],
     "def": "Blanching is briefly boiling vegetables or fruit, usually 1 to 3 minutes, then plunging them into ice "
            "water to stop the cooking. It keeps green beans and broccoli bright and crisp and loosens tomato skins."},
    {"term": "roasting", "aka": ["roast"],
     "sense": _COOK + ["oven", "vegetables", "potatoes", "turkey", "beef", "pork"],
     "def": "Roasting is cooking food uncovered in a hot oven, usually 200 to 230 °C (400 to 450 °F), so the outside "
            "browns and caramelizes while the inside cooks through. It's perfect for chicken, potatoes and "
            "vegetables."},
    {"term": "broiling", "aka": ["broil", "grilling under the grill"],
     "def": "Broiling is cooking food with intense direct heat from above, under the oven's broiler (called the grill "
            "in the UK). It browns cheese, chars vegetables and cooks thin cuts of meat in minutes, so watch it "
            "closely."},
    {"term": "searing", "aka": ["sear", "seared"],
     "def": "Searing is browning the surface of meat or fish quickly in a very hot pan with a little oil. It creates a "
            "flavorful crust through the Maillard reaction; let the pan get really hot and don't move the food too "
            "soon."},
    {"term": "deglazing", "aka": ["deglaze"],
     "def": "Deglazing is pouring a liquid like wine, stock or water into a hot pan after searing meat, and scraping up "
            "the browned bits stuck to the bottom. Those bits (the fond) make a quick, flavorful pan sauce."},
    {"term": "stir fry", "aka": ["stir frying", "stir-fry", "stirfry"],
     "def": "Stir-frying is a Chinese technique of cooking small, evenly cut pieces of food very quickly in a wok over "
            "high heat with a little oil, stirring constantly. Have everything chopped before you start, because it "
            "takes only a few minutes."},
    {"term": "deep frying", "aka": ["deep fry", "deep fried"],
     "def": "Deep-frying is cooking food fully submerged in hot oil, usually 175 to 190 °C (350 to 375 °F), giving a "
            "crisp golden outside, as with fries, tempura and doughnuts."},
    {"term": "steaming", "aka": ["steam cooking", "steamed"],
     "def": "Steaming is cooking food over boiling water in a covered pot or basket, so the steam heats it gently. It "
            "keeps vegetables, fish and dumplings tender and holds on to more vitamins than boiling."},
    {"term": "grilling", "aka": ["grill", "barbecue", "barbecuing", "bbq"],
     "sense": _COOK + ["meat", "burgers", "summer", "outdoor", "charcoal", "gas", "backyard", "ribs", "steak",
                       "smoke"],
     "def": "Grilling is cooking food on a rack over direct high heat from charcoal, gas or wood, which gives it char "
            "marks and smoky flavor. Barbecue, in the American sense, is the slow, low-temperature, smoky version "
            "used for ribs and brisket."},
    {"term": "smoking", "sense": ["meat", "smoker", "brisket", "ribs", "wood", "bbq", "barbecue", "salmon", "food",
                                  "cook", "cooking", "flavor"],
     "def": "Smoking food is cooking or flavoring it slowly with smoke from smoldering wood like hickory, apple or "
            "mesquite, often at around 110 °C (225 °F) for many hours. It's how brisket, ribs and smoked salmon get "
            "their flavor."},
    {"term": "marinating", "aka": ["marinate", "marinade", "marinated"],
     "def": "Marinating is soaking food, usually meat, fish or tofu, in a seasoned liquid with acid (like citrus or "
            "vinegar), oil and spices before cooking, to add flavor and tenderize it. Fish needs about 30 minutes; "
            "chicken and beef can go a few hours or overnight."},
    {"term": "brining", "aka": ["brine", "brined"],
     "def": "Brining is soaking meat, like turkey, chicken or pork, in salty water for hours before cooking. The salt "
            "helps the meat hold on to moisture, so it stays juicy."},
    {"term": "caramelizing", "aka": ["caramelize", "caramelization", "caramelise", "caramelised onions",
                                     "caramelized onions"],
     "def": "Caramelizing is cooking sugar, or the natural sugars in foods like onions, until it turns golden brown and "
            "nutty-sweet. Caramelized onions take about 30 to 45 minutes over low heat."},
    {"term": "maillard reaction",
     "def": "The Maillard reaction is the browning that happens when proteins and sugars in food react under high "
            "heat, above about 140 °C, creating rich, savory flavors. It's what gives seared steak, toast, roasted "
            "coffee and fresh bread their taste."},
    {"term": "reduction", "aka": ["reduce a sauce", "reducing"],
     "sense": _COOK + ["sauce", "sauces", "wine", "liquid", "thicken"],
     "def": "A reduction is a sauce or liquid simmered uncovered until some of the water evaporates, making it thicker "
            "and its flavor more concentrated, like a balsamic glaze or red wine sauce."},
    {"term": "emulsion", "aka": ["emulsify", "emulsifying"],
     "def": "An emulsion is a smooth mix of two liquids that normally don't combine, like oil and vinegar or oil and "
            "egg yolk. Whisking them together, often with an emulsifier like mustard or egg, makes vinaigrette, "
            "mayonnaise and hollandaise."},
    {"term": "folding", "aka": ["fold in"],
     "sense": ["batter", "egg", "whites", "cream", "baking", "bake", "cake", "mixture", "flour", "recipe", "souffle"],
     "def": "Folding is gently combining a light ingredient, like whipped egg whites or cream, into a heavier one with "
            "a spatula, cutting down through the middle and turning the mixture over so it keeps its air."},
    {"term": "kneading", "aka": ["knead"],
     "def": "Kneading is working dough by pressing, folding and turning it, usually for about 8 to 10 minutes, to "
            "develop gluten so bread becomes stretchy and rises well. It's ready when it's smooth and springs back "
            "when poked."},
    {"term": "proofing", "aka": ["proving", "proof dough"],
     "sense": ["dough", "bread", "yeast", "rise", "baking", "bake", "rising"],
     "def": "Proofing is letting shaped yeast dough rise before baking, so the yeast fills it with gas. Dough is "
            "usually proofed somewhere warm until it has roughly doubled, often 30 to 90 minutes."},
    {"term": "julienne",
     "def": "Julienne is a knife cut that slices food into thin matchsticks, about 3 mm thick and 5 cm long, often used "
            "for carrots, peppers and zucchini in stir-fries and salads."},
    {"term": "dicing", "aka": ["dice", "diced"],
     "sense": _COOK + ["onion", "onions", "cut", "cutting", "knife", "vegetable", "carrots", "potatoes"],
     "def": "Dicing is cutting food into small, even cubes, usually about 0.5 to 2 cm, so it cooks evenly. A recipe "
            "might ask for a small, medium or large dice."},
    {"term": "mincing", "aka": ["mince", "minced"],
     "sense": _COOK + ["garlic", "ginger", "herbs", "onion", "knife", "cut", "chop"],
     "def": "Mincing is chopping food, like garlic, ginger or herbs, as finely as possible, into tiny bits that melt "
            "into a dish. In British English, mince also means ground meat."},
    {"term": "zest", "aka": ["zesting", "citrus zest", "lemon zest", "orange zest"],
     "def": "Zest is the thin, colored outer layer of citrus peel, like lemon or orange, which holds fragrant oils. "
            "Grate it with a microplane, stopping before the bitter white pith, to add bright flavor to baking, "
            "dressings and pasta."},
    {"term": "al dente",
     "def": "Al dente is Italian for \"to the tooth\": pasta (or vegetables) cooked until tender but still slightly "
            "firm in the center when you bite it. Taste a minute or two before the time on the package."},
    {"term": "mise en place",
     "def": "Mise en place is French for \"everything in its place\": measuring, chopping and laying out all your "
            "ingredients and tools before you start cooking. It's how chefs keep calm and avoid burning things."},
    {"term": "sous vide",
     "def": "Sous vide is a cooking method where food is sealed in a bag and cooked in a water bath held at a precise "
            "temperature by an immersion circulator. A steak at 54 °C comes out perfectly medium-rare from edge to "
            "edge, then gets a quick sear."},
    {"term": "tempering", "aka": ["temper"],
     "sense": ["chocolate", "eggs", "egg", "cooking", "baking", "custard", "recipe", "melt", "melting"],
     "def": "In cooking, tempering means slowly raising a delicate ingredient's temperature, like whisking a little hot "
            "milk into eggs so they don't scramble. Tempering chocolate means heating and cooling it so it sets "
            "glossy and snaps cleanly."},
    {"term": "basting", "aka": ["baste"],
     "def": "Basting is spooning or brushing fat, juices or a sauce over food while it cooks, like turkey or roast "
            "chicken, to add flavor and help the outside brown."},
    {"term": "fermentation", "aka": ["fermenting", "fermented food", "fermented foods"],
     "def": "Fermentation is when microbes like yeast or bacteria break down sugars in food, creating acids, gas or "
            "alcohol. It's how bread rises and how yogurt, sauerkraut, kimchi, kombucha and beer are made."},
    {"term": "pickling", "aka": ["pickle"],
     "sense": ["vegetables", "cucumbers", "vinegar", "brine", "jar", "jars", "food", "preserve", "cooking", "onions"],
     "def": "Pickling is preserving food in vinegar or salty brine, which gives it a tangy flavor and lets it keep for "
            "weeks or months. Quick-pickled onions are ready in about 30 minutes."},
    {"term": "canning", "aka": ["home canning"],
     "def": "Canning is preserving food by sealing it in jars and heating them to kill microbes, so it keeps for a "
            "year or more. High-acid foods like jams and pickles use a boiling water bath; low-acid foods need a "
            "pressure canner."},
    # tools
    {"term": "pastry brush", "aka": ["basting brush"],
     "def": "A pastry brush is a small brush with silicone or natural bristles used in baking and cooking to spread "
            "liquids evenly.",
     "use": "A pastry brush is for painting liquids onto food: egg wash on pie crusts and bread for a golden shine, "
            "melted butter between layers of phyllo, syrup over cakes, or oil and marinade onto meat. Silicone ones "
            "are easiest to clean."},
    {"term": "rolling pin",
     "def": "A rolling pin is a smooth cylinder, usually wood or marble, used to flatten dough evenly for pie crusts, "
            "cookies, pastry and pizza.",
     "use": "A rolling pin is used to roll out dough into an even sheet for pie crusts, cookies, pizza, pasta and "
            "pastry; dust it and the counter with flour so the dough doesn't stick."},
    {"term": "whisk",
     "def": "A whisk is a kitchen tool made of looped wires on a handle, used to beat air into eggs and cream and to "
            "mix batters and sauces smoothly without lumps.",
     "use": "A whisk is used to beat eggs, whip cream and egg whites, and mix batters, dressings and sauces until "
            "smooth, adding air and breaking up lumps."},
    {"term": "spatula",
     "def": "A spatula is a flat, flexible kitchen tool. Turners are used to flip pancakes, burgers and eggs, and "
            "rubber or silicone spatulas scrape bowls and fold batters.",
     "use": "A spatula is used to flip foods like pancakes, eggs and burgers (a turner), or to scrape bowls clean and "
            "fold batters (a rubber or silicone spatula)."},
    {"term": "colander",
     "def": "A colander is a bowl-shaped kitchen tool full of holes, used to drain pasta and rinse fruits, vegetables "
            "and beans.",
     "use": "A colander is used to drain pasta and boiled vegetables and to rinse fruit, salad greens, rice or canned "
            "beans under the tap."},
    {"term": "sieve", "aka": ["strainer", "fine mesh strainer", "sifter"],
     "def": "A sieve is a fine mesh strainer used to sift flour and powdered sugar, strain sauces and stocks, and rinse "
            "grains like quinoa."},
    {"term": "mandoline", "aka": ["mandoline slicer", "mandolin slicer"],
     "def": "A mandoline is a slicing tool with a sharp, adjustable blade that cuts vegetables and fruit into very thin, "
            "even slices fast, perfect for potato gratin or cucumber salad. Always use the hand guard; it's easy to "
            "cut yourself."},
    {"term": "microplane", "aka": ["zester", "rasp grater"],
     "def": "A microplane is a long, fine rasp grater for zesting citrus and finely grating hard cheese, garlic, "
            "ginger and nutmeg."},
    {"term": "dutch oven",
     "def": "A Dutch oven is a heavy pot, usually cast iron and often enamel-coated, with a tight lid. It holds heat "
            "evenly, so it's ideal for braises, stews, soups, deep-frying and baking crusty no-knead bread, on the "
            "stove or in the oven."},
    {"term": "cast iron skillet", "aka": ["cast iron pan", "cast iron"],
     "def": "A cast-iron skillet is a heavy iron frying pan that holds heat superbly, great for searing steak, "
            "cornbread and frying. Season it with a thin layer of oil, wash with minimal soap and dry it right away "
            "so it doesn't rust; it can last generations."},
    {"term": "wok",
     "def": "A wok is a deep, round-bottomed pan from China, used for stir-frying, steaming, deep-frying and "
            "smoking. Its shape lets you toss food quickly over very high heat, and carbon steel woks heat up fastest."},
    {"term": "stand mixer", "aka": ["kitchenaid"],
     "def": "A stand mixer is an electric mixer on a stand with a bowl and attachments, a paddle, whisk and dough hook, "
            "that mixes batters, whips cream and kneads bread dough hands-free. KitchenAid is the classic brand."},
    {"term": "hand mixer", "aka": ["electric mixer"],
     "def": "A hand mixer is a small handheld electric mixer with two beaters, good for whipping cream, beating eggs "
            "and mixing cake batter and cookie dough."},
    {"term": "immersion blender", "aka": ["stick blender", "hand blender"],
     "def": "An immersion blender is a handheld stick blender you put straight into the pot or cup, great for pureeing "
            "soups, making smoothies and blending sauces without transferring them."},
    {"term": "meat thermometer", "aka": ["food thermometer", "instant read thermometer"],
     "def": "A meat thermometer measures the inside temperature of food so you know it's safely cooked: chicken is "
            "done at 74 °C (165 °F), and medium-rare beef at about 57 °C (135 °F)."},
    {"term": "chef's knife", "aka": ["chefs knife", "chef knife"],
     "def": "A chef's knife is the all-purpose kitchen knife, usually 20 cm (8 inches) long, with a curved blade for "
            "rocking through herbs and chopping vegetables, meat and fruit. A sharp one is safer than a dull one."},
    {"term": "cutting board", "aka": ["chopping board"],
     "def": "A cutting board is a flat board of wood, plastic or bamboo to chop food on, protecting your counter and "
            "your knife's edge. Keep separate boards for raw meat and for produce."},
    {"term": "baking sheet", "aka": ["sheet pan", "baking tray", "cookie sheet"],
     "def": "A baking sheet is a flat metal pan for baking cookies and roasting vegetables. A rimmed sheet pan holds "
            "juices, and lining it with parchment saves cleanup."},
    {"term": "parchment paper", "aka": ["baking paper"],
     "def": "Parchment paper is a nonstick, heat-resistant paper used to line baking sheets and cake pans, so food "
            "doesn't stick and cleanup is easy. It's oven-safe up to about 220 to 230 °C (425 to 450 °F)."},
    {"term": "springform pan", "aka": ["springform", "springform tin", "spring form pan"],
     "def": "A springform pan is a round cake pan with a removable base and a side that unlatches with a clamp, so you "
            "can release delicate cakes like cheesecake and tortes without turning them upside down. Wrap the outside "
            "in foil if you bake it in a water bath, since the seam can leak.",
     "use": "A springform pan is used for cakes you can't flip out of a pan, like cheesecake, tortes, mousse cakes and "
            "deep-dish quiche: unclip the side and lift it away, leaving the cake on the base. Wrap it in foil for a "
            "water bath, since the seam can leak."},
    {"term": "roasting pan", "aka": ["roasting tin", "roaster pan"],
     "def": "A roasting pan is a large, sturdy pan with low sides, often with a rack, for roasting turkeys, chickens "
            "and big cuts of meat. The rack lifts the meat so hot air circulates, and the drippings collect "
            "underneath for gravy.",
     "use": "A roasting pan is used to roast turkey, whole chickens, hams and large joints of meat, usually on a rack "
            "so the heat circulates and the drippings collect below for gravy. It's also handy for big batches of "
            "roasted vegetables or lasagna."},
    {"term": "double boiler", "aka": ["bain marie", "bain-marie"],
     "def": "A double boiler is a heatproof bowl or pan set over a pot of barely simmering water, so steam heats the "
            "food gently. It's used to melt chocolate and to make custards, hollandaise and other delicate sauces "
            "without scorching them; a heatproof bowl over a saucepan works the same way."},
    {"term": "ghee", "aka": ["clarified butter"],
     "def": "Ghee is butter simmered until the milk solids brown and are strained out, leaving a golden fat with a "
            "nutty flavor and a high smoke point, about 250 °C (480 °F). It's a staple of Indian cooking for frying "
            "spices, curries and dal, and it keeps for months without refrigeration."},
    {"term": "shallot", "aka": ["shallots"],
     "def": "A shallot is a small, mild member of the onion family with coppery skin that grows in clusters of cloves "
            "like garlic. It tastes sweeter and more delicate than onion, so it's great raw in vinaigrettes or "
            "cooked into pan sauces; one shallot gives about 2 tablespoons chopped."},
    {"term": "ramekin",
     "def": "A ramekin is a small, round ceramic dish, used for baking individual desserts like crème brûlée and "
            "soufflés, or for serving dips and sauces."},
    {"term": "mortar and pestle",
     "def": "A mortar and pestle is a heavy bowl (the mortar) and a club-shaped tool (the pestle) used to crush and "
            "grind spices, herbs and garlic into pastes and powders, as in pesto or guacamole."},
    {"term": "piping bag", "aka": ["pastry bag", "icing bag"],
     "def": "A piping bag is a cone-shaped bag fitted with a nozzle, used to squeeze frosting, cream, dough or fillings "
            "into neat shapes, like swirls on cupcakes."},
    # baking and ingredients
    {"term": "baking soda", "aka": ["bicarbonate of soda", "sodium bicarbonate", "bicarb"],
     "def": "Baking soda (sodium bicarbonate) is a leavening agent that makes baked goods rise when it reacts with an "
            "acid like buttermilk, yogurt or lemon juice, releasing carbon dioxide bubbles. It's about four times "
            "stronger than baking powder."},
    {"term": "baking powder",
     "def": "Baking powder is a leavening agent that contains baking soda plus a dry acid, so it makes cakes, muffins "
            "and pancakes rise as soon as it gets wet and again in the oven's heat. Use about 1 teaspoon per cup of "
            "flour."},
    {"term": "yeast",
     "def": "Yeast is a tiny living fungus that eats sugar and gives off carbon dioxide gas, which makes bread dough "
            "rise, and alcohol, which is how beer and wine are made. Bakers use active dry, instant or fresh yeast."},
    {"term": "sourdough", "aka": ["sourdough starter", "starter"],
     "sense": ["bread", "baking", "bake", "yeast", "flour", "dough", "sourdough", "loaf", "feed", "feeding"],
     "def": "Sourdough is bread leavened by a starter, a fermented mix of flour and water full of wild yeast and "
            "bacteria, instead of commercial yeast. It gives a tangy flavor and chewy crust, and the starter is fed "
            "with fresh flour and water to keep it alive."},
    {"term": "roux",
     "def": "A roux is equal parts fat (usually butter) and flour cooked together and used to thicken sauces, soups "
            "and gravies. A white roux cooked 2 minutes is the base of béchamel; cooked longer to dark brown, it "
            "flavors Cajun gumbo."},
    {"term": "bechamel", "aka": ["béchamel", "bechamel sauce", "white sauce"],
     "def": "Béchamel is a classic French white sauce made by whisking milk into a roux of butter and flour, seasoned "
            "with salt and nutmeg. It's the base of lasagna, mac and cheese and croque monsieur."},
    {"term": "egg wash",
     "def": "An egg wash is a beaten egg, sometimes with a splash of milk or water, brushed onto pastry or bread before "
            "baking to give it a shiny, golden-brown finish and help toppings like seeds stick."},
    {"term": "buttermilk",
     "def": "Buttermilk is a tangy, slightly thick fermented milk used in baking pancakes, biscuits and fried chicken "
            "batter. No buttermilk? Stir a tablespoon of lemon juice or vinegar into a cup of milk and let it sit "
            "for 5 minutes."},
    {"term": "umami",
     "def": "Umami is the savory, meaty fifth basic taste, alongside sweet, salty, sour and bitter. It comes from "
            "glutamates in foods like Parmesan, mushrooms, tomatoes, soy sauce and miso."},
    {"term": "stock", "aka": ["broth"],
     "sense": _COOK + ["soup", "soups", "bones", "chicken", "beef", "vegetable", "simmer", "gravy", "risotto"],
     "def": "Stock is a flavorful liquid made by simmering bones, vegetables and herbs for hours, the base of soups, "
            "sauces and risotto. Broth is similar but usually made with meat and seasoned to sip on its own."},
    {"term": "vinaigrette",
     "def": "A vinaigrette is a salad dressing made by whisking oil and vinegar, usually 3 parts oil to 1 part vinegar, "
            "with salt, pepper and often mustard to help them blend."},
    {"term": "pesto",
     "def": "Pesto is an Italian sauce from Genoa made by blending fresh basil, garlic, pine nuts, Parmesan and olive "
            "oil. It's classic tossed with pasta and great on sandwiches and pizza."},
    {"term": "aioli",
     "def": "Aioli is a garlicky Mediterranean sauce, originally just garlic and olive oil pounded together; today it "
            "usually means garlic mayonnaise. It's great with fries, seafood and sandwiches."},
    {"term": "hummus", "aka": ["houmous"],
     "def": "Hummus is a creamy Middle Eastern dip of blended chickpeas, tahini (sesame paste), lemon juice, garlic and "
            "olive oil. It's great with pita, vegetables or in wraps, and packed with protein and fiber."},
    {"term": "tahini",
     "def": "Tahini is a smooth paste made from ground sesame seeds, used in hummus, baba ganoush, dressings and sweets "
            "like halva."},
    {"term": "tofu", "aka": ["bean curd"],
     "def": "Tofu is a protein-rich food made from soy milk that's curdled and pressed into blocks, a bit like making "
            "cheese. It soaks up flavors from marinades; press out water first and pan-fry or bake it for crispy "
            "edges."},
    {"term": "tempeh",
     "def": "Tempeh is a firm, nutty cake of fermented soybeans from Indonesia. It has more protein and fiber than tofu "
            "and is great sliced and pan-fried or crumbled into stir-fries."},
    {"term": "seitan",
     "def": "Seitan is a chewy, meaty plant protein made from wheat gluten, used in vegetarian dishes like stir-fries "
            "and sandwiches. It's not suitable for anyone avoiding gluten."},
    {"term": "quinoa",
     "def": "Quinoa is a seed from the Andes cooked and eaten like a grain. It's a complete protein, naturally "
            "gluten-free and cooks in about 15 minutes; rinse it first to remove its bitter coating."},
    {"term": "couscous",
     "def": "Couscous is tiny steamed balls of semolina wheat from North Africa. Most store-bought couscous is ready in "
            "5 minutes: just pour boiling water over it, cover and fluff with a fork."},
    {"term": "miso",
     "def": "Miso is a salty, savory Japanese paste of fermented soybeans, used in miso soup, glazes, marinades and "
            "dressings. White miso is milder and sweeter; red miso is stronger."},
    {"term": "kimchi",
     "def": "Kimchi is a Korean side dish of fermented vegetables, usually napa cabbage and radish, with chili, garlic, "
            "ginger and fish sauce. It's tangy, spicy and full of probiotics."},
    {"term": "sauerkraut",
     "def": "Sauerkraut is finely shredded cabbage fermented with salt until tangy, a traditional German food. Raw, "
            "unpasteurized sauerkraut is rich in probiotics."},
    {"term": "kombucha",
     "def": "Kombucha is a fizzy, slightly sour fermented tea made by adding a culture of bacteria and yeast (a SCOBY) "
            "to sweet tea. It contains probiotics and a trace of alcohol."},
    {"term": "kefir",
     "def": "Kefir is a tangy fermented milk drink, like a thin drinkable yogurt, made with kefir grains of bacteria "
            "and yeast. It's packed with probiotics."},
    {"term": "matcha",
     "def": "Matcha is finely ground powder of specially grown Japanese green tea leaves. You whisk it into hot water "
            "or milk, so you consume the whole leaf, giving a grassy flavor and a steadier caffeine lift than coffee."},
    {"term": "espresso",
     "def": "Espresso is strong, concentrated coffee made by forcing hot water through finely ground coffee under high "
            "pressure, served in small shots of about 30 ml. It's the base of lattes, cappuccinos and Americanos."},
    {"term": "latte", "aka": ["caffe latte", "café latte"],
     "def": "A latte is a coffee drink of espresso with lots of steamed milk and a thin layer of foam. It's milder and "
            "creamier than a cappuccino."},
    {"term": "cappuccino",
     "def": "A cappuccino is an Italian coffee drink of espresso topped with equal parts steamed milk and thick milk "
            "foam, often dusted with cocoa. It's stronger and foamier than a latte."},
    {"term": "americano", "aka": ["caffe americano"],
     "def": "An Americano is espresso diluted with hot water, giving a drink similar in strength to drip coffee but "
            "with espresso's flavor."},
    {"term": "cold brew", "aka": ["cold brew coffee"],
     "def": "Cold brew is coffee made by steeping coarse grounds in cold water for 12 to 24 hours, then straining. It's "
            "smoother and less acidic than hot coffee poured over ice."},
    {"term": "bubble tea", "aka": ["boba", "boba tea", "pearl milk tea"],
     "def": "Bubble tea, or boba, is a Taiwanese drink of sweetened tea, usually with milk, served with chewy tapioca "
            "pearls you suck up through a wide straw."},
    {"term": "smoothie",
     "def": "A smoothie is a thick blended drink of fruit, often with yogurt, milk or juice, and sometimes vegetables, "
            "nuts or protein powder. Frozen fruit makes it cold and creamy without ice."},
    # dishes and cuisines
    {"term": "sushi",
     "def": "Sushi is a Japanese dish of vinegared rice combined with fillings or toppings like raw fish, seafood, "
            "vegetables or egg. Maki are rolls wrapped in seaweed, nigiri are hand-pressed rice topped with fish, and "
            "sashimi is sliced raw fish without rice."},
    {"term": "sashimi",
     "def": "Sashimi is thinly sliced, very fresh raw fish or seafood, like salmon or tuna, served without rice, "
            "usually with soy sauce, wasabi and pickled ginger."},
    {"term": "ramen",
     "def": "Ramen is a Japanese noodle soup of wheat noodles in a rich broth, flavored with soy, miso, salt or pork "
            "bone (tonkotsu), topped with things like sliced pork, a soft egg, green onions and seaweed."},
    {"term": "pho", "no_plural": True,
     "def": "Pho is a Vietnamese noodle soup of rice noodles in a fragrant beef or chicken broth spiced with star "
            "anise, cinnamon and ginger, served with fresh herbs, bean sprouts, lime and chili."},
    {"term": "pad thai",
     "def": "Pad thai is Thailand's famous stir-fried rice noodle dish with egg, tofu or shrimp, bean sprouts and "
            "peanuts, in a sweet-sour tamarind sauce, served with lime."},
    {"term": "curry",
     "def": "Curry is a broad name for dishes with a spiced sauce, from India, Thailand, Japan and beyond. Indian "
            "curries often build on onions, garlic, ginger and spices like cumin and turmeric, while Thai curries "
            "use coconut milk and curry paste."},
    {"term": "biryani",
     "def": "Biryani is a fragrant South Asian rice dish layered with spiced meat (or vegetables), saffron and fried "
            "onions, slowly cooked so the rice soaks up the flavors."},
    {"term": "dim sum",
     "def": "Dim sum is a Cantonese tradition of small dishes, like dumplings, buns and rolls, served in steamer "
            "baskets with tea, often for brunch. Har gow (shrimp dumplings) and char siu bao (pork buns) are "
            "favorites."},
    {"term": "dumpling", "aka": ["dumplings"], "no_plural": True,
     "def": "Dumplings are pieces of dough wrapped around a filling, like meat, vegetables or sweets, then boiled, "
            "steamed or fried. Chinese jiaozi, Japanese gyoza, Polish pierogi and Nepali momo are all dumplings."},
    {"term": "tapas",
     "def": "Tapas are small Spanish dishes, like patatas bravas, garlic shrimp, croquetas and olives, shared with "
            "drinks. Going from bar to bar for tapas is a classic Spanish evening."},
    {"term": "paella",
     "def": "Paella is a Spanish rice dish from Valencia, cooked in a wide, shallow pan with saffron, olive oil and "
            "ingredients like chicken, rabbit, seafood or vegetables. The crispy rice at the bottom, the socarrat, "
            "is the best part."},
    {"term": "gazpacho",
     "def": "Gazpacho is a chilled Spanish soup of blended raw tomatoes, peppers, cucumber, garlic, olive oil and "
            "vinegar, perfect for hot summer days."},
    {"term": "risotto",
     "def": "Risotto is a creamy Italian rice dish made by slowly stirring hot stock into short-grain rice like Arborio, "
            "a ladle at a time, until it's tender and silky, then finishing with butter and Parmesan."},
    {"term": "gnocchi",
     "def": "Gnocchi are small, soft Italian dumplings, usually made from potato and flour, boiled until they float and "
            "served with butter and sage, tomato sauce or pesto."},
    {"term": "lasagna", "aka": ["lasagne"],
     "def": "Lasagna is an Italian baked dish of wide, flat pasta sheets layered with meat or vegetable sauce, béchamel "
            "or ricotta, and cheese."},
    {"term": "carbonara",
     "def": "Carbonara is a Roman pasta dish of spaghetti tossed with eggs, Pecorino Romano cheese, cured pork "
            "(guanciale) and black pepper. The eggs make a creamy sauce off the heat, with no cream."},
    {"term": "bruschetta",
     "def": "Bruschetta is an Italian appetizer of grilled bread rubbed with garlic and drizzled with olive oil, often "
            "topped with diced tomatoes, basil and salt."},
    {"term": "tiramisu",
     "def": "Tiramisu is an Italian dessert of ladyfinger biscuits dipped in espresso, layered with a mascarpone and "
            "egg cream, and dusted with cocoa. The name means \"pick me up.\""},
    {"term": "gelato",
     "def": "Gelato is Italian ice cream. It has more milk and less cream than American ice cream and is churned slowly "
            "with less air, making it denser and more intensely flavored, and it's served slightly warmer."},
    {"term": "croissant",
     "def": "A croissant is a flaky, buttery French pastry shaped like a crescent, made by folding butter into yeasted "
            "dough many times so it bakes into dozens of thin layers."},
    {"term": "baguette",
     "def": "A baguette is a long, thin French bread with a crisp crust and an airy, chewy inside, best eaten the day "
            "it's baked."},
    {"term": "crepe", "aka": ["crêpe", "crepes"],
     "def": "A crêpe is a very thin French pancake made from a runny batter, filled with sweet fillings like Nutella "
            "and banana or savory ones like ham, egg and cheese."},
    {"term": "quiche",
     "def": "Quiche is a French savory tart with a pastry crust filled with a baked custard of eggs and cream, plus "
            "ingredients like bacon and cheese (quiche Lorraine) or spinach."},
    {"term": "ratatouille",
     "def": "Ratatouille is a Provençal French stew of summer vegetables, like eggplant, zucchini, peppers, tomatoes and "
            "onions, cooked slowly with olive oil, garlic and herbs."},
    {"term": "charcuterie", "aka": ["charcuterie board"],
     "def": "Charcuterie is cured and prepared meats, like salami, prosciutto and pâté. A charcuterie board arranges "
            "them with cheeses, crackers, fruit, nuts and pickles for sharing."},
    {"term": "fondue",
     "def": "Fondue is a Swiss dish of melted cheese, often with white wine and garlic, kept warm in a pot at the "
            "table. Diners dip bread cubes on long forks; chocolate fondue is the dessert version."},
    {"term": "tacos", "aka": ["taco"], "no_plural": True,
     "def": "Tacos are a Mexican dish of soft corn or flour tortillas folded around fillings, like grilled meat, "
            "fish, beans or vegetables, topped with salsa, onion, cilantro and lime. Al pastor and carnitas are "
            "classics."},
    {"term": "burrito",
     "def": "A burrito is a large flour tortilla wrapped around fillings like rice, beans, meat, cheese, salsa and sour "
            "cream, a Mexican-American favorite."},
    {"term": "enchiladas", "aka": ["enchilada"], "no_plural": True,
     "def": "Enchiladas are Mexican corn tortillas rolled around a filling, like chicken, cheese or beans, covered in a "
            "chili sauce and baked with cheese."},
    {"term": "guacamole",
     "def": "Guacamole is a Mexican dip of mashed avocado with lime juice, salt, onion, cilantro and chili. Pressing "
            "plastic wrap right onto its surface stops it browning."},
    {"term": "salsa", "sense": ["dip", "chips", "tomato", "tomatoes", "food", "mexican", "sauce", "spicy", "tacos",
                                "recipe", "eat"],
     "def": "Salsa is a Mexican sauce, usually of chopped tomatoes, onion, chili, cilantro and lime, eaten with chips "
            "or spooned over tacos. Salsa verde uses tomatillos instead of tomatoes."},
    {"term": "salsa", "sense": ["dance", "dancing", "dances", "music", "class", "classes", "latin"],
     "def": "Salsa is a lively partner dance and music style with Cuban and Puerto Rican roots, developed in New York in "
            "the 1960s and 70s. Its basic step is quick-quick-slow over eight counts."},
    {"term": "falafel",
     "def": "Falafel are crispy Middle Eastern fritters made from ground chickpeas or fava beans with herbs and spices, "
            "deep-fried and often served in pita with salad and tahini sauce."},
    {"term": "shawarma",
     "def": "Shawarma is Middle Eastern spiced meat, like chicken, lamb or beef, stacked on a vertical rotisserie, "
            "slow-roasted and shaved off in thin slices, then wrapped in flatbread with garlic sauce and pickles."},
    {"term": "kebab", "aka": ["kabob", "kebabs"],
     "def": "A kebab is grilled meat, often on skewers, from Middle Eastern and Turkish cooking. Shish kebabs are "
            "skewered chunks of meat and vegetables, and doner kebab is meat sliced from a rotating spit."},
    {"term": "baklava",
     "def": "Baklava is a sweet pastry of many paper-thin layers of phyllo dough filled with chopped nuts, baked and "
            "soaked in honey or syrup, popular in Turkey, Greece and the Middle East."},
    {"term": "poke", "aka": ["poke bowl", "poké"],
     "sense": ["bowl", "bowls", "fish", "tuna", "salmon", "hawaii", "hawaiian", "food", "rice", "eat", "raw"],
     "def": "Poke is a Hawaiian dish of cubed raw fish, usually tuna or salmon, marinated in soy sauce and sesame oil, "
            "served over rice with toppings like avocado, seaweed and edamame."},
    {"term": "brunch",
     "def": "Brunch is a late-morning meal combining breakfast and lunch, usually on weekends, with dishes like eggs "
            "Benedict, pancakes, avocado toast and mimosas."},
    {"term": "eggs benedict",
     "def": "Eggs Benedict is a brunch dish of a toasted English muffin topped with ham or Canadian bacon, a poached "
            "egg and buttery hollandaise sauce."},
    {"term": "street food",
     "def": "Street food is ready-to-eat food sold by vendors at stalls, carts and food trucks, like tacos in Mexico "
            "City, pad thai in Bangkok or hot dogs in New York. It's usually cheap, quick and very local."},
    {"term": "comfort food",
     "def": "Comfort food is warm, familiar food that makes you feel good, often tied to childhood, like mac and "
            "cheese, chicken soup, mashed potatoes or grilled cheese with tomato soup."},
    {"term": "fusion cuisine", "aka": ["fusion food", "fusion"],
     "sense": ["food", "cuisine", "restaurant", "dish", "dishes", "cooking", "flavors", "korean", "mexican",
               "japanese"],
     "def": "Fusion cuisine blends ingredients and techniques from different food cultures, like Korean barbecue tacos, "
            "sushi burritos or ramen burgers."},
    {"term": "farm to table", "aka": ["farm-to-table"],
     "def": "Farm-to-table means restaurants or home cooks sourcing ingredients directly from local farms, so food is "
            "fresh, seasonal and traceable."},
    {"term": "food truck",
     "def": "A food truck is a vehicle fitted with a kitchen that sells meals on the street or at events, from tacos "
            "and burgers to Korean barbecue and crêpes."},
    {"term": "meal prep", "aka": ["meal prepping"],
     "def": "Meal prep means cooking or preparing meals and snacks ahead of time, often on a Sunday, and portioning "
            "them into containers for the week. It saves time and money and makes healthy eating easier."},
    {"term": "meal kit", "aka": ["meal kits", "meal kit delivery"], "no_plural": True,
     "def": "A meal kit is a box of pre-measured ingredients and recipe cards delivered to your door, like HelloFresh "
            "or Blue Apron, so you can cook a set number of meals without planning or shopping."},
    # eating styles
    {"term": "vegan", "aka": ["veganism", "vegan diet"],
     "def": "A vegan diet excludes all animal products, meat, fish, dairy, eggs and usually honey, built instead on "
            "vegetables, fruit, grains, beans, nuts and seeds. Vegans should take vitamin B12, the one nutrient "
            "plants don't supply."},
    {"term": "vegetarian", "aka": ["vegetarianism", "vegetarian diet"],
     "def": "A vegetarian diet leaves out meat and fish but usually includes eggs and dairy. Beans, lentils, tofu, eggs "
            "and dairy provide protein."},
    {"term": "pescatarian", "aka": ["pescetarian"],
     "def": "A pescatarian eats fish and seafood but no other meat, along with vegetables, grains and often dairy and "
            "eggs."},
    {"term": "flexitarian",
     "def": "A flexitarian eats a mostly plant-based diet but has meat or fish occasionally, a flexible way to cut back "
            "on meat."},
    {"term": "plant based diet", "aka": ["plant based", "plant-based", "plant-based diet", "plant based eating"],
     "def": "A plant-based diet focuses on foods from plants, like vegetables, fruit, whole grains, beans, nuts and "
            "seeds. Some people who follow it are fully vegan, while others still eat small amounts of meat, fish or "
            "dairy."},
    {"term": "keto diet", "aka": ["keto", "ketogenic diet", "ketosis"],
     "def": "The keto (ketogenic) diet is very low in carbs, usually under 50 grams a day, and high in fat, so the body "
            "burns fat for fuel (ketosis). It cuts bread, pasta, sugar and most fruit; talk to a doctor first if you "
            "have health conditions."},
    {"term": "paleo diet", "aka": ["paleo"],
     "def": "The paleo diet is based on foods people might have eaten as hunter-gatherers: meat, fish, eggs, "
            "vegetables, fruit, nuts and seeds, with no grains, dairy, legumes, sugar or processed foods."},
    {"term": "mediterranean diet",
     "def": "The Mediterranean diet is based on the traditional eating habits of countries like Greece and Italy: lots "
            "of vegetables, fruit, whole grains, beans, nuts, olive oil and fish, with little red meat and sugar. It's "
            "one of the best-studied diets for heart health."},
    {"term": "intermittent fasting", "aka": ["16 8 fasting", "16:8 fasting", "time restricted eating"],
     "def": "Intermittent fasting means cycling between periods of eating and fasting, like the popular 16:8 method: "
            "eat within an 8-hour window, such as noon to 8 p.m., and fast for 16 hours."},
    {"term": "gluten free", "aka": ["gluten-free", "gluten free diet"],
     "def": "Gluten-free means without gluten, the protein in wheat, barley and rye. A gluten-free diet is essential "
            "for people with celiac disease, using foods like rice, potatoes, corn, quinoa and certified gluten-free "
            "oats."},
    {"term": "organic food", "aka": ["organic", "organic foods"],
     "def": "Organic food is grown without synthetic pesticides, chemical fertilizers or GMOs, and organic meat comes "
            "from animals raised without routine antibiotics or growth hormones. Look for a certified organic label."},
    {"term": "gmo", "aka": ["gmos", "genetically modified", "genetically modified food", "genetically modified foods"],
     "def": "A GMO (genetically modified organism) is a plant or animal whose DNA has been changed in a lab, for example "
            "corn made resistant to pests. Major scientific bodies consider approved GM foods safe to eat."},
    {"term": "superfood bowl", "aka": ["acai bowl", "açaí bowl", "smoothie bowl"],
     "def": "An açaí bowl is a thick smoothie of frozen açaí berries blended with banana and other fruit, served in a "
            "bowl and topped with granola, fresh fruit, coconut and honey."},

    # cuisines
    {"term": "japanese cuisine", "aka": ["japanese food", "japanese cooking"],
     "def": "Japanese cuisine is built on rice, seafood, soy, seasonal vegetables and dashi, a savory broth of kelp and "
            "bonito flakes. Famous dishes include sushi, ramen, tempura, miso soup, udon and teriyaki, and meals "
            "focus on fresh ingredients and beautiful presentation."},
    {"term": "italian cuisine", "aka": ["italian food", "italian cooking"],
     "def": "Italian cuisine centers on simple, high-quality ingredients: pasta, tomatoes, olive oil, garlic, basil, "
            "cheeses like Parmesan and mozzarella, and cured meats. It's very regional, from Neapolitan pizza and Roman "
            "carbonara to risotto in the north."},
    {"term": "mexican cuisine", "aka": ["mexican food", "mexican cooking"],
     "def": "Mexican cuisine is based on corn, beans and chilies, with tortillas, avocado, tomatoes, lime and cilantro. "
            "Classics include tacos, tamales, enchiladas, mole sauce, pozole and guacamole, and it's on UNESCO's list "
            "of cultural heritage."},
    {"term": "chinese cuisine", "aka": ["chinese food", "chinese cooking"],
     "def": "Chinese cuisine is hugely varied by region: Cantonese dim sum, fiery Sichuan dishes with numbing "
            "peppercorns, Beijing's Peking duck and Shanghai's soup dumplings. Rice, noodles, soy sauce, ginger, "
            "garlic and stir-frying in a wok are common threads."},
    {"term": "indian cuisine", "aka": ["indian food", "indian cooking"],
     "def": "Indian cuisine is known for its layered spices, like cumin, coriander, turmeric, cardamom and garam "
            "masala, and its many vegetarian dishes. Favorites include curries, dal, biryani, tandoori chicken, "
            "samosas and breads like naan and roti."},
    {"term": "thai cuisine", "aka": ["thai food", "thai cooking"],
     "def": "Thai cuisine balances sweet, sour, salty, spicy and bitter flavors, using lemongrass, lime, chili, fish "
            "sauce, basil and coconut milk. Popular dishes include pad thai, green curry, tom yum soup and mango "
            "sticky rice."},
    {"term": "french cuisine", "aka": ["french food", "french cooking"],
     "def": "French cuisine is famous for its techniques and sauces, butter, cheese, wine and bread. Classic dishes "
            "include coq au vin, beef bourguignon, ratatouille, quiche, croissants and crème brûlée, and many cooking "
            "terms come from French."},
    {"term": "greek cuisine", "aka": ["greek food", "greek cooking"],
     "def": "Greek cuisine is Mediterranean cooking with lots of olive oil, vegetables, lemon, herbs like oregano, feta "
            "cheese and seafood. Favorites include moussaka, souvlaki, spanakopita, Greek salad, tzatziki and "
            "baklava."},
    {"term": "korean cuisine", "aka": ["korean food", "korean cooking"],
     "def": "Korean cuisine is bold and savory, built on rice, fermented foods like kimchi and gochujang chili paste, "
            "garlic and sesame. Popular dishes include Korean barbecue, bibimbap, bulgogi, tteokbokki and "
            "japchae, served with many small side dishes called banchan."},
    {"term": "spanish cuisine", "aka": ["spanish food", "spanish cooking"],
     "def": "Spanish cuisine is Mediterranean cooking rich in olive oil, garlic, seafood, peppers and cured ham like "
            "jamón ibérico. Famous dishes include paella, tapas, gazpacho, tortilla española (potato omelet) and "
            "churros with chocolate."},
    {"term": "vietnamese cuisine", "aka": ["vietnamese food"],
     "def": "Vietnamese cuisine is fresh and herby, balancing salty fish sauce, lime, chili and sugar. Favorites "
            "include pho noodle soup, banh mi sandwiches, fresh spring rolls and bun cha grilled pork with noodles."},
    {"term": "middle eastern cuisine", "aka": ["middle eastern food", "lebanese food", "lebanese cuisine"],
     "def": "Middle Eastern cuisine features chickpeas, lentils, olive oil, lemon, garlic, sesame and spices like "
            "cumin and sumac. Dishes include hummus, falafel, shawarma, tabbouleh, kebabs and flatbreads."},
    {"term": "american cuisine", "aka": ["american food"],
     "def": "American cuisine blends influences from immigrants and regions: burgers, hot dogs and barbecue, Southern "
            "fried chicken and biscuits, Tex-Mex, New England clam chowder, Cajun gumbo and apple pie."},
    {"term": "cuisine",
     "def": "A cuisine is a style of cooking tied to a country, region or culture, with its own ingredients, "
            "techniques and dishes, like Italian, Japanese or Mexican cuisine."},
    # more foods and drinks
    {"term": "rice cakes", "aka": ["rice cake", "puffed rice cakes"], "no_plural": True,
     "def": "Rice cakes are light, crunchy discs of puffed rice pressed together, about 35 calories each. On their own "
            "they're low in protein and fiber, so top them with peanut butter and banana, avocado, hummus or cottage "
            "cheese for a more filling snack; in Korean cooking, rice cakes (tteok) are chewy cylinders instead."},
    {"term": "granola",
     "def": "Granola is a crunchy mix of rolled oats, nuts and seeds baked with honey or syrup and oil, often with "
            "dried fruit. It's great with yogurt or milk, though store-bought versions can be high in sugar."},
    {"term": "oatmeal", "aka": ["porridge", "overnight oats"],
     "def": "Oatmeal, or porridge, is oats cooked with water or milk into a creamy hot cereal. Overnight oats skip the "
            "cooking: soak oats in milk or yogurt in the fridge overnight. Both are rich in filling fiber."},
    {"term": "greek yogurt", "aka": ["greek yoghurt", "strained yogurt"],
     "def": "Greek yogurt is yogurt strained to remove much of the liquid whey, making it thick, tangy and about twice "
            "as high in protein as regular yogurt."},
    {"term": "edamame",
     "def": "Edamame are young green soybeans, usually steamed in the pod and sprinkled with salt. They're a protein-"
            "rich snack popular in Japanese restaurants."},
    {"term": "avocado toast",
     "def": "Avocado toast is toasted bread topped with mashed avocado, salt, pepper and often lemon, chili flakes, a "
            "poached egg or tomatoes, a popular breakfast and brunch dish."},
    {"term": "trail mix",
     "def": "Trail mix is a snack of nuts, seeds and dried fruit, often with chocolate pieces, handy for hiking because "
            "it's light, filling and full of energy."},
    {"term": "jerky", "aka": ["beef jerky"],
     "def": "Jerky is lean meat, usually beef, sliced thin, marinated and dried, making a chewy, protein-packed snack "
            "that keeps for months."},
    {"term": "hors d'oeuvres", "aka": ["hors d oeuvres", "appetizers", "appetizer", "starters"], "no_plural": True,
     "def": "Hors d'oeuvres, or appetizers, are small bites served before a meal or at parties, like bruschetta, "
            "stuffed mushrooms, shrimp cocktail or cheese and crackers."},
    {"term": "mocktail", "aka": ["mocktails", "virgin cocktail"],
     "def": "A mocktail is an alcohol-free mixed drink made to taste like a cocktail, using juices, sparkling water, "
            "herbs and syrups, like a virgin mojito."},
    {"term": "herbal tea", "aka": ["herbal teas", "tisane"],
     "def": "Herbal tea is an infusion of herbs, flowers, fruit or spices rather than tea leaves, like chamomile, "
            "peppermint, rooibos and ginger. Most are naturally caffeine-free, and chamomile is a classic before "
            "bed."},
    {"term": "green tea",
     "def": "Green tea is made from tea leaves that are heated soon after picking so they don't oxidize, keeping a "
            "fresh, grassy flavor. It has about a third of the caffeine of coffee and is rich in antioxidants."},
    {"term": "electrolyte drink", "aka": ["sports drink", "sports drinks"],
     "def": "A sports drink contains water, sugar and electrolytes like sodium and potassium to replace what you lose "
            "in sweat. It helps during long or hot workouts over about an hour; for shorter ones, water is enough."},
]
