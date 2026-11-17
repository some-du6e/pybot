"""Short recipes for baked goods with no other entry: cinnamon rolls, biscuits, cornbread, scones, chocolate and
vanilla cake, cupcakes, carrot cake, tiramisu, pumpkin pie, naan, flour tortillas and croutons.

Rows use the same builder as recipes.py. Technique and problem asks (how long, which temperature, why it sank,
decorating, frosting) stay with the baking.py entries, so these rows skip them.
"""

from .recipes import _dish

# Asks about a step or a problem, which baking.py answers.
NOT_BAKE_STEP = ["temperature", "how long", "sank", "sinking", "dry", "dense", "rise", "rising", "decorate",
                 "decorating", "frosting", "icing", "sticking", "stuck", "burnt", "burned", "flavor", "flavors",
                 "ideas", "mixer", "done", "cool", "cooling"]

BAKES = [
    ("cinnamon_rolls", ["cinnamon rolls", "cinnamon roll", "cinnamon buns", "cinnamon bun"],
     "Knead a soft dough of 3 1/2 cups (440 g) of flour, a packet of instant yeast, 1/4 cup of sugar, 1 cup (240 ml) "
     "of warm milk, 1/3 cup (75 g) of melted butter, an egg and a pinch of salt, and let it rise until doubled. Roll it "
     "out, spread with soft butter, brown sugar and cinnamon, roll up and cut 12 slices, let them rise 30 minutes and "
     "bake at 350 F (175 C) for 20 to 25 minutes."),
    ("biscuits", ["biscuits", "buttermilk biscuits", "southern biscuits", "flaky biscuits"],
     "Cut 1/2 cup (115 g) of cold butter into 2 cups (250 g) of flour mixed with 1 tablespoon of baking powder, 1/2 "
     "teaspoon of baking soda and 1 teaspoon of salt until it looks like coarse crumbs, then stir in 3/4 cup (180 ml) "
     "of cold buttermilk just until it comes together. Pat it 3/4 inch (2 cm) thick, cut straight down without "
     "twisting, and bake at 450 F (230 C) for 12 to 15 minutes.", ["dog", "dogs", "dog biscuits", "cookie"]),
    ("cornbread", ["cornbread", "corn bread", "cornbread muffins", "corn bread muffins", "corn muffins"],
     "Whisk 1 cup (150 g) of cornmeal, 1 cup (125 g) of flour, 1/4 cup of sugar, 1 tablespoon of baking powder and 1/2 "
     "teaspoon of salt, then stir in 1 cup (240 ml) of milk or buttermilk, an egg and 1/3 cup (75 g) of melted butter. "
     "Bake it in a greased 8 inch (20 cm) pan or a hot cast-iron skillet at 400 F (200 C) for 20 to 25 minutes, or as "
     "muffins for 15 to 18."),
    ("scones", ["scones", "scone"],
     "Rub 1/2 cup (115 g) of cold butter into 2 cups (250 g) of flour with 1 tablespoon of baking powder, 1/4 cup of "
     "sugar and a pinch of salt, then stir in 2/3 cup (160 ml) of cold milk or cream, and raisins if you like, just "
     "until it comes together. Pat it 1 inch (2.5 cm) thick, cut rounds, brush with milk and bake at 425 F (220 C) for "
     "12 to 15 minutes. Serve with jam and clotted cream."),
    ("chocolate_cake", ["chocolate cake", "chocolate layer cake", "chocolate sheet cake"],
     "Whisk 1 3/4 cups (220 g) of flour, 2 cups (400 g) of sugar, 3/4 cup (65 g) of cocoa, 1 1/2 teaspoons each of "
     "baking powder and baking soda and a teaspoon of salt, then beat in 2 eggs, 1 cup (240 ml) of milk, 1/2 cup of "
     "oil and 2 teaspoons of vanilla, and finally 1 cup of boiling water or hot coffee. Bake in two greased 9 inch (23 "
     "cm) pans at 350 F (175 C) for 30 to 35 minutes.", NOT_BAKE_STEP + ["birthday", "best", "favorite"]),
    ("vanilla_cake", ["vanilla cake", "sponge cake", "victoria sponge", "yellow cake", "plain cake", "simple cake"],
     "Beat 1 cup (225 g) of soft butter with 1 cup (200 g) of sugar until pale, add 4 eggs one at a time, then fold in "
     "1 3/4 cups (225 g) of self-raising flour (or all-purpose plus 2 teaspoons of baking powder), a splash of milk and "
     "a teaspoon of vanilla. Bake in two greased, lined 8 inch (20 cm) pans at 350 F (175 C) for 20 to 25 minutes, "
     "until springy.", NOT_BAKE_STEP + ["ingredients", "need", "birthday", "favorite"]),
    ("cupcakes", ["cupcakes", "cupcake", "vanilla cupcakes"],
     "Beat 1/2 cup (115 g) of soft butter with 3/4 cup (150 g) of sugar until fluffy, beat in 2 eggs and 2 teaspoons of "
     "vanilla, then mix in 1 1/2 cups (190 g) of flour, 1 1/2 teaspoons of baking powder and a pinch of salt, "
     "alternating with 1/2 cup (120 ml) of milk. Fill 12 lined muffin cups two-thirds full and bake at 350 F (175 C) for "
     "18 to 20 minutes, then cool before frosting.", NOT_BAKE_STEP),
    ("carrot_cake", ["carrot cake"],
     "Whisk 2 cups (250 g) of flour, 2 teaspoons of baking powder, 1 teaspoon of baking soda, 2 teaspoons of cinnamon "
     "and a pinch of salt. Beat 4 eggs with 1 1/2 cups (300 g) of sugar and 1 cup (240 ml) of oil, fold in the dry mix "
     "and 3 cups (300 g) of grated carrots, plus walnuts or raisins, and bake in two 9 inch (23 cm) pans at 350 F "
     "(175 C) for 30 to 35 minutes. Frost with cream cheese frosting.", NOT_BAKE_STEP),
    ("tiramisu", ["tiramisu"],
     "Whisk 4 egg yolks with 1/2 cup (100 g) of sugar until pale, beat in 1 cup (225 g) of mascarpone, and fold in 1 cup "
     "(240 ml) of cream whipped to soft peaks. Dip ladyfingers quickly in strong cooled coffee, with a splash of rum or "
     "marsala if you like, layer them with the cream in a dish, repeat, dust with cocoa and chill for at least 6 "
     "hours."),
    ("pumpkin_pie", ["pumpkin pie"],
     "Whisk a 15 oz (425 g) can of pumpkin puree with a 12 oz (354 ml) can of evaporated milk, 3/4 cup (150 g) of sugar, "
     "2 eggs, 1 1/2 teaspoons of pumpkin pie spice and a pinch of salt. Pour it into an unbaked pie crust and bake at "
     "425 F (220 C) for 15 minutes, then at 350 F (175 C) for 40 to 50 more, until the center barely jiggles."),
    ("naan", ["naan", "naan bread", "nan bread"],
     "Mix 2 cups (250 g) of flour, a teaspoon each of instant yeast and sugar, 1/2 teaspoon of salt, 1/2 cup (120 g) of "
     "plain yogurt and about 1/3 cup (80 ml) of warm water into a soft dough, knead briefly and let it rise an hour. "
     "Roll 6 ovals and cook them in a very hot dry cast-iron pan for 1 to 2 minutes a side, until puffed and charred in "
     "spots, then brush with garlic butter."),
    ("tortillas", ["tortillas", "flour tortillas", "homemade tortillas", "tortilla"],
     "Mix 2 cups (250 g) of flour with a teaspoon of salt and 1/2 teaspoon of baking powder, rub in 1/4 cup (55 g) of "
     "lard, butter or oil, then add about 3/4 cup (180 ml) of warm water and knead into a soft dough. Rest it 20 "
     "minutes, divide into 8 balls, roll them thin and cook in a hot dry skillet for 30 to 60 seconds a side, until "
     "puffed with brown spots.", ["chips", "tortilla chips", "warm", "warm up", "soft", "wrap", "wraps"]),
    ("croutons", ["croutons", "crouton"],
     "Cut day-old bread into 3/4 inch (2 cm) cubes, toss with olive oil, salt, garlic powder and dried herbs, and bake "
     "on a sheet pan at 375 F (190 C) for 10 to 15 minutes, stirring once, until golden and crisp. They keep about a "
     "week in an airtight container."),
]

ENTRIES = [_dish(row[0], row[1], row[2], row[3] if len(row) > 3 else ()) for row in BAKES]
