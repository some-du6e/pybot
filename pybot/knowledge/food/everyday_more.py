"""More everyday food asks that got a bare fallback, a neighbouring list or the wrong cuisine: cold-pressed
juice, a smoothie without a blender, a healthier frozen pizza, meals from the microwave, the spiciest
cuisines, digital or paper coupons, hot chocolate bombs, breakfast for a crowd and breakfast casseroles,
granola bars with the most protein, and cooking tempeh.

Each entry needs its food word plus a word for the ask, so the general lists keep the plain asks.
"""

ENTRIES = [
    {"id": "food.juice.cold_pressed",
     "any": ["cold pressed", "cold press", "cold pressed juice*", "pressed juice*"],
     "also": [["juice", "juices", "juicery", "juice bar", "juice bars", "bottle", "bottles"]],
     "not": ["juicer", "juicers", "machine", "coffee", "brew", "oil", "olive"],
     "answers": ["Mostly you pay for freshness and convenience: cold-pressed juice keeps a little more vitamin C than "
                 "juice from a fast spinning juicer, but it still has the fruit's sugar and none of its fiber, and a "
                 "bottle often costs $8 to $12. If you buy it, pick vegetable-heavy green blends; whole fruit or a "
                 "smoothie gives you more nutrition for the money."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.smoothie.no_blender",
     "any": ["smoothie", "smoothies", "shake", "shakes"],
     "also": [["without a blender", "no blender", "do not have a blender", "do not own a blender", "without blender",
               "blender broke", "blender is broken", "food processor", "immersion blender", "stick blender",
               "hand blender", "by hand", "in a jar", "shaker bottle"]],
     "not": ["protein powder", "milkshake*", "dog", "dogs", "baby", "toddler"],
     "answers": ["Yes, with soft fruit: mash a very ripe banana, berries or mango with a fork until smooth, then shake "
                 "it hard in a lidded jar with yogurt, milk and a spoon of nut butter or oats. A stick blender or food "
                 "processor also works. Ice, frozen fruit, kale and whole nuts are the things that really need a "
                 "blender."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.pizza.frozen_healthier",
     "any": ["frozen pizza", "frozen pizzas", "store bought pizza", "supermarket pizza"],
     "also": [["healthier", "healthy", "better for you", "lighter", "upgrade", "dress up", "doctor up", "improve",
               "make it better", "less unhealthy", "more nutritious", "add vegetables", "add veggies"]],
     "not": ["dog", "dogs", "how long", "temperature", "air fryer", "crispy", "soggy"],
     "answers": ["Start with a thin-crust or veggie one with about 700 mg of sodium or less per serving, then pile on "
                 "vegetables before baking: spinach, peppers, mushrooms, onions or cherry tomatoes. Add grilled "
                 "chicken or a little fresh mozzarella for protein, and have a slice or two with a big side salad "
                 "instead of the whole pie."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.meals.microwave",
     "any": ["microwave", "microwaves", "microwaved", "microwaving"],
     "also": [["meal", "meals", "dinner", "dinners", "lunch", "lunches", "breakfast", "recipe", "recipes",
               "something to make", "make in", "cook in", "cooking in", "food to make", "ideas"]],
     "not": ["no microwave", "without a microwave", "do not have a microwave", "there is no microwave",
             "not have a microwave", "clean*", "buy", "buying", "which microwave", "best microwave", "popcorn",
             "defrost*", "thaw*", "reheat*", "safe", "plastic", "container*", "radiation", "metal", "foil",
             "dog", "dogs", "frozen meal*", "tv dinner*", "how long"],
     "answers": ["A microwave can cook a real meal in minutes: a baked potato in 7 to 8 minutes, topped with beans and "
                 "cheese; a mug omelet with spinach in about 90 seconds; steamed frozen vegetables with a pouch of "
                 "rice and a can of tuna or chickpeas; or a quesadilla in 1 minute. Cover the dish and stir halfway "
                 "so it heats evenly."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.cuisines.spiciest",
     "any": ["spiciest", "most spicy", "spicier", "the hottest food", "hottest cuisine", "hottest cuisines"],
     "also": [["cuisine", "cuisines", "food", "foods", "dishes", "cooking"]],
     "not": ["pepper", "peppers", "chili pepper", "chilli pepper", "challenge", "chip", "chips", "wings",
             "stomach", "heartburn", "reflux", "baby", "kids", "dog", "dogs"],
     "answers": ["Thai, Sichuan Chinese, Indian, Korean, Mexican and Ethiopian cooking are known as the spiciest. "
                 "Sichuan food adds a tingly numbness from Sichuan peppercorns, Thai dishes like som tam and jungle "
                 "curry use fiery bird's eye chilies, and southern Indian dishes such as Andhra chicken and Goan "
                 "vindaloo are among the hottest curries."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.coupons.digital_or_paper",
     "any": ["digital coupon*", "paper coupon*", "e coupon*", "app coupon*", "printable coupon*", "clipping coupons"],
     "also": [["better", "vs", "versus", " or ", "difference", "worth", "which", "prefer"]],
     "not": ["organize*", "binder", "expired", "stack*", "where can i find", "where do i find", "where to find"],
     "answers": ["Digital coupons are usually easier: you clip them in your store's app or on its website and they "
                 "come off at the register automatically, so you never forget them, and many deals are digital "
                 "only. Paper coupons from inserts and printables still help with manufacturer deals you can stack "
                 "on a store coupon, so serious savers use both."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.hot_chocolate.bomb",
     "any": ["hot chocolate bomb*", "cocoa bomb*", "chocolate bomb*", "hot cocoa bomb*"],
     "not": ["dog", "dogs", "calories"],
     "answers": ["A hot chocolate bomb is a hollow chocolate ball filled with cocoa mix and mini marshmallows. Put it in "
                 "a mug and pour about a cup of steaming milk over it: the shell melts open, the filling spills out, "
                 "and a good stir turns it into hot chocolate."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.crowd",
     "any": ["breakfast", "brunch", "breakfast casserole*", "breakfast bake", "breakfast strata", "egg casserole*",
             "strata"],
     "also": [["crowd", "big group", "large group", "a group", "lot of people", "lots of people", "many people",
               "for 10", "for 12", "for 15", "for 20", "for ten", "for twelve", "for twenty", "houseguests",
               "house guests", "overnight guests", "the whole family", "big family", "casserole", "casseroles",
               "strata", "breakfast bake", "feed everyone", "sleepover", "team breakfast"]],
     "not": ["hotel", "restaurant", "buffet", "kid", "kids", "toddler", "dog", "dogs", "without egg*", "no egg*",
             "vegan"],
     "answers": ["A make-ahead egg strata feeds a crowd with no morning fuss: layer cubed bread, cooked sausage and "
                 "shredded cheddar in a 9x13 inch pan, pour over 10 eggs whisked with 2 cups (480 ml) of milk, chill "
                 "it overnight, then bake at 350 F (175 C) for 45 to 55 minutes until set. It serves 8 to 10; add a "
                 "big fruit salad and a sheet pan of bacon, and swap the sausage for spinach and mushrooms if some "
                 "guests are vegetarian."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.granola_bars.most_protein",
     "any": ["granola bar*", "snack bar*", "breakfast bar*", "cereal bar*"],
     "also": [["most protein", "high protein", "more protein", "higher protein", "lots of protein", "a lot of protein",
               "protein packed",
               "protein rich", "enough protein", "grams of protein"]],
     "not": ["vs", "versus", "instead of", "or a protein bar", "or protein bars", "homemade", "make my own",
             "dog", "dogs", "baby", "toddler"],
     "answers": ["Most granola bars have only 2 to 4 g of protein. For more, look at KIND Protein bars (about 12 g), "
                 "Nature Valley Protein (10 g), RXBAR (12 g, from egg whites and nuts), or Clif Builders and Quest "
                 "bars at about 20 g. Check that sugar stays under about 10 g per bar."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.tempeh.cook",
     "any": ["tempeh"],
     "also": [["cook", "cooking", "prepare", "preparing", "make", "how do i", "how to", "best way", "taste",
               "tastes", "flavor", "flavour", "bitter", "marinate", "marinade", "recipe", "recipes"]],
     "not": ["dog", "dogs", "what is", "calories", "protein in"],
     "answers": ["Slice it thin or crumble it, then simmer or steam it for 10 minutes to soften its slight bitterness "
                 "and help it soak up flavor. Marinate it for 30 minutes in soy sauce, maple syrup, garlic and a "
                 "splash of vinegar, then pan-fry it in oil over medium-high heat for 3 to 4 minutes a side until "
                 "golden, or crumble and brown it like ground meat for tacos, chili or a stir-fry."],
     "ask": "",
     "weight": 0.2},
]
