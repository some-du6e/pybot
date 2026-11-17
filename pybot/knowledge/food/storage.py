"""Keeping food: which produce goes in the fridge, keeping produce fresh, potatoes and onions, bananas,
freezer times and freezer burn, food past its date, what freezes well, canned food, mold, cutting food
waste, and the four food safety basics.

How long cooked leftovers keep, reheating, thawing, eggs and fish freshness, and how long food can sit
out are in pybot/knowledge/cooking/ (kitchen_tips.py, safety.py, fixes.py); herbs in planning.py.
"""

from ._shared import NOT_FOOD_FOR, first

PRODUCE = ["fruit", "fruits", "vegetables", "veggies", "veg", "produce", "tomatoes", "tomato", "bananas", "banana",
           "potatoes", "onions", "garlic", "avocados", "avocado", "apples", "berries", "strawberries", "peaches",
           "melon", "melons", "citrus", "oranges", "lemons", "limes", "cucumbers", "peppers", "grapes", "lettuce",
           "carrots", "celery", "broccoli", "mushrooms", "spinach", "salad greens", "greens"]

# Cooked food, meat and dairy have their own entries in the cooking files.
_NOT_PRODUCE_ASK = ["cooked", "leftover", "leftovers", "left out", "overnight", "sit out", "meat", "chicken", "fish",
                    "rice", "pasta", "soup", "eggs", "milk", "butter", "cheese", "cake", "pie", "dough", "wine",
                    "medicine", "insulin", "breast milk", "herbs", "basil", "cilantro", "parsley", "mint", "dill"]

_PAST_DATE = [
    (("yogurt", "yoghurt"),
     "Unopened yogurt is usually fine for 1 to 2 weeks past its date if it's been kept cold. Some liquid on top is "
     "normal and can be stirred back in, but mold, a yeasty or very sour smell, or a bulging lid mean throw it out."),
    (("milk",),
     "Milk often stays good for about 5 to 7 days past its date if it's been refrigerated the whole time. Trust "
     "your nose: a sour smell, lumps or a yellowish color mean it's off."),
    (("bread", "loaf", "bagels", "tortillas"),
     "Bread is usually fine a few days past its date if there's no mold; once you see any, throw out the whole "
     "loaf, since mold spreads below the surface. Freezing bread before the date keeps it fresh for about 3 months."),
    (("cheese",),
     "Hard cheeses like cheddar and Parmesan keep well past their date, and if a spot of mold appears you can cut "
     "off an inch (2.5 cm) around it. Soft cheeses like brie, ricotta, cottage cheese and cream cheese should go if "
     "they're moldy or smell off."),
    (("canned", "cans", "can of", "tinned", "tins"),
     "Canned food is safe for years past its 'best by' date if the can is in good shape: high-acid foods like "
     "tomatoes and fruit keep their best quality for 12 to 18 months and low-acid ones like vegetables, beans and "
     "soups for 2 to 5 years. Throw out cans that bulge, leak or are badly dented."),
]


def _past_date(turn, ctx):
    return first(turn, _PAST_DATE,
                 "Usually, for most foods: 'best by' and 'sell by' dates are about quality, not safety, so dry and "
                 "canned goods, cereal, pasta, chips and frozen food are fine well past them if stored properly. "
                 "Dairy is good for a few days to a week or two past the date if it looks and smells normal; 'use "
                 "by' dates on meat, fish and ready meals are the ones to take seriously.")


_MOLD = [
    (("cheese", "cheddar", "parmesan", "brie"),
     "On hard cheese like cheddar, Parmesan or Swiss, cut off at least an inch (2.5 cm) around and below the moldy "
     "spot and the rest is fine. Soft cheeses such as brie, ricotta, cream cheese and cottage cheese should go in "
     "the trash, since mold spreads through them easily."),
    (("bread", "loaf", "bagel", "bagels", "tortillas", "buns"),
     "Throw out the whole loaf: mold on bread sends threads through the soft crumb below what you can see, so "
     "cutting off the spot isn't enough. Keep bread somewhere cool and dry, and freeze half the loaf if you won't "
     "finish it within a few days."),
    (("berries", "strawberries", "raspberries", "blueberries", "grapes"),
     "Toss the moldy ones and any that touch them, then check the rest: firm berries with no soft spots are fine, "
     "so rinse them just before eating. Store berries unwashed in the fridge in a container lined with a paper "
     "towel to help the rest last."),
]


def _mold(turn, ctx):
    return first(turn, _MOLD,
                 "With soft or moist foods like bread, berries, yogurt, soft cheese, jam, leftovers and sauces, throw "
                 "the whole thing out, since mold roots spread below what you can see. Firm foods are the exception: "
                 "cut at least an inch (2.5 cm) around and below the spot on hard cheese, carrots, cabbage or bell "
                 "peppers, keeping the knife out of the mold.")


def _freezer(turn, ctx):
    if turn.has_any(("freezer burn", "freezer burned", "freezer burnt")):
        return ("Freezer-burned food is safe to eat: the dry, grayish patches are just where air reached it, so cut "
                "them off if the texture bothers you. Prevent it by squeezing the air out of bags or wrapping food "
                "tightly, using it within a few months, and keeping the freezer at 0 F (-18 C).")
    return ("Food kept at 0 F (-18 C) stays safe indefinitely, but quality fades, so for best taste use raw steaks "
            "and roasts within 6 to 12 months, raw chicken within 9, ground meat and fish within 3 to 4, and cooked "
            "leftovers, soups and casseroles within 2 to 3 months. Bread keeps about 3 months; label everything with "
            "the date.")


ENTRIES = [
    {"id": "food.storage.fridge_or_not",
     "any": ["not go in the fridge", "not go in the refrigerator", "not be refrigerated", "not be kept in the fridge",
             "not to refrigerate", "should not refrigerate", "do not refrigerate", "not put in the fridge",
             "out of the fridge", "on the counter", "on the countertop", "room temperature", "refrigerate",
             "refrigerated", "in the fridge", "in the refrigerator", "fridge or", "keep in the fridge",
             "go in the fridge", "put in the fridge"],
     "also": [PRODUCE],
     "not": NOT_FOOD_FOR + _NOT_PRODUCE_ASK + ["how long", "last", "ripen", "ripening", "juice", "smoothie",
                                              "salad dressing"],
     "answers": ["Keep bananas, tomatoes, potatoes, onions, garlic, whole melons and winter squash out of the fridge, "
                 "along with avocados, peaches, pears and plums until they're ripe; cold dulls tomatoes' flavor and "
                 "turns potato starch sweet. Berries, grapes, apples, citrus, leafy greens, carrots, broccoli and "
                 "most herbs last much longer refrigerated."]},

    {"id": "food.storage.produce_fresh",
     "any": ["fresh longer", "fresher longer", "last longer", "stay fresh", "keep fresh", "keeping fresh",
             "stays fresh", "from going bad", "from spoiling", "go bad so fast", "goes bad so fast",
             "goes bad quickly", "go bad quickly", "spoil so fast", "spoils so fast", "spoils quickly",
             "rot so fast", "rots so fast", "from rotting", "wilting", "store", "storing"],
     "also": [["produce", "fruit", "fruits", "vegetables", "veggies", "veg", "lettuce", "salad greens", "greens",
               "spinach", "berries", "strawberries", "celery", "carrots", "cucumbers", "kale", "grapes"]],
     "not": NOT_FOOD_FOR + _NOT_PRODUCE_ASK + ["flowers", "cut flowers", "bouquet", "garden", "grow", "growing", "plant",
                                              "plants", "smoothie", "smoothies", "juice", "freeze", "freezing",
                                              "freezer", "canning", "pickle", "pickling", "jam", "dehydrate",
                                              "dehydrating", "bananas", "banana", "potatoes", "onions", "avocado",
                                              "avocados", "store bought", "grocery store", "store brand",
                                              "farmers market", "buy", "cheap", "how long", "how many days"],
     "answers": ["Store most fruit and vegetables in the fridge's crisper drawer, but keep ethylene-givers like apples, "
                 "bananas, avocados and tomatoes away from leafy greens, which they make wilt faster. Wrap greens in "
                 "a dry paper towel inside a container, don't wash berries until you eat them, and keep potatoes and "
                 "onions in a cool, dark place, but not together."]},

    {"id": "food.storage.potatoes_onions",
     "any": ["potatoes and onions", "onions and potatoes", "potatoes together", "onions together", "store potatoes",
             "storing potatoes", "keep potatoes", "keeping potatoes", "store onions", "storing onions", "keep onions",
             "keeping onions", "potatoes from sprouting", "potatoes sprouting", "sprouting potatoes",
             "potatoes sprout", "potatoes last", "onions last"],
     "not": NOT_FOOD_FOR + ["grow", "growing", "plant", "planting", "garden", "cooked", "mashed", "boiled", "roasted",
                            "baked", "fries", "salad", "recipe", "recipes"],
     "answers": ["Keep them apart: onions give off gas and moisture that make potatoes sprout and spoil faster. Store "
                 "potatoes in a cool, dark, airy place like a paper bag or basket in the pantry, not the fridge, and "
                 "onions somewhere cool, dry and ventilated; that way potatoes keep for several weeks and onions for "
                 "a month or two."]},

    {"id": "food.storage.bananas",
     "any": ["bananas", "banana"],
     "also": [["brown", "browning", "turning brown", "going brown", "ripe", "ripening", "ripen", "overripe",
               "last longer", "fresh", "fresher", "store", "storing", "keep", "keeping", "slow down", "too fast",
               "black", "spotty"]],
     "not": NOT_FOOD_FOR + ["bread", "recipe", "recipes", "bake", "baking", "muffin", "muffins", "pancake",
                            "pancakes", "smoothie", "smoothies", "what can i make", "what can i do with", "use up",
                            "make with", "cook with", "freeze", "freezing", "frozen", "healthy", "healthier",
                            "good for", "bad for", "calories", "potassium", "plant", "tree", "grow"],
     "weight": 0.05,
     "answers": ["Keep bananas on the counter away from other fruit, ideally hanging, and wrap the stems in plastic "
                 "wrap, which slows the ripening gas they give off. Once they're as ripe as you like, move them to "
                 "the fridge: the peel darkens but the fruit stays good for several more days. Peel and freeze any "
                 "extras for smoothies or banana bread."]},

    {"id": "food.storage.freezer",
     "any": ["in the freezer", "freezer life", "frozen food last", "frozen food keep", "frozen foods last",
             "frozen meat last", "freezer burn", "freezer burned", "freezer burnt", "how long can i freeze",
             "how long can you freeze", "how long does frozen", "how long do frozen", "keep in the freezer",
             "last in the freezer", "stay in the freezer", "freeze for", "frozen for", "freezer"],
     # Two groups (the freezer, and how long or freezer burn) so a freezer ask outranks the fridge-life entry.
     "also": [["freezer", "frozen", "freeze"],
              ["how long", "last", "keep", "good", "safe", "still good", "still safe", "months", "years", "burn",
               "burned", "burnt", "freezer burn"]],
     "not": NOT_FOOD_FOR + ["breast milk", "ice cream maker", "ice cubes", "defrost the freezer", "freezer not",
                            "freezer stopped", "power outage", "power cut", "blackout", "lost power", "thaw", "noise", "noises",
                            "noisy", "broken", "not working", "stopped working", "leaking", "ice build up",
                            "ice buildup", "frost", "hot food", "hot pot", "glass", "jar", "jars", "bottle",
                            "bottles", "beer", "wine", "vodka", "temperature",
                            "thawing", "defrost", "defrosting", "refreeze", "refreezing", "bread"],
     "answers": [_freezer]},

    {"id": "food.storage.past_date",
     "any": ["past the expiration date", "past its expiration date", "past the expiry date", "after the expiration date",
             "after the expiry date", "past the best before", "past the best by", "past the sell by",
             "after the sell by", "after the best before", "expired", "past the date", "out of date", "past its date",
             "after the date", "expiration date", "expiry date", "sell by date", "use by date", "best by date",
             "best before date"],
     "also": [["yogurt", "yoghurt", "milk", "cheese", "bread", "loaf", "bagels", "tortillas", "cereal", "pasta",
               "rice", "canned", "cans", "tinned", "chips", "crackers", "food", "foods", "butter", "sour cream",
               "cream cheese", "juice", "snacks", "flour", "condiments", "ketchup", "mayo", "mayonnaise",
               "frozen food", "cookies", "chocolate", "groceries"]],
     "not": NOT_FOOD_FOR + ["eggs", "egg", "medicine", "medication", "medications", "pills", "vitamins", "passport",
                            "license", "card", "coupon", "coupons", "sunscreen", "makeup", "car seat",
                            "fire extinguisher", "formula", "meat", "chicken", "fish", "seafood", "deli", "spices",
                            "difference between", "vs", "versus", "what does", "what do", "mean", "meaning"],
     "answers": [_past_date]},

    {"id": "food.storage.what_freezes",
     "any": ["freezes well", "freeze well", "foods that freeze", "food that freezes", "what can i freeze",
             "what can you freeze", "what foods can i freeze", "what food can i freeze", "things to freeze",
             "good to freeze", "should not freeze", "can not be frozen", "cannot be frozen", "do not freeze well",
             "does not freeze well", "foods not to freeze", "best foods to freeze", "foods you can freeze",
             "foods can be frozen", "can be frozen"],
     "not": NOT_FOOD_FOR + ["breast milk", "computer", "phone", "laptop", "app", "screen", "game", "pipes", "camera",
                            "meal prep", "freezer meals", "make ahead", "casserole recipes"],
     "answers": ["Most things freeze well: bread, cooked rice and grains, soups, stews, chili and sauces, raw and "
                 "cooked meat, bananas, berries, butter, grated cheese and most baked goods. Foods full of water or "
                 "that rely on texture don't: lettuce, cucumbers, raw potatoes, mayonnaise, yogurt and soft cheeses, "
                 "cooked egg whites and anything fried, which turns soggy."]},

    {"id": "food.storage.canned",
     "any": ["canned food", "canned foods", "canned goods", "tinned food", "tinned foods", "canned vegetables",
             "canned soup", "cans of food", "dented can", "dented cans", "bulging can", "bulging cans"],
     "also": [["last", "keep", "good", "safe", "expire", "expires", "expired", "how long", "shelf life", "dented",
               "bulging", "date", "dates", "store", "storing"]],
     "not": NOT_FOOD_FOR + ["healthy", "healthier", "nutritious", "recipe", "recipes", "donate", "food bank",
                            "food drive", "canning", "home canned"],
     "answers": ["Canned food is safe for years if the can is in good shape: high-acid foods like tomatoes and fruit "
                 "keep their best quality for 12 to 18 months and low-acid ones like vegetables, beans and soups for "
                 "2 to 5 years. Store cans somewhere cool and dry, and throw out any that bulge, leak, spurt when "
                 "opened or have deep dents along the seams."]},

    {"id": "food.storage.mold",
     "any": ["mold", "moldy", "mould", "mouldy"],
     "also": [["bread", "cheese", "fruit", "berries", "strawberries", "raspberries", "blueberries", "grapes", "jam",
               "jelly", "yogurt", "food", "foods", "leftovers", "leftover", "vegetables", "tomatoes", "lemons",
               "oranges", "sauce", "salsa", "hummus", "sour cream", "cream cheese", "peanut butter", "loaf", "bagel",
               "bagels", "tortillas", "rice", "pasta", "cottage cheese", "cucumbers", "carrots", "potatoes",
               "onions", "garlic", "cheddar", "parmesan", "brie", "buns"]],
     "not": NOT_FOOD_FOR + ["wall", "walls", "bathroom", "shower", "ceiling", "basement", "carpet", "window",
                            "windows", "grout", "caulk", "house", "home", "apartment", "air", "humid", "humidity",
                            "clothes", "towel", "towels", "washing machine", "fridge seal", "allergy", "allergies",
                            "symptoms", "black mold", "toxic mold", "blue cheese", "penicillin"],
     "answers": [_mold]},

    {"id": "food.storage.waste",
     "any": ["food waste", "wasting food", "waste food", "waste less food", "throw away food", "throwing away food",
             "throw out food", "throwing out food", "throw food away", "throwing food away", "food goes bad",
             "food going bad", "food goes to waste", "goes to waste", "go to waste", "food spoils", "food spoiling",
             "food scraps", "wasting so much food", "waste so much food", "throw away so much"],
     "not": NOT_FOOD_FOR + ["recycle", "recycling", "plastic", "garbage disposal", "restaurant", "restaurants",
                            "business", "school cafeteria"],
     "answers": ["Plan meals and check the fridge before you shop, so you buy only what you'll use, and store food "
                 "properly. Put older food at the front of the fridge to use first, freeze leftovers, bread and ripe "
                 "fruit before they turn, cook clean-out-the-fridge meals like soups, stir-fries and frittatas, and "
                 "remember 'best by' dates are about quality, not safety."]},

    {"id": "food.safety.basics",
     "any": ["food safety", "food hygiene", "kitchen hygiene", "safe food handling", "handle food safely",
             "handling food safely", "food poisoning", "foodborne illness", "food borne illness",
             "prevent food poisoning", "avoid food poisoning", "food safety rules", "food safety tips"],
     "not": NOT_FOOD_FOR + ["symptoms", "i have food poisoning", "i think i have", "got food poisoning", "recover",
                            "recovering", "treat", "treatment", "how long does food poisoning last", "throwing up",
                            "vomit", "vomiting", "diarrhea", "doctor", "hospital", "feel sick", "feeling sick",
                            "certificate", "certification", "course", "job", "inspection", "restaurant"],
     "answers": ["Food safety comes down to four steps: clean (wash hands for 20 seconds and wipe surfaces), separate "
                 "(keep raw meat and its juices away from food you won't cook), cook (chicken to 165 F/74 C and "
                 "ground meat to 160 F/71 C, checked with a thermometer) and chill (refrigerate leftovers within 2 "
                 "hours, with the fridge at 40 F/4 C or below)."]},
]
