"""Desserts: dessert ideas for an occasion or a need (holidays, no-bake, vegan, for a crowd, summer,
kids, quick, chocolate, fruit, healthy), cakes for birthdays and weddings, Christmas cookies, pies,
ice cream flavors and toppings.

Plain list asks ("popular desserts", "types of cake") are answered by the examples module from
pybot/knowledge/lists/food.py at 0.72; our general entries carry -0.1 so they only answer phrasings
it misses, while the narrow entries carry +0.12 because they fit the ask better than a general list.
Baking how-tos (times, temperatures, sunken cakes, frosting) live in pybot/knowledge/cooking/baking.py,
so every entry keeps HOWTO and baking-problem words in `not`. Desserts of one cuisine ("Italian
desserts") are in cuisines.py.
"""

from ._shared import HEALTHY, HOWTO, KIDS, NOT_FOOD_FOR, PICKS, QUICK, first

NOT_BAKING = ["sank", "sink", "sunk", "dry", "dense", "moist", "fluffy", "frosting", "icing", "decorate",
              "decorating", "rise", "rising", "oven", "pan", "batter", "mixer", "flour", "eggs", "butter", "sugar free"]
DESSERT_WORDS = ["dessert", "desserts", "something sweet", "sweet treat", "sweet treats", "sweet tooth", "sweets",
                 "pudding", "puddings"]
NOT_DESSERT = HOWTO + NOT_FOOD_FOR + ["wine", "dessert wine", "desert", "deserts", "diabetes", "diabetic", "teeth",
                                      "cavities", "cavity", "dentist", "trick or treat", "treat my", "treat yourself",
                                      "treat you", "treat them", "treat it", "treat a", "treat the", "treatment",
                                      "treatments", "yorkshire pudding", "black pudding", "proof is in the pudding"]

_DESSERT_DEFAULT = (
    "Popular desserts fall into a few families: cakes (chocolate, carrot, cheesecake), cookies and brownies, pies and "
    "tarts (apple, pecan, lemon), puddings and custards (crème brûlée, panna cotta, chocolate mousse), frozen treats "
    "like ice cream, gelato and sorbet, and pastries such as éclairs and cream puffs.")

DESSERT_VARIANTS = [
    (("christmas", "xmas", "festive"),
     "Christmas classics: a Yule log (bûche de Noël), gingerbread and sugar cookies, Christmas pudding with brandy "
     "butter, stollen or fruitcake, peppermint bark, and a pecan or mince pie. A trifle or a pavlova with berries "
     "makes a lighter, show-stopping finish."),
    (("thanksgiving",),
     "Pie rules at Thanksgiving: pumpkin is the classic, with pecan, apple and sweet potato close behind. For "
     "something different, try pumpkin cheesecake, apple crisp, or a maple pecan bread pudding."),
    (("halloween",),
     "Halloween treats: caramel or candy apples, pumpkin cupcakes, 'dirt cups' (chocolate pudding with crushed cookies "
     "and gummy worms), spiderweb brownies, popcorn balls and monster cookies loaded with candy."),
    (("easter",),
     "Easter favorites: carrot cake with cream cheese frosting, hot cross buns, lemon tart, a nest cake topped with "
     "mini chocolate eggs, coconut macaroons, and in Italy, the dove-shaped colomba cake."),
    (("valentine", "valentines", "romantic", "date night", "anniversary", "for two"),
     "For a romantic dessert, try molten chocolate lava cakes, chocolate-dipped strawberries, crème brûlée, tiramisu "
     "or a chocolate fondue for two. Lava cakes look impressive but take about 12 minutes in the oven."),
    (("no bake", "without baking", "no oven", "without an oven", "without oven", "no baking"),
     "No-bake favorites: icebox cake (cookies layered with whipped cream that soften overnight), no-bake cheesecake, "
     "chocolate mousse, peanut butter oat bars, tiramisu, chocolate truffles, and frozen yogurt bark with berries. All "
     "you need is a fridge or freezer."),
    (("vegan", "dairy free", "plant based", "egg free", "eggless", "without eggs", "without dairy"),
     "Vegan desserts that don't feel like a compromise: dark chocolate avocado mousse, fruit sorbet, coconut milk "
     "panna cotta or rice pudding, banana 'nice cream', oat and fruit crumbles made with coconut oil, and dark "
     "chocolate-dipped strawberries. Many dark chocolates are dairy-free too."),
    (("party", "parties", "crowd", "potluck", "large group", "big group", "guests", "bbq", "barbecue", "cookout"),
     "For a crowd, pick desserts you can make ahead and slice: a sheet cake, brownies or blondies, a big trifle, "
     "cheesecake bars, cupcakes or a cookie platter. A make-your-own sundae bar is always a hit with kids."),
    (("summer", "hot day", "hot weather", "refreshing", "cold dessert", "cold desserts", "frozen"),
     "On hot days, cool desserts win: ice cream or gelato, sorbet, homemade popsicles from blended fruit, key lime "
     "pie, an icebox cake, watermelon with mint and lime, or a berry pavlova."),
    (KIDS,
     "Kid favorites: chocolate chip cookies, brownies, cupcakes they can decorate themselves, ice cream sundaes, "
     "rice crispy treats, fruit kebabs with yogurt dip, and banana splits."),
    (HEALTHY,
     "Lighter picks that still feel like dessert: Greek yogurt with berries and honey, baked apples or pears with "
     "cinnamon, a couple of squares of dark chocolate (70% or more) with almonds, frozen banana 'nice cream', chia "
     "pudding made with milk and vanilla, or grilled pineapple."),
    (QUICK,
     "Quick and easy ones: chocolate-dipped strawberries, a 2-minute mug brownie in the microwave, affogato (a scoop "
     "of vanilla ice cream with hot espresso poured over), a no-bake cheesecake in jars, banana 'nice cream' blended "
     "from frozen bananas, or yogurt parfaits layered with granola and berries."),
    (("chocolate", "chocolatey", "chocolaty", "cocoa"),
     "Chocolate lovers can't go wrong with molten lava cakes, fudgy brownies, chocolate mousse, a flourless "
     "chocolate cake, a chocolate tart with a cookie crust, or chocolate fondue with strawberries and marshmallows "
     "for dipping."),
    (("fruit", "fruits", "fruity", "fruit based", "berry", "berries", "apple", "apples", "peach", "peaches", "lemon",
      "strawberry", "strawberries", "cherry", "cherries", "mango", "pear", "pears", "citrus"),
     "Fruit desserts to try: apple pie or apple crisp, peach cobbler, strawberry shortcake, a berry pavlova (crisp "
     "meringue with cream and fruit), lemon tart, banana pudding and cherry clafoutis. For something lighter, try "
     "pears poached in wine or a mango sorbet."),
]
OCCASION_WORDS = sorted({p for phrases, _ in DESSERT_VARIANTS for p in phrases})

_CAKE_DEFAULT = (
    "Chocolate cake is the all-time favorite, followed by vanilla, red velvet with cream cheese frosting, carrot cake, "
    "lemon drizzle and cheesecake. For something special, try a Black Forest cake (chocolate, cherries and cream), a "
    "coconut layer cake, or a light angel food cake with berries.")

CAKE_VARIANTS = [
    (("wedding", "weddings"),
     "Popular wedding cake flavors are vanilla or almond sponge, lemon with raspberry, red velvet, chocolate and "
     "carrot cake, often with a different flavor in each tier. Naked cakes and cupcake towers are popular "
     "alternatives to a fondant cake."),
    (("birthday", "birthdays", "celebration"),
     "For a birthday, chocolate cake with chocolate buttercream is the safest crowd-pleaser, followed by vanilla "
     "funfetti, red velvet with cream cheese frosting, an ice cream cake, or a cookies and cream cake. For kids, a "
     "sprinkle-covered vanilla sheet cake is easy to cut and serve."),
    (("anniversary", "anniversaries", "retirement", "graduation", "engagement", "mother's day", "father's day",
      "valentine's", "valentines", "special occasion"),
     "For a celebration that feels special without fancy skills, bake a two-layer vanilla or chocolate cake filled "
     "with whipped cream and fresh berries, a Victoria sponge with jam and cream, or a rich flourless chocolate cake "
     "dusted with cocoa. Finish it with fresh flowers, berries or their initials piped in melted chocolate."),
    (("easy", "easiest", "simple", "beginner", "beginners", "first time", "quick"),
     "Easy cakes to start with: a one-bowl chocolate cake, a simple vanilla sheet cake, banana bread, a lemon "
     "drizzle loaf, carrot cake, or a classic pound cake. Loaf and sheet cakes need no layering or fancy decorating."),
    (HEALTHY,
     "Lighter cakes: angel food cake (made with egg whites and no butter), a fruit-topped sponge, olive oil and "
     "citrus cake, carrot or zucchini cake with less sugar, or flourless almond cake. Serve smaller slices with fresh "
     "berries instead of frosting."),
]
CAKE_OCCASIONS = sorted({p for phrases, _ in CAKE_VARIANTS for p in phrases})

CAKE_WORDS = ["cake", "cakes", "types of cake", "types of cakes", "kinds of cake", "kinds of cakes", "cake flavor",
              "cake flavors", "cake flavour", "cake flavours", "popular cakes", "cake ideas"]
NOT_CAKE = HOWTO + NOT_BAKING + NOT_FOOD_FOR + ["rice cake", "rice cakes", "fish cake", "fish cakes", "crab cake",
                                                "crab cakes", "piece of cake", "pancake", "pancakes", "cake pop",
                                                "cake pops", "cake stand", "cake pan", "cake tin", "urinal",
                                                "cake topper", "bakery near", "near me", "deliver", "delivery",
                                                "price", "cost", "costs", "cupcake", "cupcakes"]

COOKIE_WORDS = ["cookie", "cookies", "biscuit", "biscuits", "types of cookies", "kinds of cookies", "cookie flavors",
                "cookie ideas", "cookie recipes"]
NOT_COOKIE = HOWTO + NOT_BAKING + NOT_FOOD_FOR + ["browser", "browsers", "website", "websites", "clear", "delete",
                                                  "accept", "tracking", "privacy", "cache", "chrome", "safari",
                                                  "firefox", "settings", "enable", "disable", "biscuits and gravy",
                                                  "fortune cookie", "dog biscuit", "dog biscuits", "chewy", "crispy",
                                                  "soft", "flat", "spread", "hard", "burnt", "dough"]
NOT_ICE_CREAM = HOWTO + NOT_FOOD_FOR + ["ice cream maker", "machine", "difference", "vs", "versus", "same as",
                                        "compared", "truck", "headache", "brain freeze", "near me", "shop near"]

ENTRIES = [
    {"id": "food.desserts.ideas",
     "any": DESSERT_WORDS + ["dessert ideas", "dessert recipes", "popular desserts", "types of dessert",
                             "types of desserts", "kinds of dessert", "kinds of desserts", "dessert types"],
     "also": [PICKS + ["craving", "crave", "make", "serve", "bring", "after dinner", "something"]],
     "not": NOT_DESSERT + OCCASION_WORDS,
     "weight": -0.1,
     "answers": [_DESSERT_DEFAULT]},
    {"id": "food.desserts.occasion",
     "any": OCCASION_WORDS,
     "also": [DESSERT_WORDS + ["treats"]],
     "not": NOT_DESSERT,
     "weight": 0.16,
     "answers": [lambda turn, ctx: first(turn, DESSERT_VARIANTS, _DESSERT_DEFAULT)]},
    {"id": "food.desserts.cakes",
     "any": CAKE_WORDS,
     "also": [PICKS + ["flavor", "flavors", "flavour", "flavours", "bake for", "make for", "order for", "get for"]],
     "not": NOT_CAKE + CAKE_OCCASIONS,
     "weight": -0.1,
     "answers": [_CAKE_DEFAULT]},
    {"id": "food.desserts.cake_occasion",
     "any": CAKE_OCCASIONS,
     "also": [["cake", "cakes", "cake flavor", "cake flavors", "cake flavour", "cake flavours"]],
     "not": [w for w in NOT_CAKE if w not in ("cost", "costs", "price")] + ["how much", "too much", "wedding dress",
                                                                            "wedding planning", "venue"],
     "weight": 0.16,
     "answers": [lambda turn, ctx: first(turn, CAKE_VARIANTS, _CAKE_DEFAULT)]},
    {"id": "food.desserts.cookies",
     "any": COOKIE_WORDS,
     "also": [PICKS + ["bake for", "make for", "bake sale"]],
     "not": NOT_COOKIE + ["christmas", "xmas", "holiday", "holidays", "festive", "cookie exchange"],
     "weight": -0.1,
     "answers": ["Chocolate chip is the classic, followed by oatmeal raisin, peanut butter, snickerdoodles (rolled in "
                 "cinnamon sugar), sugar cookies for decorating, shortbread and double chocolate. For something fancier, "
                 "try French macarons, Italian biscotti or chewy ginger molasses cookies."]},
    {"id": "food.desserts.christmas_cookies",
     "any": ["christmas", "xmas", "holiday", "holidays", "festive", "cookie exchange"],
     "also": [["cookie", "cookies", "biscuit", "biscuits"]],
     "not": NOT_COOKIE,
     "weight": 0.16,
     "answers": ["Christmas cookie favorites: gingerbread men, cut-out sugar cookies with icing, Russian tea cakes "
                 "(snowballs), peanut butter blossoms, shortbread, linzer cookies with jam, and crinkle cookies dusted "
                 "with powdered sugar."]},
    {"id": "food.desserts.pies",
     "any": ["pie", "pies", "types of pie", "types of pies", "kinds of pie", "kinds of pies", "pie flavors",
             "pie flavours"],
     "also": [PICKS + ["thanksgiving", "flavor", "flavors", "flavour", "flavours", "bake for", "make for"]],
     "not": HOWTO + NOT_BAKING + NOT_FOOD_FOR + ["pie chart", "pie charts", "pie crust", "crust", "shepherd",
                                                 "pot pie", "pork pie", "meat pie", "graph", "chart"],
     "answers": ["Apple is the classic, with pumpkin and pecan leading at Thanksgiving, then cherry, key lime, lemon "
                 "meringue, banana cream, blueberry and sweet potato. For savory pies, try chicken pot pie, shepherd's "
                 "pie or a steak and ale pie."]},
    {"id": "food.desserts.ice_cream",
     "any": ["ice cream", "ice creams", "gelato", "sorbet", "frozen yogurt", "froyo", "ice cream flavor",
             "ice cream flavors", "ice cream flavour", "ice cream flavours"],
     "also": [PICKS + ["flavor", "flavors", "flavour", "flavours", "order", "get", "try"]],
     "not": NOT_ICE_CREAM + ["topping", "toppings", "sundae", "sundaes"],
     "weight": -0.1,
     "answers": ["Vanilla is the top seller, followed by chocolate, cookies and cream, mint chocolate chip, strawberry, "
                 "butter pecan and salted caramel. For something different, try pistachio or stracciatella gelato, "
                 "mango sorbet, or Japanese mochi ice cream."]},
    {"id": "food.desserts.ice_cream_toppings",
     "any": ["topping", "toppings", "sundae", "sundaes"],
     "also": [["ice cream", "gelato", "frozen yogurt", "froyo", "sundae", "sundaes"]],
     "not": NOT_ICE_CREAM,
     "weight": 0.16,
     "answers": ["Favorite toppings: hot fudge, caramel sauce, sprinkles, whipped cream with a cherry, crushed cookies "
                 "or candy bars, chopped nuts, fresh berries or sliced banana, and a drizzle of peanut butter. A pinch "
                 "of flaky salt on caramel is a great grown-up touch."]},
]
