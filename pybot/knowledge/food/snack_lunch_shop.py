"""Food asks that one word used to drag onto another topic: freezing bulk meat (not muscle bulking),
bulk buying for one or two, rice cakes, low-sugar and homemade granola bars, healthier fast-food
orders, lunches with no microwave or from the pantry, fruit that travels in a bag, checkout-line
snacking and keeping coupons in order.

Each entry needs the food word plus a word for the ask (a fix, a pick, a verdict), so the general
snack, lunch and bulk answers keep their own asks. Storing bulk rice and flour is
shopping.bulk.storage; what to buy in bulk is food.grocery.bulk_items.
"""

_BULK = ["bulk", "costco*", "sam's club", "sams club", "warehouse club", "warehouse store*", "bj's"]
_RICE_CAKES = ["rice cake", "rice cakes", "rice crackers"]
_BARS = ["granola bar", "granola bars", "snack bar", "snack bars", "cereal bar", "cereal bars", "protein bar",
         "protein bars", "energy bar", "energy bars", "oat bar", "oat bars", "breakfast bar", "breakfast bars"]

ENTRIES = [
    {"id": "food.bulk.freeze_meat",
     "any": _BULK + ["family pack*", "value pack*", "big pack*", "jumbo pack*", "bought a lot of", "stocked up on",
                     "stock up on"],
     "also": [["meat", "meats", "chicken", "beef", "ground beef", "ground turkey", "pork", "steak", "steaks",
               "salmon", "fish", "turkey", "sausage", "sausages", "bacon", "mince", "chops"],
              ["keep", "keeps", "go bad", "goes bad", "going bad", "spoil*", "last", "freez*", "store", "storing",
               "storage", "fresh", "waste", "wasting", "use it up", "use it all", "before i can", "before it"]],
     "not": ["bulking", "muscle", "recipe", "recipes"],
     "answers": ["Divide it into one-meal portions the day you bring it home, squeeze the air out of freezer bags "
                 "(or vacuum-seal them) and write the date on each. Freeze the packs flat so they stack and thaw "
                 "overnight in the fridge. Ground meat keeps its quality for 3 to 4 months frozen, chicken pieces "
                 "and steaks for 6 to 9, and only what you'll cook in the next two days needs to stay in the fridge."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.bulk.for_one",
     "any": _BULK,
     "also": [["alone", "single person", "one person", "just me", "by myself", "for one", "solo", "single guy",
               "single woman", "small household", "two people", "two of us", "just the two", "couple",
               "small family", "small apartment", "tiny apartment"]],
     "not": ["bulking", "muscle"],
     "answers": ["For a household of one or two, bulk only pays off on things that keep: rice, oats, pasta, dried "
                 "beans, coffee, frozen fruit and vegetables, olive oil, and paper towels or detergent. Meat and "
                 "bread work too if you split and freeze them the day you shop. Big packs of fresh produce, dairy, "
                 "sauces and spices usually go off before you finish them, so skip those or split a pack with a "
                 "friend."],
     "ask": "",
     "weight": 0.05},

    {"id": "food.rice_cakes.healthy",
     "any": _RICE_CAKES,
     "also": [["healthy", "healthier", "good for you", "bad for you", "empty carbs", "empty calories", "carbs",
               "calories", "diet", "dieting", "lose weight", "losing weight", "weight loss", "cut calories",
               "cutting", "nutrition", "nutritious", "blood sugar", "glycemic", "worth eating", "fattening"]],
     "not": ["korean", "tteok*", "mochi", "recipe"],
     "answers": ["They're light more than nutritious: a plain one has about 35 calories but almost no fiber or "
                 "protein, and it raises blood sugar quickly, so on its own it won't keep you full for long. Make it "
                 "a real snack by adding protein or fat, like peanut butter, hummus, cottage cheese or avocado, and "
                 "choose the brown-rice or multigrain kind."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.rice_cakes.toppings",
     "any": _RICE_CAKES,
     "also": [["top", "topping", "toppings", "put on", "eat with", "eat them with", "taste better", "boring",
               "bland", "dress up", "spread", "pair with", "go with", "go well", "goes well"]],
     "not": ["korean", "tteok*", "mochi"],
     "answers": ["Treat them like a cracker: almond or peanut butter with banana slices, cream cheese with smoked "
                 "salmon, smashed avocado with chili flakes, hummus with cucumber, or ricotta with honey and "
                 "berries. A thin layer of chocolate spread with a pinch of salt makes a good sweet one."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.rice_cakes.gluten",
     "any": _RICE_CAKES,
     "also": [["gluten", "gluten free", "celiac", "coeliac", "wheat"],
              ["free", "contain", "contains", "have", "has", "safe", "ok", "okay", "eat", "allowed"]],
     "answers": ["Plain puffed rice cakes are naturally gluten-free, since they're only rice and sometimes salt. "
                 "Flavored and multigrain ones can add barley, wheat or malt, or be made on shared lines, so if "
                 "you're celiac buy a pack labeled certified gluten-free."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.granola_bars.low_sugar",
     "any": _BARS,
     "also": [["sugar", "sugars", "sugary", "sweet", "low sugar", "less sugar", "added sugar", "sugar free",
               "keto", "diabetic", "diabetes"]],
     "not": ["recipe", "homemade", "make my own", "make them", "bake", "baking"],
     "answers": ["Check the added-sugar line and aim for 5 g or less per bar. RXBAR (egg whites, nuts and dates, "
                 "nothing added), Larabar (just fruit and nuts), KIND Zero Added Sugar, and KIND Nuts & Spices at "
                 "about 5 g are good picks, and Quest or ONE bars are near zero if you want protein. Most chewy "
                 "granola bars carry 7 to 12 g, about what a cookie has."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.granola_bars.homemade",
     "any": _BARS + ["flapjack", "flapjacks"],
     "also": [["homemade", "home made", "make", "making", "recipe", "bake", "baking", "fall apart", "falling apart",
               "crumbl*", "hold together", "stick together"]],
     "answers": ["Toast 2 cups of rolled oats for 10 minutes, then mix them with a cup of chopped nuts, seeds or "
                 "dried fruit and a warm binder of 1/2 cup nut butter and 1/3 cup honey or maple syrup. Press it "
                 "down hard in a lined pan, chill for at least 2 hours and cut into bars. If they crumble, use more "
                 "binder or press firmer; baking them 20 minutes at 350 F (175 C) makes them crunchy."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.fast_food.healthier",
     "any": ["fast food", "fast foods", "drive thru", "drive thrus", "mcdonald*", "burger king", "wendy's",
             "taco bell", "chick fil a", "kfc", "chipotle", "five guys", "in n out", "popeyes", "arby's",
             "jack in the box"],
     "also": [["healthy", "healthier", "healthiest", "better choice*", "better option*", "smart choice*",
               "low calorie", "lower calorie", "fewer calories", "lighter", "light option*", "on a diet", "diet",
               "lose weight", "losing weight", "nutritious", "low carb", "keto", "eat better", "eating better"]],
     "not": ["dog", "dogs", "cat", "cats", "work at", "working at", "hiring", "franchise", "stock", "shares"],
     "answers": ["Order grilled instead of fried: a grilled chicken sandwich or wrap, a burrito bowl heavy on beans "
                 "and salsa, or a salad with the dressing on the side. A single small burger is fine too if you skip "
                 "the bacon and creamy sauce. The easiest big cut is the sides and the drink: fruit, a side salad "
                 "or a small fries, and water or unsweetened iced tea can save 400 to 600 calories."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.lunch.no_microwave",
     "any": ["no microwave", "without a microwave", "without microwave", "do not have a microwave",
             "there is no microwave", "no access to a microwave", "can not heat", "cannot heat", "no way to heat",
             "can not warm", "no way to warm", "eat cold", "eaten cold", "taste good cold", "tastes good cold",
             "cold lunch", "cold lunches"],
     "also": [["lunch", "lunches", "pack", "packed", "bring", "eat", "meal", "meals", "work", "office", "desk",
               "school", "job site"]],
     "not": ["buy a microwave", "which microwave", "best microwave", "microwave oven", "baby", "formula"],
     "answers": ["Pack food that's good cold: a wrap or a sturdy sandwich, pasta or grain salad, cold sesame "
                 "noodles, a chickpea or tuna salad, or a snack box of hummus, pita, cheese, boiled eggs and cut "
                 "vegetables, with an ice pack if there's no fridge. For something hot, fill a wide-mouth thermos "
                 "with boiling water for a few minutes, empty it, then add steaming soup or chili and it stays hot "
                 "until lunch."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.lunch.pantry_quick",
     "any": ["pantry", "cupboard", "cupboards", "canned", "tinned", "what i have", "what i have on hand",
             "stuff i have", "things i have", "nothing in the fridge", "fridge is empty", "empty fridge"],
     "also": [["lunch", "lunches"],
              ["quick", "quickly", "fast", "minutes", "minute", "hurry", "no time", "in a rush", "rushed"]],
     "not": ["organize", "organizing", "organise", "moths", "bugs", "shelves", "storage", "store", "stock my"],
     "answers": ["Mash a can of tuna or chickpeas with mayo, mustard and a pinch of salt and roll it in a tortilla "
                 "or pile it on crackers; it takes five minutes and holds you until dinner. Other fast pantry "
                 "lunches: microwave rice with black beans, salsa and cheese, instant noodles with an egg and frozen "
                 "peas stirred in, or peanut butter and banana on toast."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.snacks.portable_fruit",
     "any": ["fruit", "fruits", "fruit snack", "fruit snacks"],
     "also": [["bag", "backpack", "purse", "handbag", "lunch box", "lunchbox", "desk", "commute", "on the go",
               "toss", "carry", "squish*", "squash*", "bruis*", "messy", "travel*", "pocket", "glovebox"]],
     "not": ["fruit fly", "fruit flies", "dog", "cat", "baby", "fruit bowl", "tree", "trees", "garden", "grow"],
     "answers": ["Pick fruit with a tough skin: apples, clementines, firm pears and bananas in a banana guard all "
                 "ride in a bag without getting crushed. Dried mango, apricots or dates, freeze-dried strawberries "
                 "and applesauce pouches can't bruise at all, and grapes or blueberries are fine in a rigid lidded "
                 "tub."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.shopping.checkout_snacks",
     "any": ["checkout", "checkout line", "checkout lane", "check out line", "cash register", "at the register",
             "by the register", "near the register", "impulse snack*", "grab snacks", "grabbing snacks",
             "grab candy", "grabbing candy"],
     "also": [["snack", "snacks", "candy", "chocolate", "chocolate bar", "chocolate bars", "gum", "soda", "treats",
               "junk food", "sweets", "chips", "grab", "grabbing"]],
     "not": ["vending machine", "online checkout", "website"],
     "answers": ["Those shelves are stocked for the few bored minutes in line, so give your hands a job: unload the "
                 "cart, check your list, or use self-checkout or a lane without candy when your store has one. Eat "
                 "before you shop and keep a planned snack or water bottle in your bag, so you aren't hungry at the "
                 "register, and remember a candy bar there costs about twice the aisle price."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.coupons.organize",
     "any": ["coupon", "coupons"],
     "also": [["organized", "organize", "organizing", "organise", "organised", "keep track", "track", "expire*",
               "expired", "expiring", "forget", "forgetting", "forgot", "remember", "wallet", "binder", "folder",
               "envelope", "system", "lose", "lost", "pile up", "piling up"]],
     "not": ["promo code", "promo codes", "code", "codes"],
     "answers": ["Keep every coupon in one pocket-sized expanding file, filed by the month it runs out, and keep it "
                 "with your shopping list or in the car so it actually comes with you. When you write the list, "
                 "pull the coupons that match it, and clear out the expired ones once a week. Clipping digital "
                 "coupons to the store's app or loyalty card skips the paper, since they come off at the register "
                 "on their own."],
     "ask": "",
     "weight": 0.15},
]
