"""Food and drink lists for the examples module that had no row and fell to a fallback or to a
neighbor's list: kinds of hot chocolate, granola and snack bars, protein bars, chocolate, doughnuts,
dumplings, potato chips, milk and noodles. How-to and recipe asks for these foods stay with the
cooking knowledge entries, so each row skips making and baking words.
"""

_PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "bird", "birds",
         "hamster", "rabbit", "guinea pig"]
_HOW = ["make", "making", "homemade", "recipe", "recipes", "how do i", "how to", "bake", "baking", "cook",
        "cooking", "melt", "melting"]

LISTS = [
    {"id": "food.hot_chocolate_kinds",
     "any": ["hot chocolate*", "hot cocoa*", "drinking chocolate", "cocoa drinks"],
     "not": _PETS + _HOW + ["calories", "caffeine", "healthy", "healthier", "powder brand", "mix brand"],
     "answers": ["Popular kinds of hot chocolate are classic milk hot chocolate, rich dark hot chocolate, creamy white "
                 "hot chocolate, and Mexican hot chocolate spiced with cinnamon and a pinch of chili. Thick Italian "
                 "cioccolata calda and Spanish hot chocolate for dipping churros are almost like pudding, and "
                 "peppermint, salted caramel and mocha are favorite flavors, topped with whipped cream or "
                 "marshmallows."]},

    {"id": "food.snack_bars",
     "any": ["granola bar*", "snack bar*", "cereal bar*", "breakfast bar*", "nut bar*", "fruit bar*", "oat bar*",
             "chewy bar*", "fruit and nut bar*"],
     "not": _PETS + _HOW + ["protein bar", "protein bars", "candy bar", "candy bars", "chocolate bar",
                            "chocolate bars"],
     "answers": ["Popular granola and snack bars include Nature Valley Crunchy and Chewy bars, Quaker Chewy, KIND bars "
                 "with whole nuts and honey, Clif bars for energy, Larabar, made from just dates and nuts, and Kashi "
                 "and Nature's Bakery fig bars. For a healthier pick, look for one with under 8 grams of sugar and at "
                 "least 3 grams of fiber."]},

    {"id": "food.protein_bars",
     "any": ["protein bar*", "energy bar*", "high protein bar*"],
     "not": _PETS + _HOW,
     "answers": ["Well-liked protein bars include Quest bars (about 20 g of protein and little sugar), RXBAR, made from "
                 "egg whites, dates and nuts, ONE bars, Pure Protein, Built bars, and Clif Builders for a bigger "
                 "protein hit. For a snack rather than a meal, aim for 10 to 20 g of protein, under 10 g of sugar and "
                 "a short ingredient list."]},

    {"id": "food.chocolate_kinds",
     "any": ["chocolate", "chocolates", "types of chocolate", "kinds of chocolate"],
     "not": _PETS + _HOW + ["hot chocolate", "hot cocoa", "chocolate cake", "chocolate cakes", "chocolate chip",
                            "chocolate chips", "chocolate bar", "chocolate bars", "chocolate milk", "milk chocolate or",
                            "chocolate lab", "chocolate labs", "chocolate labrador", "dessert", "desserts", "cookie",
                            "cookies", "brownie", "brownies", "frosting", "ice cream", "candy", "candies",
                            "fondue", "mousse", "truffle recipe", "gift", "gifts", "box", "boxes"],
     "answers": ["The three main kinds are dark chocolate, with 50 to 90% cocoa (bittersweet and semisweet are both "
                 "dark), milk chocolate, sweeter and creamier with milk powder, and white chocolate, made from cocoa "
                 "butter with no cocoa solids at all. There's also naturally pink, fruity ruby chocolate and "
                 "unsweetened baking chocolate. Well-loved makers include Lindt, Ghirardelli, Godiva, Cadbury and "
                 "Toblerone."]},

    {"id": "food.doughnut_kinds",
     "any": ["donut*", "doughnut*"],
     "not": _PETS + _HOW + ["fry", "frying", "calories", "healthy", "dough", "near me", "shop", "shops", "store",
                            "stores", "donut hole", "pool", "float", "floats", "tire", "tires"],
     "answers": ["Popular doughnuts are the classic glazed yeast ring, Boston cream, jelly-filled, chocolate frosted "
                 "with sprinkles, old-fashioned cake doughnuts, crullers, apple fritters and maple bars. Around the "
                 "world, try Italian bomboloni, French beignets, Polish paczki and Spanish churros, which are close "
                 "cousins."]},

    {"id": "food.dumpling_kinds",
     "any": ["dumpling*"],
     "not": _PETS + _HOW + ["fold", "folding", "wrap", "wrapping", "freeze", "freezing", "steam", "steaming",
                            "fry", "frying", "boil", "boiling", "calories", "dough"],
     "answers": ["Popular dumplings include Chinese jiaozi (called potstickers when pan-fried), soup-filled "
                 "xiaolongbao, shrimp har gow and pork shumai from dim sum, Japanese gyoza, Korean mandu, Nepali and "
                 "Tibetan momos, Polish pierogi, Georgian khinkali and Italian ravioli. In the American South, chicken "
                 "and dumplings means fluffy drop dumplings simmered in the stew."]},

    {"id": "food.potato_chips",
     "any": ["chips", "potato chips", "crisps", "tortilla chips", "kettle chips"],
     "not": _PETS + _HOW + ["chocolate chip", "chocolate chips", "computer", "computers", "semiconductor",
                            "semiconductors", "poker", "casino", "fish and chips", "chip shop", "baked chips",
                            "healthy", "healthier", "calories", "microchip", "microchips", "wood chips", "paint chips",
                            "blue chip", "blue chips", "chipmunk", "chipmunks", "fries", "salsa", "dip", "dips",
                            "flavor", "flavors", "flavour", "flavours", "phone", "phones", "processor", "processors",
                            "gpu", "cpu", "credit card", "card"],
     "answers": ["Best-selling chips include Lay's, Doritos, Pringles, Ruffles, Cheetos, Tostitos tortilla chips, "
                 "Kettle Brand and Cape Cod kettle-cooked chips, Fritos and Sun Chips. The classic flavors are plain "
                 "salted, sour cream and onion, barbecue, salt and vinegar, and cheddar."]},

    {"id": "food.milk_kinds",
     "any": ["kinds of milk", "types of milk", "milk alternative*", "plant milk*", "plant based milk*",
             "non dairy milk*", "dairy free milk*", "milk substitute*", "nut milk*", "milks", "milk"],
     "not": _PETS + _HOW + ["breast", "breastfeeding", "baby", "babies", "infant", "formula", "toddler",
                            "milk teeth", "milk tooth", "milk snake", "milk thistle", "milkshake", "milkshakes",
                            "chocolate milk", "milk chocolate", "spilled milk", "expired", "how long", "go bad",
                            "goes bad", "sour", "freeze", "store", "storing", "pumping", "pump", "cow", "cows",
                            "goat", "goats", "farm", "dairy farm", "milk carton", "price", "prices", "cost"],
     "answers": ["Cow's milk comes as whole (about 3.25% fat), 2%, 1% and skim, plus lactose-free versions. The popular "
                 "plant milks are oat milk, the creamiest for coffee, almond milk, the lowest in calories, soy milk, "
                 "the closest to dairy in protein, and coconut, rice, cashew and pea milk. Goat's milk is another "
                 "option that some people find easier to digest."]},

    {"id": "food.noodle_kinds",
     "any": ["noodle*", "asian noodle*", "rice noodle*", "egg noodle*"],
     "not": _PETS + _HOW + ["pool noodle", "pool noodles", "noodle around", "noodling", "instant", "calories",
                            "healthy", "healthier"],
     "answers": ["Popular noodles include Japanese ramen, thick, chewy udon and buckwheat soba, Chinese egg noodles for "
                 "lo mein and chow mein, flat rice noodles for pad thai and pho, thin rice vermicelli for spring rolls "
                 "and salads, and Korean glass noodles made from sweet potato starch for japchae. In Western "
                 "kitchens, egg noodles go into chicken noodle soup and stroganoff."]},
]
