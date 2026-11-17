"""How long a food keeps: "How long does cheese last in the fridge?", "How long is opened salsa good for?",
"How long do berries keep?" One entry per food from KEEPS, each needing a how-long word.

Cooked leftovers, raw meat and fish, soup and boiled eggs are in pybot/knowledge/cooking/kitchen_tips.py
(fridge_life), fresh eggs in cooking/fixes.py, herbs in cooking/planning.py, spices in cooking/spices.py,
potatoes and onions in storage.py, so KEEPS leaves those out.
"""

from ._shared import NOT_FOOD_FOR

HOW_LONG = ["how long", "how many days", "how many weeks", "how many months", "good for how long", "go bad", "goes bad", "gone bad", "going bad", "shelf life",
            "stay fresh", "stays fresh", "stay good", "stays good", "still good", "still okay", "still ok",
            "last in the fridge", "last in the pantry", "last on the counter", "keep in the fridge",
            "keep in the pantry", "last once opened", "last after opening", "keep once opened", "keep after opening",
            "does it last", "do they last", "will it last", "will they last", "does it keep", "do they keep"]

# Food left out (cooking/fixes.py sit_out), freezing (storage.py), recipes and other senses of the names.
NOT_KEEPING = NOT_FOOD_FOR + ["left out", "room temperature overnight", "overnight", "sat out", "sitting out",
                              "freeze", "freezer", "frozen", "freezing", "thaw", "recipe", "recipes", "make",
                              "making", "bake", "baking", "healthy", "healthier", "good for you", "bad for you",
                              "calories", "breast milk", "formula", "power outage", "power cut", "expired",
                              "expiration", "expiry", "past the date", "past its date", "best before", "sell by",
                              "use by", "best by"] + [
    # "How long should I let the cheese sit before serving?" and other cooking or serving times.
    "cook", "cooking", "boil", "boiling", "simmer", "steam", "steaming", "melt", "melting", "marinate",
    "marinating", "rest", "resting", "rise", "proof", "chill", "chilling", "cool", "cooling", "breathe", "decant",
    "aerate", "ferment", "fermenting", "age", "aged", "aging", "ripen", "ripening", "soak", "soaking", "toast",
    "toasting", "grill", "grilling", "roast", "roasting", "fry", "frying", "microwave", "reheat", "heat", "warm up",
    "sit before", "before serving", "soften", "set", "dry", "drying", "grow", "growing", "plant"]

KEEPS = [
    ("milk", ["milk", "oat milk", "almond milk", "soy milk"], ["chocolate milk recipe", "milk teeth", "coconut milk"],
     "Unopened milk keeps until about its date, and once opened it lasts about 7 days in the fridge; opened plant "
     "milks like oat and almond last 7 to 10. Store it on a shelf rather than in the door, which is warmer, and "
     "sniff before you pour: a sour smell or lumps mean it's off."),
    ("cheese", ["cheese", "cheddar", "parmesan", "mozzarella", "brie", "cream cheese", "cheeses"], ["cottage cheese"],
     "Hard cheeses like cheddar and Parmesan keep 3 to 4 weeks once opened and up to 6 months unopened, while soft "
     "ones like brie, mozzarella and cream cheese last about 1 to 2 weeks. Wrap cheese in wax or parchment paper "
     "rather than plastic so it can breathe."),
    ("butter", ["butter"], ["peanut butter", "almond butter", "nut butter", "cocoa butter", "shea butter"],
     "Butter keeps 1 to 3 months in the fridge and 6 to 9 months in the freezer. A small amount in a covered butter "
     "dish is fine on the counter for a few days as long as your kitchen stays below about 70 F (21 C)."),
    ("yogurt", ["yogurt", "yoghurt", "greek yogurt", "sour cream", "cottage cheese"], [],
     "Yogurt, sour cream and cottage cheese keep about 1 to 2 weeks in the fridge once opened, and unopened ones are "
     "often fine a week or so past the date. Use a clean spoon each time, and toss them if you see mold or they "
     "smell yeasty or very sour."),
    ("berries", ["berries", "strawberries", "blueberries", "raspberries", "blackberries"], [],
     "Berries keep about 3 to 7 days in the fridge: raspberries and blackberries only 2 to 3, strawberries up to a "
     "week, and blueberries as long as 2 weeks. Store them unwashed in a container lined with a paper towel and "
     "rinse them just before eating."),
    ("greens", ["lettuce", "salad greens", "bagged salad", "salad mix", "spinach", "kale", "arugula", "salad"],
     ["potato salad", "pasta salad", "chicken salad", "egg salad", "tuna salad", "fruit salad", "salad dressing"],
     "Whole heads of lettuce keep 1 to 2 weeks in the fridge, while loose leaves, spinach and bagged salad last about "
     "3 to 5 days. Wrap them in a dry paper towel inside a bag or container to soak up moisture, which is what makes "
     "greens slimy."),
    ("bread", ["bread", "loaf", "sourdough", "bagels", "tortillas", "buns"], ["banana bread", "bread dough"],
     "Bread keeps about 3 to 7 days at room temperature in a bread box or paper bag; the fridge dries it out faster, "
     "though it slows mold in humid weather. For longer, slice and freeze it for up to 3 months and toast slices "
     "straight from frozen."),
    ("salsa", ["salsa", "opened salsa", "jar of salsa", "pasta sauce", "jar of sauce", "tomato sauce", "marinara",
               "pesto"], [],
     "An opened jar of salsa keeps about 1 to 2 weeks in the fridge, while opened pasta sauce, fresh deli salsa "
     "and pesto last about 5 to 7 days. Use a clean spoon each time, and toss it if it smells off or grows mold."),
    ("hummus", ["hummus", "guacamole", "tzatziki", "dip", "dips"], [],
     "Store-bought hummus keeps about 7 days in the fridge once opened, homemade 3 to 4 days, and guacamole only 1 "
     "to 2 days because it browns. Keep dips covered, with plastic wrap pressed on the surface of guacamole, and "
     "throw them out if they smell sour."),
    ("wine", ["wine", "opened wine", "bottle of wine", "red wine", "white wine", "prosecco", "champagne"], [],
     "Opened red wine keeps 3 to 5 days with the cork back in, best in the fridge, while white and rosé last 3 to 5 "
     "days chilled and sparkling wine 1 to 3 days with a stopper. Boxed wine stays fresh for about a month once "
     "opened."),
    ("condiments", ["mayo", "mayonnaise", "ketchup", "mustard", "jam", "jelly", "condiments", "salad dressing",
                    "soy sauce", "hot sauce", "bbq sauce", "barbecue sauce"], [],
     "Opened condiments keep a long time in the fridge: mayonnaise about 2 months, salad dressing 1 to 3 months, "
     "jam and jelly 6 to 12 months, ketchup and mustard around 6 months to a year, and soy and hot sauce even longer. "
     "Toss anything that changes color, smells off or grows mold."),
    ("tofu", ["tofu"], [],
     "Opened tofu keeps 3 to 5 days in the fridge, covered in fresh water that you change daily; unopened, it lasts "
     "until its date. Frozen, it keeps 3 to 5 months and turns chewier, which many people like."),
    ("bacon", ["bacon", "hot dogs", "sausages", "deli meat", "lunch meat", "ham"], ["cooked bacon recipe"],
     "Unopened bacon and hot dogs keep about 2 weeks in the fridge, or until the use-by date, but once opened eat "
     "bacon within 7 days, hot dogs and deli meat within 3 to 5, and cooked bacon within 4 to 5 days."),
    ("avocado", ["avocado", "avocados", "cut avocado", "half an avocado"], ["guacamole"],
     "A ripe whole avocado keeps 3 to 5 days in the fridge, while a cut half lasts 1 to 2 days: leave the pit in, "
     "brush the flesh with lemon or lime juice and wrap it tightly. Unripe ones should ripen on the counter "
     "first."),
    ("bananas", ["bananas", "banana"], ["banana bread"],
     "Bananas last 2 to 7 days on the counter depending on how ripe they are, and another 5 to 7 days in the fridge "
     "once ripe; the peel turns dark but the fruit is fine. Peeled and frozen, they keep 2 to 3 months for "
     "smoothies and baking."),
    ("apples", ["apples", "apple"], ["apple pie", "apple juice", "apple cider", "apple watch", "apple tv"],
     "Apples keep 1 to 2 months in the fridge's crisper drawer but only about a week on the counter. Store them "
     "away from other produce, since the gas they give off ripens everything around them."),
    ("tomatoes", ["tomatoes", "tomato"], ["tomato sauce", "tomato soup", "canned tomatoes"],
     "Ripe tomatoes keep 3 to 5 days on the counter, stem side down and out of direct sun. Once they're fully ripe "
     "you can refrigerate them for a few more days, but let them warm to room temperature before eating for the "
     "best flavor."),
    ("carrots", ["carrots", "carrot", "baby carrots", "celery"], ["carrot cake"],
     "Whole carrots keep 3 to 4 weeks in the fridge in a bag or container, baby carrots 2 to 3 weeks and celery 1 to "
     "2 weeks wrapped in foil. Cut the green tops off carrots first, since they pull moisture from the roots."),
    ("citrus", ["oranges", "orange", "lemons", "lemon", "limes", "lime", "grapefruit", "clementines"],
     ["orange juice", "lemon juice", "lime juice", "lemonade"],
     "Oranges, lemons and limes keep about a week on the counter and 3 to 4 weeks in the fridge's crisper drawer. "
     "Once cut, wrap them and use them within 3 to 4 days."),
    ("grapes", ["grapes"], [],
     "Grapes keep 1 to 2 weeks in the fridge if you store them unwashed in their vented bag. Pull off any squashy "
     "or moldy ones first, and rinse just before eating."),
    ("mushrooms", ["mushrooms"], [],
     "Fresh mushrooms keep about 3 to 7 days in the fridge in a paper bag, which lets them breathe; plastic makes "
     "them slimy. Wipe or rinse them just before cooking."),
    ("broccoli", ["broccoli", "cauliflower", "cucumbers", "cucumber", "bell peppers", "peppers", "zucchini",
                  "asparagus", "green beans"], [],
     "Broccoli, cauliflower, peppers, zucchini and cucumbers keep about 4 days to a week in the fridge's crisper "
     "drawer, and asparagus 3 to 5 days standing in a little water. Store them unwashed and loosely wrapped so "
     "moisture can escape."),
    ("cut fruit", ["cut fruit", "watermelon", "melon", "cantaloupe", "pineapple", "fruit salad"], [],
     "Cut melon, pineapple and fruit salad keep 3 to 5 days in a sealed container in the fridge. A whole watermelon "
     "or cantaloupe lasts 1 to 2 weeks on the counter, longer in the fridge."),
    ("garlic", ["garlic"], ["garlic bread"],
     "Whole heads of garlic keep 3 to 6 months in a cool, dark, airy spot, single unpeeled cloves about 3 weeks, and "
     "peeled cloves about a week in the fridge. Throw out cloves that are soft, moldy or sprouting green shoots, or "
     "just cut out the shoot."),
    ("nuts", ["nuts", "almonds", "walnuts", "pecans", "cashews", "peanuts", "seeds", "chia seeds"], [],
     "Nuts keep about 3 months in the pantry, 6 months in the fridge and a year in the freezer; their oils turn "
     "rancid with heat and light, so smell them before using. Store them in an airtight container."),
    ("flour", ["flour", "whole wheat flour", "all purpose flour"], [],
     "White flour keeps 6 to 12 months in a sealed container in the pantry, while whole-wheat flour lasts about 3 "
     "months, or 6 months in the fridge, because its natural oils go rancid."),
    ("honey", ["honey"], [],
     "Honey practically never goes bad: sealed and kept at room temperature, it lasts for years. If it crystallizes, "
     "stand the jar in warm water and stir until it's smooth again."),
    ("juice", ["juice", "orange juice", "apple juice", "fruit juice"], [],
     "Opened orange juice and other refrigerated juices keep about 7 to 10 days in the fridge, while shelf-stable "
     "bottles last until their date unopened and 7 to 10 days once opened. Fresh-squeezed juice is best within 2 "
     "to 3 days."),
    ("pizza", ["pizza", "leftover pizza"], [],
     "Leftover pizza keeps 3 to 4 days in the fridge in an airtight container or wrapped in foil. Reheat it in a "
     "dry skillet or the oven to crisp the crust back up."),
    ("cake", ["cake", "cakes", "cupcakes", "cheesecake", "cookies", "brownies", "muffins", "pie", "pies"], [],
     "Most cakes, brownies and cookies keep 3 to 5 days covered at room temperature, while anything with cream "
     "cheese frosting, whipped cream, custard or fresh fruit, like cheesecake or cream pies, needs the fridge and "
     "lasts about a week there."),
]


ENTRIES = [
    {"id": "food.keeps." + key.replace(" ", "_"),
     "any": names,
     "also": [HOW_LONG],
     "not": NOT_KEEPING + not_words,
     "answers": [text]}
    for key, names, not_words, text in KEEPS
]
