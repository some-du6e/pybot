"""Specific cooking asks that a broader entry used to answer with the wrong aspect or a neighbor topic:
burgers that come out dry, dense gluten-free bread, silicone baking mats, caring for a wooden board,
sneaking vegetables into a picky eater's food, cutting the sugar in a recipe, cooking shows that teach
technique, running a bake-off at home, a vegan or vegetarian holiday main, variety in meal prep, and
staples for a tight grocery budget.

Each entry names the food or tool in `any` and the problem or goal in `also`, so a plain recipe,
storage or buying ask keeps its own entry.
"""

from ._shared import NOT_FOOD_FOR, has, is_yesno

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "parrot", "hamster",
        "rabbit"]
BAKE_WORDS = ["bake", "baking", "baked", "cake", "cakes", "cookie", "cookies", "muffin", "muffins", "brownie",
              "brownies", "bread", "banana bread", "zucchini bread", "quick bread", "loaf", "pie", "crumble",
              "cobbler", "scones", "cupcakes", "recipe", "recipes", "batter", "dough"]
SHOW_LIVE = ["who won", "winner", "winners", "won the", "new season", "next season", "episode", "episodes",
             "tonight", "what channel", "where can i watch", "where to watch", "where can i stream", "streaming on",
             "cancelled", "canceled", "renewed", "host of", "judges on", "cast of"]


def _yes(turn, text, lead="Yes. "):
    return (lead + text) if is_yesno(turn) else text


def _dry_burgers(turn, ctx):
    text = ("Start with 80/20 ground beef, since leaner meat dries out, and handle it as little as you can: shape "
            "loose patties without kneading, salt only the outside right before cooking, and press a shallow dimple "
            "in the middle. Never press them with the spatula, flip once, and take them off at 160 F (71 C).")
    if has(turn, ("turkey", "chicken")):
        text += " For turkey or chicken burgers, mix in a spoonful of mayo or grated onion to keep them moist."
    return text


def _gf_bread(turn, ctx):
    return ("Gluten-free dough needs a binder in place of gluten: add about 1 teaspoon of xanthan gum per cup of "
            "flour blend (skip it if the blend already has some), or a tablespoon or two of psyllium husk powder, "
            "which gives the most bread-like crumb. Make the dough wetter than a wheat dough, like a thick batter, "
            "let it rest 30 minutes, and bake until the center reads about 205 F (96 C) so it isn't gummy.")


def _silicone_mat(turn, ctx):
    if has(turn, ("safe", "toxic", "chemicals", "chemical", "healthy")):
        return ("Food-grade silicone mats are safe for baking up to about 480 F (250 C): they don't react with food "
                "or release fumes at oven temperatures. Keep them off direct flame and the broiler, and replace one "
                "that has torn, gone sticky or holds a smell.")
    return _yes(turn, "A silicone baking mat insulates the bottoms of cookies, so they brown evenly instead of "
                      "scorching, and nothing sticks. For cookies that spread too much, chill the dough for 30 "
                      "minutes, use a light-colored sheet and let hot sheets cool between batches. Wash the mat "
                      "with warm soapy water and never cut on it.", "Yes, it helps. ")


def _wood_board(turn, ctx):
    return ("Oil it about monthly, or when the wood looks pale and thirsty: a thin coat of food-grade mineral oil or "
            "board cream, left overnight, then wipe off the excess. Clean it by hand with hot soapy water, dry it on its "
            "edge, and keep it out of the dishwasher and the sink, since soaking warps and splits the wood.")


def _sneak_veg(turn, ctx):
    return ("Blend them into foods they already like: puree spinach, carrots or roasted red pepper into pasta sauce, "
            "stir mashed cauliflower or butternut squash into mac and cheese, grate zucchini or carrot into "
            "meatballs, pancakes and muffins, and hide a handful of spinach in a berry or banana smoothie. Keep "
            "offering a small portion of plain vegetables too, since kids often need many tries before they "
            "accept one.")


def _less_sugar_amount(turn, ctx):
    if has(turn, ("banana", "bananas", "zucchini", "pumpkin", "applesauce", "carrot")):
        return ("Banana bread and other fruit-sweetened quick breads take a big cut: use a third to half less "
                "sugar, so about 1/2 to 2/3 cup instead of a full cup. Very ripe, brown-spotted bananas make up "
                "for most of the sweetness, and a teaspoon of cinnamon or vanilla helps it taste sweeter than it is.")
    return ("Most cakes, muffins and cookies still work with a quarter to a third less sugar, and few people notice. "
            "Go further than that and they turn dry, pale and dense, since sugar keeps bakes tender and helps them "
            "brown. Vanilla, cinnamon, citrus zest or ripe fruit make them taste sweeter than they are.")


def _learn_show(turn, ctx):
    if has(turn, ("baking", "bake", "baker", "bread", "pastry")):
        return ("The Great British Bake Off's technical rounds and Paul Hollywood's notes teach a lot, but for "
                "step-by-step lessons try Claire Saffitz's Dessert Person videos on YouTube, Sally's Baking "
                "Addiction, and America's Test Kitchen, which explains why each step works.")
    return ("Good Eats with Alton Brown is the classic: each episode takes one dish and shows why every step works. "
            "America's Test Kitchen tests methods side by side, Basics with Babish on YouTube starts from knife "
            "skills, eggs and rice, and Salt Fat Acid Heat on Netflix teaches you how to season by taste.")


def _bake_off(turn, ctx):
    return ("Number each entry and judge blind, so nobody knows whose bake is whose. Give every judge a score card "
            "rating taste, appearance and creativity from 1 to 10, add up the totals, and settle ties on taste "
            "alone. Pick a theme or a time limit, ask bakers to list their ingredients for anyone with allergies, "
            "and hand out small prizes like a wooden spoon trophy or a 'most creative' award.")


def _vegan_holiday(turn, ctx):
    lead = ("A mushroom and chestnut Wellington makes a festive centerpiece: wrap a mushroom, lentil and chestnut "
            "filling in puff pastry and bake it until golden. A lentil and walnut loaf with a tangy glaze or a whole "
            "roasted cauliflower with a garlic and herb crust works too.")
    if has(turn, ("vegan", "plant", "dairy")):
        return (lead + " Most store-bought puff pastry is vegan, but check the label, and make the gravy and "
                "stuffing with vegetable stock and olive oil so she can eat those too.")
    return lead + " Make the gravy and stuffing with vegetable stock so the sides suit everyone."


def _meal_prep_variety(turn, ctx):
    return ("Prep components instead of finished meals: two proteins (baked chicken thighs, hard-boiled eggs or "
            "spiced chickpeas), a grain or two like brown rice and farro, and a mix of roasted and raw vegetables. "
            "Each morning, combine them in a different way and change the sauce, from peanut-lime to salsa, tahini "
            "or curry. Every box keeps protein, grain and vegetables, but the flavors change from day to day.")


def _budget_staples(turn, ctx):
    return ("On a tight budget, build the week around cheap, filling staples: rice, pasta, oats, dried beans and "
            "lentils, eggs, potatoes, onions, carrots, cabbage, bananas, frozen vegetables, canned tomatoes and "
            "peanut butter, plus chicken thighs when they're on sale. Those turn into fried rice, chili, curries, "
            "soups and pasta for very little per serving, and a few spices keep them from getting boring.")


def _poached_chicken(turn, ctx):
    return ("Keep the water at a bare simmer, with only a few small bubbles: a rolling boil tightens the meat and "
            "makes it rubbery. Start the chicken in cold, well-salted water or stock with a bay leaf and garlic, "
            "bring it just to a simmer, then cover, turn off the heat and let it sit 15 to 20 minutes until it "
            "reaches 165 F (74 C). Let it cool in the liquid before slicing so it stays juicy.")


def _by_feel(turn, ctx):
    return ("Cook it together once and measure before anything goes in: hand over each ingredient in a measuring "
            "cup or spoon, or set the bowl on a kitchen scale and note the weight after each addition. Measure every "
            "'handful' and 'pinch', jot down pan sizes, heat and timings, then make the dish yourself from your notes "
            "and adjust until it tastes like the original.")


def _family_cookbook(turn, ctx):
    return ("Start by gathering the recipes: ask relatives for their favorites, scan or photograph handwritten cards "
            "(the handwriting is part of the charm), and type each one into the same template with amounts, steps "
            "and a line about who made it and when. Add family photos and stories, then print it as a photo book "
            "through a service like Shutterfly or Mixbook, or keep a shared online document everyone can add to.")


def _family_shows(turn, ctx):
    return ("MasterChef Junior is the top pick: talented young cooks and kind judges, with no yelling. Nailed It! is "
            "silly enough to make everyone laugh, The Great British Bake Off is gentle and cozy, and Kids Baking "
            "Championship on Food Network often inspires kids to bake something themselves afterwards.")


def _chicken_rice(turn, ctx):
    return ("Make a quick fried rice: brown bite-size pieces of chicken in a hot oiled pan, add a couple of handfuls "
            "of frozen vegetables, then cold cooked rice and a splash of soy sauce, and push it aside to scramble an "
            "egg in the pan before tossing it all together. For hands-off cooking, bake seasoned chicken on top of "
            "rice, vegetables and stock in a covered dish at 375 F (190 C) for about 45 minutes.")


def _knife_grip(turn, ctx):
    return ("Use a pinch grip: choke up on the handle so your thumb and the side of your index finger pinch the "
            "blade just in front of the bolster, with your other fingers wrapped around the handle. Curl the "
            "fingertips of your other hand into a claw, so your knuckles guide the blade, and rock the knife forward "
            "and down through the food instead of chopping straight down.")


def _grill_veg_picks(turn, ctx):
    return ("The best vegetables for the grill are zucchini and summer squash, bell peppers, red onions, corn on the "
            "cob, asparagus, portobello mushrooms and eggplant, plus halved romaine or cherry tomatoes on skewers. Cut "
            "them into large flat pieces, brush with oil and salt, and grill over medium-high heat for 4 to 6 minutes "
            "per side.")


ENTRIES = [
    {"id": "cooking.specific.dry_burgers",
     "any": ["dry", "dried out", "crumbly", "fall apart", "falls apart", "falling apart", "tough", "rubbery",
             "shrink", "shrinks", "shrinking", "not juicy", "juicier", "doing wrong", "dense", "hockey puck*"],
     "also": [["burger", "burgers", "patty", "patties", "hamburger", "hamburgers", "cheeseburger", "cheeseburgers"]],
     "not": NOT_FOOD_FOR + ["veggie burger", "veggie burgers", "bean burger", "bean burgers", "black bean",
                            "lentil", "chickpea", "quinoa", "mushroom burger", "beyond", "impossible", "bun", "buns",
                            "restaurant", "near me", "fast food", "mcdonald's", "skin", "hair", "dry rub", "dry aged",
                            "dry age"],
     "weight": 0.1,
     "answers": [_dry_burgers]},

    {"id": "cooking.specific.gluten_free_bread",
     "any": ["dense", "crumbly", "falls apart", "fall apart", "falling apart", "gummy", "heavy", "like a brick",
             "hold together", "holds together", "does not rise", "will not rise", "did not rise", "binder",
             "binding", "xanthan", "psyllium"],
     "also": [["gluten free", "gf", "celiac", "coeliac"],
              ["bread", "breads", "loaf", "loaves", "dough", "rolls", "pizza crust", "pizza dough", "buns", "baguette"]],
     "not": PETS + ["store bought", "brand", "brands", "buy", "which bread"],
     "weight": 0.1,
     "answers": [_gf_bread]},

    {"id": "cooking.specific.silicone_mat",
     "any": ["silicone mat", "silicone mats", "silicone baking mat", "silicone baking mats", "silpat", "silpats",
             "baking mat", "baking mats"],
     "also": [["cookie", "cookies", "baking", "bake", "worth", "use", "using", "help", "helps", "work", "better",
               "parchment", "sheet", "pan", "tray", "macarons", "need", "should i", "safe", "toxic", "clean",
               "difference", "instead"]],
     "not": PETS + ["yoga", "bath mat", "shower", "dish drying", "drying mat", "car", "floor"],
     "weight": 0.1,
     "answers": [_silicone_mat]},

    {"id": "cooking.specific.wood_board_care",
     "any": ["wooden cutting board", "wood cutting board", "wooden cutting boards", "wood cutting boards",
             "wooden board", "wooden boards", "wood board", "wood boards", "bamboo cutting board", "bamboo board",
             "butcher block board", "wooden chopping board", "wood chopping board", "chopping board", "cutting board",
             "cutting boards"],
     "also": [["care", "take care", "maintain", "maintenance", "oil", "oiling", "oiled", "condition", "conditioning",
               "dry", "dried out", "drying out", "cracked", "cracking", "cracks", "crack", "split", "splitting",
               "warped", "warping", "last", "last longer", "rough", "fuzzy", "dull", "pale", "mineral oil",
               "beeswax", "how often", "restore", "refinish", "sand"]],
     "not": PETS + ["countertop", "countertops", "counter", "counters", "table", "floor", "floors", "deck", "fence",
                    "furniture", "skateboard", "surfboard", "keyboard", "circuit", "plastic", "glass", "marble"],
     "weight": 0.1,
     "answers": [_wood_board]},

    {"id": "cooking.specific.sneak_vegetables",
     "any": ["sneak", "sneaking", "sneaky", "hide", "hiding", "hidden", "disguise", "disguising", "without them noticing",
             "without noticing", "will not notice", "not notice", "never notice", "hardly notice"],
     "also": [["vegetables", "vegetable", "veggies", "veggie", "veg", "greens", "spinach", "zucchini", "cauliflower",
               "carrots", "broccoli", "kale"],
              ["kids", "kid", "children", "child", "son", "daughter", "toddler", "toddlers", "picky", "fussy",
               "husband", "wife", "partner", "family", "teen", "teenager", "boyfriend", "girlfriend", "they", "them"]],
     "not": PETS + ["garden", "gardening", "grow", "growing", "plant", "planting", "pill", "pills", "medicine",
                    "vitamin", "vitamins", "hide and seek", "hidden camera", "hidden fees"],
     "weight": 0.1,
     "answers": [_sneak_veg]},

    {"id": "cooking.specific.less_sugar_amount",
     "any": ["cut", "cut back", "cut down", "reduce", "reducing", "less", "lower", "decrease", "halve", "use less",
             "lighten", "too much sugar", "so much sugar", "full cup of sugar", "cups of sugar"],
     "also": [["sugar"], BAKE_WORDS,
              ["how much", "how far", "how little", "without ruining", "ruin", "ruining", "ruin it", "still work",
               "percent", "a third", "a quarter", "by half", "in half", "too far"]],
     "not": NOT_FOOD_FOR + ["blood sugar", "diabetes", "diabetic", "coffee", "tea", "drinks", "soda", "candy",
                            "brown sugar", "powdered sugar", "icing sugar", "my diet", "eating less", "eat less",
                            "lose weight", "weight loss", "honey", "maple", "agave", "stevia", "substitute",
                            "instead", "replace", "alternative", "alternatives", "sweetener", "sweeteners",
                            "cut into", "cutting board", "cut the cake", "cut a cake"],
     "weight": 0.05,
     "answers": [_less_sugar_amount]},

    {"id": "cooking.specific.learn_show",
     "any": ["show", "shows", "tv show", "tv shows", "series", "program", "programs", "programme", "programmes"],
     "also": [["cooking", "cook", "kitchen", "chef", "baking", "bake", "recipes", "food"],
              ["teach", "teaches", "teaching", "taught", "learn", "learning", "beginner", "beginners", "basics",
               "basic", "technique", "techniques", "fundamentals", "step by step", "skills", "explains", "novice",
               "how to cook"]],
     "not": SHOW_LIVE + PETS + ["show me", "show us", "show you", "show my", "show them", "show him", "show her",
                                "to show", "my own show", "start a", "competition", "competitions", "reality", "contest",
                                "contestant", "contestants", "kids", "children", "family friendly", "cooking class",
                                "cooking classes"],
     "weight": 0.1,
     "answers": [_learn_show]},

    {"id": "cooking.specific.bake_off_at_home",
     "any": ["bake off", "bake offs", "baking contest", "baking competition", "cook off", "cookoff", "chili cook off",
             "cooking contest", "cooking competition", "cupcake contest", "cookie contest", "pie contest",
             "baking challenge", "cooking challenge", "dessert contest"],
     "also": [["host", "hosting", "throw", "throwing", "organize", "organizing", "run", "running", "plan",
               "planning", "judge", "judging", "judged", "judges", "score", "scoring", "scores", "fair", "fairly",
               "rules", "categories", "prizes", "prize", "entries", "at home", "office", "at work", "party",
               "our own", "with friends", "my friends", "neighbors"]],
     "not": [w for w in SHOW_LIVE if w not in ("winner", "winners")] + PETS + [
         "watch", "watching", "netflix", "tv", "season", "series", "enter", "entering", "audition", "apply",
         "contestant on"],
     "weight": 0.1,
     "answers": [_bake_off]},

    {"id": "cooking.specific.vegan_holiday_main",
     "any": ["vegan", "vegans", "vegetarian", "vegetarians", "plant based", "meatless", "does not eat meat",
             "do not eat meat", "does not eat animal"],
     "also": [["thanksgiving", "christmas", "xmas", "holiday", "holidays", "easter", "friendsgiving", "festive",
               "sunday roast", "roast dinner", "celebration"],
              ["main", "main dish", "main course", "centerpiece", "centrepiece", "entree", "instead of turkey",
               "instead of the turkey", "replace the turkey", "turkey", "ham", "hearty", "make", "cook", "serve",
               "dish"]],
     "not": PETS + ["recipe for turkey", "restaurant", "restaurants", "near me", "is it healthy", "protein",
                    "nutrients", "b12", "gift", "gifts", "present", "presents", "cookies", "dessert", "desserts",
                    "pie", "pies", "cake"],
     "weight": 0.15,
     "answers": [_vegan_holiday]},

    {"id": "cooking.specific.meal_prep_variety",
     "any": ["meal prep", "meal prepping", "meal prepped", "prep lunches", "prepping lunches", "prep my lunches",
             "batch cook", "batch cooking", "prep for the week", "lunches for the week", "lunches for the work week",
             "weekly prep", "sunday prep"],
     "also": [["same thing", "same meal", "same food", "same lunch", "every day", "bored", "boring", "variety",
               "varied", "different", "mix it up", "switch it up", "change it up", "tired of", "sick of",
               "repetitive", "monotonous", "keep it interesting", "balanced"]],
     "not": NOT_FOOD_FOR + ["containers", "container", "how long", "fridge", "freeze", "freezer", "keep for",
                            "safe"],
     "weight": 0.1,
     "answers": [_meal_prep_variety]},
    {"id": "cooking.specific.budget_staples",
     "any": ["staples", "staple foods", "pantry staples", "what should i buy", "what to buy", "what groceries",
             "which groceries", "stock up on", "essentials", "basics to buy", "cheapest things", "best things to buy"],
     "also": [["budget", "a week", "per week", "a month", "per month", "dollars", "cheap", "cheaply", "tight",
               "broke", "college student", "student", "save money", "saving money", "stretch", "afford",
               "low income", "inexpensive", "as far as", "go further", "money", "frugal"],
              ["groceries", "grocery", "food", "foods", "pantry", "kitchen", "meals", "cook", "cooking", "eat",
               "eating", "supermarket"]],
     "not": NOT_FOOD_FOR + ["office", "school supplies", "dorm", "camping", "hiking", "travel", "trip", "makeup",
                            "skincare", "wardrobe", "clothes", "tools", "emergency kit", "first aid"],
     "weight": 0.1,
     "answers": [_budget_staples]},
    {"id": "cooking.specific.poached_chicken",
     "any": ["poach", "poached", "poaching", "boil", "boiled", "boiling", "simmer", "simmered", "simmering"],
     "also": [["chicken", "chicken breast", "chicken breasts", "chicken thighs"],
              ["dry", "dries", "drying", "dried out", "rubbery", "tough", "stringy", "chewy", "juicy", "juicier",
               "tender", "moist", "overcook", "overcooked", "overcooking"]],
     "not": NOT_FOOD_FOR + ["soup", "broth", "stock", "noodle", "egg", "eggs", "dumplings", "rice", "curry"],
     "weight": 0.1,
     "answers": [_poached_chicken]},
    {"id": "cooking.specific.by_feel",
     "any": ["by feel", "by eye", "never measures", "never measured", "does not measure", "did not measure",
             "never measure", "without measuring", "without measurements", "no measurements", "eyeballs", "eyeball",
             "eyeballing", "a pinch of this", "never written down", "never wrote"],
     "also": [["recipe", "recipes", "cook", "cooks", "cooking", "cooked", "bake", "bakes", "baking", "dish", "dishes",
               "dumplings", "sauce", "soup", "bread", "kitchen", "ingredients", "food", "makes"]],
     "not": PETS + ["guitar", "piano", "music", "song", "songs", "drawing", "painting", "knitting", "sewing"],
     "weight": 0.1,
     "answers": [_by_feel]},

    {"id": "cooking.specific.family_cookbook",
     "any": ["family cookbook", "family cook book", "family recipe book", "recipe book", "cookbook", "cook book",
             "recipe cards", "recipe card", "recipe binder", "recipe collection"],
     "also": [["family", "grandma", "grandmother", "grandma's", "grandmother's", "mom's", "mother's", "nana",
               "relatives", "our recipes", "handwritten", "old recipes", "family's"],
              ["make", "making", "create", "creating", "turn", "put together", "compile", "gift", "print",
               "printing", "digitize", "scan", "preserve", "keep", "save", "start", "organize", "design",
               "self publish", "into a book"]],
     # Fading, stained or torn cards are a care ask (third_aspects.recipe_cards), not a cookbook project.
     "not": PETS + ["recommend", "best cookbook", "best cookbooks", "good cookbook", "buy", "fade", "fading",
                    "faded", "stained", "stains", "falling apart", "laminate", "laminating", "frame", "framed",
                    "framing", "yellowing", "torn", "fragile"],
     "weight": 0.1,
     "answers": [_family_cookbook]},

    {"id": "cooking.specific.family_shows",
     "any": ["cooking show", "cooking shows", "baking show", "baking shows", "cooking competition",
             "cooking competitions", "baking competition", "baking competitions", "food show", "food shows",
             "reality cooking", "cooking reality"],
     "also": [["kids", "kid", "family", "families", "children", "family friendly", "kid friendly", "all ages",
               "wholesome", "daughter", "son"]],
     "not": SHOW_LIVE + PETS + ["host a", "hosting a", "enter", "audition", "apply", "teach", "learn", "basics"],
     "weight": 0.1,
     "answers": [_family_shows]},

    {"id": "cooking.specific.chicken_and_rice",
     "any": ["chicken", "chicken thighs", "chicken breast", "chicken breasts"],
     "also": [["rice"],
              ["what can i make", "what can i cook", "what should i make", "what should i cook", "throw together",
               "make with", "cook with", "only have", "all i have", "i have", "what to make", "ideas", "idea",
               "something", "anything"]],
     "not": NOT_FOOD_FOR + ["soup", "casserole recipe", "sides", "side dish", "healthy", "calories", "protein",
                            "diet", "how long", "temperature", "reheat", "fridge", "freeze"],
     "weight": 0.05,
     "answers": [_chicken_rice]},
    {"id": "cooking.specific.knife_grip",
     "any": ["hold", "holding", "grip", "gripping", "knife grip", "pinch grip", "claw grip", "knife safely",
             "knife properly", "knife correctly", "use a knife", "knife technique", "knife skills"],
     "also": [["knife", "knives", "chef's knife", "chefs knife", "chef knife", "blade"],
              ["how", "how do i", "how to", "how should i", "properly", "correctly", "right way", "best way",
               "safely", "proper", "technique", "tips"]],
     "not": PETS + ["hold on", "on hold", "hold off", "hold up", "holding up", "household", "throw", "throwing",
                    "self defense", "fight", "carry", "pocket knife", "hunting", "whittle", "whittling", "buy",
                    "best knife", "sharpen", "sharpening", "steak knife", "butter knife", "class", "classes",
                    "course", "courses", "injury", "bleeding", "stitches", "wound", "store", "storage", "block",
                    "magnetic", "drawer"],
     "weight": 0.15,
     "answers": [_knife_grip]},
    {"id": "cooking.specific.chop_faster",
     "any": ["chop faster", "chop vegetables faster", "chop onions faster", "dice faster", "cut faster",
             "chop like a chef", "chop like a pro", "without cutting my fingers", "dice an onion like"],
     "also": [["chop", "chopping", "dice", "dicing", "cut", "cutting", "slice", "slicing", "onion", "onions",
               "vegetables", "veggies", "knife", "kitchen", "cook", "cooking"]],
     "not": PETS + ["hair", "grass", "lawn", "wood", "firewood", "trees", "paper", "fabric", "costs", "expenses",
                    "cry", "crying", "tears", "tearing up", "teary", "eyes water*", "eyes burn*", "eyes sting*"],
     "weight": 0.1,
     "answers": [_knife_grip]},
    # Which vegetables grill best is a pick ask: the grilling how-to and nutrition lists answer it worse.
    {"id": "cooking.specific.grill_veg_picks",
     "any": ["which vegetables", "which veggies", "what vegetables", "what veggies", "best vegetables",
             "best veggies", "which ones", "work best", "good vegetables", "good veggies", "vegetables are best",
             "veggies are best", "vegetables work", "veggies work"],
     "also": [["grill", "grilled", "grilling", "bbq", "barbecue", "barbeque", "cookout"],
              ["vegetables", "vegetable", "veggies", "veggie", "veg"]],
     "not": NOT_FOOD_FOR + ["grow", "growing", "garden", "plant", "planting", "grilled cheese", "with questions"],
     "weight": 0.1,
     "answers": [_grill_veg_picks]},
]
