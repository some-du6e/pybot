"""Boiling, simmering and steaming: potatoes, mashed potatoes, eggs, pasta, rice, quinoa, green
vegetables and corn on the cob.

Each answer leads with the time (and water ratio where it matters), then how to tell it's done.
Fried rice lives in frying.py, poached and scrambled eggs in techniques.py.
"""

from ._shared import NOT_FOOD_FOR

BOIL = ["boil", "boils", "boiling", "boiled", "simmer", "simmering"]

ENTRIES = [
    {"id": "cooking.boil.potatoes",
     "any": ["potato", "potatoes", "spuds", "new potatoes", "baby potatoes"],
     "also": [BOIL],
     "not": ["mash", "mashed", "mashing", "sweet potato fries", "chips"] + NOT_FOOD_FOR,
     "answers": ["Cut into 1 inch (2 to 3 cm) chunks, potatoes take about 10 to 15 minutes once the water boils; "
                 "small whole potatoes take 15 to 20 and large whole ones 20 to 30. Start them in cold, salted "
                 "water so they cook evenly, keep it at a steady simmer, and test with a knife: it should slide "
                 "into the center with no resistance. Drain them and let them steam dry for a minute."]},

    {"id": "cooking.boil.mashed_potatoes",
     "any": ["mashed potato", "mashed potatoes", "mash potatoes", "mashing potatoes", "potato mash"],
     "also": [["creamy", "fluffy", "lumpy", "gluey", "gummy", "smooth", "perfect", "best", "make", "making",
               "how", "tips", "secret", "boil", "boiling", "how long", "potato", "potatoes"]],
     "not": ["instant", "box", "leftover", "leftovers", "reheat", "monster mash"] + NOT_FOOD_FOR,
     "answers": ["Use starchy russets or buttery Yukon Golds cut into even chunks, start them in cold salted water "
                 "and simmer 15 to 20 minutes until very tender. Drain well and let them steam dry for a minute, "
                 "then mash with warm milk and plenty of butter, about 1/2 cup (120 ml) of milk and 4 tablespoons "
                 "of butter per 2 lb (1 kg) of potatoes. Never use a blender or food processor, which turns them "
                 "gluey."]},

    {"id": "cooking.boil.eggs",
     "any": ["boiled egg", "boiled eggs", "boil eggs", "boil an egg", "boil egg", "boil the eggs", "boiling eggs",
             "boiling an egg", "boil some eggs", "hard boil", "hard boiled", "hard boiling", "soft boil",
             "soft boiled", "soft boiling", "hardboiled", "softboiled", "jammy egg", "jammy eggs"],
     "not": ["easter", "dye", "dyeing", "decorate", "decorating", "calories", "protein", "diet"] + NOT_FOOD_FOR,
     "answers": ["Lower the eggs into boiling water, then keep it at a gentle boil: 6 to 7 minutes gives a soft, "
                 "jammy yolk, 9 minutes a just-set yolk, and 11 to 12 minutes a fully hard-boiled egg. Move them "
                 "straight into a bowl of ice water for 5 minutes so they stop cooking, don't get a green ring and "
                 "peel easily; eggs that are a week or two old peel best."]},

    {"id": "cooking.boil.pasta",
     "any": ["pasta", "spaghetti", "noodles", "penne", "macaroni", "linguine", "fettuccine", "rigatoni", "fusilli",
             "lasagna noodles"],
     "also": [BOIL + ["cook", "cooking", "cooked", "how long", "al dente", "water", "salt", "stick", "sticky",
                      "sticking", "sticks", "clumps", "clumping", "mushy", "soggy", "overcooked", "undercooked",
                      "how much water"]],
     "not": ["sauce", "sauces", "recipe", "recipes", "ideas", "idea", "dish", "dishes", "salad", "bake", "baked",
             "casserole", "gluten", "calories", "healthy", "healthier", "carbs", "whole wheat", "kids", "leftover",
             "leftovers", "store", "reheat", "homemade pasta", "fresh pasta", "pasta dough",
             "instant noodles", "ramen", "cup noodles"] + NOT_FOOD_FOR,
     "answers": ["Use a big pot with about 4 quarts (4 liters) of water per pound (450 g) of pasta and a generous "
                 "tablespoon of salt, and bring it to a full rolling boil before the pasta goes in. Stir during "
                 "the first minute so it doesn't stick (oil in the water isn't needed), and start tasting 1 to 2 "
                 "minutes before the package time: al dente means tender with a slight bite in the center. Save a "
                 "mug of the starchy water to loosen your sauce."]},

    {"id": "cooking.boil.rice",
     "any": ["rice", "white rice", "brown rice", "basmati", "jasmine rice", "long grain rice"],
     "also": [BOIL + ["cook", "cooking", "cooked", "make", "making", "ratio", "water", "fluffy", "sticky", "mushy",
                      "soggy", "burnt", "burns", "rinse", "rinsing", "wash", "washing", "how long", "stove",
                      "stovetop", "pot", "perfect", "rice cooker"]],
     "not": ["fried rice", "rice cake", "rice cakes", "rice paper", "rice krispies", "rice wine", "rice vinegar",
             "rice pudding", "rice flour", "rice milk", "recipe", "recipes", "ideas", "dish", "dishes", "risotto",
             "sushi", "calories", "healthy", "healthier", "carbs", "reheat", "reheating", "leftover", "leftovers",
             "grow", "growing", "farm", "farming", "paddy", "paddies", "terraces", "instant pot",
             "pressure cooker"] + NOT_FOOD_FOR,
     "answers": ["For fluffy white rice, rinse it until the water runs mostly clear, then use about 1 1/2 cups of "
                 "water per cup of rice (up to 2 cups for softer rice) with a pinch of salt. Bring it to a boil, "
                 "cover, turn the heat to low and cook 15 to 18 minutes without lifting the lid, then let it sit "
                 "covered off the heat for 10 minutes and fluff with a fork. Brown rice needs about 2 1/2 cups of "
                 "water and 40 to 45 minutes."]},

    {"id": "cooking.boil.quinoa",
     "any": ["quinoa"],
     "also": [BOIL + ["cook", "cooking", "make", "making", "ratio", "water", "how long", "rinse", "bitter",
                      "fluffy", "mushy", "prepare"]],
     "not": ["recipe", "recipes", "ideas", "salad", "calories", "protein", "healthy"] + NOT_FOOD_FOR,
     "answers": ["Rinse quinoa in a fine sieve to wash off its bitter coating, then simmer 1 cup of it in 2 cups of "
                 "water or stock with a pinch of salt, covered, for about 15 minutes, until the water is absorbed "
                 "and little white tails appear. Let it stand covered for 5 minutes and fluff with a fork; 1 cup "
                 "dry makes about 3 cups cooked. Toasting it in the dry pot first adds a nutty flavor."]},

    {"id": "cooking.boil.green_vegetables",
     "any": ["steam", "steamed", "steaming", "steamer", "blanch", "blanched", "blanching"] + BOIL,
     "also": [["vegetable", "vegetables", "veggie", "veggies", "broccoli", "green beans", "carrot", "carrots",
               "cauliflower", "asparagus", "spinach", "peas", "brussels sprouts", "cabbage", "kale", "zucchini"]],
     "not": ["potato", "potatoes", "egg", "eggs", "pasta", "rice", "soup", "stock", "broth", "roast", "roasted",
             "roasting", "grill", "grilled", "grilling", "garden", "grow", "growing", "plant", "planting",
             "water bath", "canning", "steam cleaner", "steam clean", "iron", "facial", "nutrient", "nutrients",
             "vitamin", "vitamins", "nutrition", "nutritional", "healthy", "healthier", "healthiest"] + NOT_FOOD_FOR,
     "answers": ["Steam green vegetables over simmering water with the lid on for about 3 to 8 minutes: asparagus "
                 "and peas 3 to 4, broccoli and green beans about 5, carrot slices and cauliflower 6 to 8. Boiled "
                 "in well-salted water they cook a minute or two faster. Take them off while they're bright and "
                 "still slightly crisp, and plunge them into ice water if you're not serving them right away to "
                 "keep the color. Steaming keeps more vitamins than boiling."]},

    {"id": "cooking.boil.corn",
     "any": ["corn on the cob", "corn cob", "corn cobs", "ears of corn", "ear of corn", "sweet corn", "corn"],
     "also": [BOIL + ["cook", "cooking", "how long", "grill", "grilled", "grilling", "microwave", "roast"]],
     "not": ["popcorn", "cornbread", "cornstarch", "corn syrup", "corn flour", "cornmeal", "candy corn", "corn snake",
             "grow", "growing", "plant", "planting", "field", "farm", "maze", "allergy", "allergic"] + NOT_FOOD_FOR,
     "answers": ["Fresh corn cooks fast: drop shucked ears into a big pot of boiling water and cook 3 to 5 minutes, "
                 "until the kernels are bright and tender (very fresh sweet corn needs even less). To grill it, "
                 "brush the ears with oil and cook over medium-high heat for 10 to 15 minutes, turning every few "
                 "minutes until lightly charred. Serve with butter, salt and a squeeze of lime."]},
]
