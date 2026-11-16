"""Cooking and food pairs: baking ingredients, fats and oils, cooking methods, cookware and
appliances, dairy, produce, dishes, cuisines, diets, coffee, tea and drinks."""

PAIRS = [
    {"id": "baking.butter_margarine",
     "sides": [["butter"], ["margarine", "marg", "spread", "vegan butter", "plant butter"]],
     "answer": "Butter is churned cream, so it's a natural dairy fat with richer flavor that browns "
               "beautifully, though it's high in saturated fat. Margarine is made from vegetable "
               "oils, so it spreads straight from the fridge and has less saturated fat; modern "
               "versions no longer contain trans fats. For baking flavor butter usually wins, and "
               "only use a margarine labeled for baking."},
    {"id": "baking.salted_unsalted_butter",
     "sides": [["salted", "salted butter"], ["unsalted", "unsalted butter"]],
     "also": [["butter"]],
     "answer": "Unsalted butter lets you control exactly how much salt goes into a recipe, which is "
               "why most baking recipes call for it, and it tends to be fresher. Salted butter has "
               "roughly 1/4 teaspoon of salt per stick and tastes better on toast or vegetables. If "
               "you bake with salted butter, cut the recipe's salt by about 1/4 tsp per stick."},
    {"id": "baking.ghee_butter",
     "sides": [["ghee", "clarified butter"], ["butter", "regular butter"]],
     "answer": "Ghee is butter simmered until its water cooks off and the milk solids brown and are "
               "strained out, leaving pure, nutty-tasting butterfat. That gives it a much higher "
               "smoke point, about 250°C (480°F) against about 150°C (300°F) for butter, a long "
               "shelf life without refrigeration, and almost no lactose. It's a staple of Indian "
               "cooking."},
    {"id": "oil.evoo_regular_olive",
     "sides": [["extra virgin", "evoo", "extra virgin olive oil"],
               ["regular olive oil", "regular", "light olive oil", "light", "pure olive oil", "pure",
                "virgin olive oil", "refined olive oil", "normal olive oil"]],
     "also": [["olive", "evoo"]],
     "answer": "Extra virgin olive oil is cold-pressed from fresh olives without heat or chemicals, "
               "so it keeps a fruity, peppery taste and the most antioxidants; it's best for "
               "dressings, drizzling and everyday cooking. Regular or 'light' olive oil is refined "
               "and blended, so it's milder, cheaper and handles higher heat, which suits frying "
               "and baking."},
    {"id": "oil.olive_vegetable",
     "sides": [["olive oil", "extra virgin", "evoo"],
               ["vegetable oil", "canola oil", "canola", "sunflower oil", "rapeseed oil", "corn oil",
                "seed oil", "seed oils"]],
     "answer": "Olive oil, especially extra virgin, has a distinct fruity flavor and is rich in "
               "heart-healthy monounsaturated fats and antioxidants, great for dressings, roasting "
               "and sautéing. Vegetable or canola oil is neutral in taste, cheaper and has a higher "
               "smoke point, so it's better for deep frying, hard searing and baking where you want "
               "no flavor."},
    {"id": "oil.coconut_olive",
     "sides": [["coconut oil"], ["olive oil", "extra virgin olive oil", "evoo"]],
     "answer": "Olive oil is mostly heart-healthy unsaturated fat and is the better everyday choice "
               "for cooking and dressings. Coconut oil is about 80 to 90% saturated fat, solid at "
               "room temperature, with a mild coconut taste that suits baking, curries and dairy-"
               "free recipes, but health experts suggest using it only in moderation."},
    {"id": "method.saute_stir_fry",
     "sides": [["saute", "sauteing", "sauteed", "sauté", "sautéing", "sautéed", "pan fry", "pan frying"],
               ["stir fry", "stir frying", "stir fried", "stir fries"]],
     "answer": "Sautéing uses a little oil in a wide pan over medium-high heat, cooking food in one "
               "layer and moving it occasionally until browned. Stir-frying uses a wok over very "
               "high heat with nonstop tossing, cooking small, evenly cut pieces in a few minutes "
               "so they stay crisp. Both are fast; stir-frying is hotter and quicker."},
    {"id": "method.bake_roast",
     "sides": [["bake", "baking", "baked"], ["roast", "roasting", "roasted"]],
     "not": ["coffee", "beans", "soda", "powder", "bread flour"],
     "answer": "Both cook food in the dry heat of an oven. Roasting usually means higher heat, "
               "around 200°C (400°F) or more, for foods that already have structure, like meat and "
               "vegetables, so the outside browns and crisps. Baking usually means moderate heat "
               "for foods that start as batter or dough and set in the oven, like bread, cakes and "
               "casseroles."},
    {"id": "method.broil_bake",
     "sides": [["broil", "broiling", "broiler", "grill setting"], ["bake", "baking", "baked"]],
     "answer": "Baking surrounds food with hot air from all sides at a set temperature, cooking it "
               "evenly through. Broiling blasts intense direct heat from the top element only, like "
               "an upside-down grill, so it browns, melts or chars the surface in minutes, great "
               "for melting cheese or crisping a gratin. Watch closely: things burn fast under a "
               "broiler."},
    {"id": "method.boil_simmer",
     "sides": [["boil", "boiling", "rolling boil", "boiled"], ["simmer", "simmering", "simmered"]],
     "answer": "Boiling is water at 100°C (212°F) with big, rolling bubbles breaking the surface, used "
               "for pasta and blanching vegetables. Simmering is gentler, around 85 to 95°C (185 to "
               "205°F), with small bubbles rising lazily, used for soups, stews, sauces and stocks "
               "so they cook through without turning tough or cloudy."},
    {"id": "method.braise_stew",
     "sides": [["braise", "braising", "braised"], ["stew", "stewing", "stewed", "stews"]],
     "answer": "Both cook meat slowly in liquid in a covered pot. Braising uses large pieces, like a "
               "pot roast or short ribs, seared first and only partly covered in liquid; stewing "
               "uses bite-sized pieces fully submerged, so you eat it with its broth. Either turns "
               "tough, cheap cuts tender after a few hours at a low simmer."},
    {"id": "method.grill_barbecue",
     "sides": [["grill", "grilling", "grilled"], ["barbecue", "barbecuing", "bbq", "barbeque", "smoking", "smoked", "smoker"]],
     "not": ["gas", "charcoal", "propane", "pan", "pans", "cheese", "sandwich"],
     "answer": "Grilling is hot and fast: cooking burgers, steaks, sausages or vegetables directly "
               "over high heat for minutes. American-style barbecue is low and slow: cooking big, "
               "tough cuts like brisket, ribs or pork shoulder with smoky indirect heat around "
               "110°C (225°F) for hours until tender. In the UK and Australia, 'barbecue' often "
               "just means grilling outdoors."},
    {"id": "oven.convection_conventional",
     "sides": [["convection", "convection oven", "fan oven", "fan assisted", "fan forced", "fan"],
               ["conventional", "conventional oven", "regular oven", "regular", "standard", "standard oven",
                "normal oven"]],
     "also": [["oven", "ovens", "bake", "baking", "setting"]],
     "answer": "A convection (fan) oven blows hot air around the food, so it cooks about 25% faster "
               "and more evenly and browns and crisps better, great for roasting and cookies. A "
               "conventional oven relies on still heat from the elements, which can leave hot spots "
               "but is gentler for delicate cakes and custards. With convection, lower the recipe "
               "temperature by about 15°C (25°F)."},
    {"id": "appliance.air_fryer_oven",
     "sides": [["air fryer", "air fryers", "airfryer", "air frying"], ["oven", "ovens", "convection oven"],
               ["deep fryer", "deep fryers", "deep frying", "deep fry", "deep fried"]],
     "answer": "An air fryer is basically a small, powerful convection oven: a fan blasts hot air "
               "around a basket, so it heats almost instantly and crisps fries, wings and leftovers "
               "fast with little or no oil. A full oven holds much more and suits roasts, baking "
               "and family meals. Compared with deep frying, air-fried food is far less greasy, if "
               "a little less crunchy."},
    {"id": "appliance.slow_pressure_cooker",
     "sides": [["slow cooker", "slow cookers", "crock pot", "crockpot", "crock pots", "crockpots"],
               ["pressure cooker", "pressure cookers", "instant pot", "instapot", "instant pots"]],
     "answer": "A slow cooker simmers food gently for 4 to 10 hours, so you can load it in the "
               "morning and come home to a tender stew. A pressure cooker, like an Instant Pot, "
               "traps steam to cook at higher temperatures, making the same dishes in about a third "
               "of the time, and cooks dried beans in under an hour. Most Instant Pots can slow cook "
               "too."},
    {"id": "appliance.blender_food_processor",
     "sides": [["blender", "blenders", "immersion blender", "stick blender"], ["food processor", "food processors"]],
     "answer": "A blender has a tall jar and fast blades that pull food into a vortex, so it's best "
               "for liquids: smoothies, soups, sauces and crushed ice. A food processor has a wide "
               "bowl and swappable blades and discs, so it's best for drier jobs: chopping onions, "
               "slicing, shredding cheese, pastry or hummus. Choose by whether you mostly drink or "
               "chop."},
    {"id": "appliance.stand_hand_mixer",
     "sides": [["stand mixer", "stand mixers", "kitchenaid"], ["hand mixer", "hand mixers", "electric whisk",
                                                                "handheld mixer"]],
     "answer": "A hand mixer is cheap, light and easy to store, and handles whipped cream, egg whites "
               "and cake batters. A stand mixer is a bigger investment but works hands-free, has a "
               "strong motor for heavy bread and cookie doughs, and takes attachments like pasta "
               "rollers. Bake often or make bread? Get a stand mixer; otherwise a hand mixer is "
               "plenty."},
    {"id": "knife.dice_chop_mince",
     "sides": [["dice", "diced", "dicing"], ["chop", "chopped", "chopping"], ["mince", "minced", "mincing"],
               ["julienne", "julienned"]],
     "not": ["meat", "beef", "pie", "pies"],
     "answer": "Chopping means cutting into rough, roughly bite-sized pieces that don't need to "
               "match. Dicing means neat, even cubes, from about 6 mm (1/4 inch) for small dice up "
               "to 2 cm, so they cook evenly. Mincing is the finest: tiny bits of garlic, ginger or "
               "herbs that melt into a dish. Julienne means thin matchsticks."},
    {"id": "baking.parchment_wax_foil",
     "sides": [["parchment", "parchment paper", "baking paper"], ["wax paper", "waxed paper"],
               ["aluminum foil", "foil", "tin foil", "aluminium foil"]],
     "answer": "Parchment paper is coated with silicone, so it's non-stick and safe in the oven up to "
               "about 220°C (425°F), perfect for lining baking sheets and cake pans. Wax paper is "
               "coated with wax, which melts and can smoke in the oven, so keep it for cold jobs "
               "like wrapping food or rolling dough. Foil handles high heat and the grill, but food "
               "can stick to it."},
    {"id": "dairy.cream_types",
     "sides": [["heavy cream", "heavy whipping cream", "double cream"], ["whipping cream", "light whipping cream"],
               ["half and half", "half n half", "light cream", "single cream"]],
     "answer": "The difference is fat. Heavy cream has at least 36% milk fat, so it whips into stiff, "
               "stable peaks and won't curdle easily in sauces. Whipping cream has 30 to 36%, so it "
               "whips lighter and softer. Half-and-half is about 10 to 18%, half milk and half "
               "cream, and won't whip at all; it's for coffee. UK double cream is around 48%."},
    {"id": "dairy.buttermilk_milk",
     "sides": [["buttermilk"], ["milk", "regular milk", "whole milk"]],
     "answer": "Buttermilk is milk fermented with lactic acid bacteria, so it's thick and tangy, and "
               "its acid reacts with baking soda for fluffy pancakes, biscuits and tender fried "
               "chicken. Regular milk is sweeter and neutral. No buttermilk? Stir 1 tablespoon of "
               "lemon juice or vinegar into a cup of milk and let it sit 5 to 10 minutes."},
    {"id": "baking.yeast_types",
     "sides": [["active dry", "active dry yeast", "dry active", "active yeast"],
               ["instant", "instant yeast", "rapid rise", "quick rise", "fast action", "rapid rise yeast"],
               ["fresh yeast", "cake yeast", "fresh"]],
     "also": [["yeast"]],
     "answer": "Active dry yeast has bigger granules and is traditionally dissolved in warm water "
               "first. Instant (rapid-rise) yeast has finer granules, goes straight into the flour, "
               "and rises a little faster. You can swap them one for one, giving active dry a few "
               "extra minutes to rise. Fresh yeast is moist and perishable; use about two to three "
               "times its dry weight."},
    {"id": "seasoning.salt_types",
     "sides": [["sea salt"], ["table salt", "regular salt", "iodized salt", "normal salt"], ["kosher salt"],
               ["himalayan salt", "pink salt", "himalayan pink salt", "pink himalayan salt"]],
     "answer": "They're all mostly sodium chloride; the difference is crystal size and trace "
               "minerals. Table salt is fine-grained and usually iodized. Kosher salt has big, flaky "
               "crystals that are easy to pinch, so a teaspoon is less salty than table salt. Sea "
               "salt and pink Himalayan salt add trace minerals and crunch, best for finishing "
               "dishes. Health-wise they're about equal."},
    {"id": "sugar.white_brown",
     "sides": [["white sugar", "granulated sugar", "white", "granulated", "caster sugar", "regular sugar"],
               ["brown sugar", "brown", "light brown sugar", "dark brown sugar"]],
     "also": [["sugar", "sugars"]],
     "answer": "Brown sugar is white sugar with some molasses mixed back in, which gives it a caramel "
               "flavor, extra moisture and a soft, clumpy texture. In baking it makes cookies "
               "chewier and moister, while white sugar makes them crisper and spread more. "
               "Nutritionally they're almost identical; light and dark brown differ only in how "
               "much molasses they contain."},
    {"id": "sugar.honey_sugar",
     "sides": [["honey"], ["sugar", "white sugar", "table sugar"]],
     "answer": "Honey is sweeter than sugar, so you need less, and it has traces of antioxidants, but "
               "it's still mostly sugar (fructose and glucose) with slightly more calories per "
               "spoon. In baking, use about 3/4 cup of honey per cup of sugar, cut other liquids by "
               "about 1/4 cup, and lower the oven by 15°C (25°F) since honey browns faster."},
    {"id": "soup.stock_broth",
     "sides": [["stock", "stocks"], ["broth", "broths", "bouillon"]],
     "also": [["chicken", "beef", "vegetable", "soup", "soups", "cooking", "recipe", "recipes", "bone",
               "bones", "broth", "bouillon", "gravy", "risotto"]],
     "not": ["market", "markets", "shares", "invest", "investing"],
     "answer": "Stock is made by simmering bones, often roasted, for hours, so it's rich in gelatin "
               "with a fuller body and little or no salt; it's a base for sauces, gravies and "
               "risottos. Broth is made mainly from meat and vegetables, simmered for less time, and "
               "seasoned so it tastes good on its own as soup. In most recipes you can swap them "
               "freely."},
    {"id": "herb.cilantro_coriander",
     "sides": [["cilantro"], ["coriander"]],
     "answer": "They're the same plant. In the US, 'cilantro' means the fresh leaves and stems and "
               "'coriander' means the dried seeds, which taste warm and citrusy, nothing like the "
               "leaves. In the UK and most other countries, the fresh leaves are also called "
               "coriander. Some people find cilantro tastes soapy, thanks to a gene that affects "
               "smell."},
    {"id": "produce.scallion_green_spring_onion",
     "sides": [["scallion", "scallions"], ["green onion", "green onions"], ["spring onion", "spring onions"]],
     "answer": "Scallions and green onions are the same thing: young onions with a slim white base "
               "and long green tops, used raw or lightly cooked. Spring onions are a bit more "
               "mature, with a small round bulb and a stronger flavor, though in the UK and "
               "Australia 'spring onion' is simply the everyday name for scallions."},
    {"id": "produce.shallot_onion",
     "sides": [["shallot", "shallots"], ["onion", "onions", "red onion", "red onions", "yellow onion",
                                         "yellow onions", "white onion"]],
     "answer": "Shallots are smaller, grow in clusters like garlic, and taste milder and sweeter with "
               "a hint of garlic, so they shine raw in dressings or in delicate sauces. Onions are "
               "bigger, sharper and cheaper, and turn sweet when cooked down. Swap about 3 small "
               "shallots for 1 small onion, but expect a gentler flavor."},
    {"id": "produce.sweet_potato_yam",
     "sides": [["sweet potato", "sweet potatoes"], ["yam", "yams"]],
     "answer": "Most 'yams' in US supermarkets are really orange sweet potatoes; the name was a "
               "marketing label. True yams are a different plant from Africa and Asia, with rough, "
               "bark-like skin and dry, starchy white flesh, and they can grow huge. Sweet potatoes "
               "have smooth skin and moist, sweet flesh, and the orange ones are rich in vitamin A."},
    {"id": "produce.sweet_potato_potato",
     "sides": [["sweet potato", "sweet potatoes"], ["potato", "potatoes", "white potato", "white potatoes",
                                                    "regular potato", "regular potatoes"]],
     "answer": "Both are nutritious, with similar calories. Sweet potatoes are packed with vitamin A "
               "(one gives you more than a day's worth), have a bit more fiber and taste sweeter. "
               "Regular potatoes have more potassium and slightly more protein. How you cook them "
               "matters more: baked or boiled with the skin on beats fried for either."},
    {"id": "preserve.jam_jelly",
     "sides": [["jam", "jams"], ["jelly", "jellies"], ["preserves"], ["marmalade", "marmalades"]],
     "answer": "Jelly is made from strained fruit juice, so it's clear and smooth with no pieces of "
               "fruit. Jam is made from crushed or chopped fruit, so it's thicker and spreadable "
               "with bits in it. Preserves contain large chunks or whole fruit in syrup or soft "
               "jelly, and marmalade is a citrus preserve with peel. (In the UK, 'jelly' also means "
               "the wobbly dessert Americans call Jell-O.)"},
    {"id": "baking.frosting_icing",
     "sides": [["frosting", "frostings"], ["icing", "icings", "glaze"]],
     "answer": "Frosting is thick and fluffy, usually butter or cream cheese beaten with powdered "
               "sugar, and spread on cakes and cupcakes. Icing is thinner and glossier, often just "
               "powdered sugar with milk or water, so it's drizzled or dipped and sets firm, like on "
               "cinnamon rolls or sugar cookies. In the UK, 'icing' covers both."},
    {"id": "baking.muffin_cupcake",
     "sides": [["muffin", "muffins"], ["cupcake", "cupcakes"]],
     "answer": "Cupcakes are mini cakes: light, sweet, made by creaming butter and sugar, and topped "
               "with frosting. Muffins use less sugar and fat and are mixed quickly by stirring wet "
               "ingredients into dry, which gives a denser, coarser crumb; they're often filled with "
               "fruit, bran or nuts and eaten at breakfast without frosting."},
    {"id": "breakfast.pancake_crepe_waffle",
     "sides": [["pancake", "pancakes", "hotcake", "hotcakes"], ["crepe", "crepes", "crêpe", "crêpes"],
               ["waffle", "waffles"]],
     "answer": "Pancakes contain baking powder, so they puff up thick and fluffy. Crepes have no "
               "raising agent and a runny batter, so they cook paper-thin and get folded or rolled "
               "around sweet or savory fillings. Waffle batter is like pancake batter with more fat "
               "and sugar, cooked in a gridded iron so it's crisp outside with pockets for syrup."},
    {"id": "dessert.gelato_ice_cream",
     "sides": [["gelato", "gelatos"], ["ice cream", "ice creams"], ["frozen yogurt", "froyo"]],
     "answer": "Gelato is churned more slowly, so it holds less air and is denser and silkier, and it "
               "uses more milk and less cream, so it's lower in fat. It's also served a few degrees "
               "warmer, which makes flavors taste more intense. Ice cream has more cream and air, "
               "so it's richer, fluffier and colder. Frozen yogurt swaps cream for tangy cultured "
               "yogurt."},
    {"id": "dessert.sorbet_sherbet",
     "sides": [["sorbet", "sorbets"], ["sherbet", "sherbert", "sherbets"]],
     "answer": "Sorbet is just fruit or juice and sugar, frozen, with no dairy at all, so it's vegan "
               "and very refreshing. Sherbet adds a little milk or cream, giving it a creamier, "
               "lighter texture, but it still has far less fat than ice cream. (In the UK, sherbet "
               "is also a fizzy sweet powder.)"},
    {"id": "dessert.custard_pudding",
     "sides": [["custard", "custards"], ["pudding", "puddings"]],
     "answer": "Custard is thickened mainly with egg yolks, gently cooked so it sets silky, like "
               "crème brûlée, flan or pouring custard. American pudding is usually thickened with "
               "cornstarch instead, so it's simpler and sets softer, like chocolate pudding cups. "
               "In the UK, 'pudding' is also the general word for dessert."},
    {"id": "coffee.espresso_drip",
     "sides": [["espresso", "espressos", "shot of espresso"],
               ["coffee", "drip coffee", "regular coffee", "filter coffee", "brewed coffee"]],
     "answer": "Espresso is made by forcing hot water through finely ground coffee under high "
               "pressure in about 25 to 30 seconds, giving a small, thick, intense shot topped with "
               "crema. Drip coffee lets water trickle through coarser grounds by gravity, making a "
               "bigger, milder cup. Per serving, a regular cup actually has more caffeine: about "
               "95 mg against 63 mg in a single shot."},
    {"id": "coffee.espresso_drinks",
     "sides": [["latte", "lattes", "caffe latte"], ["cappuccino", "cappuccinos"], ["flat white", "flat whites"],
               ["macchiato", "macchiatos"]],
     "answer": "They all start with espresso; the difference is the milk. A cappuccino is about equal "
               "parts espresso, steamed milk and thick foam, so it's strong and airy. A latte has "
               "much more steamed milk and just a thin layer of foam, so it's milder and creamier. A "
               "flat white is smaller and stronger than a latte, with silky microfoam, and a "
               "macchiato is a shot 'marked' with a spoonful of foam."},
    {"id": "coffee.cold_brew_iced",
     "sides": [["cold brew", "cold brewed", "cold brews"], ["iced coffee", "ice coffee", "iced coffees"]],
     "answer": "Iced coffee is regular hot-brewed coffee cooled and poured over ice, so it's quick "
               "and bright-tasting but can get watery and bitter. Cold brew steeps coarse grounds "
               "in cold water for 12 to 24 hours, which makes it smoother, sweeter and less acidic, "
               "and usually stronger in caffeine because it's brewed as a concentrate."},
    {"id": "coffee.arabica_robusta",
     "sides": [["arabica"], ["robusta"]],
     "answer": "Arabica beans taste smoother, sweeter and more complex, with fruity or chocolatey "
               "notes, and make up most specialty coffee. Robusta beans are hardier and cheaper to "
               "grow, taste stronger, more bitter and earthy, and carry nearly twice the caffeine; "
               "they're common in instant coffee and Italian espresso blends for extra crema."},
    {"id": "coffee.light_dark_roast",
     "sides": [["light roast", "light", "blonde roast", "blonde"], ["dark roast", "dark", "french roast"],
               ["medium roast", "medium"]],
     "also": [["roast", "roasts", "coffee", "beans"]],
     "answer": "Light roasts are roasted briefly, so they keep more of the bean's own flavor: bright, "
               "fruity, acidic and tea-like. Dark roasts are roasted longer until oily, giving bold, "
               "smoky, bitter-chocolate flavors with less acidity. Caffeine is about the same by "
               "weight, so the 'strong' taste of dark roast doesn't mean more kick. Medium sits in "
               "between."},
    {"id": "tea.green_black",
     "sides": [["green tea", "green", "matcha"], ["black tea", "black"]],
     "also": [["tea", "teas", "matcha"]],
     "answer": "Both come from the same plant, Camellia sinensis. Black tea leaves are fully "
               "oxidized, which turns them dark and gives a bold, malty taste and more caffeine, "
               "about 40 to 70 mg a cup. Green tea leaves are heated soon after picking to stop "
               "oxidation, so they stay green, taste fresh and grassy, and have about 20 to 45 mg. "
               "Brew green tea cooler, around 80°C (175°F)."},
    {"id": "tea.coffee_tea",
     "sides": [["coffee", "coffees"], ["tea", "teas", "green tea", "black tea"]],
     "answer": "A cup of brewed coffee has roughly twice the caffeine of black tea, about 95 mg "
               "against 47 mg, so it gives a stronger, faster jolt. Tea has less caffeine plus "
               "L-theanine, which many people find gives a calmer, steadier focus. Both are rich in "
               "antioxidants and fine in moderation; up to about 400 mg of caffeine a day is "
               "considered safe for most adults."},
    {"id": "wine.red_white",
     "sides": [["red wine", "red", "reds"], ["white wine", "white", "whites"], ["rose", "rosé"]],
     "also": [["wine", "wines"]],
     "answer": "Red wine is fermented with the dark grape skins, which give it its color and "
               "tannins, the drying grip, plus a fuller body; serve it slightly cool, around 16°C "
               "(60°F). White wine is made from juice without skins, so it's lighter, crisper and "
               "fruitier, and best chilled. The old rule, red with red meat and white with fish, "
               "still works as a starting point."},
    {"id": "wine.champagne_prosecco",
     "sides": [["champagne", "champagnes"], ["prosecco", "proseccos"], ["cava"]],
     "answer": "Champagne comes only from the Champagne region of France and gets its fine bubbles "
               "from a second fermentation inside each bottle, giving toasty, bready, complex "
               "flavors. Prosecco is from northeast Italy, fermented in big tanks, so it's lighter "
               "and fruitier with bigger bubbles, and much cheaper. Spanish cava is made the "
               "Champagne way at prosecco prices."},
    {"id": "beer.ale_lager",
     "sides": [["ale", "ales"], ["lager", "lagers"], ["stout", "stouts"], ["ipa", "ipas"]],
     "answer": "The difference is the yeast. Ales use top-fermenting yeast at warmer temperatures, "
               "which gives fuller, fruitier, more complex flavors; IPAs, stouts and pale ales are "
               "all ales. Lagers use bottom-fermenting yeast at cooler temperatures and are aged "
               "longer, which makes them crisper, cleaner and more refreshing, like pilsners and "
               "most mass-market beers."},
    {"id": "spirits.whiskey_bourbon_scotch",
     "sides": [["whiskey", "whisky", "whiskeys", "whiskies"], ["bourbon", "bourbons"], ["scotch"]],
     "answer": "Bourbon and scotch are both types of whiskey. Bourbon must be made in the US from at "
               "least 51% corn and aged in new charred oak barrels, which makes it sweet, with "
               "vanilla and caramel notes. Scotch must be made in Scotland, mostly from malted "
               "barley, and aged at least three years; some taste smoky from peat. Whiskey on its "
               "own covers them all."},
    {"id": "eatery.bistro_restaurant_cafe",
     "sides": [["bistro", "bistros"], ["restaurant", "restaurants"], ["cafe", "cafes", "café", "cafés", "coffee shop"],
               ["brasserie", "brasseries"]],
     "answer": "A bistro is a small, relaxed restaurant, originally French, serving hearty home-style "
               "dishes like steak frites or coq au vin at moderate prices, often from a short "
               "chalkboard menu. 'Restaurant' is the umbrella term for any sit-down place, from "
               "casual chains to fine dining. A café focuses on coffee, drinks and light meals, and "
               "a brasserie is a bigger, busier bistro."},
    {"id": "eatery.fast_food_fast_casual",
     "sides": [["fast food"], ["fast casual"]],
     "answer": "Fast-food chains like McDonald's or Burger King focus on speed and low prices, with "
               "mostly pre-made items and drive-throughs. Fast-casual places like Chipotle or "
               "Panera still have counter service but use fresher ingredients, make food to order "
               "and charge a bit more. Neither has table service; full-service restaurants do."},
    {"id": "japanese.sushi_sashimi",
     "sides": [["sushi"], ["sashimi"], ["nigiri"], ["maki", "sushi roll", "sushi rolls", "maki roll", "maki rolls"]],
     "answer": "Sushi means anything made with vinegared rice: nigiri is a slice of fish pressed onto "
               "a little mound of rice, and maki are rolls of rice and fillings wrapped in seaweed. "
               "Sashimi is just thinly sliced raw fish or seafood with no rice at all. So sashimi "
               "isn't technically sushi, though both star at sushi restaurants."},
    {"id": "noodles.ramen_pho_udon",
     "sides": [["ramen"], ["pho"], ["udon"], ["soba"]],
     "answer": "Ramen is Japanese: chewy wheat noodles in a rich broth, like pork tonkotsu, soy or "
               "miso, topped with egg, pork and nori. Pho is Vietnamese: flat rice noodles in a "
               "clear, fragrant beef or chicken broth spiced with star anise and cinnamon, served "
               "with fresh herbs, lime and bean sprouts. Udon are thick, soft wheat noodles; soba "
               "are thin buckwheat ones."},
    {"id": "mexican.taco_burrito",
     "sides": [["taco", "tacos"], ["burrito", "burritos"], ["enchilada", "enchiladas"],
               ["quesadilla", "quesadillas"], ["fajita", "fajitas"]],
     "answer": "A taco is a small corn or flour tortilla folded around a filling and eaten by hand. "
               "A burrito is a large flour tortilla wrapped all the way around a filling, often with "
               "rice and beans, so it's a full meal. Enchiladas are corn tortillas rolled around a "
               "filling, smothered in chili sauce and baked. A quesadilla is a tortilla folded over "
               "melted cheese and grilled."},
    {"id": "cuisine.mexican_tex_mex",
     "sides": [["mexican", "authentic mexican", "traditional mexican"], ["tex mex"]],
     "answer": "Tex-Mex is the Texan take on Mexican cooking, heavy on yellow cheese, ground beef, "
               "flour tortillas, cumin and dishes like chili con carne, nachos and fajitas. "
               "Traditional Mexican food varies a lot by region and leans on corn tortillas, fresh "
               "salsas, slow-cooked meats, moles, white cheeses like queso fresco, and plenty of "
               "herbs and chilies."},
    {"id": "dairy.greek_regular_yogurt",
     "sides": [["greek yogurt", "greek", "greek yoghurt", "strained yogurt", "skyr"],
               ["regular yogurt", "regular", "plain yogurt", "normal yogurt", "regular yoghurt"]],
     "also": [["yogurt", "yoghurt", "yogurts", "skyr"]],
     "answer": "Greek yogurt is strained to remove most of the liquid whey, so it's much thicker and "
               "tangier, with about twice the protein and less sugar and lactose than regular "
               "yogurt. Regular yogurt is thinner and milder, with more calcium. Greek is great for "
               "breakfast bowls, dips and as a sour cream swap; regular suits smoothies and "
               "dressings."},
    {"id": "dairy.milk_alternatives",
     "sides": [["almond milk", "almond"], ["oat milk", "oat"], ["soy milk", "soya milk", "soy", "soya"],
               ["cow's milk", "dairy milk", "cow milk", "regular milk", "dairy"]],
     "also": [["milk", "milks"]],
     "answer": "Soy milk is closest to cow's milk in protein, about 7 to 8 g a cup. Oat milk is "
               "creamy, a little naturally sweet and foams well in coffee, but has more carbs and "
               "little protein. Almond milk is the lowest in calories, about 30 to 40 a cup "
               "unsweetened, but thin and low in protein. Whichever you like, pick an unsweetened, "
               "calcium-fortified version."},
    {"id": "eggs.cage_free_free_range",
     "sides": [["free range"], ["cage free"], ["pasture raised"], ["caged", "battery", "conventional"]],
     "also": [["egg", "eggs", "chicken", "chickens", "hen", "hens"]],
     "answer": "Cage-free hens aren't in cages but usually live crowded inside a barn without going "
               "outdoors. Free-range hens must have some access to the outdoors, though it can be a "
               "small door onto a small yard. Pasture-raised is best for welfare, with plenty of "
               "outdoor space per bird. Nutritionally the eggs are very similar; the difference is "
               "how the hens live."},
    {"id": "eggs.brown_white",
     "sides": [["brown", "brown eggs"], ["white", "white eggs"]],
     "also": [["egg", "eggs"]],
     "not": ["yolk", "yolks", "whites"],
     "answer": "There's no nutritional difference: shell color just depends on the breed of hen. "
               "Brown-egg breeds are often bigger birds that eat more, which is why their eggs can "
               "cost more. Taste and quality come from the hen's diet and how fresh the egg is, not "
               "the shell."},
    {"id": "grain.brown_white_rice",
     "sides": [["brown rice", "brown"], ["white rice", "white", "jasmine rice", "basmati"]],
     "also": [["rice"]],
     "answer": "Brown rice keeps its bran and germ, so it has several times more fiber plus extra "
               "magnesium and B vitamins, a nutty chew, and a gentler effect on blood sugar. White "
               "rice has those layers milled off, so it cooks in about 15 minutes instead of 40, "
               "tastes milder and is easier to digest. For everyday health brown wins, but white is "
               "fine as part of a balanced plate."},
    {"id": "grain.whole_wheat_white",
     "sides": [["whole wheat", "whole grain", "wholemeal", "wholegrain", "brown bread", "whole wheat bread",
                "whole grain bread"],
               ["white bread", "white", "refined", "white flour", "white pasta"]],
     "also": [["bread", "breads", "flour", "pasta", "toast", "grain", "grains", "wheat"]],
     "answer": "Whole wheat is made from the entire grain, bran and germ included, so it has more "
               "fiber, protein, vitamins and minerals and keeps you full longer. White bread and "
               "pasta use refined flour with those parts removed, so they're softer and milder but "
               "digest quickly. Check labels: 'multigrain' or a brown color doesn't guarantee whole "
               "grain; look for '100% whole wheat'."},
    {"id": "grain.quinoa_rice",
     "sides": [["quinoa"], ["rice", "brown rice", "white rice"], ["couscous"]],
     "answer": "Quinoa is a seed that cooks like a grain in about 15 minutes, and it has more protein "
               "than rice, about 8 g per cooked cup with all nine essential amino acids, plus more "
               "fiber, iron and magnesium. Rice is cheaper, milder and fits more cuisines. Couscous "
               "is tiny pasta made from wheat, the quickest of all. For a protein boost in bowls and "
               "salads, choose quinoa."},
    {"id": "food.organic_conventional",
     "sides": [["organic"], ["non organic", "nonorganic", "conventional", "regular", "conventionally grown"]],
     "also": [["food", "foods", "produce", "fruit", "fruits", "vegetables", "veggies", "milk", "meat",
               "eggs", "apples", "strawberries", "grocery", "groceries", "farming", "chicken", "beef"]],
     "not": ["fertilizer", "fertilizers", "fertiliser", "chemistry", "compound", "compounds"],
     "answer": "Organic food is grown without synthetic pesticides or fertilizers, GMOs or routine "
               "antibiotics, while conventional farming can use them within safety limits. Studies "
               "find organic produce has lower pesticide residues but similar nutrition. It costs "
               "more, so many people buy organic for thin-skinned produce like strawberries and "
               "spinach and conventional for things they peel."},
    {"id": "food.fresh_frozen_produce",
     "sides": [["fresh"], ["frozen"], ["canned", "tinned"]],
     "also": [["vegetables", "vegetable", "veggies", "fruit", "fruits", "berries", "produce", "peas",
               "spinach", "corn", "broccoli"]],
     "answer": "Frozen vegetables and fruit are picked ripe and frozen within hours, so they often "
               "hold as many vitamins as fresh, sometimes more than produce that sat for a week. "
               "Fresh tastes and feels best raw and in salads; frozen is cheaper, keeps for months "
               "and is perfect for soups, stir-fries and smoothies. Canned is fine too; just rinse "
               "off extra salt or syrup."},
    {"id": "herb.fresh_dried",
     "sides": [["fresh", "fresh herbs"], ["dried", "dry", "dried herbs"]],
     "also": [["herb", "herbs", "basil", "oregano", "thyme", "parsley", "rosemary", "dill", "cilantro", "mint"]],
     "answer": "Dried herbs are more concentrated, so use about a third as much: 1 teaspoon dried for "
               "1 tablespoon fresh. Add dried herbs early so they soften and release flavor, and "
               "tender fresh herbs like basil, parsley and cilantro at the end. Hardy herbs like "
               "rosemary, thyme and oregano dry well; basil and parsley lose most of their flavor."},
    {"id": "pasta.fresh_dried",
     "sides": [["fresh", "fresh pasta", "homemade"], ["dried", "dry", "dried pasta", "boxed"]],
     "also": [["pasta", "spaghetti", "noodles", "fettuccine", "tagliatelle"]],
     "answer": "Fresh pasta is made with eggs and soft flour, so it's tender and silky and cooks in 2 "
               "to 4 minutes; it's best with delicate butter or cream sauces and filled shapes like "
               "ravioli. Dried pasta is made from durum wheat and water, so it's firmer, holds its "
               "bite, keeps for a year or more, and suits hearty tomato and oil-based sauces."},
    {"id": "diet.vegan_vegetarian",
     "sides": [["vegan", "vegans", "veganism"], ["vegetarian", "vegetarians", "vegetarianism", "veggie"],
               ["pescatarian", "pescetarian", "pescatarians"]],
     "answer": "Vegetarians don't eat meat, poultry or fish, but most still eat animal products like "
               "eggs, dairy and honey. Vegans avoid all animal products, in food and often in "
               "clothing and cosmetics too. Pescatarians are vegetarians who still eat fish and "
               "seafood. Vegans should take a vitamin B12 supplement, since it comes mainly from "
               "animal foods."},
    {"id": "diet.keto_paleo",
     "sides": [["keto", "ketogenic", "keto diet"], ["paleo", "paleo diet"], ["low carb"]],
     "answer": "Keto is about macros: very low carbs, around 20 to 50 g a day, and high fat, so your "
               "body burns fat for fuel (ketosis); dairy is fine but most fruit, grains and starchy "
               "vegetables are out. Paleo is about food types: meat, fish, vegetables, fruit, nuts "
               "and seeds like early humans ate, with no grains, legumes, dairy or processed food, "
               "and carbs aren't counted."},
    {"id": "protein.tofu_tempeh",
     "sides": [["tofu"], ["tempeh"], ["seitan"]],
     "answer": "Tofu is soy milk curdled and pressed into soft or firm blocks, so it's mild, smooth "
               "and soaks up marinades. Tempeh is whole soybeans fermented into a firm, nutty cake, "
               "so it's chewier, more flavorful and higher in protein and fiber. Seitan is made "
               "from wheat gluten, the meatiest in texture but off-limits for celiacs."},
    {"id": "sweets.dark_milk_white_chocolate",
     "sides": [["dark chocolate", "dark"], ["milk chocolate", "milk"], ["white chocolate", "white"]],
     "also": [["chocolate", "chocolates", "cocoa"]],
     "answer": "Dark chocolate has the most cocoa solids, usually 50 to 90%, so it's less sweet, a "
               "little bitter, and richest in antioxidants, fiber and iron. Milk chocolate adds milk "
               "powder and more sugar for a creamier, sweeter taste, often with just 25 to 40% "
               "cocoa. White chocolate has no cocoa solids at all, only cocoa butter, sugar and "
               "milk."},
    {"id": "sweets.cocoa_cacao",
     "sides": [["cocoa", "cocoa powder"], ["cacao", "cacao powder", "cacao nibs"]],
     "answer": "Both come from cacao beans. Cacao usually means the raw or lightly processed product, "
               "like cacao nibs or raw cacao powder, which is more bitter. Cocoa powder is made from "
               "beans roasted at higher heat, which mellows the flavor and makes it cheaper. "
               "Nutritionally they're close; raw cacao keeps a bit more of its antioxidants."},
    {"id": "menu.appetizer_entree",
     "sides": [["appetizer", "appetizers", "starter", "starters", "hors d'oeuvres"],
               ["entree", "entrees", "entrée", "entrées"], ["main course", "main courses", "mains"]],
     "answer": "An appetizer (starter) is a small dish to begin a meal. In the US, the entrée is the "
               "main course; in France, the UK and Australia, 'entrée' means the starter, which "
               "trips up a lot of travelers. On a menu abroad, entrées listed before the mains are "
               "the small plates."},
    {"id": "cheese.parmesan_parmigiano",
     "sides": [["parmesan"], ["parmigiano reggiano", "parmigiano", "reggiano", "parmigiano-reggiano"]],
     "answer": "Parmigiano-Reggiano is the protected Italian cheese, made only around Parma under "
               "strict rules and aged at least 12 months, usually 24. Outside the EU, 'parmesan' can "
               "be any similar hard cheese, often aged less and sometimes sold pre-grated with "
               "fillers. The real thing has its name stamped into the rind and a nutty, crystalline "
               "bite."},
    {"id": "stove.gas_electric_induction",
     "sides": [["induction", "induction cooktop", "induction hob"], ["gas", "gas stove", "gas hob", "gas range"],
               ["electric", "electric stove", "electric range", "coil", "glass top", "ceramic hob"]],
     "also": [["stove", "stoves", "cooktop", "cooktops", "hob", "hobs", "range", "cooking", "cook",
               "burner", "burners", "induction"]],
     "answer": "Gas gives instant, visible flame control and works with any pan, but it's less "
               "efficient and gives off fumes, so it needs good ventilation. Standard electric (coil "
               "or glass) is cheap and easy to clean but slow to heat up and cool down. Induction "
               "uses magnetism to heat the pan itself, so it's the fastest, most precise and safest, "
               "but needs magnetic pans like cast iron or most stainless steel."},
    {"id": "drink.smoothie_juice",
     "sides": [["smoothie", "smoothies"], ["juice", "juices", "juicing", "fruit juice"], ["shake", "shakes", "milkshake"]],
     "answer": "Juice is the liquid pressed or squeezed out of fruit and vegetables, with the pulp and "
               "most of the fiber left behind, so it's quick to drink but spikes blood sugar. A "
               "smoothie blends the whole fruit or vegetable, sometimes with yogurt, milk or seeds, "
               "so it keeps the fiber, fills you up more and makes an easier meal. A shake is "
               "ice-cream or protein-powder based."},
    {"id": "tea.herbal_true",
     "sides": [["herbal tea", "herbal teas", "herbal", "tisane", "tisanes", "infusion", "infusions"],
               ["true tea", "real tea", "regular tea", "black tea", "green tea", "normal tea"]],
     "answer": "True teas, black, green, white and oolong, all come from the Camellia sinensis plant "
               "and contain caffeine. Herbal teas, or tisanes, are infusions of other plants, like "
               "chamomile, peppermint, rooibos, ginger or hibiscus, so they're naturally caffeine-"
               "free (yerba mate is an exception), which makes them a good evening drink."},
    {"id": "method.boil_steam",
     "sides": [["boil", "boiling", "boiled"], ["steam", "steaming", "steamed"]],
     "also": [["vegetables", "vegetable", "veggies", "broccoli", "carrots", "potatoes", "rice", "fish", "dumplings",
               "cook", "cooking", "food"]],
     "not": ["simmer", "simmering"],
     "answer": "Steaming cooks food in the vapor above boiling water, so vegetables keep more of their "
               "color, crunch and water-soluble vitamins like C and folate, which leach out into "
               "boiling water. Boiling is faster for big batches and suits pasta, potatoes and "
               "tough greens. For broccoli, green beans and fish, steaming usually tastes and keeps "
               "nutrients better."},
    {"id": "bakeware.glass_metal",
     "sides": [["glass", "pyrex", "glass pan", "glass dish"], ["metal", "aluminum", "metal pan", "aluminium", "steel"],
               ["silicone"], ["ceramic", "stoneware"]],
     "also": [["pan", "pans", "dish", "bakeware", "baking", "bake", "cake", "brownies", "casserole", "tray", "sheet"]],
     "answer": "Metal pans heat up and cool down fast, giving golden, crisp edges, so they're best for "
               "cakes, cookies, brownies and breads. Glass and ceramic heat slowly but hold heat "
               "longer, great for casseroles, lasagna and pies; lower the oven by about 15°C (25°F) "
               "when baking in glass. Silicone is non-stick and flexible but browns poorly."},
    {"id": "cake.buttercream_fondant",
     "sides": [["buttercream", "butter cream"], ["fondant"], ["ganache"], ["royal icing"]],
     "answer": "Buttercream is soft, creamy frosting made from butter and powdered sugar; it's easy to "
               "make, pipe and spread, and most people prefer the taste. Fondant is a sugar dough "
               "rolled into a smooth sheet and draped over a cake for a flawless, sculpted look, "
               "but it's chewy and very sweet. Ganache is chocolate melted with cream, and royal "
               "icing dries hard for fine piping and cookies."},
    {"id": "grain.basmati_jasmine",
     "sides": [["basmati", "basmati rice"], ["jasmine", "jasmine rice"], ["arborio", "arborio rice"],
               ["sushi rice", "short grain", "short grain rice"]],
     "also": [["rice", "basmati", "jasmine", "arborio"]],
     "answer": "Basmati is a long, slender grain from India and Pakistan that cooks up fluffy and "
               "separate with a nutty aroma, ideal for biryani and curries. Jasmine, from Thailand, "
               "is also long-grain but softer, slightly sticky and floral, ideal for Thai and "
               "Southeast Asian dishes. Short-grain rices like arborio (for risotto) and sushi rice "
               "are starchier and stickier."},
    {"id": "baking.yeast_chemical_leavener",
     "sides": [["yeast"], ["baking powder", "baking soda", "chemical leavener", "leavening agent"]],
     "answer": "Yeast is a living fungus that eats sugar and slowly gives off carbon dioxide, so dough "
               "needs an hour or more to rise and gains a bready flavor; it's for breads, pizza and "
               "cinnamon rolls. Baking powder and soda are chemical leaveners that release gas "
               "within minutes in the oven, so they suit quick breads, cakes, muffins and pancakes."},
    {"id": "meat.grass_grain_fed",
     "sides": [["grass fed", "grass finished", "pasture raised"], ["grain fed", "grain finished", "conventional",
                                                                    "regular beef", "corn fed"]],
     "also": [["beef", "meat", "steak", "steaks", "cattle", "cow", "cows", "butter", "milk"]],
     "answer": "Grass-fed beef comes from cattle that graze on pasture, so it's leaner, with a "
               "slightly gamier, more mineral flavor and a little more omega-3 and vitamin E. "
               "Grain-fed (or grain-finished) cattle eat corn and soy at the end, so the meat is "
               "fattier, more marbled, milder and more tender, and usually cheaper. Grass-fed cooks "
               "faster, so watch it closely."},
    {"id": "fish.wild_farmed",
     "sides": [["wild", "wild caught", "wild salmon"], ["farmed", "farm raised", "farmed salmon", "farm"]],
     "also": [["fish", "salmon", "seafood", "shrimp", "tuna", "trout", "cod"]],
     "answer": "Wild-caught fish feed naturally, so they're usually leaner, firmer and more "
               "flavorful, but cost more and vary by season. Farmed fish are cheaper and available "
               "all year, and farmed salmon actually has as much or more omega-3 because it's "
               "fattier, though quality depends on the farm. Both are healthy choices; look for "
               "sustainability labels like MSC or ASC."},
    {"id": "dairy.cheddar_mozzarella",
     "sides": [["cheddar"], ["mozzarella"], ["parmesan"], ["swiss"], ["brie"]],
     "also": [["cheese", "cheeses", "cheddar", "mozzarella", "brie"]],
     "answer": "Mozzarella is a fresh, mild, milky cheese with lots of moisture, so it melts into "
               "stretchy strings, perfect for pizza and caprese. Cheddar is aged from a few months to "
               "years, so it's firmer and sharper, melting smoothly for mac and cheese and grilled "
               "cheese. Parmesan is aged longest, hard and salty for grating, and brie is soft and "
               "creamy with an edible rind."},
]
