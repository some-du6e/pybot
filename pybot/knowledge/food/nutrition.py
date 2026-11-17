"""Eating healthier: where to start, what to eat more and less of, eating clean, healthy fats, whole grains,
fiber, protein sources, eating less meat, organic food, how many meals a day, counting calories, meals
that keep you full, healthy pantry staples, and the healthiest fruits and vegetables.

Lists that pybot/knowledge/lists/food.py already gives (healthy foods, fruits, vegetables, protein, fiber,
healthy fats) carry "weight": -0.1 here, so they answer only the phrasings the examples module misses.
"Is X healthy?" for a named food is pybot/modules/food_verdicts.py; cooking healthier (methods, swaps,
meal makeovers) is pybot/knowledge/cooking/healthy.py.
"""

from ._shared import NOT_FOOD_FOR

HEALTHY_GOAL = ["eat healthier", "eating healthier", "eat healthy", "eating healthy", "healthy eating",
                "healthier diet", "eat better", "eating better", "eat well", "eating well", "improve my diet",
                "better diet", "clean eating", "eat clean", "eating clean", "healthier eating", "change my diet",
                "fix my diet", "eat more healthily", "healthy diet", "healthier lifestyle", "healthy lifestyle"]

HEALTH_WORDS = ["healthy", "healthier", "healthily", "eat better", "eat well", "diet", "nutrition", "nutritious",
                "nutrient", "nutrients", "clean"]

# A health condition, a sport or a time of day changes what to eat; those asks belong elsewhere.
CONDITIONS = ["blood pressure", "cholesterol", "diabetes", "diabetic", "pregnant", "pregnancy", "gout", "ibs",
              "reflux", "heartburn", "allergy", "allergies", "allergic", "gluten", "celiac", "kidney", "kidneys",
              "sick", "cold", "flu", "fever", "nausea", "upset stomach", "diarrhea", "constipated", "constipation",
              "hangover", "acne", "skin", "hair", "migraine", "headache", "headaches", "surgery", "medication",
              "period", "cramps"]
SPORT_TIME = ["before a", "after a", "before my", "after my", "workout", "run", "running", "race", "marathon", "gym",
              "game", "training", "bed", "bedtime", "night", "sleep"]

NOT_DIET = NOT_FOOD_FOR + CONDITIONS + SPORT_TIME


def _fiber(turn, ctx):
    if turn.has_any(("how much", "enough", "a day", "per day", "daily", "intake", "need")):
        return ("Most adults need about 25 g of fiber a day for women and 30 to 38 g for men, but the average is only "
                "around 15 g. Beans and lentils (about 15 g a cup), raspberries, pears, oats, chia seeds, whole-wheat "
                "bread and pasta, broccoli and avocados are the easiest ways to close the gap; add it gradually and "
                "drink plenty of water.")
    return ("Beans and lentils are the fiber champions at about 15 g per cooked cup, followed by raspberries and "
            "pears, oats, chia and flax seeds, whole-wheat bread and pasta, broccoli, avocados, almonds and potatoes "
            "with the skin. Most adults need 25 to 35 g a day, so add it gradually and drink plenty of water so your "
            "gut can adjust.")


ENTRIES = [
    {"id": "food.nutrition.start",
     "any": ["start eating healthier", "start eating healthy", "start eating better", "begin eating healthier",
             "where to start", "where do i start", "where should i start", "how do i start", "how to start",
             "how can i start", "first step", "first steps", "best way to start", "get started", "getting started",
             "simple changes", "small changes", "easy changes", "easy ways", "simple ways", "tips", "advice"],
     "also": [HEALTHY_GOAL],
     "not": NOT_DIET + ["cook", "cooking", "recipes", "recipe", "kitchen", "meals at home", "home cooked", "kids",
                        "children", "family", "toddler", "picky", "budget", "cheap", "money", "afford", "expensive",
                        "breakfast", "lunch", "dinner", "snack", "snacks", "sweet tooth", "sugar", "salt", "portions",
                        "work", "office", "restaurant", "eating out", "travel", "college", "dorm", "hate",
                        "do not like", "picky"],
     "weight": -0.05,
     "answers": ["Start small and change one habit at a time: add a vegetable to lunch and dinner, swap soda and juice "
                 "for water, choose whole grains like oats and brown rice, and keep fruit and nuts around for snacks. "
                 "Cooking a few more meals at home and checking labels for added sugar and salt make a big "
                 "difference too; aim for progress, not perfection."]},

    {"id": "food.nutrition.eat_more",
     "any": ["eat more of", "eating more of", "should i eat more", "foods should i eat", "what should i be eating",
             "what should i eat", "include in my diet", "add to my diet", "adding to my diet", "foods to eat",
             "foods i should eat", "foods to include", "what to eat", "best foods to eat"],
     "also": [HEALTH_WORDS],
     "not": NOT_DIET + ["breakfast", "lunch", "dinner", "snack", "snacks", "dessert", "desserts", "less of", "avoid",
                        "limit", "cut out", "stop eating", "protein", "fiber", "fibre", "iron", "calcium", "vitamin",
                        "vitamins", "lose weight", "weight loss", "gain weight", "build muscle", "muscle", "restaurant",
                        "tonight", "today"],
     "weight": -0.15,
     "answers": ["Eat more vegetables (aim for half your plate), fruit, whole grains like oats, brown rice and "
                 "whole-wheat bread, beans and lentils, nuts and seeds, and fish twice a week. Eat less of sugary "
                 "drinks, sweets, processed meats like bacon and hot dogs, and fried or ultra-processed snacks; "
                 "swapping soda for water is one of the easiest wins."]},

    {"id": "food.nutrition.eat_less",
     "any": ["eat less of", "eating less of", "should i avoid", "foods to avoid", "foods should i avoid",
             "what to avoid", "should i stay away from", "foods to limit", "should i limit", "should i cut out",
             "should i cut back on", "should i stop eating", "foods to cut out", "worst foods", "unhealthiest foods",
             "unhealthy foods", "bad foods", "foods that are bad", "what not to eat", "foods to stay away from",
             "should not eat", "should i not eat"],
     "also": [HEALTH_WORDS + ["lose weight", "weight", "food", "foods", "eat", "eating"]],
     "not": NOT_DIET + ["teeth", "braces"],
     "answers": ["The ones worth limiting most are sugary drinks like soda and energy drinks, processed meats such as "
                 "bacon, hot dogs and deli meats, deep-fried foods, sweets and pastries, and salty packaged snacks. "
                 "You don't have to cut anything out completely: eating mostly whole foods and keeping these as "
                 "occasional treats is what makes the difference."]},

    {"id": "food.nutrition.eat_clean",
     "any": ["eat clean", "eating clean", "clean eating", "clean diet", "eat cleaner", "eating cleaner"],
     "not": NOT_DIET + ["dishes", "kitchen", "clean up", "cleaning", "tips", "advice", "where", "start",
                        "budget", "cheap", "breakfast", "lunch", "dinner", "snack", "snacks"],
     "answers": ["Eating clean usually means building your diet on whole, minimally processed foods: vegetables, fruit, "
                 "whole grains, beans, nuts, eggs, fish and lean meat, cooked at home more often. In practice it's "
                 "about cutting back on sugary drinks, sweets, fried food and ultra-processed snacks rather than "
                 "following strict rules, so treats now and then are fine."]},

    {"id": "food.nutrition.healthy_fats",
     "any": ["healthy fats", "healthy fat", "good fats", "good fat", "unsaturated fat", "unsaturated fats",
             "omega 3", "omega 3s", "omega threes"],
     "not": NOT_FOOD_FOR + ["supplement", "supplements", "pill", "pills", "capsule", "capsules", "fish oil", "oil",
                            "oils", "cooking", "cook"],
     "weight": -0.1,
     "answers": ["Healthy fats are the unsaturated ones: olive and canola oil, avocados, nuts like almonds and "
                 "walnuts, seeds such as chia, flax and pumpkin, and oily fish like salmon, sardines and mackerel, "
                 "which also give you omega-3s. They're good for your heart and keep you full; the fats to limit are "
                 "saturated fat from butter, fatty meat and cheese, and trans fats."]},

    {"id": "food.nutrition.whole_grains",
     "any": ["whole grain", "whole grains", "wholegrain", "wholegrains", "whole wheat", "wholemeal",
             "counts as a whole grain", "is a whole grain"],
     "not": NOT_FOOD_FOR + ["flour", "bake", "baking", "dough", "loaf", "bread machine", "recipe", "recipes", "knead",
                            "rise", "sourdough", "pasta recipe", "than", "or white", "vs"],
     "answers": ["Whole grains keep the bran, germ and endosperm, so they have more fiber, B vitamins and minerals "
                 "than refined grains. Good ones are oats, brown and wild rice, quinoa, barley, bulgur, farro, "
                 "buckwheat, popcorn, and whole-wheat bread and pasta. On labels, look for '100% whole grain' or "
                 "'whole wheat' as the first ingredient; 'multigrain' and 'wheat flour' don't guarantee it."]},

    {"id": "food.nutrition.fiber",
     "any": ["fiber", "fibre", "high fiber", "high in fiber", "fiber rich", "rich in fiber", "high fibre",
             "high in fibre", "fibre rich", "rich in fibre", "more fiber", "more fibre", "enough fiber",
             "enough fibre", "fiber intake", "fibre intake", "how much fiber", "how much fibre"],
     "also": [["food", "foods", "eat", "eating", "diet", "sources", "source", "get", "add", "need", "breakfast",
               "snack", "snacks", "day", "daily", "intake", "meals", "much", "more", "enough"]],
     "not": NOT_FOOD_FOR + ["optic", "optics", "internet", "fabric", "fabrics", "broadband", "cable", "fiberglass",
                            "fibreglass", "carbon fiber", "carbon fibre", "muscle fiber", "muscle fibers",
                            "muscle fibre", "nerve", "nerves", "fiber arts", "yarn", "wool", "rope", "supplement",
                            "supplements", "metamucil", "constipated", "constipation"],
     "weight": -0.1,
     "answers": [_fiber]},

    {"id": "food.nutrition.protein_sources",
     "any": ["protein", "proteins"],
     "also": [["sources", "source", "foods", "food", "high in", "rich in", "get more", "eat more", "more", "add",
               "good", "best", "packed"]],
     "not": NOT_FOOD_FOR + ["powder", "powders", "shake", "shakes", "bar", "bars", "cell", "cells", "dna", "synthesis",
                            "vegetarian", "vegetarians", "vegan", "vegans", "plant based", "meat free", "without meat",
                            "no meat", "how much protein", "grams of protein", "protein a day", "per day", "a day",
                            "daily", "per kilo", "per kilogram", "per pound", "muscle", "muscles", "bodybuilding", "gym",
                            "workout", "after", "before", "breakfast", "snack", "snacks", "lunch", "dinner", "meal",
                            "meals", "recipe", "recipes", "in an egg", "in eggs", "or", "than"],
     "weight": -0.1,
     "answers": ["Good protein sources are chicken and turkey, fish like salmon and tuna, eggs, Greek yogurt and "
                 "cottage cheese, lean beef and pork, and on the plant side lentils, beans, chickpeas, tofu, tempeh, "
                 "edamame, nuts and seeds. A palm-sized portion of one of these at each meal, plus a protein snack "
                 "like yogurt or a boiled egg, covers most people's needs."]},

    {"id": "food.nutrition.less_meat",
     "any": ["eat less meat", "eating less meat", "cut back on meat", "cut down on meat", "cutting down on meat",
             "cutting back on meat", "reduce meat", "reduce my meat", "less meat", "cut out meat", "give up meat",
             "giving up meat", "flexitarian", "meatless monday", "meatless mondays", "go meatless",
             "less red meat", "eat less red meat", "cut back on red meat", "cut down on red meat"],
     "not": NOT_FOOD_FOR + ["recipe for", "lasagna", "chili recipe", "burger recipe"],
     "answers": ["Beans, lentils and chickpeas are the easiest swap: cheap, filling and full of protein and fiber, great "
                 "in chili, tacos, curries and burgers. Tofu and tempeh take on any marinade, eggs and Greek yogurt "
                 "cover breakfast, and mushrooms give a meaty texture to pasta sauces. Starting with a meatless Monday "
                 "or a few plant-based dinners a week makes it easy."]},

    {"id": "food.nutrition.organic",
     "any": ["organic", "organics"],
     "also": [["food", "foods", "produce", "fruit", "fruits", "vegetables", "veggies", "veg", "groceries", "grocery",
               "eat", "eating", "buy", "buying", "milk", "meat", "eggs", "apples", "strawberries", "spinach",
               "chicken", "worth", "healthier", "better"]],
     "not": NOT_FOOD_FOR + ["chemistry", "compound", "compounds", "molecule", "molecules", "fertilizer",
                            "fertilizers", "garden", "gardening", "grow", "growing", "compost", "soil", "cotton",
                            "clothes", "clothing", "mattress", "skincare", "makeup", "shampoo", "tampons",
                            "organic reach", "instagram", "seo", "traffic", "marketing", "social media", "followers",
                            "what does organic mean", "what is organic", "definition"],
     "answers": ["Organic food is grown without synthetic pesticides and fertilizers, but studies find it isn't much "
                 "more nutritious than conventional. If you want to spend selectively, buy organic for produce that "
                 "tends to carry more pesticide residue, like strawberries, spinach, kale, apples and grapes, and save "
                 "on thick-skinned ones like avocados, onions, pineapple and sweet corn. Washing all produce well "
                 "matters more."]},

    {"id": "food.nutrition.meals_a_day",
     "any": ["meals a day", "meals per day", "how often should i eat", "how many meals", "eat every few hours",
             "eat every 2 hours", "eat every 3 hours", "small meals", "smaller meals", "three meals", "3 meals",
             "six small meals", "6 small meals", "frequent meals", "times a day should i eat"],
     "not": NOT_FOOD_FOR + ["feed", "feeding", "fish", "brush", "teeth", "medicine", "pill", "pills", "dose",
                            "prep", "meal prep", "plan", "planning", "ideas", "recipes", "budget", "cheap"],
     "answers": ["There's no magic number: three meals a day, or two meals and a snack or two, all work as long as the "
                 "total amount and quality of food are right. Most people do best eating every 3 to 5 hours, which "
                 "keeps hunger steady and makes it easier not to overeat later; just don't let small frequent meals "
                 "turn into constant grazing."]},

    {"id": "food.nutrition.count_calories",
     "any": ["count calories", "counting calories", "calorie counting", "track calories", "tracking calories",
             "track my calories", "calorie tracking", "count my calories", "calorie counter", "calorie counters"],
     "not": NOT_FOOD_FOR + ["app recommendation", "best app", "which app"],
     "answers": ["You don't have to, but tracking for a week or two with an app like MyFitnessPal or Cronometer is a "
                 "great way to learn portion sizes and spot hidden calories in drinks, snacks and sauces. Long term, "
                 "most people do fine with simpler habits: half a plate of vegetables, a palm of protein, and fewer "
                 "sugary drinks and snacks."]},

    {"id": "food.nutrition.filling",
     "any": ["more filling", "keep me full", "keeps me full", "keep you full", "stay full", "feel full",
             "fuller longer", "full longer", "full for longer", "filling foods", "filling food", "most filling",
             "always hungry", "still hungry", "hungry all the time", "hungry after eating", "hungry after meals",
             "hungry between meals"],
     "not": NOT_FOOD_FOR + CONDITIONS + ["snack ideas", "breakfast", "medication"],
     "answers": ["Build meals around protein and fiber, which keep you full longest: eggs, Greek yogurt, chicken, "
                 "fish, beans and lentils, plus vegetables, oats and other whole grains. Bulking meals up with "
                 "high-volume foods like salads, soups, berries and roasted vegetables, adding a little healthy fat "
                 "and drinking a glass of water first all help; boiled potatoes are among the most filling foods per "
                 "calorie."]},

    {"id": "food.nutrition.pantry",
     "any": ["pantry", "pantry staples", "keep in my pantry", "stock my pantry", "stock my kitchen", "kitchen staples",
             "have on hand", "keep on hand", "keep at home", "keep in the house", "keep in my kitchen",
             "keep in the kitchen", "staples"],
     "also": [["healthy", "healthier", "eat better", "eat well", "nutritious", "eating clean", "eat clean"]],
     "not": NOT_FOOD_FOR + ["organize", "organizing", "organise", "pests", "moths", "bugs", "ants", "mice", "shelves",
                            "containers", "label", "labels", "cleaning"],
     "answers": ["Healthy pantry staples: oats, brown rice, quinoa and whole-wheat pasta, canned beans, lentils and "
                 "chickpeas, canned tomatoes, tuna and salmon, nuts, seeds and natural peanut butter, olive oil, "
                 "vinegar, spices and low-sodium broth. Add frozen vegetables and berries to the freezer and you can "
                 "always throw together a healthy meal."]},

    {"id": "food.nutrition.less_fast_food",
     "any": ["less fast food", "cut back on fast food", "cut down on fast food", "cutting back on fast food",
             "cutting down on fast food", "stop eating fast food", "quit fast food", "quit eating fast food",
             "too much fast food", "eat out less", "eating out less", "less takeout", "less takeaway",
             "cut back on takeout", "cut down on takeout", "stop ordering takeout", "stop ordering food",
             "too much takeout", "order less takeout", "stop eating out", "eat out so much", "eating out so much",
             "order takeout so much", "addicted to fast food"],
     "not": NOT_FOOD_FOR + ["money", "budget", "save", "saving", "restaurant recommendations"],
     "answers": ["Make cooking easier than ordering: plan a few simple dinners for the week and keep quick backups "
                 "at home, like eggs, frozen vegetables, pasta and canned beans. Batch-cook on the weekend, pack lunch "
                 "the night before, keep healthy snacks handy so you're not starving at 6 pm, and when you do eat "
                 "out, pick grilled options and water instead of fries and soda."]},

    {"id": "food.nutrition.healthiest_fruits",
     "any": ["healthiest fruit", "healthiest fruits", "most nutritious fruit", "most nutritious fruits",
             "healthy fruit", "healthy fruits", "good fruits", "best fruits", "best fruit", "nutritious fruit",
             "nutritious fruits", "fruits to eat", "fruit to eat", "fruits are healthiest", "fruit is healthiest",
             "fruits are the healthiest", "fruit is the healthiest", "fruits are best", "fruits are good for"],
     "not": NOT_FOOD_FOR + ["smoothie", "smoothies", "dessert", "desserts", "tree", "trees", "grow", "growing",
                            "plant", "plants", "garden", "fly", "flies", "basket", "salad", "juice", "juices",
                            "in season", "seasonal", "bird", "birds", "parrot", "hamster", "rabbit", "guinea pig",
                            "diabetes", "diabetic"],
     "weight": -0.1,
     "answers": ["Berries top most lists: blueberries, strawberries and raspberries are packed with fiber, vitamin C "
                 "and antioxidants for few calories. Apples and pears with the skin, oranges and kiwis for vitamin C, "
                 "bananas for potassium and avocados for healthy fats are close behind; eating a mix of colors "
                 "through the week matters more than any single fruit."]},

    {"id": "food.nutrition.healthiest_vegetables",
     "any": ["healthiest vegetable", "healthiest vegetables", "most nutritious vegetable", "most nutritious vegetables",
             "healthy vegetable", "healthy vegetables", "nutritious vegetable", "nutritious vegetables",
             "healthiest veg", "healthiest veggies", "healthy veggies", "best vegetables to eat", "vegetables to eat",
             "veggies to eat", "vegetables are healthiest", "vegetables are the healthiest",
             "vegetable is the healthiest", "vegetables are best for", "vegetables are good for"],
     "not": NOT_FOOD_FOR + ["grow", "growing", "garden", "gardening", "plant", "plants", "seeds", "soup", "soups",
                            "roast", "roasting", "grill", "grilling", "stir fry", "salad", "juice", "juices", "smoothie",
                            "smoothies", "in season", "seasonal", "rabbit", "guinea pig", "tortoise", "hamster"],
     "weight": -0.1,
     "answers": ["Dark leafy greens like spinach and kale lead the pack, with vitamins A, C and K, folate and iron. "
                 "Broccoli, Brussels sprouts and other cabbage-family vegetables, carrots and sweet potatoes for "
                 "vitamin A, bell peppers for vitamin C, and peas and beans for protein and fiber are all excellent; "
                 "aim to fill half your plate with a mix of colors."]},
]
