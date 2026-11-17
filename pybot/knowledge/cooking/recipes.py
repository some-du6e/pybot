"""Short recipes for everyday dishes that had no entry: how to make a tomato sauce, chocolate chip cookies,
lasagna, guacamole, mac and cheese and about forty more, each with the key amounts, temperature and time in
two or three sentences.

Each dish is a row in DISHES: (id, names, answer). _dish() turns a row into an entry that needs a dish name
plus a "make" word (make, recipe, how do i, homemade...), and skips asks that belong elsewhere: storage,
reheating, swaps, healthier versions, nutrition, buying, restaurants and side dishes. Dishes that already
have entries (pizza dough, bread, pancakes, eggs, steak, chili, stew, soup, gravy...) are not repeated here.
"""

from ._shared import NOT_FOOD_FOR, is_yesno

MAKE = ["make", "making", "made", "recipe", "recipes", "how do i", "how to", "how can i", "how do you",
        "homemade", "from scratch", "cook", "cooking", "prepare", "preparing", "bake", "baking", "whip up",
        "best way", "secret", "trick", "tricks", "tips", "easy", "simple", "steps", "teach me", "show me", "at home"]
NOT_RECIPE = NOT_FOOD_FOR + [
    "healthy", "healthier", "healthiest", "lighter", "low fat", "low calorie", "calories", "calorie", "carbs",
    "protein", "nutrition", "restaurant", "restaurants", "near me", "buy", "brand", "brands", "store bought",
    "order", "delivery", "history", "origin", "invented", "come from", "allergic", "allergy", "how long does",
    "how long do", "how long will", "how long can", "last in", "keep in", "store", "storing", "freeze", "freezing",
    "reheat", "reheating", "leftover", "leftovers", "too salty", "too spicy", "too thin", "too thick", "substitute",
    "instead", "without", "replace", "replacement", "vegan", "gluten free", "dairy free", "keto", "side dish",
    "side dishes", "sides", "serve with", "goes with", "go with", "pair", "pairs", "wine", "difference", "vs",
    "versus", "best place", "where to eat", "where can i get", "favorite", "kinds of", "types of", "made of",
    "made from", "pyrex", "glass dish", "glass pan", "glass baking dish", "glass casserole"]


def _dish(id_, names, answer, extra_not=(), keep=(), weight=0.0):
    """An entry for one dish; `keep` drops words from the shared not-list ("without" for no-churn ice cream).
    Other cooking files build their dish rows with this too (recipes_baking.py, recipes_more.py)."""
    nots = [w for w in NOT_RECIPE if w not in keep] + list(extra_not)
    return {"id": "cooking.recipe." + id_, "any": list(names), "also": [MAKE], "not": nots, "weight": weight,
            "answers": [answer]}


def _sushi(turn, ctx):
    lead = "Not really, if you start with simple rolls. " if is_yesno(turn) else "Start with simple rolls. "
    return lead + ("Cook short-grain sushi rice and season it while warm with rice vinegar, a little sugar and salt, "
                   "then spread a thin layer on a sheet of nori on a bamboo mat, add strips of cucumber, avocado and "
                   "cooked crab or smoked salmon, and roll it tightly. Slice it with a wet, sharp knife, and only use "
                   "raw fish sold as sushi-grade.")


def _risotto(turn, ctx):
    if turn.has_any(("which rice", "what rice", "type of rice", "kind of rice", "best rice", "rice for risotto",
                     "rice should i use", "rice do i use")):
        return ("Use a short-grain Italian rice: Arborio is the easiest to find, while Carnaroli is the chef's "
                "favorite because it holds its shape and makes an even creamier risotto, and Vialone Nano is "
                "great for looser, seafood risottos. Never rinse it, since the surface starch makes it creamy.")
    return ("Toast 1 1/2 cups (300 g) of Arborio rice in butter with a chopped shallot for 2 minutes, add a splash of "
            "white wine, then add about 5 cups (1.2 L) of hot stock a ladle at a time, stirring often and letting "
            "each one absorb, for 18 to 20 minutes. When the rice is creamy but still a little firm, stir in butter "
            "and Parmesan off the heat.")


DISHES = [
    ("tomato_sauce", ["tomato sauce", "marinara", "marinara sauce", "pasta sauce", "spaghetti sauce", "red sauce",
                      "pizza sauce", "napoli sauce"],
     "Soften a chopped onion in olive oil for 5 minutes, add 2 or 3 cloves of garlic for a minute, then a 28 oz "
     "(800 g) can of crushed or whole peeled tomatoes, a pinch of salt and sugar, and dried oregano or basil. "
     "Simmer it uncovered for 20 to 30 minutes, stirring now and then, and finish with fresh basil and a drizzle "
     "of olive oil.", ["too acidic", "acidic", "jar", "jarred"]),
    ("chocolate_chip_cookies", ["chocolate chip cookies", "chocolate chip cookie", "cookies", "cookie",
                                "choc chip cookies"],
     "Cream 1 cup (225 g) of soft butter with 3/4 cup each of brown and white sugar, beat in 2 eggs and 2 "
     "teaspoons of vanilla, then stir in 2 1/4 cups (280 g) of flour, 1 teaspoon each of baking soda and salt, and "
     "2 cups of chocolate chips. Scoop tablespoon-sized balls onto a lined tray and bake at 375 F (190 C) for 9 to "
     "11 minutes, until golden at the edges.",
     ["temperature", "how long", "spread", "spreading", "chewy", "crispy", "crunchy", "soft", "flat", "texture",
      "decorate", "decorating", "icing", "sugar cookies", "cookie cutter", "christmas", "browser", "website",
      "websites", "chrome", "clear", "delete", "flavor", "flavors", "ideas", "kinds", "mixer", "dough last",
      "burnt", "burning", "oatmeal", "gingerbread", "shortbread", "peanut butter"]),
    ("lasagna", ["lasagna", "lasagne"],
     "Layer cooked or no-boil noodles with meat or tomato sauce, a ricotta, egg and Parmesan mix, and mozzarella, "
     "ending with sauce and cheese. Cover it with foil and bake at 375 F (190 C) for about 25 minutes, then uncover "
     "for another 20 to 25 until bubbling and golden. Let it rest 15 minutes before cutting so the layers hold."),
    ("guacamole", ["guacamole", "guac"],
     "Mash 3 ripe avocados with the juice of a lime and about 1/2 teaspoon of salt, then stir in a little finely "
     "chopped onion, cilantro, a diced tomato and some minced jalapeno. Taste and add more lime or salt, and press "
     "plastic wrap onto the surface if you're not serving it right away, so it doesn't brown."),
    ("garlic_bread", ["garlic bread"],
     "Mix 1/2 cup (115 g) of soft butter with 3 or 4 minced garlic cloves, a pinch of salt and chopped parsley, "
     "spread it on a halved baguette or Italian loaf, and bake at 400 F (200 C) for 10 to 12 minutes, finishing "
     "under the broiler for a minute if you like it crisp. A handful of grated Parmesan or mozzarella on top is "
     "great too."),
    ("mac_and_cheese", ["mac and cheese", "macaroni and cheese", "mac n cheese", "macaroni cheese", "mac & cheese"],
     "Cook 8 oz (225 g) of elbow macaroni until just al dente. Meanwhile melt 2 tablespoons of butter, whisk in 2 "
     "tablespoons of flour for a minute, add 2 cups (480 ml) of milk and simmer until thick, then stir in 2 cups "
     "(200 g) of grated sharp cheddar off the heat. Toss with the pasta; for baked mac, top with breadcrumbs and "
     "bake at 350 F (175 C) for 20 minutes.", ["box", "boxed", "kraft"]),
    ("cheese_sauce", ["cheese sauce", "nacho cheese", "cheddar sauce", "queso"],
     "Melt 2 tablespoons of butter, whisk in 2 tablespoons of flour for a minute, then slowly whisk in 1 1/2 cups "
     "(360 ml) of warm milk and simmer until it thickens, 3 to 5 minutes. Off the heat, stir in 1 1/2 cups (150 g) "
     "of grated sharp cheddar a handful at a time with salt and a pinch of mustard powder. Gentle heat keeps it "
     "smooth.", ["mac and cheese", "macaroni"]),
    ("caramel", ["caramel", "caramel sauce", "salted caramel"],
     "Heat 1 cup (200 g) of sugar in a heavy saucepan over medium heat, swirling but not stirring, until it melts "
     "and turns deep amber, about 8 to 10 minutes. Off the heat, carefully whisk in 6 tablespoons (85 g) of butter, "
     "then 1/2 cup (120 ml) of warm heavy cream (it will bubble up) and a pinch of salt. It thickens as it cools.",
     ["caramelize", "caramelized", "onions", "color", "hair", "macchiato", "latte", "popcorn"]),
    ("no_churn_ice_cream", ["ice cream", "no churn ice cream"],
     "Whip 2 cups (480 ml) of cold heavy cream to stiff peaks, then fold in a 14 oz (397 g) can of sweetened "
     "condensed milk and 2 teaspoons of vanilla, plus mix-ins like chocolate chips or crushed cookies. Spread it in "
     "a loaf pan, cover and freeze for at least 6 hours. No machine needed, and it scoops straight from the "
     "freezer.", ["shop", "truck", "sandwich", "cone", "cones",
                  "sundae", "flavors", "flavor"]),
    ("hummus", ["hummus", "houmous"],
     "Blend a 15 oz (425 g) can of drained chickpeas with 1/4 cup (60 ml) of tahini, the juice of a lemon, a small "
     "garlic clove, a pinch of salt and 2 to 4 tablespoons of ice water until very smooth, 3 to 4 minutes. Drizzle "
     "it with olive oil and a pinch of paprika to serve."),
    ("salsa", ["salsa", "pico de gallo", "fresh salsa"],
     "For fresh salsa (pico de gallo), finely chop 4 ripe tomatoes, half a white onion, a jalapeno and a handful of "
     "cilantro, mix with the juice of a lime and 1/2 teaspoon of salt, and let it sit 15 minutes. For a smooth, "
     "restaurant-style salsa, pulse a can of tomatoes with onion, garlic, jalapeno, cilantro, lime and salt in a "
     "blender.", ["dance", "dancing", "music", "class", "classes", "lessons", "verde"]),
    ("pesto", ["pesto", "basil pesto", "pesto sauce"],
     "Blend 2 packed cups (50 g) of fresh basil with 1/3 cup (45 g) of toasted pine nuts, a garlic clove and 1/2 "
     "cup (50 g) of grated Parmesan, then stream in about 1/2 cup (120 ml) of olive oil and season with salt and "
     "a squeeze of lemon. Toss it with hot pasta and a splash of the pasta water."),
    ("french_toast", ["french toast"],
     "Whisk 2 eggs with 1/2 cup (120 ml) of milk, a teaspoon of vanilla and a pinch each of cinnamon and salt. Dip "
     "thick slices of day-old bread for about 10 seconds a side, then cook them in a buttered pan over medium heat "
     "for 2 to 3 minutes per side until golden. Serve with maple syrup, berries or powdered sugar."),
    ("crepes", ["crepes", "crepe"],
     "Blend 1 cup (125 g) of flour, 2 eggs, 1 1/4 cups (300 ml) of milk, 2 tablespoons of melted butter and a pinch "
     "of salt until smooth, and rest the batter for 30 minutes. Pour about 1/4 cup into a hot buttered non-stick "
     "pan, swirl it thin, cook for a minute until the edges lift, then flip and cook 30 seconds more."),
    ("waffles", ["waffles", "waffle"],
     "Whisk 2 cups (250 g) of flour, 1 tablespoon of baking powder, 2 tablespoons of sugar and 1/2 teaspoon of salt, "
     "then stir in 2 eggs, 1 3/4 cups (420 ml) of milk and 1/2 cup (115 g) of melted butter until just combined. "
     "Cook in a hot, greased waffle iron for 4 to 5 minutes, until golden and the steam slows.",
     ["waffle iron", "waffle maker", "frozen"]),
    ("chicken_curry", ["chicken curry", "curry", "curries"],
     "Soften a chopped onion in oil, add garlic, ginger and 2 tablespoons of curry powder or paste for a minute, "
     "then brown bite-sized chicken thighs. Pour in a can of tomatoes or coconut milk, simmer for 20 minutes until "
     "the chicken is cooked through and the sauce thickens, and finish with salt, lime and cilantro. Serve with rice "
     "or naan.", ["curry powder", "curry paste", "too spicy", "spices for", "thai", "japanese", "favor", "favour",
                  "boss", "teacher", "stephen curry", "steph curry", "basketball"]),
    ("risotto", ["risotto"], _risotto),
    ("carbonara", ["carbonara", "spaghetti carbonara"],
     "For two, cook 7 oz (200 g) of spaghetti. Meanwhile crisp 3 1/2 oz (100 g) of diced guanciale or pancetta, and "
     "whisk 2 eggs plus 2 yolks with 1/2 cup (50 g) of grated pecorino or Parmesan and lots of black pepper. Toss "
     "the hot pasta with the pork off the heat, then stir in the egg mix and a splash of pasta water until creamy."),
    ("alfredo", ["alfredo", "alfredo sauce", "fettuccine alfredo"],
     "Simmer 1 cup (240 ml) of heavy cream with 4 tablespoons (55 g) of butter for 3 to 4 minutes, then whisk in "
     "1 cup (100 g) of finely grated Parmesan off the heat and season with salt, pepper and a little nutmeg. Toss it "
     "with hot fettuccine and a splash of the pasta water so it coats every strand."),
    ("grilled_cheese", ["grilled cheese", "cheese toastie", "toastie"],
     "Butter the outside of two slices of bread, put cheddar (or a mix with mozzarella) between them, and cook in a "
     "pan over medium-low heat for 3 to 4 minutes a side, pressing gently, until golden and melted. Low heat is the "
     "secret: it gives the cheese time to melt before the bread burns."),
    ("quesadilla", ["quesadilla", "quesadillas"],
     "Sprinkle shredded cheese over half a flour tortilla, add cooked chicken, beans or peppers if you like, fold it "
     "over and cook in a dry or lightly oiled pan over medium heat for 2 to 3 minutes a side, until crisp and "
     "melted. Cut it into wedges and serve with salsa, sour cream or guacamole."),
    ("popcorn", ["popcorn"],
     "Heat 3 tablespoons of oil with 3 kernels in a large pot over medium-high heat; when they pop, add 1/2 cup "
     "(100 g) of kernels, cover and shake the pot now and then. Take it off the heat when the pops slow to 2 or 3 "
     "seconds apart, and toss with melted butter and salt.", ["movie", "movies", "microwave popcorn bag"]),
    ("deviled_eggs", ["deviled eggs", "devilled eggs"],
     "Hard-boil 6 eggs for 11 to 12 minutes, cool them in ice water, peel and halve them. Mash the yolks with 3 "
     "tablespoons of mayo, 1 teaspoon of Dijon mustard, a splash of vinegar, salt and pepper, spoon or pipe it back "
     "into the whites, and dust with paprika."),
    ("potato_salad", ["potato salad"],
     "Boil 2 lb (900 g) of cubed waxy potatoes in salted water for 10 to 12 minutes until just tender, drain, and "
     "toss with a splash of vinegar while warm. Once cool, mix in 1/2 cup of mayo, a spoonful of mustard, chopped "
     "celery, red onion and pickles or hard-boiled eggs, season well and chill for an hour.",
     ["how long", "boil the potatoes"]),
    ("coleslaw", ["coleslaw", "cole slaw", "slaw"],
     "Toss 6 cups of shredded cabbage and a grated carrot with a dressing of 1/2 cup (120 ml) of mayo, 1 tablespoon "
     "each of vinegar and sugar, and salt and pepper. For a lighter, tangy slaw, use olive oil, apple cider vinegar "
     "and a little honey instead. Let it sit 30 minutes so the cabbage softens slightly."),
    ("bruschetta", ["bruschetta"],
     "Dice 4 ripe tomatoes and mix them with a minced garlic clove, torn basil, a tablespoon of olive oil, a splash "
     "of balsamic and salt. Toast or grill slices of baguette brushed with olive oil, rub them with a cut garlic "
     "clove, and spoon the tomatoes on just before serving so the bread stays crisp."),
    ("stuffed_peppers", ["stuffed peppers", "stuffed bell peppers"],
     "Halve 4 bell peppers and scoop out the seeds. Fill them with browned ground beef or turkey mixed with cooked "
     "rice, a cup of tomato sauce, onion, garlic and seasoning, top with cheese, and bake covered at 375 F (190 C) "
     "for 30 minutes, then uncovered for 10 to 15 more, until the peppers are tender."),
    ("enchiladas", ["enchiladas", "enchilada"],
     "Roll shredded cooked chicken, beans or cheese in warmed corn or flour tortillas, lay them seam side down in a "
     "baking dish over a little enchilada sauce, pour more sauce over the top and cover with shredded cheese. Bake "
     "at 375 F (190 C) for 20 to 25 minutes, until bubbling."),
    ("fajitas", ["fajitas", "fajita"],
     "Slice chicken or steak, 2 bell peppers and an onion into strips, toss with oil, lime juice, chili powder, "
     "cumin, garlic powder, paprika and salt, and sear in a very hot skillet in batches, about 5 to 7 minutes for "
     "chicken. Serve in warm tortillas with salsa, guacamole and sour cream."),
    ("tacos", ["tacos", "taco", "taco meat", "taco seasoning", "ground beef tacos"],
     "Brown 1 lb (450 g) of ground beef with a chopped onion, drain the fat, then stir in 1 tablespoon of chili "
     "powder, 1 teaspoon each of cumin and paprika, 1/2 teaspoon each of garlic powder, oregano and salt, and 1/2 "
     "cup (120 ml) of water, and simmer 5 minutes until saucy. Serve in warm tortillas with lettuce, cheese, salsa "
     "and sour cream.", ["toppings", "taco bar", "fish tacos", "tuesday", "restaurant", "truck"]),
    ("chicken_parmesan", ["chicken parmesan", "chicken parm", "chicken parmigiana"],
     "Pound chicken breasts to an even 1/2 inch (1 cm), dip them in flour, beaten egg and breadcrumbs mixed with "
     "Parmesan, and pan-fry in oil for 3 to 4 minutes a side until golden. Top with marinara and mozzarella and "
     "bake at 425 F (220 C) for 10 to 15 minutes, until the cheese bubbles and the chicken reaches 165 F (74 C)."),
    ("granola", ["granola"],
     "Mix 3 cups (270 g) of rolled oats and 1 cup of chopped nuts with 1/3 cup (80 ml) each of maple syrup or honey "
     "and oil, plus a pinch of salt and cinnamon. Spread it on a lined baking sheet and bake at 325 F (165 C) for 20 "
     "to 25 minutes, stirring halfway, then let it cool completely so it crisps, and stir in dried fruit.",
     ["granola bar", "granola bars"]),
    ("overnight_oats", ["overnight oats"],
     "Mix 1/2 cup (45 g) of rolled oats with 1/2 cup (120 ml) of milk, 1/4 cup of yogurt, a teaspoon of chia seeds "
     "and a little honey in a jar, and refrigerate overnight. In the morning, top with fruit, nuts or peanut butter. "
     "They keep 3 to 4 days, so you can make several jars at once."),
    ("cold_brew", ["cold brew", "cold brew coffee", "iced coffee"],
     "Stir 1 cup (about 85 g) of coarsely ground coffee into 4 cups (1 liter) of cold water, cover, and leave it at "
     "room temperature or in the fridge for 12 to 18 hours. Strain it through a sieve lined with a coffee filter, "
     "then dilute the concentrate about half and half with water or milk and serve over ice.",
     ["caffeine", "starbucks", "machine"]),
    ("smoothie", ["smoothie", "smoothies", "fruit smoothie", "banana smoothie"],
     "Blend 1 cup (240 ml) of milk, yogurt or juice with about 1 1/2 cups of frozen fruit, like a banana and a "
     "handful of berries or mango, until smooth, about a minute. Frozen fruit makes it thick and cold without "
     "ice, and a handful of spinach, a spoonful of peanut butter or some oats makes it more filling.",
     ["shop", "bar", "blender", "which fruits", "best fruits", "ideas", "flavors", "weight", "protein shake"]),
    ("lemonade", ["lemonade"],
     "Stir 1 cup (200 g) of sugar into 1 cup (240 ml) of hot water until dissolved, then mix with 1 cup of fresh "
     "lemon juice (5 or 6 lemons) and 4 to 5 cups of cold water. Taste, adjust the sweetness, and serve over ice "
     "with lemon slices.", ["stand", "sell", "selling", "business"]),
    ("apple_crumble", ["apple crumble", "apple crisp", "crumble", "fruit crumble", "fruit crisp"],
     "Toss 6 sliced apples with a little sugar, cinnamon and lemon juice in a baking dish. Rub 1 cup (125 g) of "
     "flour, 1/2 cup (100 g) of sugar and 1/2 cup (115 g) of cold butter into crumbs, adding some oats if you like, "
     "scatter it over the apples and bake at 375 F (190 C) for 35 to 45 minutes, until golden and bubbling."),
    ("apple_pie", ["apple pie"],
     "Toss 6 to 7 sliced apples (about 2 1/2 lb, a mix of tart and sweet) with 1/2 cup (100 g) of sugar, 2 "
     "tablespoons of flour, cinnamon and lemon juice, pile them into a pastry-lined pie dish, cover with a top "
     "crust and cut a few vents. Bake at 425 F (220 C) for 20 minutes, then at 375 F (190 C) for 35 to 45 more, "
     "until the juices bubble."),
    ("sushi", ["sushi", "sushi rolls", "maki"], _sushi),
    ("chicken_wings", ["chicken wings", "wings", "buffalo wings"],
     "For crispy oven wings, pat 2 lb (900 g) of wings very dry, toss them with 1 tablespoon of baking powder (not "
     "soda) and a teaspoon of salt, and bake on a rack at 425 F (220 C) for 45 to 50 minutes, flipping halfway. "
     "Toss them in buffalo sauce (hot sauce and melted butter) or BBQ sauce just before serving.",
     ["fry", "fried", "frying", "deep fry", "air fryer", "air fry", "grill", "grilled", "grilling", "smoke",
      "chicken wings or", "airplane", "plane", "angel", "bird", "birds", "insect", "insects", "butterfly"]),
    ("meat_sauce", ["bolognese", "meat sauce", "ragu", "spaghetti bolognese"],
     "Brown 1 lb (450 g) of ground beef (or half beef, half pork) in olive oil, add a finely chopped onion, carrot "
     "and celery stick and cook 5 minutes, then 2 garlic cloves, 2 tablespoons of tomato paste, a splash of red "
     "wine or milk, and a 28 oz (800 g) can of crushed tomatoes. Simmer gently for at least 45 minutes, up to 2 "
     "hours, and season to taste."),
    ("shepherds_pie", ["shepherd's pie", "shepherds pie", "cottage pie"],
     "Brown 1 lb (450 g) of ground lamb (or beef for cottage pie) with onion and carrot, stir in a tablespoon of "
     "flour, tomato paste, Worcestershire sauce and a cup of stock, and simmer 15 minutes with a handful of peas. "
     "Spread it in a dish, top with mashed potatoes, rough up the surface with a fork, and bake at 400 F (200 C) "
     "for 25 minutes until golden."),
    ("chicken_pot_pie", ["pot pie", "chicken pot pie"],
     "Cook diced onion, carrot and celery in butter, stir in 1/3 cup (40 g) of flour, then 2 cups (480 ml) of "
     "chicken stock and 1/2 cup of milk and simmer until thick. Add 3 cups of cooked chicken and a cup of peas, "
     "pour it into a pie dish, cover with pie crust or puff pastry, cut vents and bake at 400 F (200 C) for 30 to "
     "35 minutes, until golden."),
    ("fried_chicken", ["fried chicken", "southern fried chicken", "crispy chicken"],
     "Soak chicken pieces in buttermilk with salt and hot sauce for at least 4 hours, then dredge them in flour "
     "seasoned with salt, pepper, paprika and garlic powder. Fry in oil at 325 to 350 F (165 to 175 C) for 12 to "
     "15 minutes for bone-in pieces, turning once, until golden and 165 F (74 C) inside, and drain on a rack.",
     ["oil", "oils", "air fryer", "air fry", "oven", "bake", "baked", "restaurant", "kfc"]),
]

KEEP = {"no_churn_ice_cream": ("without",)}

ENTRIES = [_dish(row[0], row[1], row[2], row[3] if len(row) > 3 else (), KEEP.get(row[0], ())) for row in DISHES]

ENTRIES.append(
    {"id": "cooking.recipe.sauce_acidity",
     "any": ["acidic", "too acidic", "too sour", "too tangy", "bitter", "acidity"],
     "also": [["tomato sauce", "pasta sauce", "spaghetti sauce", "marinara", "red sauce", "tomato soup", "chili",
               "bolognese", "sauce"]],
     "not": NOT_FOOD_FOR + ["stomach", "reflux", "heartburn", "soil", "coffee"],
     "weight": 0.1,
     "answers": ["Simmer it a little longer, then add a pinch of sugar or a finely grated carrot to balance the acid. "
                 "For a really sharp sauce, stir in a tiny pinch of baking soda, about 1/4 teaspoon per quart (1 "
                 "liter), which neutralizes acid as it fizzes; a knob of butter or a splash of cream rounds it out "
                 "too."]})
ENTRIES.append(
    {"id": "cooking.recipe.risotto_rice",
     "any": ["risotto"],
     "also": [["which rice", "what rice", "type of rice", "kind of rice", "best rice", "rice for risotto",
               "rice should i use", "rice do i use", "arborio"]],
     "not": NOT_FOOD_FOR,
     "weight": 0.1,
     "answers": [_risotto]})
ENTRIES.append(
    {"id": "cooking.recipe.taco_toppings",
     "any": ["toppings", "topping", "fixings", "taco bar"],
     "also": [["taco", "tacos", "taco bar", "taco night", "taco tuesday", "nachos", "burrito", "burritos"]],
     "not": NOT_FOOD_FOR + ["restaurant", "restaurants", "near me", "pizza", "ice cream"],
     "answers": ["Set out shredded lettuce, diced tomatoes or pico de gallo, shredded cheese, sour cream, guacamole "
                 "or sliced avocado, salsa, chopped onion and cilantro, pickled jalapenos and lime wedges. For "
                 "something extra, add quick-pickled red onions, crumbled cotija or a crunchy cabbage slaw."]})
