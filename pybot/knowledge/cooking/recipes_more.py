"""More short recipes: deli salads (chicken, tuna, egg, pasta, Caesar, Greek), a cheese board, a parfait, sauces
(roux, bechamel, hollandaise, barbecue, teriyaki), dumplings, ramen, pad thai, falafel, nachos, couscous, lentils,
quiche, frittata, breakfast burritos, ground beef, frozen shrimp, poached chicken, baked beans, beef jerky,
pickles, yogurt, jam, and drinks (hot chocolate, iced tea, milkshake, sangria).

Rows use the same builder as recipes.py.
"""

from .recipes import _dish

DISHES = [
    ("chicken_salad", ["chicken salad"],
     "Mix 2 cups of chopped cooked chicken with 1/3 cup (80 g) of mayo or Greek yogurt, a diced celery stalk, a little "
     "chopped red onion, a squeeze of lemon, salt and pepper; halved grapes, dried cranberries or chopped pecans are "
     "great additions. Chill it for 30 minutes and serve it on bread, a croissant or lettuce.",
     ["grilled chicken salad", "caesar"]),
    ("tuna_salad", ["tuna salad", "tuna mayo", "tuna sandwich"],
     "Drain two 5 oz (140 g) cans of tuna and mix with 3 tablespoons of mayo, a diced celery stalk, a little chopped "
     "red onion or pickle, a squeeze of lemon, salt and pepper. A spoonful of Dijon mustard or some capers adds zip; "
     "serve it in a sandwich, a wrap or on crackers."),
    ("egg_salad", ["egg salad", "egg mayo"],
     "Chop 6 hard-boiled eggs and mix them with 3 tablespoons of mayo, a teaspoon of Dijon mustard, a little chopped "
     "celery or chives, salt and pepper, and a pinch of paprika. Chill it and serve on toast or in a sandwich."),
    ("pasta_salad", ["pasta salad"],
     "Cook 8 oz (225 g) of short pasta like rotini until just al dente, rinse it under cold water, and toss with cherry "
     "tomatoes, cucumber, bell pepper, red onion, olives and mozzarella or feta. Dress it with about 1/3 cup (80 ml) of "
     "Italian dressing or vinaigrette and chill for an hour, adding a splash more before serving since the pasta soaks "
     "it up."),
    ("caesar_salad", ["caesar salad", "caesar dressing"],
     "Whisk a minced garlic clove, 2 mashed anchovies (or a teaspoon of anchovy paste), a tablespoon each of lemon juice "
     "and Dijon, 2 tablespoons of mayo and 1/3 cup (80 ml) of olive oil, then stir in 1/4 cup of grated Parmesan. Toss "
     "it with chopped romaine and croutons, and finish with more Parmesan and black pepper."),
    ("greek_salad", ["greek salad"],
     "Cut tomatoes, cucumber, a green pepper and a red onion into chunks, add Kalamata olives and a slab of feta, then "
     "dress with olive oil, a splash of red wine vinegar, dried oregano and salt. The classic version has no lettuce."),
    ("cheese_board", ["cheese board", "charcuterie board", "cheese platter", "charcuterie", "grazing board"],
     "Pick 3 cheeses with different textures, like a soft brie, an aged cheddar or gouda and a blue or goat cheese, "
     "about 1 to 2 oz (30 to 60 g) per person. Add cured meats like prosciutto and salami, crackers and sliced "
     "baguette, grapes or figs, nuts, honey or jam, and olives, and take the cheese out 30 to 60 minutes early.",
     ["wood", "buy a board", "board game", "board games"]),
    ("parfait", ["parfait", "parfaits", "yogurt parfait"],
     "Layer Greek yogurt, fresh berries or sliced banana and granola in a glass or jar, repeating two or three times, "
     "and finish with a drizzle of honey. Add the granola just before eating so it stays crunchy."),
    ("roux", ["roux"],
     "Melt equal amounts of butter or oil and flour, say 2 tablespoons each, over medium heat and whisk constantly: 2 "
     "to 3 minutes gives a blond roux for white sauces and gravy, 10 to 15 a peanut-butter color for richer sauces, "
     "and 30 to 45 a dark chocolate roux for gumbo. Whisk in warm liquid slowly to avoid lumps."),
    ("bechamel", ["bechamel", "béchamel", "white sauce"],
     "Melt 2 tablespoons of butter, whisk in 2 tablespoons of flour and cook for a minute, then gradually whisk in 1 1/4 "
     "cups (300 ml) of warm milk and simmer for 3 to 5 minutes until thick, stirring. Season with salt, pepper and a "
     "little nutmeg; add grated cheese off the heat for a cheese sauce.", ["wine"]),
    ("hollandaise", ["hollandaise", "hollandaise sauce"],
     "Whisk 3 egg yolks with a tablespoon of lemon juice in a bowl over barely simmering water until thick and pale, "
     "then slowly drizzle in 1/2 cup (115 g) of melted butter, whisking constantly, until thick and glossy. Season "
     "with salt and a pinch of cayenne; if it gets too thick, whisk in a teaspoon of warm water.",
     ["split", "curdled", "broke", "broken"]),
    ("bbq_sauce", ["barbecue sauce", "bbq sauce", "barbeque sauce"],
     "Simmer 1 cup (240 ml) of ketchup with 1/4 cup each of brown sugar and apple cider vinegar, 2 tablespoons of "
     "Worcestershire sauce, a tablespoon of molasses or honey, and a teaspoon each of smoked paprika, garlic powder and "
     "onion powder for 15 to 20 minutes, until thick. Add chili flakes or hot sauce for heat."),
    ("teriyaki", ["teriyaki", "teriyaki sauce", "teriyaki chicken"],
     "Simmer 1/2 cup (120 ml) of soy sauce, 1/4 cup each of mirin and water, 2 tablespoons of brown sugar or honey, and "
     "a teaspoon each of grated ginger and garlic for a few minutes, then thicken with a tablespoon of cornstarch mixed "
     "into 2 tablespoons of water. Brush it on chicken or salmon near the end of cooking so the sugar doesn't burn."),
    ("dumplings", ["dumplings", "potstickers", "gyoza", "dumpling"],
     "Mix 1/2 lb (225 g) of ground pork with finely chopped cabbage or chives, grated ginger, garlic, a tablespoon of "
     "soy sauce and a teaspoon of sesame oil. Put a teaspoon in the center of each wrapper, wet the edge, fold and "
     "pleat to seal, then pan-fry in a little oil until the bottoms brown, add 1/3 cup (80 ml) of water, cover and "
     "steam 6 to 8 minutes.", ["chicken and dumplings", "stew", "apple dumplings"]),
    ("ramen", ["ramen", "ramen noodles", "ramen soup"],
     "For a quick homemade bowl, simmer 4 cups (1 liter) of chicken stock with soy sauce, a spoonful of miso, garlic "
     "and ginger for 10 minutes, cook the noodles separately and pour the broth over them. Top with a soft-boiled egg "
     "(6 1/2 minutes), scallions, sauteed mushrooms or spinach, and leftover chicken or pork.", ["instant ramen only"]),
    ("pad_thai", ["pad thai"],
     "Soak 8 oz (225 g) of flat rice noodles in hot water for 8 to 10 minutes. Stir-fry garlic with shrimp, chicken or "
     "tofu in a hot wok, push it aside and scramble 2 eggs, then add the noodles and a sauce of 3 tablespoons each of "
     "fish sauce and tamarind paste (or lime juice) with 2 tablespoons of brown sugar. Toss with bean sprouts and "
     "scallions, and top with crushed peanuts and lime."),
    ("falafel", ["falafel", "falafels"],
     "Soak 1 cup (200 g) of dried chickpeas overnight (canned are too wet), then pulse them with a small onion, 3 garlic "
     "cloves, a big handful of parsley and cilantro, and a teaspoon each of cumin, coriander and salt until coarse. "
     "Stir in a teaspoon of baking powder, shape small patties and fry at 350 F (175 C) for 3 to 4 minutes, or bake at "
     "400 F (200 C) for 25 minutes, turning once."),
    ("nachos", ["nachos"],
     "Spread tortilla chips in one layer on a sheet pan, scatter shredded cheddar or Monterey Jack, black beans or "
     "seasoned ground beef and sliced jalapenos, and repeat for a second layer. Bake at 400 F (200 C) for 6 to 8 "
     "minutes until the cheese melts, then top with salsa, guacamole, sour cream, tomatoes and cilantro.",
     ["toppings"]),
    ("couscous", ["couscous", "cous cous"],
     "Bring 1 cup (240 ml) of water or stock to a boil with a pinch of salt and a little butter or oil, stir in 1 cup "
     "(175 g) of couscous, cover and take it off the heat for 5 minutes, then fluff it with a fork. Pearl (Israeli) "
     "couscous is different: simmer it like pasta for 8 to 10 minutes."),
    ("lentils", ["lentils", "lentil", "red lentils", "green lentils", "brown lentils", "dal", "dhal"],
     "Rinse them; lentils need no soaking. Simmer 1 cup (200 g) in 3 cups (720 ml) of water or stock: red lentils turn "
     "soft in 15 to 20 minutes, perfect for soup and dal, while brown and green lentils hold their shape in 20 to 30 "
     "minutes, and French or black lentils in 25 to 30. Add salt near the end.",
     ["soup recipe", "salad", "protein in", "iron"], (), 0.1),
    ("quiche", ["quiche", "quiche lorraine"],
     "Fit a pie crust into a 9 inch (23 cm) dish, scatter in about 1 1/2 cups of fillings like cooked bacon, sauteed "
     "spinach or onions and a cup of grated Gruyere or cheddar, then pour over 4 eggs whisked with 1 1/2 cups (360 ml) "
     "of milk or half-and-half, salt and pepper. Bake at 375 F (190 C) for 35 to 45 minutes, until just set in the "
     "center."),
    ("frittata", ["frittata", "frittatas"],
     "Whisk 8 eggs with 1/4 cup (60 ml) of milk, salt and pepper. Saute your fillings, like onions, peppers, spinach "
     "or leftover potatoes, in an oven-safe non-stick skillet, pour in the eggs and cook over medium-low heat for 5 to "
     "6 minutes until the edges set, then add cheese and finish under the broiler or in a 400 F (200 C) oven for 5 to "
     "8 minutes."),
    ("breakfast_burritos", ["breakfast burrito", "breakfast burritos"],
     "Scramble 6 eggs with salt and pepper, and cook some crumbled sausage or bacon and diced potatoes or hash browns. "
     "Spoon it all onto warm large flour tortillas with shredded cheese and salsa, roll them tightly and toast them "
     "seam side down in a pan for a minute. Wrapped in foil, they freeze for up to 3 months."),
    ("ground_beef", ["ground beef", "minced beef", "beef mince", "hamburger meat", "ground turkey"],
     "Heat a heavy skillet over medium-high heat with a little oil, add the meat in a single layer and leave it 3 to 4 "
     "minutes to brown before breaking it up, then cook until no pink remains, 160 F (71 C) for beef and 165 F (74 C) "
     "for turkey. Drain off extra fat and season once it's browned; cook big batches in two rounds so the meat sears "
     "instead of steaming.",
     ["make with", "do with", "use up", "using", "recipes", "recipe", "ideas", "dishes", "meals", "dinner",
      "tacos", "burgers", "meatballs", "meatloaf", "chili", "lasagna", "bolognese", "thaw", "defrost", "raw"]),
    ("frozen_shrimp", ["frozen shrimp", "frozen prawns"],
     "Thaw them in a colander under cold running water for 5 to 10 minutes, or overnight in the fridge, and pat dry. "
     "Saute in a hot pan with oil or butter and garlic for 1 to 2 minutes a side, until pink and curled into a C "
     "shape, not an O, which means they're overcooked. Pre-cooked frozen shrimp only need thawing and a quick "
     "warm-through.", [], (), 0.1),
    ("poached_chicken", ["poach chicken", "poached chicken", "poaching chicken", "poach chicken breasts",
                         "boil chicken", "boiled chicken", "boiling chicken"],
     "Put chicken breasts in a pot, cover them with cold water or stock by an inch, and add salt, a bay leaf, "
     "peppercorns and a few slices of onion or garlic. Bring it to a bare simmer, cover, turn off the heat and let it "
     "sit 15 to 20 minutes, until the chicken reaches 165 F (74 C). It's perfect for salads, sandwiches and soups.",
     ["dog", "dogs"], (), 0.1),
    ("baked_beans", ["baked beans"],
     "Mix 2 cans of drained navy or white beans with a cup (240 ml) of tomato sauce or ketchup, 1/4 cup each of "
     "molasses and brown sugar, a tablespoon of mustard, a chopped onion and a few slices of cooked bacon. Bake covered "
     "at 325 F (165 C) for an hour, then uncovered for 20 to 30 minutes, until thick and sticky."),
    ("beef_jerky", ["beef jerky", "jerky"],
     "Partly freeze 2 lb (900 g) of lean beef like eye of round, slice it 1/4 inch (6 mm) thick against the grain, and "
     "marinate overnight in soy and Worcestershire sauce with garlic powder, pepper and a little brown sugar. Pat it "
     "dry and dry it on racks in a 175 F (80 C) oven with the door cracked, or a dehydrator at 160 F (70 C), for 4 to "
     "6 hours, until it bends and cracks without snapping."),
    ("quick_pickles", ["pickles", "pickled cucumbers", "quick pickles", "refrigerator pickles", "pickle",
                       "pickled onions", "pickled red onions"],
     "For quick fridge pickles, pack sliced cucumbers or onions into a jar with garlic and dill, then pour over a hot "
     "brine of 1 cup (240 ml) each of white vinegar and water with a tablespoon of salt and 1 to 2 tablespoons of sugar. "
     "Cool, seal and refrigerate: they're tasty after 24 hours and keep about a month.",
     ["pickleball", "in a pickle", "pickle juice for"], (), 0.1),
    ("yogurt", ["yogurt", "yoghurt", "greek yogurt"],
     "Heat 4 cups (1 liter) of milk to 180 F (82 C), cool it to 110 F (43 C), and stir in 2 tablespoons of plain yogurt "
     "with live cultures. Keep it warm, around 110 F (43 C), in an oven with just the light on or on an Instant Pot's "
     "yogurt setting for 6 to 12 hours until set, then chill; strain it through cheesecloth for Greek yogurt.",
     ["parfait", "frozen yogurt", "sour cream", "mayo", "dressing", "dip", "marinade", "with yogurt", "using yogurt",
      "instead of yogurt", "face", "mask", "skin", "hair", "make with", "do with"]),
    ("jam", ["jam", "jelly", "preserves", "strawberry jam", "jam at home"],
     "Mash 2 lb (900 g) of berries or chopped fruit with about 2 1/2 cups (500 g) of sugar and the juice of a lemon, "
     "then boil hard, stirring, for 10 to 20 minutes, until it reaches 220 F (104 C) or a drop wrinkles when pushed on "
     "a chilled plate. Pour it into clean, hot jars; it keeps about 3 weeks in the fridge, or longer if you process the "
     "jars in a water bath.", ["traffic", "printer", "paper jam", "music", "jam session", "jelly beans", "jellyfish",
                               "peanut butter and jelly", "door"]),
    ("sandwich", ["sandwich", "sandwiches", "good sandwich", "perfect sandwich"],
     "Start with good bread, toasted if the filling is wet, and spread something creamy edge to edge, like mayo, "
     "pesto, hummus or mustard, which also stops the bread going soggy. Layer protein and cheese first, then crisp "
     "vegetables and greens, season the tomatoes with salt and pepper, and slice it in half with a sharp knife.",
     ["ideas", "fillings ideas", "kinds", "lunch ideas", "tuna", "chicken salad", "egg salad", "grilled cheese",
      "club", "near me", "shop", "bread for"]),
    ("hot_chocolate", ["hot chocolate", "hot cocoa", "drinking chocolate"],
     "Whisk 2 tablespoons each of cocoa powder and sugar with a splash of milk into a paste in a saucepan, then whisk in "
     "1 cup (240 ml) of milk and heat until steaming, not boiling. Add a pinch of salt and a drop of vanilla, or melt "
     "in an ounce (30 g) of chopped chocolate for a richer cup, and top with whipped cream or marshmallows."),
    ("iced_tea", ["iced tea", "ice tea", "sweet tea"],
     "Steep 4 to 6 black tea bags in 4 cups (1 liter) of just-boiled water for 4 to 5 minutes, remove them, and stir in "
     "sugar or honey to taste while it's hot. Add 4 cups of cold water, chill, and serve over ice with lemon. For "
     "smoother cold-brewed tea, leave the bags in cold water in the fridge for 8 to 12 hours."),
    ("milkshake", ["milkshake", "milkshakes", "milk shake"],
     "Blend 3 big scoops (about 1 1/2 cups) of ice cream with 1/2 cup (120 ml) of cold milk until just smooth; use less "
     "milk for a thicker shake. Add chocolate syrup, a banana, strawberries or a spoonful of peanut butter for flavor, "
     "and top with whipped cream.", ["protein"]),
    ("sangria", ["sangria"],
     "Combine a bottle of fruity red wine like Spanish Tempranillo or Garnacha with 1/4 cup (60 ml) each of brandy and "
     "orange juice, 2 to 3 tablespoons of sugar or honey, and sliced oranges, lemons and apples. Chill it at least 2 "
     "hours so the fruit soaks in, then top with sparkling water and serve over ice."),
]

ENTRIES = [_dish(*row) for row in DISHES]
