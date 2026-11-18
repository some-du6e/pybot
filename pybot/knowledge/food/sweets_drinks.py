"""Sweet, breakfast and drink asks that fell back or got a neighbouring topic: a dessert for the
fruit you have, an ice-cream maker's first batch and icy homemade ice cream, a gluten-free birthday
cake, crisp waffles, toast toppings, steeping tea by type, caffeine in herbal tea, Mexican hot
chocolate, cocoa vs hot chocolate, richer hot chocolate, easy tapas and paella at home, an easy
French dessert, crepes that tear, what a bistro serves and what prix fixe means.

Each entry needs the food word plus a word for the ask (a fix, a pick, a comparison), so the general
dessert, breakfast and cuisine lists keep the broad asks ("popular desserts?", "a French dish?").
"""

from ._shared import first

_DESSERT = ["dessert", "desserts", "something sweet", "sweet treat", "sweet treats", "a treat", "sweets",
            "bake", "baking", "bake with"]

_FRUIT_DESSERTS = [
    (("banana", "bananas"),
     "Bananas Foster is the quick one: melt butter with brown sugar and a pinch of cinnamon, add sliced bananas "
     "for 2 to 3 minutes until glossy, and spoon them warm over vanilla ice cream. With an hour to spare, the "
     "spottiest bananas make the best banana bread, and frozen slices blend into soft-serve 'nice cream'."),
    (("apple", "apples"),
     "An apple crisp is the easiest: toss sliced apples with sugar, cinnamon and a squeeze of lemon, cover them "
     "with a crumbly mix of oats, flour, brown sugar and butter, and bake at 350 F (175 C) for 40 to 45 minutes. "
     "Baked apples stuffed with oats and raisins, or a free-form apple galette, are just as simple."),
    (("peach", "peaches", "nectarine", "nectarines"),
     "Peach cobbler is hard to beat: toss sliced peaches with sugar and cinnamon, spoon a simple biscuit topping "
     "over them and bake at 375 F (190 C) for about 40 minutes. With no oven, halve them and grill or broil them "
     "cut side down until caramelized, then serve warm with ice cream or yogurt and honey."),
    (("strawberry", "strawberries"),
     "Strawberry shortcake is the classic: slice the berries, sprinkle them with a little sugar and let them sit "
     "20 minutes to get juicy, then pile them on split biscuits or sponge with whipped cream. An Eton mess, the "
     "same berries and cream folded with crushed meringue, takes five minutes."),
    (("blueberry", "blueberries", "raspberry", "raspberries", "blackberry", "blackberries", "berries", "berry"),
     "A berry crumble is the easiest: toss the berries with a spoonful of sugar and cornstarch, top them with a "
     "butter, flour, oat and brown sugar crumble, and bake at 350 F (175 C) for 30 to 35 minutes until bubbling. "
     "For no baking, fold them into whipped cream for a quick fool, or layer them with yogurt and granola."),
    (("cherry", "cherries"),
     "Make a clafoutis: scatter pitted cherries in a buttered dish, pour over a pancake-like batter of eggs, "
     "milk, sugar and a little flour, and bake at 350 F (175 C) for about 40 minutes until puffed and set. "
     "It's rustic and very forgiving. Cherries also make a fast crumble or a warm sauce for ice cream."),
    (("pear", "pears"),
     "Poach them: simmer peeled pears in water or red wine with sugar, a cinnamon stick and a strip of lemon "
     "peel for 20 to 25 minutes, until a knife slides in easily, then boil the liquid down to a syrup to pour "
     "over. Pears also bake beautifully in a crumble or an upside-down tarte Tatin."),
    (("lemon", "lemons"),
     "Lemon bars are the go-to: a buttery shortbread base topped with a lemon, egg and sugar filling, baked "
     "about 20 minutes and dusted with powdered sugar. A lemon posset is even easier: boil cream with sugar, "
     "stir in lemon juice and chill until set, with no baking at all."),
    (("pineapple", "pineapples"),
     "Pineapple upside-down cake is the classic: lay pineapple rings in melted butter and brown sugar in the "
     "pan, pour vanilla cake batter over them, bake and flip it out. For something quicker, grill pineapple "
     "spears until caramelized and serve them with ice cream or coconut yogurt."),
    (("mango", "mangoes", "mangos"),
     "Mango sticky rice is the star: ripe mango slices with sticky rice cooked in sweetened coconut milk. For "
     "something faster, blend frozen mango with a little yogurt or coconut milk into an instant sorbet, or fold "
     "the puree into whipped cream for a mango fool."),
    (("plum", "plums", "rhubarb"),
     "Bake them, since plums and rhubarb turn jammy and tart in the oven: a crumble is the easiest, with the "
     "fruit tossed in plenty of sugar under a butter and oat topping and baked about 35 minutes at 350 F "
     "(175 C). A simple butter cake with the fruit pressed into the top is just as good."),
]

_FRUITS = sorted({p for phrases, _ in _FRUIT_DESSERTS for p in phrases})

_TEA_STEEP = [
    (("green tea", "matcha", "sencha", "jasmine", "genmaicha", "gyokuro"),
     "Green tea likes cooler water, about 175 F (80 C), or boiling water left to sit for 2 minutes. Steep it "
     "2 to 3 minutes with about a teaspoon of leaves per cup; hotter water or a longer steep is what makes it "
     "bitter. Good loose leaves can be steeped two or three times."),
    (("white tea",),
     "White tea is delicate: use water around 175 to 185 F (80 to 85 C) and steep it 4 to 5 minutes. It turns "
     "bitter less easily than green tea, so you can push it a little longer for more flavor."),
    (("oolong",),
     "Oolong does best with water just off the boil, about 190 to 200 F (88 to 93 C), steeped 3 to 5 minutes. "
     "Rolled oolong leaves open up as they brew and can be steeped several times, each cup a little different."),
    (("black tea", "earl grey", "english breakfast", "assam", "darjeeling", "ceylon", "chai"),
     "Black tea wants water at a full boil, about 200 to 212 F (93 to 100 C), and 3 to 5 minutes: 3 for a "
     "lighter cup, 5 if you take milk. Past 5 minutes it turns bitter, so lift the bag or leaves out instead of "
     "leaving them in."),
    (("chamomile", "herbal", "rooibos", "peppermint", "mint", "hibiscus", "ginger", "lavender", "lemon balm",
      "rosehip", "tisane", "fruit tea", "flowers"),
     "Herbal teas need water right off the boil and a longer steep than tea-plant teas: about 5 minutes for a "
     "gentle cup, up to 10 for a stronger, more floral one. They don't turn bitter the way green or black tea "
     "does, and covering the cup while it steeps keeps the aroma in. Use about a tablespoon of dried flowers "
     "or leaves per cup."),
]

_TEA_STEEP_DEFAULT = (
    "It depends on the tea: green and white teas like cooler water, about 175 F (80 C), for 2 to 3 minutes; "
    "oolong about 195 F (90 C) for 3 to 5; black tea boiling water for 3 to 5; and herbal teas boiling water "
    "for 5 to 7. Steeping longer or hotter mostly adds bitterness, not strength.")

_TEAS = ["tea", "teas", "chamomile", "oolong", "rooibos", "matcha", "sencha", "earl grey", "tea bag", "tea bags",
         "tea leaves", "loose leaf", "tisane", "darjeeling", "assam", "hibiscus"]

_TOAST = [
    (("peanut butter", "almond butter", "nut butter"),
     "Slice a banana over the peanut butter and drizzle it with honey, or sprinkle on cinnamon and a pinch of "
     "flaky salt. Apple slices, a few chocolate chips or a thin layer of jam for a PB and J on toast are good "
     "swaps too."),
    (("avocado", "avocados"),
     "Mash the avocado with lemon juice, salt and chili flakes, then top it with a fried or jammy egg, sliced "
     "cherry tomatoes, feta or a shake of everything bagel seasoning."),
]

_TOAST_DEFAULT = (
    "A few easy upgrades: peanut butter with sliced banana and a drizzle of honey, smashed avocado with salt, "
    "lemon and chili flakes, ricotta with honey and berries, or a fried egg with a little cheese. For something "
    "sweet, butter and cinnamon sugar make a quick cinnamon toast.")

_PRIX_FIXE = [
    (("tasting menu", "tasting menus", "omakase"),
     "A tasting menu is a set series of small courses chosen by the chef, often seven or more, so you get to "
     "try the kitchen's best dishes in one sitting. It's priced per person, usually takes two to three hours, "
     "and often comes with an optional wine pairing. Tell them about allergies when you book."),
]

_PRIX_FIXE_DEFAULT = (
    "Prix fixe means a set price for a fixed number of courses, usually two or three, like a starter, a main "
    "and a dessert, where you pick one dish from a short list for each. It's often better value than ordering "
    "the same dishes separately, and drinks are usually extra.")

ENTRIES = [
    {"id": "food.desserts.by_fruit",
     "any": _FRUITS,
     "also": [_DESSERT,
              ["make", "making", "bake", "whip up", "use", "use up", "using", "do with", "idea", "ideas",
               "suggest*", "recommend*", "recipe", "recipes", "quick", "easy", "simple", "good", "what", "any"]],
     "not": ["allerg*", "dog", "dogs", "cat", "cats", "puppy", "juice", "smoothie", "smoothies", "diabet*",
             "how many calories", "calories in", "healthy", "healthier", "low sugar", "sugar free",
             "no sugar", "no added sugar", "low calorie", "diet", "guilt free"],
     "answers": [lambda turn, ctx: first(turn, _FRUIT_DESSERTS, _FRUIT_DESSERTS[0][1])],
     "ask": "",
     "weight": 0.2},

    {"id": "food.ice_cream_maker.first_batch",
     "any": ["ice cream maker", "ice cream makers", "ice cream machine", "ice cream machines"],
     "also": [["flavor", "flavors", "flavour", "flavours", "first", "start", "starting", "start with", "beginner",
               "easy", "easiest", "simple", "recipe", "recipes", "try", "new", "just got", "just bought"]],
     "not": ["buy", "buying", "worth", "brand", "brands", "which ice cream maker", "best ice cream maker", "clean",
             "cleaning", "broken", "icy"],
     "answers": ["Start with a plain vanilla base: 2 cups of heavy cream, 1 cup of whole milk, 3/4 cup of sugar "
                 "and 2 teaspoons of vanilla, stirred until the sugar dissolves and chilled for a few hours. Freeze "
                 "the machine's bowl a full day ahead, churn 20 to 25 minutes until it looks like soft-serve, then "
                 "firm it up in the freezer. Once that works, add mix-ins like chocolate chips or crushed cookies "
                 "in the last minute of churning."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.ice_cream.icy",
     "any": ["ice cream", "gelato", "sorbet", "frozen yogurt"],
     "also": [["icy", "ice crystals", "crystals", "grainy", "rock hard", "too hard", "hard as a rock",
               "freezer burn", "freezer burnt", "crunchy"]],
     "answers": ["Ice crystals form when the base freezes slowly or melts and refreezes. Chill the base overnight "
                 "so it churns fast, keep the full amount of sugar and fat (they keep it soft), and a tablespoon of "
                 "corn syrup or vodka helps it stay scoopable. Store it in a shallow airtight container with plastic "
                 "wrap pressed on the surface, at the back of the freezer, and eat it within a week or two."],
     "ask": "",
     "weight": 0.12},

    {"id": "food.cake.gluten_free",
     "any": ["gluten free", "celiac", "coeliac", "no gluten", "without gluten", "can not eat gluten",
             "cannot eat gluten", "can not have gluten", "gluten intolerant", "gluten intolerance",
             "gluten sensitive", "allergic to gluten"],
     "also": [["cake", "cakes", "birthday", "cupcake", "cupcakes", "dessert", "desserts"],
              ["make", "bake", "what", "which", "idea", "ideas", "recipe", "suggest*", "recommend*", "kind", "good",
               "easy", "can i", "should i"]],
     "not": ["store bought", "buy", "bakery", "restaurant", "order"],
     "answers": ["A flourless chocolate cake is the easiest win: it's naturally gluten-free, just chocolate, "
                 "butter, sugar and eggs, and rich enough for a celebration. An almond flour cake (orange or "
                 "lemon is lovely) or a cheesecake with a crust of ground nuts also works. Check that the baking "
                 "powder, chocolate and sprinkles are labeled gluten-free, and wash bowls and pans well so no "
                 "flour sneaks in."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.waffles.crisp",
     "any": ["waffle", "waffles"],
     "also": [["soggy", "limp", "soft", "floppy", "crisp", "crispy", "crispier", "crunchy", "chewy", "mushy",
               "rubbery", "dense", "go soft", "goes soft"]],
     "not": ["fries", "cone", "cones"],
     "answers": ["Soggy waffles usually mean too little fat or an iron that isn't hot enough. Use a batter with "
                 "plenty of melted butter or oil, let the iron heat fully, and cook until it stops steaming "
                 "before you open it. Swapping a couple of tablespoons of flour for cornstarch makes them "
                 "crisper, and cooling them on a wire rack instead of a plate keeps the steam from softening "
                 "them."],
     "ask": "",
     "weight": 0.12},

    {"id": "food.toast.toppings",
     "any": ["toast", "toasts"],
     "also": [["topping", "toppings", "top it", "put on", "on top", "boring", "less boring", "jazz up",
               "dress up", "ideas", "idea", "besides butter", "other than butter", "spread", "spreads", "fancy",
               "upgrade", "more interesting", "go with", "goes with", "with it"]],
     "not": ["wedding", "speech", "best man", "maid of honor", "raise a toast", "propose a toast", "give a toast",
             "toaster", "toaster oven", "french toast", "cheers", "glass"],
     "answers": [lambda turn, ctx: first(turn, _TOAST, _TOAST_DEFAULT)],
     "ask": "",
     "weight": 0.12},

    {"id": "food.tea.steeping",
     "any": _TEAS,
     "also": [["steep", "steeping", "steeped", "brew", "brewing", "brewed", "how hot", "water temperature",
               "hot water", "boiling water", "temperature", "degrees", "bitter", "leave the bag in",
               "leave it in", "infuse", "infusing"]],
     "not": ["iced tea", "sweet tea", "bubble tea", "boba", "kombucha", "plant", "plants", "garden"],
     "answers": [lambda turn, ctx: first(turn, _TEA_STEEP, _TEA_STEEP_DEFAULT)],
     "ask": "",
     "weight": 0.15},

    {"id": "food.tea.herbal_caffeine",
     "any": ["herbal tea", "herbal teas", "peppermint", "chamomile", "rooibos", "hibiscus", "mint tea",
             "ginger tea", "lemon balm", "lavender tea", "fruit tea", "fruit teas", "tisane", "tisanes"],
     "also": [["caffeine", "caffeinated", "caffeine free", "decaf", "keep me up", "keep me awake", "stimulant"]],
     "answers": ["Peppermint, chamomile, rooibos, hibiscus, ginger and most other herbal teas are naturally "
                 "caffeine-free, because they aren't made from the tea plant, so they're fine in the evening. "
                 "The exceptions are yerba mate, guayusa and blends that mix herbs with green or black tea, so "
                 "check the label."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.hot_chocolate.mexican",
     "any": ["mexican hot chocolate", "mexican chocolate", "champurrado", "abuelita", "chocolate caliente"],
     "also": [["different", "difference", "special", "what is", "what makes", "make", "taste", "tastes", "how",
               "recipe", "spicy", "cinnamon", "regular", "ingredients", "in it", "try", "like"]],
     "answers": ["Mexican hot chocolate is spiced: it's made from tablets of chocolate already mixed with sugar and "
                 "cinnamon (brands like Abuelita or Ibarra), often with vanilla or a pinch of chili, and frothed "
                 "with a wooden whisk called a molinillo. It's less sweet and a little grainier than the usual "
                 "kind, with a warm cinnamon finish. Champurrado is its thicker cousin, made with masa."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.hot_chocolate.vs_cocoa",
     "any": ["hot cocoa", "cocoa"],
     "also": [["hot chocolate", "drinking chocolate"],
              ["difference", "different", "same", "same thing", "vs", "versus", "compare", "better", "or"]],
     "answers": ["Hot cocoa is made from cocoa powder, which has most of the cocoa butter pressed out, so it's "
                 "lighter, thinner and usually sweeter. True hot chocolate is melted chocolate stirred into milk "
                 "or cream, so it's richer and thicker. In the US the two names are often swapped, so a cafe's "
                 "'hot chocolate' may well be cocoa."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.hot_chocolate.richer",
     "any": ["hot chocolate", "hot cocoa"],
     "also": [["richer", "rich", "creamier", "creamy", "thicker", "thick", "taste better", "upgrade", "fancy",
               "decadent", "watery", "thin", "better"]],
     "not": ["mexican", "difference", "vs", "versus", "same"],
     "answers": ["Use whole milk with a splash of cream instead of water, and melt in chopped real chocolate, "
                 "about 2 oz (55 g) per cup, along with the cocoa. A pinch of salt and a drop of vanilla deepen the "
                 "flavor, a teaspoon of cornstarch thickens it Italian-style, and whisking hard as it heats makes "
                 "it frothy."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.spanish.tapas_home",
     "any": ["tapas", "tapa", "pintxos", "pinchos"],
     "also": [["easy", "easiest", "simple", "make", "making", "at home", "host", "hosting", "party", "serve",
               "serving", "cook", "prepare", "recipe", "recipes", "ideas", "idea", "which", "dinner party",
               "crowd", "guests", "friends", "spread"]],
     "not": ["bar", "bars", "restaurant", "restaurants", "order", "ordering", "madrid", "barcelona", "seville",
             "granada", "spain trip", "tour", "crawl", "travel", "traveling", "visiting"],
     "answers": ["Easy ones to make at home: patatas bravas (crispy potatoes with a smoky paprika sauce), gambas "
                 "al ajillo (shrimp sizzled in olive oil with garlic and chili), pan con tomate (toasted bread "
                 "rubbed with garlic and ripe tomato) and chorizo simmered in red wine. Add olives, Manchego and a "
                 "tortilla española you can make ahead, and you have a spread."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.spanish.paella_home",
     "any": ["paella", "paellas"],
     "also": [["make", "making", "cook", "cooking", "recipe", "how do", "at home", "pan", "socarrat", "stir",
               "crispy", "bottom"]],
     "not": ["restaurant", "order", "valencia trip", "where to eat"],
     "answers": ["Use a wide, shallow pan and short-grain Spanish rice such as bomba. Brown chicken or chorizo in "
                 "olive oil, cook a sofrito of onion, garlic, tomato and smoked paprika, stir in the rice, then add "
                 "hot stock with a pinch of saffron, about 3 cups per cup of rice. From then on don't stir: simmer "
                 "18 to 20 minutes, tuck in shrimp near the end, and turn up the heat for the last minute to get "
                 "the crispy bottom called socarrat."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.french.dessert_easy",
     "any": ["french"],
     "also": [["dessert", "desserts", "sweet", "sweets", "pastry", "pastries"],
              ["easy", "easiest", "simple", "not too hard", "not too difficult", "not hard", "beginner", "make ahead",
               "at home", "make", "dinner party", "host", "hosting", "impress", "guests", "suggestion",
               "suggestions", "recommend*"]],
     "not": ["bakery", "buy", "paris trip", "restaurant", "order", "toast", "fries", "press", "bulldog",
             "braid", "manicure", "door", "doors"],
     "answers": ["Chocolate mousse is the easiest crowd-pleaser: melt dark chocolate, fold it into whipped egg "
                 "whites and a little whipped cream, and chill it in small glasses for a few hours, so you can make "
                 "it the day before. A fruit clafoutis or crème brûlée is just as forgiving, and none of them need "
                 "pastry skills."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.crepes.tearing",
     "any": ["crepe", "crepes"],
     "also": [["tear", "tears", "tearing", "torn", "rip", "rips", "ripping", "break", "breaks", "breaking",
               "fall apart", "falls apart", "falling apart", "stick", "sticks", "sticking", "flip", "flipping",
               "rubbery", "tough", "holes", "too thick"]],
     "answers": ["Rest the batter for at least 30 minutes so the flour hydrates, and thin it to the texture of "
                 "light cream. Heat a nonstick or well-buttered pan over medium heat, swirl in just enough batter "
                 "to coat it, and wait until the edges look dry and lift on their own, about a minute, before you "
                 "flip with a thin spatula slid all the way under. The first crepe is usually a test, so don't "
                 "judge by it."],
     "ask": "",
     "weight": 0.12},

    {"id": "food.bistro.menu",
     "any": ["bistro", "bistros", "brasserie", "brasseries"],
     "also": [["order", "ordering", "expect", "menu", "dish", "dishes", "eat", "try", "serve", "serves", "food",
               "first time", "never been", "get"]],
     "not": ["difference", "vs", "versus", "compared", "table", "tables", "chair", "chairs", "set", "lights",
             "patio", "balcony", "open a", "opening a", "start a"],
     "answers": ["Expect French comfort food: onion soup, steak frites, coq au vin, duck confit, mussels with "
                 "fries, a croque monsieur at lunch, and crème brûlée or tarte Tatin for dessert. Many bistros chalk "
                 "a plat du jour (dish of the day) on a board, which is usually fresh and good value, and the "
                 "house wine by the carafe is a safe pick."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.menu.prix_fixe",
     "any": ["prix fixe", "set menu", "set menus", "fixed price menu", "fixed price", "tasting menu", "tasting menus",
             "table d'hote", "omakase"],
     "not": ["wedding", "caterer", "catering"],
     "answers": [lambda turn, ctx: first(turn, _PRIX_FIXE, _PRIX_FIXE_DEFAULT)],
     "ask": "",
     "weight": 0.2},

    {"id": "food.seasonal.where_you_live",
     "any": ["in season", "seasonal produce", "seasonal fruit", "seasonal fruits", "seasonal vegetables",
             "seasonal food", "seasonal foods", "seasonally"],
     "also": [["where i live", "near me", "my area", "local", "locally", "region", "my state", "my country",
               "find out", "figure out", "how can i tell", "how do i know", "how do i tell", "how to tell",
               "how do i find", "how can i find", "how would i know"]],
     "not": ["allerg*", "pollen", "flu", "hunting", "fishing", "fashion", "wear"],
     "answers": ["Look up a seasonal produce guide for your state or region: university extension offices and "
                 "sites like the Seasonal Food Guide list what's ripe each month. A farmers market is the easiest "
                 "check, since farmers only bring what's ready, and at the supermarket the local, abundant and "
                 "cheap produce is usually what's in season. Out-of-season fruit is often picked unripe and "
                 "shipped far, which is why it tastes flat."],
     "ask": "",
     "weight": 0.15},
]
