"""Home dishes and baked goods by aspect, for modules/cook_items.py (layout in that module's docstring)."""

OVEN = r"bak(e|ed|ing)|oven|roast\w*"
SLOW = r"slow cook\w*|crock ?pot"
PRESSURE = r"instant pot|pressure cook\w*"
STOVE = r"simmer\w*|stove ?top|on the stove|pot|boil\w*"

ITEMS = [
    {"id": "lasagna", "keys": "lasagna lasagne lasagnas", "dish": True,
     "names": [r"lasagnas?", r"lasagne"],
     "words": "noodles layers layer ricotta mozzarella parmesan sauce",
     "use": [(r"chees\w*|ricotta|mozzarella|parmesan",
              "Classic lasagna uses three cheeses: ricotta mixed with an egg and some Parmesan for the creamy layers, "
              "shredded low-moisture mozzarella for the melty middle and top, and grated Parmesan for flavor. About "
              "15 oz (425 g) of ricotta, 1 lb (450 g) of mozzarella and 1 cup of Parmesan fill a 9x13 inch pan."),
             (r"noodles?|pasta|sheets",
              "No-boil (oven-ready) noodles are the easiest: they soften in the sauce as the lasagna bakes, so keep "
              "the sauce a little loose. Regular noodles need boiling until just shy of al dente first. About 12 "
              "noodles fill a 9x13 inch pan in three layers."),
             (r"pans?|dish",
              "A 9x13 inch (23x33 cm) baking dish at least 3 inches (7.5 cm) deep is the standard lasagna pan. Glass "
              "or ceramic bakes evenly and goes from oven to table, while metal browns the edges more."),
             (r"meat|beef|sausage",
              "Most lasagna uses ground beef, or half beef and half Italian sausage for more flavor: about 1 to 1 1/2 "
              "lb (450 to 700 g) for a 9x13 inch pan, browned and simmered in the tomato sauce.")],
     "time": "Bake a 9x13 inch lasagna covered with foil at 375 F (190 C) for about 25 minutes, then uncovered for "
             "another 20 to 25, until it bubbles at the edges and the top is golden. Let it rest 15 minutes before "
             "cutting so the layers set.",
     "done": "Lasagna is done when the edges are bubbling, the cheese on top is melted and spotted golden, and a knife "
             "slides through the noodles easily; the center should reach about 165 F (74 C). Let it rest 15 minutes "
             "before cutting, or it slides apart.",
     "ahead": "Lasagna is ideal to make ahead: assemble it, cover it tightly and refrigerate it for up to 24 hours, "
              "then bake it covered at 375 F (190 C) for about 45 minutes and uncovered for 15 to 20 more. It often "
              "tastes even better the next day.",
     "freeze": "Yes, lasagna freezes beautifully for up to 3 months, baked or unbaked. Wrap the pan tightly in plastic "
               "wrap and foil, then bake it from frozen, covered, at 375 F (190 C) for about 1 1/2 hours and "
               "uncovered for 15 minutes more, or thaw it overnight in the fridge first.",
     "keeps": "Leftover lasagna keeps 3 to 5 days in the fridge, covered. Reheat single slices in the microwave, or the "
              "whole pan covered with foil at 350 F (175 C) for 20 to 30 minutes.",
     "texture": [(r"watery|runny|soupy|soggy|fall apart|falls apart|falling apart",
                  "To keep lasagna from being watery, drain the ricotta, squeeze the water out of vegetables like "
                  "spinach or zucchini, use low-moisture mozzarella, don't over-sauce, and let it rest 15 to 20 "
                  "minutes after baking before slicing.")]},

    {"id": "chili", "keys": "chili chilli con carne", "dish": True,
     "names": [r"chili(?! (peppers?|flakes|powder|oil|sauce|paste|crisp|lime|garlic))",
               r"chilli(?! (peppers?|flakes|powder|oil|sauce|paste|crisp))", r"chili con carne"],
     "not": [r"chili (cook ?off|dogs?|cheese fries)"],
     "words": "beans meat beef",
     "time": [(SLOW, "Cook chili in a slow cooker on low for 6 to 8 hours or on high for 3 to 4; brown the meat and "
                     "onions in a pan first for the best flavor."),
              (PRESSURE, "Pressure cook chili on high for 15 to 20 minutes after browning the meat, then let the "
                         "pressure release naturally for 10 minutes."),
              (STOVE, "Simmer chili gently, partly covered, for at least 30 minutes once everything is in the pot, and "
                      "ideally 1 to 2 hours, stirring now and then: the flavors deepen and the meat turns tender. Add "
                      "a splash of water or broth if it gets too thick."),
              ("", "Simmer chili gently, partly covered, for at least 30 minutes once everything is in the pot, and "
                   "ideally 1 to 2 hours, stirring now and then: the flavors deepen and the meat turns tender. In a "
                   "slow cooker, give it 6 to 8 hours on low.")],
     "ingredients": "A classic chili needs ground beef or turkey, onion, garlic, canned tomatoes, kidney or pinto "
                    "beans, and spices: chili powder, cumin, paprika and oregano, with salt and a pinch of cayenne. A "
                    "spoonful of tomato paste and some broth give it body.",
     "season": "The core chili spices are chili powder, about 2 to 3 tablespoons per pound (450 g) of meat, plus "
               "cumin, smoked paprika and oregano, with garlic, salt, pepper and cayenne or chipotle for heat. A "
               "pinch of cinnamon or a spoonful of cocoa adds depth.",
     "thicken": "To thicken chili, simmer it uncovered for 15 to 30 minutes, mash some of the beans against the side "
                "of the pot, or stir in 1 to 2 tablespoons of masa harina or cornmeal mixed with a little water and "
                "simmer it 10 minutes more.",
     "toppings": "Top chili with shredded cheddar, sour cream, chopped onions or scallions, avocado and sliced "
                 "jalapenos, and serve it with cornbread, tortilla chips or rice.",
     "serve": "Chili goes well with cornbread, rice, baked potatoes or tortilla chips, plus a crisp green salad or "
              "slaw. Set out toppings like cheddar, sour cream, scallions and avocado.",
     "freeze": "Yes, chili freezes very well for 4 to 6 months. Cool it quickly, pack it in freezer containers or flat "
               "freezer bags with a little headspace, and thaw it overnight in the fridge before reheating it until "
               "it's piping hot.",
     "keeps": "Chili keeps 3 to 4 days in the fridge in a covered container; cool it within 2 hours of cooking and "
              "reheat it until it's steaming hot. It often tastes even better the next day.",
     "ahead": "Chili is perfect for making ahead, since it tastes better after a night in the fridge as the flavors "
              "meld. Make it up to 2 days before, cool it quickly, refrigerate it covered and reheat it gently on "
              "the stove with a splash of water."},

    {"id": "soup", "keys": "soup soups", "dish": True,
     "names": [r"soups?"],
     "not": [r"soup kitchens?", r"for the soul"],
     "words": "broth stock",
     "freeze": [(r"cream\w*|dairy|milk|potato\w*|noodles?|pasta",
                 "Soups with cream, milk, potatoes or pasta don't freeze as well: dairy can separate and pasta and "
                 "potatoes go soft. Freeze the base for up to 3 months and stir in the cream or cook fresh pasta when "
                 "you reheat it."),
                ("", "Yes, most soups freeze well for 2 to 3 months. Cool them quickly, leave about an inch (2.5 cm) "
                     "of headspace for expansion, and freeze them flat in bags to save space. Add pasta, rice or "
                     "cream when you reheat.")],
     "keeps": "Homemade soup keeps 3 to 4 days in the fridge in a sealed container. Cool it within 2 hours of "
              "cooking and bring it back to a boil when reheating; seafood soups are best within 2 days.",
     "thicken": "To thicken soup, simmer it uncovered to reduce it, blend part of it and stir it back in, or whisk 1 "
                "tablespoon of cornstarch into 2 tablespoons of cold water per 2 cups (500 ml) of soup and simmer "
                "for a couple of minutes. A mashed potato or a handful of oats also works.",
     "season": "For more flavor, cook the onions, garlic, carrots and celery well before adding liquid, use a good "
               "stock, add a bay leaf and thyme, and finish with salt and a squeeze of lemon or a splash of vinegar "
               "to brighten it. A Parmesan rind simmered in it adds depth.",
     "ahead": "Most soups taste even better made a day ahead. Cool it quickly, refrigerate it covered for up to 3 "
              "days and reheat it gently, adding any pasta, rice, fresh herbs or cream at the end.",
     "serve": "Serve soup with crusty bread, a grilled cheese sandwich, a green salad or crackers; a hearty soup with "
              "a sandwich makes a full meal."},

    {"id": "stew", "keys": "stew stews", "dish": True,
     "names": [r"(beef |lamb |chicken |irish )?stews?"],
     "not": [r"stew (on|over) it", r"let (him|her|them|it) stew"],
     "words": "meat beef chuck potatoes carrots vegetables",
     "time": [(SLOW, "Cook beef stew in a slow cooker on low for 8 to 10 hours or on high for 4 to 6; brown the meat "
                     "first for a richer flavor."),
              (PRESSURE, "Pressure cook beef stew on high for 30 to 35 minutes, then let the pressure release "
                         "naturally for 10 minutes."),
              (OVEN, "Braise stew covered in a 300 to 325 F (150 to 165 C) oven for 2 1/2 to 3 hours, until the meat "
                     "is fork-tender."),
              (STOVE, "Simmer beef stew gently, covered, for 2 to 3 hours until the meat is fork-tender, adding "
                      "potatoes and carrots for the last 45 minutes so they don't fall apart. A bare simmer, not a "
                      "boil, keeps the meat from turning tough."),
              ("", "Simmer beef stew gently, covered, for 2 to 3 hours until the meat is fork-tender, adding potatoes "
                   "and carrots for the last 45 minutes so they don't fall apart. In a slow cooker, give it 8 hours "
                   "on low.")],
     "use": [(r"meat|beef|cut|cuts", "Use beef chuck for stew: its fat and connective tissue melt during long cooking "
                                     "into tender, juicy meat. Cut it into 1 1/2 inch (4 cm) cubes yourself rather "
                                     "than buying mixed stew meat, which can stay dry."),
             (r"potato\w*", "Use Yukon Gold or red potatoes in stew: they hold their shape, where russets fall apart "
                            "and thicken the broth.")],
     "thicken": "To thicken stew, simmer it uncovered for the last 20 to 30 minutes, mash a few of the potatoes into "
                "the liquid, or stir in 1 tablespoon of cornstarch or flour mixed with 2 tablespoons of cold water "
                "and simmer it a few minutes more. Tossing the beef in flour before browning thickens it from the "
                "start.",
     "texture": [(r"tender|tough|chewy|dry",
                  "Tough stew meat just needs more time: keep it at a gentle simmer, covered, until a fork slides in "
                  "easily, usually 2 to 3 hours for chuck. Boiling makes it tough, and lean cuts never turn tender.")],
     "freeze": "Yes, stew freezes well for up to 3 months, though potatoes can turn a little grainy. Cool it quickly, "
               "freeze it in airtight containers with some headspace and thaw it overnight in the fridge.",
     "keeps": "Stew keeps 3 to 4 days in the fridge in a covered container and tastes even better the next day. "
              "Reheat it until it's steaming hot all the way through."},

    {"id": "curry", "keys": "curry curries", "dish": True,
     "names": [r"curr(y|ies)(?! (powder|paste|leaves))"],
     "not": [r"curry favou?r", r"steph(en)? curry", r"seth curry"],
     "use": [(r"rice", "Basmati is the classic rice for Indian curries and jasmine for Thai ones: both cook up "
                       "fluffy and fragrant. Rinse it well and let it steam off the heat for 10 minutes."),
             (r"chicken|meat|cut", "Boneless chicken thighs are the best choice for curry: they stay tender and juicy "
                                   "while they simmer, where breast turns dry. For beef or lamb curry, use chuck or "
                                   "shoulder and give it 1 1/2 to 2 hours."),
             (r"coconut", "Use full-fat canned coconut milk for a rich, creamy curry; light coconut milk makes a "
                          "thinner sauce. Shake the can first.")],
     "time": "Simmer a chicken curry for 20 to 30 minutes once the sauce is in, until the chicken is tender and the "
             "sauce has thickened. Beef or lamb curries need 1 1/2 to 2 hours of gentle simmering, and vegetable or "
             "lentil curries 20 to 40 minutes.",
     "season": "A basic Indian curry starts with onion, garlic and ginger cooked until golden, then cumin, coriander, "
               "turmeric, garam masala and chili, cooked in the oil for a minute before the tomatoes or coconut milk "
               "go in. Thai curries use red, green or yellow curry paste with coconut milk, fish sauce and lime.",
     "thicken": "To thicken curry, simmer it uncovered for 10 to 15 minutes, stir in a spoonful of tomato paste or "
                "ground almonds, or add 1 teaspoon of cornstarch mixed with a tablespoon of cold water. Coconut cream "
                "or yogurt also make it richer and thicker.",
     "freeze": "Yes, most curries freeze well for up to 3 months, and many taste better the next day. Freeze it "
               "without the rice; creamy curries may separate a little but come back together when stirred as they "
               "reheat.",
     "keeps": "Curry keeps 3 to 4 days in the fridge in a covered container. Reheat it until it's steaming hot, adding "
              "a splash of water if it has thickened."},

    {"id": "stir_fry", "keys": "stir fry fries fried frying stirfry", "dish": True,
     "names": [r"stir ?fr(y|ies|ied|ying)"],
     "use": [(r"\boils?\b", "Use an oil with a high smoke point for stir-frying: peanut, canola, vegetable, avocado or "
                            "rice bran oil. Save sesame oil for a few drops at the end, since it burns at high heat."),
             (r"vegetables?|veggies", "Good stir-fry vegetables are broccoli, bell peppers, snap peas, carrots, "
                                      "mushrooms, bok choy, onions and green beans. Cut them into similar small "
                                      "pieces and add the hard ones first."),
             (r"meat|beef|chicken|protein|cut|cuts", "Use thinly sliced flank steak or sirloin, boneless chicken thighs "
                                                    "or breast, pork tenderloin, shrimp or pressed tofu. Slice meat "
                                                    "thinly against the grain and toss it with a little soy sauce and "
                                                    "cornstarch before cooking.")],
     "time": "Stir-frying is fast: thinly sliced chicken or beef takes 3 to 5 minutes over high heat, shrimp 2 to 3, "
             "and most vegetables 2 to 5. Cook hard vegetables like carrots and broccoli first and quick ones like "
             "snap peas and bean sprouts last.",
     "texture": [(r"soggy|mushy|watery|stick\w*|stuck",
                  "To keep a stir-fry from going soggy, get the pan very hot before adding the oil, cook in small "
                  "batches so the food sears instead of steaming, dry the vegetables well, and add the sauce at the "
                  "very end, just long enough to thicken.")]},

    {"id": "fried_rice", "keys": "fried rice", "dish": True,
     "names": [r"fried rice"],
     "use": [(r"rice", "Use cold, day-old cooked rice for fried rice: freshly cooked rice is too moist and turns "
                       "mushy. Long-grain jasmine is the classic; if you only have fresh rice, spread it on a tray and "
                       "chill it uncovered for an hour first."),
             (r"\boils?\b", "Use a high-heat oil like peanut, canola or vegetable oil for fried rice, and add a few "
                            "drops of sesame oil at the end for flavor.")],
     "texture": [(r"soggy|mushy|sticky|clump\w*",
                  "Fried rice goes mushy when the rice is fresh: use cold, day-old rice, a very hot pan or wok, and "
                  "cook it in batches so it fries instead of steaming. Add the soy sauce around the edge of the pan "
                  "at the end.")],
     "ingredients": "Fried rice needs cold cooked rice, eggs, soy sauce, garlic, green onions and a high-heat oil. "
                    "Frozen peas and carrots, diced onion, and leftover chicken, shrimp, ham or tofu are classic "
                    "add-ins, with a few drops of sesame oil at the end."},

    {"id": "risotto", "keys": "risotto risottos", "dish": True,
     "names": [r"risottos?"],
     "use": [(r"rice", "Use a short-grain, starchy Italian rice: arborio is the easiest to find, carnaroli is creamier "
                       "and more forgiving, and vialone nano is great for seafood risotto. Don't rinse it, since the "
                       "surface starch makes risotto creamy."),
             (r"wine", "Use a dry white wine you'd happily drink, like Pinot Grigio or Sauvignon Blanc, about 1/2 cup "
                       "(120 ml) for 1 1/2 cups of rice; dry vermouth works too.")],
     "time": "Risotto takes about 18 to 25 minutes once the rice goes in: toast the rice for a minute, add the wine, "
             "then add hot stock a ladle at a time, stirring often, until the rice is creamy and tender with a slight "
             "bite. Finish it off the heat with butter and Parmesan.",
     "done": "Risotto is done when the rice is tender but still has a slight bite in the center, and it's creamy and "
             "loose enough to spread slowly across a plate. Start tasting after 16 to 18 minutes; it should never be "
             "stiff or mushy."},

    {"id": "tacos", "keys": "taco tacos", "dish": True,
     "names": [r"tacos?"],
     "not": [r"taco bell", r"fish tacos?"],
     "use": [(r"tortillas?|shells?", "Corn tortillas are traditional for street-style tacos: warm them in a dry, hot "
                                     "pan for 30 seconds per side, and double them up if they're thin. Flour "
                                     "tortillas are softer and sturdier for big fillings, and hard shells suit "
                                     "ground beef tacos."),
             (r"meat|beef|chicken|pork|protein|filling|fillings|cut", "Seasoned ground beef is the easiest taco "
                                                                     "filling. For more flavor, try carne asada "
                                                                     "(grilled flank or skirt steak), carnitas "
                                                                     "(slow-cooked pork shoulder), chipotle chicken "
                                                                     "thighs, or grilled shrimp."),
             (r"chees\w*", "Shredded cheddar or Monterey Jack suits Tex-Mex tacos, while crumbled queso fresco or "
                           "cotija is traditional on street tacos.")],
     "season": "For taco meat, use per pound (450 g) of beef 1 tablespoon of chili powder, 1 teaspoon each of cumin "
               "and paprika, 1/2 teaspoon each of garlic powder, onion powder and oregano, salt, pepper and a pinch "
               "of cayenne, simmered with a splash of water until saucy.",
     "toppings": "Classic taco toppings are shredded lettuce, diced tomatoes, onion and cilantro, shredded cheese, sour "
                 "cream, salsa or pico de gallo, guacamole or sliced avocado, pickled jalapenos and a squeeze of "
                 "lime.",
     "serve": "Serve tacos with Mexican rice, refried or black beans, chips with salsa and guacamole, or Mexican "
              "street corn. A simple slaw or a lime and cilantro salad keeps things fresh."},

    {"id": "pancakes", "keys": "pancake pancakes flapjacks hotcakes", "dish": True,
     "names": [r"pancakes?", r"flapjacks?", r"hotcakes?"],
     "words": "batter flip griddle",
     "texture": [(r"fluff\w*|flat|dense|rubbery|tough|chewy|thin",
                  "For fluffy pancakes, don't overmix: stir the batter just until the flour disappears, lumps and all, "
                  "and let it rest 5 to 10 minutes. Make sure your baking powder is fresh, use buttermilk if you can, "
                  "and flip them once, when bubbles pop on top and the edges look set."),
                 (r"stick\w*|stuck|burn\w*|burnt", "To keep pancakes from sticking or burning, use a non-stick pan or "
                                                   "griddle over medium heat, wipe it with a little butter or oil "
                                                   "between batches, and wait until it's hot before the first "
                                                   "pancake goes in.")],
     "time": "Cook pancakes over medium heat, about 350 to 375 F (175 to 190 C) on a griddle: pour about 1/4 cup of "
             "batter, cook it 2 to 3 minutes until bubbles form and pop and the edges look dry, then flip it and "
             "cook 1 to 2 minutes more until golden.",
     "done": "Flip a pancake when bubbles form and pop across the top and the edges look set and dry, usually after 2 "
             "to 3 minutes. It's done when the second side is golden, after another 1 to 2 minutes, and the center "
             "springs back when pressed.",
     "ingredients": "Basic pancakes need 1 1/2 cups (190 g) of flour, 1 tablespoon of sugar, 2 teaspoons of baking "
                    "powder, 1/2 teaspoon of salt, 1 1/4 cups (300 ml) of milk, 1 egg and 3 tablespoons of melted "
                    "butter. Whisk the dry and wet ingredients separately, then stir them together just until "
                    "combined.",
     "freeze": "Pancakes freeze well for 2 to 3 months: cool them on a rack, freeze them flat on a tray, then bag them "
               "with parchment between. Reheat them straight from frozen in the toaster, the microwave or a 350 F "
               "(175 C) oven for 10 minutes.",
     "toppings": "Classic pancake toppings are butter and maple syrup, fresh berries or sliced bananas, whipped cream, "
                 "chocolate chips, Nutella, honey, or lemon and sugar; for savory pancakes, try bacon and a fried "
                 "egg."},

    {"id": "omelet", "keys": "omelet omelets omelette omelettes", "dish": True,
     "names": [r"omelet(te)?s?"],
     "time": "An omelet takes 2 to 3 minutes: whisk 2 to 3 eggs with a pinch of salt, pour them into a non-stick pan "
             "with melted butter over medium heat, stir gently for the first 30 seconds, then let them set. Add the "
             "fillings to one half while the top is still slightly wet, fold it and slide it out.",
     "use": [(r"pans?|skillet", "Use an 8 inch (20 cm) non-stick skillet for a 2 to 3 egg omelet; a bigger pan spreads "
                                "the eggs too thin. A well-seasoned carbon-steel or cast-iron pan works too, with "
                                "plenty of butter."),
             (r"chees\w*", "Good omelet cheeses are cheddar, Gruyere, Swiss, feta and goat cheese; grate or crumble it "
                           "and add it with the fillings just before folding so it melts.")],
     "ingredients": "Good omelet fillings are cheese like cheddar, Gruyere or feta, ham or bacon, sauteed mushrooms, "
                    "spinach, onions, bell peppers and tomatoes, or fresh herbs like chives. Cook watery vegetables "
                    "first and keep the fillings to about 1/2 cup."},

    {"id": "pizza", "keys": "pizza pizzas", "dish": True,
     "names": [r"pizzas?"],
     "not": [r"pizza (delivery|place|places|restaurant|restaurants|hut|chain|chains|parlor|parlors|joint|joints|"
             r"party|parties)", r"order\w* (a )?pizza", r"domino'?s", r"papa john'?s", r"pizza (dough|stone|steel)"],
     "words": "crust toppings",
     "time": [(r"frozen", "Bake a frozen pizza at the temperature on the box, usually 400 to 425 F (200 to 220 C), for "
                          "12 to 18 minutes, directly on the rack for a crisp crust or on a sheet pan for a softer one, "
                          "until the cheese bubbles."),
              (r"grill\w*", "Grill pizza over medium-high heat, about 450 to 500 F (230 to 260 C), with the lid closed: "
                            "cook the stretched dough 2 to 3 minutes until it firms up, flip it, add the toppings and "
                            "cook 3 to 5 minutes more."),
              (r"air ?fr\w*", "Air-fry a small pizza at 375 to 400 F (190 to 200 C) for 6 to 8 minutes, until the crust "
                              "is golden and the cheese bubbles."),
              (OVEN, "Bake homemade pizza as hot as your oven goes, usually 475 to 500 F (245 to 260 C), for 8 to 12 "
                     "minutes on a pizza stone or steel preheated for 45 minutes, until the crust is golden and the "
                     "cheese bubbles and browns in spots."),
              ("", "Bake homemade pizza as hot as your oven goes, usually 475 to 500 F (245 to 260 C), for 8 to 12 "
                   "minutes on a pizza stone or steel preheated for 45 minutes, until the crust is golden and the "
                   "cheese bubbles and browns in spots.")],
     "use": [(r"chees\w*|mozzarella", "Low-moisture whole-milk mozzarella is the best pizza cheese: it melts smoothly "
                                      "and browns without making the pizza soggy. Fresh mozzarella suits "
                                      "Neapolitan-style pizza if you tear it and pat it dry, and a little Parmesan or "
                                      "provolone adds flavor."),
             (r"flour", "Use Italian 00 flour for a thin, tender Neapolitan crust in a very hot oven, or bread flour for "
                        "a chewier New York-style crust; all-purpose flour works fine too, just a little softer."),
             (r"sauce", "A simple uncooked sauce is best: crushed canned San Marzano or plum tomatoes with salt, a "
                        "little olive oil, garlic and oregano or basil. Spread it thinly so the crust stays crisp.")],
     "toppings": "Classic pizza toppings are pepperoni, Italian sausage, mushrooms, onions, bell peppers, black olives, "
                 "ham and pineapple, fresh basil, and spinach with garlic. Keep it to 3 or 4 toppings and precook "
                 "watery vegetables so the crust stays crisp.",
     "texture": [(r"crisp\w*|crunch\w*|soggy|chewy|doughy",
                  "For a crisp crust, preheat a pizza stone or steel, or an upside-down baking sheet, at the oven's "
                  "highest setting for 45 minutes, stretch the dough thin, go light on the sauce and wet toppings, "
                  "and use low-moisture mozzarella.")],
     "keeps": "Leftover pizza keeps 3 to 4 days in the fridge, wrapped or in a sealed container; don't leave it out "
              "overnight. Reheat it in a hot skillet for a crisp bottom.",
     "freeze": "Yes, baked pizza freezes well for 1 to 2 months: wrap slices tightly in plastic wrap and foil, and "
               "reheat them from frozen in a 375 F (190 C) oven for 10 to 15 minutes."},

    {"id": "mac_and_cheese", "keys": "mac macaroni cheese", "dish": True,
     "names": [r"mac (and|n) cheese", r"macaroni (and|n) cheese", r"macaroni cheese"],
     "use": [(r"chees\w*", "Sharp cheddar is the backbone of mac and cheese; mixing it with a good melter like Gruyere, "
                           "Monterey Jack, fontina or Gouda makes it extra creamy, and a little Parmesan adds depth. "
                           "Grate it yourself, since pre-shredded cheese has starch that turns the sauce grainy."),
             (r"pasta|noodles?|macaroni|shape", "Elbow macaroni is the classic, but shells, cavatappi and rigatoni hold "
                                                "even more sauce. Cook it 2 minutes short of the package time if "
                                                "you're baking it.")],
     "texture": [(r"creamy|creamier|grainy|dry|clump\w*|gritty|thick",
                  "For creamy mac and cheese, make a smooth sauce with butter, flour and warm milk, take it off the "
                  "heat before stirring in freshly grated cheese a handful at a time, and undercook the pasta by a "
                  "couple of minutes. Make extra sauce if you're baking it, since the pasta soaks it up.")],
     "time": "Bake mac and cheese at 350 to 375 F (175 to 190 C) for 20 to 30 minutes, until it's bubbling and golden "
             "on top; a breadcrumb or cheese topping browns best in the last 5 minutes under the broiler.",
     "reheat": "Reheat mac and cheese with a splash of milk, covered, in the microwave in 30 to 60 second bursts, or on "
               "the stove over low heat, stirring, so the sauce turns creamy again.",
     "ahead": "Make mac and cheese up to a day ahead: assemble it in the baking dish with a little extra sauce, cover "
              "and refrigerate it, then bake it at 350 F (175 C) for 30 to 40 minutes, adding the topping for the "
              "last 10."},

    {"id": "meatballs", "keys": "meatball meatballs", "dish": True,
     "names": [r"meatballs?"],
     "time": [(r"air ?fr\w*", "Air-fry 1 1/2 inch (4 cm) meatballs at 380 F (195 C) for 10 to 12 minutes, shaking "
                              "the basket halfway, until they reach 160 F (71 C) inside."),
              (r"sauce|simmer\w*", "Simmer browned meatballs in sauce for 20 to 30 minutes, or raw ones for 30 to 40, "
                                   "until they reach 160 F (71 C) inside."),
              (SLOW, "Cook meatballs in sauce in a slow cooker on low for 4 to 6 hours or on high for 2 to 3."),
              (r"pan|skillet|fry|fried|frying", "Brown 1 1/2 inch (4 cm) meatballs in a hot oiled skillet over medium "
                                                "heat for 8 to 10 minutes, turning them often, until they reach 160 "
                                                "F (71 C) inside, or finish them in simmering sauce."),
              (OVEN, "Bake 1 1/2 inch (4 cm) meatballs at 400 F (200 C) for 18 to 22 minutes, until browned and 160 F "
                     "(71 C) inside, or 165 F (74 C) for chicken or turkey."),
              ("", "Bake 1 1/2 inch (4 cm) meatballs at 400 F (200 C) for 18 to 22 minutes, until browned and 160 F "
                   "(71 C) inside, or 165 F (74 C) for chicken or turkey; then simmer them in sauce if you like.")],
     "done": "Meatballs made with beef or pork are done at 160 F (71 C) in the center, or 165 F (74 C) for chicken or "
             "turkey. Cut one open: there should be no pink in the middle, and the juices should run clear.",
     "texture": [(r"tender|tough|dry|dense|hard|fall apart|falls apart|falling apart|juic\w*|moist",
                  "For tender meatballs, mix in breadcrumbs soaked in milk, use meat with some fat, like 80/20 beef or "
                  "a beef and pork mix, add an egg, and mix just until combined. If they fall apart, add a little "
                  "more breadcrumb and chill them 30 minutes before cooking.")],
     "ingredients": "Classic meatballs need 1 lb (450 g) of ground beef or a beef and pork mix, 1/2 cup of "
                    "breadcrumbs soaked in 1/4 cup of milk, 1 egg, 1/4 cup of grated Parmesan, 2 minced garlic "
                    "cloves, chopped parsley, 1 teaspoon of salt and some pepper.",
     "freeze": "Meatballs freeze well cooked or raw for up to 3 months: freeze them in a single layer on a tray, then "
               "bag them. Cooked ones can go straight from the freezer into simmering sauce for 20 to 30 minutes."},

    {"id": "cookies", "keys": "cookie cookies", "dish": True,
     "names": [r"(chocolate chip |sugar |oatmeal |peanut butter |butter )?cookies?"],
     "not": [r"browsers?", r"websites?", r"web sites?", r"cache", r"clear\w* (my |the |all )?cookies", r"accept\w*",
             r"tracking", r"third party", r"cookie (banners?|policy|policies|settings|consent|jar|cutters?)",
             r"fortune cookies?", r"cookies? (on|in) (my|the) (phone|computer|laptop|browser)", r"privacy"],
     "words": "dough chocolate chip chips",
     "time": "Bake most drop cookies at 350 F (175 C) for 8 to 12 minutes, until the edges are golden and set but the "
             "centers still look slightly soft; they firm up as they cool on the tray for 5 minutes. Larger cookies "
             "take 12 to 15 minutes, and chilled dough a minute or two longer.",
     "done": "Cookies are done when the edges are golden brown and set while the centers still look slightly puffy "
             "and underbaked; they keep cooking on the hot tray as they cool. Pull them a minute early for chewy "
             "cookies, or wait until they're golden all over for crisp ones.",
     "texture": [(r"chew\w*|soft|softer",
                  "For soft, chewy cookies, use more brown sugar than white, melt the butter, add an extra egg yolk, "
                  "chill the dough for at least 30 minutes, and take them out while the centers still look slightly "
                  "underbaked."),
                 (r"crisp\w*|crunch\w*", "For crisp cookies, use more white sugar than brown, cream the butter well, "
                                         "flatten the dough balls a little and bake them a couple of minutes "
                                         "longer, until they're golden all over."),
                 (r"flat|spread\w*|thin", "Cookies spread flat when the butter is too warm, there's too little flour, "
                                          "or the tray is hot. Chill the dough for 30 minutes, spoon and level the "
                                          "flour or weigh it, and bake on a cool, parchment-lined sheet."),
                 (r"hard|dry", "Hard, dry cookies are usually overbaked or have too much flour: take them out while "
                               "the centers still look soft, spoon and level the flour rather than scooping it, and "
                               "use some brown sugar, which keeps them moist.")],
     "store": "Store cookies in an airtight container at room temperature for 3 to 5 days, keeping soft and crisp "
              "kinds separate; a slice of bread in the container keeps soft cookies soft.",
     "freeze": [(r"dough", "Cookie dough freezes beautifully for up to 3 months: scoop it into balls, freeze them on a "
                           "tray, then bag them. Bake them straight from frozen at the usual temperature, adding 1 to "
                           "2 minutes."),
                ("", "Baked cookies freeze well for up to 3 months in an airtight container or freezer bag; thaw them "
                     "at room temperature for about 15 minutes. Freezing scooped balls of dough is even better, so you "
                     "can bake a few fresh ones anytime.")],
     "keeps": "Most baked cookies keep 3 to 5 days at room temperature in an airtight container and up to 3 months "
              "frozen; cookie dough keeps 3 to 5 days in the fridge.",
     "ingredients": "Classic chocolate chip cookies need 1 cup (225 g) of softened butter, 3/4 cup each of white and "
                    "brown sugar, 2 eggs, 2 teaspoons of vanilla, 2 1/4 cups (280 g) of all-purpose flour, 1 "
                    "teaspoon each of baking soda and salt, and 2 cups (340 g) of chocolate chips."},

    {"id": "brownies", "keys": "brownie brownies", "dish": True,
     "names": [r"brownies?"],
     "not": [r"brownie points?", r"girl scouts?"],
     "time": "Bake brownies in an 8 or 9 inch (20 to 23 cm) square pan at 350 F (175 C) for 20 to 25 minutes for "
             "fudgy ones or 25 to 30 for cakey, and in a 9x13 inch pan for 25 to 30 minutes. They're ready when a "
             "toothpick in the center comes out with a few moist crumbs.",
     "done": "Brownies are done when the edges are set and pulling away from the pan and a toothpick in the center "
             "comes out with a few moist crumbs, not wet batter; for fudgy brownies, don't wait for it to come out "
             "clean. The top should look dry and slightly crackly.",
     "texture": [(r"fudg\w*|gooey|moist|dense",
                  "For fudgy brownies, use more butter and chocolate than flour, melt the butter rather than creaming "
                  "it, use only about 1/2 cup (65 g) of flour for an 8 inch pan, and take them out when a toothpick "
                  "still shows moist crumbs."),
                 (r"cak\w*|fluffy|light", "For cakey brownies, cream the butter and sugar, add a little more flour "
                                          "and 1/2 teaspoon of baking powder, and bake them until a toothpick comes "
                                          "out clean."),
                 (r"dry|hard", "Dry brownies are almost always overbaked: take them out when a toothpick still shows "
                               "moist crumbs, since they keep cooking in the hot pan. Check them 5 minutes before the "
                               "recipe says.")],
     "use": [(r"pans?|dish|tin", "An 8 or 9 inch square metal pan lined with parchment gives the classic thickness and "
                                 "even baking. Glass bakes slower at the edges, so lower the oven by 25 F (15 C)."),
             (r"chocolate|cocoa", "Use a good dark or semisweet chocolate, 60 to 70% cocoa, for rich, fudgy brownies, "
                                  "plus a few tablespoons of Dutch-process cocoa for depth; chocolate chips have "
                                  "stabilizers and melt less smoothly.")],
     "store": "Store brownies in an airtight container at room temperature for 3 to 4 days, uncut if you can so they "
              "stay moist, or freeze them, wrapped individually, for up to 3 months.",
     "freeze": "Yes, brownies freeze very well for up to 3 months: cool them completely, cut them, wrap each one in "
               "plastic wrap and put them in a freezer bag. Thaw them at room temperature for an hour."},

    {"id": "banana_bread", "keys": "banana bread loaf", "dish": True,
     "names": [r"banana (bread|loaf|loaves|cake)"],
     "words": "bananas banana",
     "time": "Bake banana bread in a 9x5 inch (23x13 cm) loaf pan at 350 F (175 C) for 55 to 65 minutes, until a "
             "toothpick in the center comes out clean or with a few moist crumbs; tent it with foil after 40 minutes "
             "if the top browns too fast. Muffins take 18 to 22 minutes.",
     "done": "Banana bread is done when a toothpick in the center comes out clean or with a few moist crumbs, the top "
             "is deep golden and springs back, and there's a crack down the middle; the center reads about 200 to "
             "205 F (93 to 96 C). An underbaked loaf sinks in the middle.",
     "texture": [(r"moist|dry|dense|gummy|heavy|sink\w*|sank|sunk",
                  "For moist banana bread, use very ripe, heavily speckled bananas, about 3 large ones, spoon and "
                  "level the flour, mix just until combined and don't overbake it. Oil instead of butter, or a "
                  "spoonful of sour cream or yogurt, keeps it moist for days.")],
     "ripe": "Use very ripe bananas with lots of brown spots or even black skins: they're sweeter, softer and more "
             "flavorful. To ripen them fast, bake them unpeeled at 300 F (150 C) for 15 to 20 minutes until the "
             "skins turn black.",
     "store": "Wrap banana bread tightly in plastic wrap or foil, or keep it in an airtight container, at room "
              "temperature for 3 to 4 days or in the fridge for up to a week.",
     "freeze": "Yes, banana bread freezes very well for up to 3 months: cool it completely, wrap it tightly in plastic "
               "wrap and then foil or a freezer bag, whole or in slices. Thaw it at room temperature, or toast slices "
               "straight from frozen."},

    {"id": "cupcakes", "keys": "cupcake cupcakes", "dish": True,
     "names": [r"cupcakes?"],
     "time": "Bake standard cupcakes at 350 F (175 C) for 18 to 22 minutes and minis for 10 to 12, filling the liners "
             "about two-thirds full. They're done when a toothpick in the center comes out clean and the tops spring "
             "back when pressed.",
     "done": "Cupcakes are done when a toothpick in the center comes out clean or with a few dry crumbs and the tops "
             "spring back when lightly pressed, usually after 18 to 22 minutes at 350 F (175 C).",
     "store": "Keep cupcakes in an airtight container at room temperature for 2 to 3 days, or in the fridge if the "
              "frosting has cream cheese or whipped cream; let them come to room temperature before serving.",
     "freeze": "Unfrosted cupcakes freeze well for up to 3 months: cool them completely, wrap them individually or "
               "freeze them in a sealed container, and thaw them at room temperature before frosting."},

    {"id": "cake", "keys": "cake cakes", "dish": True,
     "names": [r"cakes?"],
     "not": [r"piece of cake", r"(rice|crab|fish|urinal|pan|cheese|cup|potato|salmon|corn) ?cakes?", r"cake pops?"],
     "words": "layers layer frosting sponge",
     "time": "Bake a cake at 350 F (175 C): two 8 or 9 inch (20 to 23 cm) round layers take 25 to 35 minutes, a 9x13 "
             "inch sheet cake 30 to 40, a Bundt cake 45 to 60 and cupcakes 18 to 22. It's done when a toothpick in "
             "the center comes out clean or with a few dry crumbs.",
     "done": "A cake is done when a toothpick in the center comes out clean or with a few dry crumbs, the top springs "
             "back when lightly pressed, and the edges start to pull away from the pan; the center reads about 200 to "
             "210 F (93 to 99 C).",
     "store": "Keep an unfrosted cake, or one with buttercream, covered at room temperature for 2 to 3 days. Cakes with "
              "cream cheese frosting, whipped cream or fresh fruit go in the fridge, where they keep 3 to 5 days.",
     "freeze": "Yes, cake freezes very well for up to 3 months: wrap cooled, unfrosted layers tightly in plastic wrap "
               "and then foil, and thaw them still wrapped at room temperature. Frosted cakes freeze too; chill them "
               "uncovered until firm, then wrap them.",
     "ahead": "Bake the layers 1 to 2 days ahead and keep them tightly wrapped at room temperature, or freeze them for "
              "up to a month; chilled layers are also easier to frost. Frost the cake the day before or the morning "
              "of serving.",
     "texture": [(r"moist|dry|dense|crumbly",
                  "For a moist cake, measure the flour carefully by spooning and leveling or weighing it, don't "
                  "overmix once it goes in, use oil, buttermilk or sour cream in the batter, and check it a few "
                  "minutes early so it doesn't overbake. Brushing the layers with simple syrup also adds moisture.")],
     "use": [(r"flour", "Cake flour makes the softest, finest crumb because it's low in protein; all-purpose works for "
                        "most cakes and is a little sturdier. To make your own cake flour, replace 2 tablespoons of "
                        "each cup of all-purpose flour with cornstarch.")]},

    {"id": "pie", "keys": "pie pies", "dish": True,
     "names": [r"(apple |pumpkin |pecan |cherry |blueberry |peach |berry |fruit |sweet potato |key lime |lemon "
               r"meringue )?pies?"],
     "not": [r"pie (charts?|graphs?)", r"cutie pie", r"pie in the sky", r"easy as pie", r"american pie",
             r"(shepherd'?s|cottage|pot|pork|meat|chicken|steak|fish) pies?", r"pizza pie", r"humble pie"],
     "words": "crust filling apples pumpkin",
     "time": [(r"pumpkin|sweet potato|custard", "Bake pumpkin pie at 425 F (220 C) for 15 minutes, then at 350 F (175 "
                                               "C) for 35 to 45 minutes more, until the edges are set and the center "
                                               "still jiggles slightly; it firms up as it cools."),
              (r"pecan", "Bake pecan pie at 350 F (175 C) for 50 to 60 minutes, until the edges are set and the center "
                         "jiggles only slightly; cover the crust edges with foil if they brown too fast."),
              ("", "Bake a fruit pie like apple or cherry at 425 F (220 C) for 20 minutes, then at 375 F (190 C) for 35 "
                   "to 45 minutes more, until the crust is deep golden and the filling bubbles thickly through the "
                   "vents. Let it cool 3 to 4 hours so the filling sets.")],
     "done": "A fruit pie is done when the crust is deep golden and the filling bubbles thickly through the vents, "
             "usually after 50 to 60 minutes. Custard pies like pumpkin are done when the edges are set and the "
             "center still jiggles slightly, around 175 F (80 C).",
     "texture": [(r"soggy|bottom|runny|watery",
                  "To avoid a soggy bottom, bake the pie on the lowest rack on a preheated baking sheet, blind-bake "
                  "the crust for custard pies, toss fruit with enough cornstarch or flour, and let fruit pies cool 3 "
                  "to 4 hours so the filling sets.")],
     "use": [(r"apples?", "For apple pie, use firm apples that hold their shape and balance sweet and tart: Granny "
                          "Smith, Honeycrisp, Braeburn, Jonagold and Pink Lady are favorites, and mixing two kinds "
                          "gives the best flavor."),
             (r"pans?|dish|plate|tin", "A 9 inch (23 cm) glass or ceramic pie dish is the standard: glass lets you see "
                                       "the bottom crust brown. Metal pans bake faster and crisper.")],
     "store": "Fruit pies keep at room temperature, loosely covered, for up to 2 days, then in the fridge for 2 to 3 "
              "more. Pumpkin, custard and cream pies must be refrigerated within 2 hours of baking and keep 3 to 4 "
              "days.",
     "freeze": "Fruit pies freeze well, baked or unbaked, for up to 4 months; bake an unbaked one straight from frozen "
               "at 425 F (220 C), adding 20 to 30 minutes. Custard and cream pies don't freeze well.",
     "ahead": "Fruit pies are best baked the day before so the filling sets, and pumpkin pie can be made up to 2 days "
              "ahead and kept in the fridge. You can also make the dough up to 3 days ahead or freeze it."},

    {"id": "muffins", "keys": "muffin muffins", "dish": True,
     "names": [r"(blueberry |banana |chocolate chip |bran |corn )?muffins?"],
     "not": [r"english muffins?", r"muffin top"],
     "time": "Bake standard muffins at 375 to 400 F (190 to 200 C) for 18 to 22 minutes, or start them at 425 F (220 "
             "C) for 5 minutes and lower it to 350 F (175 C) for 12 to 15 more for tall, domed tops. Minis take 10 to "
             "12 minutes.",
     "done": "Muffins are done when a toothpick in the center comes out clean or with a few dry crumbs and the tops "
             "are golden and spring back when pressed, usually after 18 to 22 minutes.",
     "texture": [(r"dense|tough|dry|rubbery|flat|dome\w*|fluffy|moist",
                  "For tender, domed muffins, mix the batter just until the flour disappears, lumps and all, fill the "
                  "cups almost to the top, and start them at 425 F (220 C) for 5 minutes before lowering the heat. "
                  "Overmixing is what makes them tough and dense.")],
     "freeze": "Muffins freeze well for up to 3 months: cool them completely, freeze them in a freezer bag, and thaw "
               "them at room temperature or warm them in the microwave for 20 to 30 seconds."},

    {"id": "bread", "keys": "bread breads loaf loaves", "dish": True,
     "names": [r"breads?", r"loaf", r"loaves"],
     "not": [r"(banana|zucchini|pumpkin|corn|garlic|short|ginger|monkey|soda|naan|flat|pita) ?breads?",
             r"bread ?(maker|machine|crumbs?|winner|pudding|basket|knife)", r"sourdough", r"(meat|banana) ?loaf",
             r"french toast"],
     "words": "dough crust yeast",
     "time": "Bake a standard sandwich loaf at 350 to 375 F (175 to 190 C) for 30 to 40 minutes, and a crusty "
             "free-form loaf at 425 to 450 F (220 to 230 C) for 30 to 45 minutes. It's done when the crust is deep "
             "golden and the bottom sounds hollow when tapped.",
     "done": "Bread is done when the crust is deep golden brown and the bottom sounds hollow when you tap it. For "
             "certainty, an instant-read thermometer in the center should read about 190 F (88 C) for soft sandwich "
             "loaves and 200 to 210 F (93 to 99 C) for crusty breads.",
     "use": [(r"flour", "Use bread flour for yeast breads: its higher protein, 12 to 14%, builds more gluten for a "
                        "chewier crumb and a better rise. All-purpose flour works for most loaves, just a little "
                        "softer; for whole wheat, start by swapping in a quarter to half of the flour."),
             (r"yeast", "Instant yeast is the easiest: mix it straight into the flour. Active dry yeast works the same "
                        "but is traditionally dissolved in warm water first, about 105 to 110 F (40 to 43 C), until "
                        "foamy.")],
     "store": "Keep bread at room temperature in a bread box or paper bag, or wrapped in a cloth, for 2 to 3 days for "
              "crusty loaves or up to a week for sandwich bread. Don't refrigerate it, which makes it stale faster; "
              "freeze what you won't eat in time.",
     "keeps": "Homemade bread keeps 2 to 3 days at room temperature and store-bought sandwich bread 5 to 7 days; both "
              "keep about 3 months in the freezer. Mold means it's time to throw out the whole loaf.",
     "freeze": "Yes, bread freezes very well for up to 3 months. Let it cool completely, slice it, wrap it tightly in "
               "plastic wrap and foil or a freezer bag, and toast slices straight from frozen or thaw the loaf at "
               "room temperature."},
]
