"""Everyday meal, snack and eating-out asks that fell back or got a neighbouring topic: a breakfast
without eggs, eggs and leftover vegetables, eggs and rice, oatmeal toppings, a dinner for a tired
night or a time limit, lunch beyond sandwiches, a packed salad that stays crisp, trail mix, hiking
snacks, a first sushi order, a French cheese board, the cost of cafe coffee, fast casual, farmers
market prices and manufacturer versus store coupons.

Each entry needs the food word plus a word for the ask (an exclusion, a time limit, a fix, a
pick), so the general breakfast, lunch, dinner and snack lists keep their plain asks.
"""

_NO_EGGS = ["without egg*", "no egg*", "not egg*", "is not egg*", "other than egg*", "besides egg*",
            "instead of egg*", "egg free", "eggless", "allergic to egg*", "egg allerg*", "do not like egg*",
            "do not eat egg*", "can not eat egg*", "cannot eat egg*", "hate egg*", "tired of egg*", "sick of egg*",
            "bored of egg*", "not a fan of egg*", "does not involve egg*", "do not involve egg*",
            "does not have egg*", "not involve egg*", "except egg*", "skip the egg*", "no more egg*"]
_ASK_WORDS = ["what", "which", "make", "cook", "ideas", "idea", "use up", "do with", "suggest*", "recommend*"]
_LUNCH_WORDS = ["lunch", "lunches", "pack", "packed", "packing", "brown bag", "bring to work", "work", "office",
                "school", "lunchbox", "lunchboxes", "lunch box", "lunch boxes"]

ENTRIES = [
    {"id": "food.breakfast.no_eggs",
     "any": ["breakfast", "breakfasts", "brunch"],
     "also": [_NO_EGGS],
     "answers": ["Greek yogurt with granola and berries, overnight oats with chia seeds and peanut butter, or "
                 "cottage cheese with fruit each give 15 to 25 grams of protein with no eggs at all. For something "
                 "warm, try a tofu scramble with spinach, a breakfast burrito with black beans and cheese, or "
                 "whole-grain toast topped with smoked salmon or hummus."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.eggs_and_veg",
     "any": ["egg", "eggs"],
     "also": [["veggie", "veggies", "vegetable", "vegetables", "spinach", "peppers", "zucchini", "mushroom",
               "mushrooms", "leftover veg*", "leftover vegetable*"],
              _ASK_WORDS + ["breakfast", "brunch", "lunch", "dinner", "meal"]],
     "not": ["rice", "noodle*", "pasta", "cake*", "bake", "baking", "hard boiled", "boil*", "dye*", "easter",
             "hen", "hens", "chicken coop", "allerg*", "substitut*", "replace*", "baby", "babies", "toddler*",
             "dog*", "cat*", "salad", "protein", "calorie*", "nutrient*", "vitamin*", "compared", "healthier"]
            + _NO_EGGS,
     "answers": ["Make a frittata: soften the chopped vegetables in an oven-safe pan with a little oil, pour in "
                 "4 to 6 beaten eggs with salt, pepper and a handful of cheese, cook on low until the edges set, "
                 "then slide it under the broiler for 2 to 3 minutes to finish the top. Short on time? Scramble "
                 "it all together, fold it into an omelet, or wrap it in a tortilla as a breakfast burrito."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.eggs_rice.fried_rice",
     "any": ["rice"],
     "also": [["egg", "eggs"], ["make", "cook", "ideas", "idea", "dinner", "lunch", "meal", "use up", "do with",
                                "leftover*"]],
     "not": ["rice cake*", "rice krispie*", "rice paper", "rice milk", "rice pudding", "risotto", "sushi",
             "allerg*", "baby", "babies", "toddler*", "dog*", "cat*", "rice cooker", "fiber", "protein"],
     "answers": ["Egg fried rice, best with day-old rice: scramble 2 eggs in a hot oiled pan and set them aside, "
                 "stir-fry a cup of frozen peas, carrots or corn for 2 minutes, then add 2 to 3 cups of cold "
                 "cooked rice and fry until it starts to crisp. Stir the eggs back in with a splash of soy sauce "
                 "and a few drops of sesame oil, and finish with sliced green onion."],
     "ask": "",
     "weight": 0.12},

    {"id": "food.oatmeal.toppings",
     "any": ["oatmeal", "oats", "porridge", "overnight oats"],
     "also": [["topping", "toppings", "top it", "top my", "add", "add to", "put in", "put on", "mix in", "mix ins",
               "boring", "bland", "tasteless", "plain", "taste better", "more flavor", "more flavour", "flavor it",
               "jazz up", "spice up", "dress up", "interesting", "upgrade", "combos", "combinations", "flavors",
               "flavours", "less boring"]],
     "not": ["cookie*", "bar", "bars", "face", "bath", "dog*", "cat*", "baby", "babies", "horse*", "oat milk",
             "oatmeal raisin", "flour", "gluten", "skin", "eczema", "steel cut or", "rolled or"],
     "answers": ["Stir in a spoonful of peanut or almond butter and top it with sliced banana and cinnamon, or "
                 "go for berries, a dollop of Greek yogurt and a drizzle of honey. Chopped apple with walnuts and "
                 "maple syrup is great in the fall, and a savory bowl with a fried egg, soy sauce and green onions "
                 "changes things up completely. A pinch of salt while it cooks makes any version taste better."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.dinner.short_time",
     "any": ["dinner", "dinners", "supper", "weeknight meal*", "evening meal*", "weeknight dinner*"],
     "also": [["under 10", "under 15", "under 20", "under 30", "in 10 minutes", "in 15 minutes", "in 20 minutes",
               "in 30 minutes", "10 minutes", "15 minutes", "20 minutes", "30 minutes", "ten minutes",
               "fifteen minutes", "twenty minutes", "thirty minutes", "half an hour", "exhausted", "too tired",
               "so tired", "tired", "no energy", "wiped out", "worn out", "drained", "after work",
               "after a long day", "long day", "busy night*", "busy weeknight*", "no time", "little time",
               "short on time", "low effort", "minimal effort", "lazy"]],
     "not": ["restaurant*", "reservation*", "party", "parties", "date night", "romantic", "thanksgiving", "christmas",
             "holiday*", "dog*", "cat*", "puppy", "baby", "babies", "toddler*", "fast food", "breakfast", "lunch",
             "slow cooker", "crockpot", "crock pot", "instant pot", "rest", "digest*", "sleep*", "bed", "bedtime",
             "after dinner", "before dinner", "skip dinner", "skipping dinner", "walk"],
     "answers": ["Shrimp or chicken stir-fried with a bag of frozen vegetables over microwave rice, black bean "
                 "quesadillas, or pasta tossed with pesto, cherry tomatoes and a handful of spinach all reach the "
                 "table in 15 to 20 minutes. A store rotisserie chicken is the best shortcut of all: shred it into "
                 "tacos, wraps or a grain bowl."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.lunch.beyond_sandwiches",
     "any": ["sandwich", "sandwiches"],
     "also": [["tired of", "sick of", "bored of", "bored with", "fed up with", "instead of", "other than", "besides",
               "no sandwich*", "not sandwich*", "not a sandwich", "not another sandwich", "without bread",
               "alternative", "alternatives", "beyond", "something other than", "what else", "same old",
               "every day", "everyday", "every single day", "except", "not just sandwich*"],
              _LUNCH_WORDS],
     "not": ["ice cream sandwich*", "cookie*", "cake*", "feedback", "compliment", "sandwich generation",
             "sandwich board", "sandwich method", "toddler*", "picky"],
     "answers": ["Try a grain bowl with rice or quinoa, roasted vegetables, chickpeas or leftover chicken and a "
                 "dressing on the side, a hearty pasta or bean salad, or a bento-style box of hummus, pita, cheese, "
                 "cut vegetables and fruit. Wraps, last night's leftovers and a thermos of soup or chili break the "
                 "sandwich rut too, and most keep fine in an insulated bag with an ice pack."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.lunch.salad_not_soggy",
     "any": ["salad", "salads", "greens", "lettuce"],
     "also": [["soggy", "wilt", "wilts", "wilted", "wilting", "limp", "mushy", "watery", "slimy", "stay fresh",
               "stays fresh", "staying fresh", "keep fresh", "keep it fresh", "keep them fresh", "stay crisp",
               "stays crisp", "keep crisp", "keep it crisp"],
              ["pack", "packed", "packing", "lunch", "lunches", "work", "meal prep", "meal prepping", "prep",
               "make ahead", "make it ahead", "night before", "ahead of time", "in advance", "jar", "jars",
               "mason jar*", "container", "containers", "school", "office", "take to"]],
     "not": ["fruit salad", "potato salad", "pasta salad", "egg salad", "tuna salad", "garden", "grow*", "plant*",
             "rabbit*", "guinea pig*", "tortoise*", "turtle*"],
     "answers": ["Keep the dressing apart: pack it in a small container, or pour it into the bottom of a jar, layer "
                 "sturdy things like chickpeas, carrots, cucumber and grains over it and put the greens on top, so "
                 "the leaves never sit in liquid. Dry the greens well after washing, add tomatoes, avocado and "
                 "croutons just before eating, and a folded paper towel in the container soaks up extra moisture."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.snacks.trail_mix",
     "any": ["trail mix", "trail mixes", "trailmix", "gorp"],
     "not": ["dog*", "bird*", "parrot*"],
     "answers": ["Aim for about half nuts and seeds, like almonds, cashews, peanuts and pumpkin or sunflower seeds, "
                 "a quarter dried fruit such as raisins, cranberries or chopped apricots, and a small handful of "
                 "treats: dark chocolate chips, M&Ms, pretzels, coconut flakes or a crunchy cereal. A pinch of sea "
                 "salt or cinnamon pulls it together; a quarter cup is roughly 150 to 200 calories, so pre-portion "
                 "it into small bags."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.snacks.hiking",
     "any": ["snack", "snacks", "snacking", "snack bar*", "energy bar*", "granola bar*", "protein bar*",
             "trail food", "food", "foods"],
     "also": [["hike", "hikes", "hiking", "hiker", "hikers", "trek", "trekking", "on the trail", "day hike*",
               "long walk", "backpacking"],
              ["bring", "pack", "packing", "take", "carry", "eat", "good", "best", "ideas", "idea", "recommend*",
               "what", "which", "should"]],
     "not": ["bear*", "store", "storing", "storage", "animal*", "wildlife", "raccoon*", "dog*", "trash", "litter",
             "leave no trace", "dehydrat*", "food poisoning", "allerg*"],
     "answers": ["Pick snacks that won't melt or get crushed and that mix quick carbs with some protein and fat: "
                 "trail mix, Clif bars or Larabars, peanut butter crackers, beef jerky, dried mango or dates, and a "
                 "cheese stick for the first few hours. Plan on roughly 200 to 300 calories an hour on a long hike, "
                 "and eat a little every hour instead of waiting until you're hungry."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.sushi.first_order",
     "any": ["sushi"],
     "also": [["first time", "never had", "never tried", "never eaten", "never been", "beginner", "beginners",
               "newbie", "new to", "start with", "starter", "what should i order", "what to order",
               "what should i get", "what do i order", "what to get", "order", "ordering", "nervous", "picky",
               "scared of raw", "do not like raw", "not into raw", "first visit"]],
     "not": ["make sushi", "making sushi", "at home", "homemade", "sushi rice", "pregnan*", "safe to eat",
             "calorie*", "where did", "origin", "invent*", "history", "dog*", "cat*", "sushi chef", "knife"],
     "answers": ["Start with cooked or mild rolls: a California roll (crab, avocado and cucumber), a shrimp tempura "
                 "roll, a cucumber or avocado roll, or salmon and avocado if you'd like to try raw fish. Dip it "
                 "lightly, fish-side down, in soy sauce, go easy on the wasabi, and eat a slice of pickled ginger "
                 "between pieces to refresh your palate. Eating nigiri with your fingers is perfectly fine."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.cheese.french_board",
     "any": ["cheese", "cheeses", "fromage"],
     "also": [["french", "france", "paris", "parisian"]],
     "not": ["onion soup", "fries", "french toast", "dressing", "burger*", "mac and cheese", "macaroni",
             "grilled cheese", "omelet*", "omelette*", "fondue", "raclette", "pizza", "lactose", "allerg*", "dog*",
             "cat*", "how is", "how are", "made", "pasteuri*", "unpasteuri*", "raw milk", "pregnan*"],
     "answers": ["Build it around one of each texture: a soft, creamy Brie or Camembert, a firm, nutty Comté, a "
                 "tangy goat cheese like Sainte-Maure or a simple chèvre log, and a bold blue such as Roquefort. "
                 "Take them out of the fridge an hour ahead and serve them with sliced baguette, grapes or figs and "
                 "a few walnuts; a washed-rind Reblochon or Époisses makes a good fifth if your guests like strong "
                 "cheese."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.coffee.home_savings",
     "any": ["coffee", "coffees", "latte", "lattes", "cappuccino", "cappuccinos", "starbucks", "coffee shop*",
             "cafe", "cafes", "dunkin"],
     "also": [["at home", "home brew*", "home brewed", "homemade", "make my own", "making my own", "brew my own",
               "brewing my own", "myself", "every day", "everyday", "daily", "each day", "a day", "every morning"],
              ["save", "saving", "saves", "savings", "cheaper", "cost", "costs", "money", "spend", "spending",
               "waste of money", "worth it", "budget", "budgeting", "expensive", "add up", "adds up"]],
     "not": ["caffeine", "sleep*", "health*", "stain*", "teeth", "grinder", "open a", "opening a", "start a",
             "starting a", "business", "franchise"],
     "answers": ["Quite a bit: a $5 cafe latte every workday comes to roughly $1,200 to $1,300 a year, while a cup "
                 "brewed at home costs about 25 to 50 cents, or around $1 for a homemade latte with milk. Even a "
                 "$100 to $200 drip machine, French press or espresso setup usually pays for itself within a few "
                 "months."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.eating_out.fast_casual",
     "any": ["fast casual", "fast casual restaurant*", "fast casual dining", "fast casual place*",
             "fast casual chain*"],
     "answers": ["Fast casual sits between fast food and a sit-down restaurant: you order at a counter, often "
                 "watching your meal being made, but the ingredients are fresher and the menu a step up, and "
                 "there's no table service, so tipping is optional. Chipotle, Panera, Sweetgreen and Shake Shack "
                 "are typical, with meals around $10 to $15."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.produce.farmers_market_price",
     "any": ["farmers market", "farmers markets", "farmer market", "farmer markets", "farm stand", "farm stands",
             "farmstand", "farmstands"],
     "also": [["cheaper", "cheap", "expensive", "pricier", "price", "prices", "cost", "costs", "save", "saving",
               "worth it", "deal", "deals", "bargain", "bargains", "money", "budget", "afford*"]],
     "answers": ["Sometimes. Produce at its seasonal peak, like summer tomatoes, corn, zucchini or berries, is often "
                 "as cheap as the supermarket or cheaper, and many vendors drop prices in the last hour. Specialty "
                 "and organic items usually cost more, so compare a few staples, buy what's abundant that week, and "
                 "ask about seconds, the bruised fruit and vegetables sold cheaply for sauce or jam."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.coupons.manufacturer_vs_store",
     "any": ["manufacturer coupon*", "manufacturers coupon*", "store coupon*", "manufacturer", "manufacturers"],
     "also": [["coupon", "coupons"],
              ["difference", "different", "vs", "versus", "what is", "what are", "mean", "means", "combine",
               "combining", "both", "same item", "together", "stack", "stacking"]],
     "answers": ["A manufacturer coupon is issued and paid for by the brand, like Tide or General Mills, so it works "
                 "at any store that takes coupons; a store coupon comes from the retailer and only works there. Most "
                 "stores let you use one of each on the same item, which is the basis of stacking, and a cash-back "
                 "app can add a rebate on top."],
     "ask": "",
     "weight": 0.1},
]
