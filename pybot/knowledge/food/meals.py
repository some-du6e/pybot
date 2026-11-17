"""Meal ideas: breakfast, quick meals, lunch and dinner ideas, vegetarian and vegan mains, comfort
food, soups, salads, sandwiches, pasta dishes, pizza, party food, potlucks and picnics.

Cooking times and techniques live in pybot/knowledge/cooking/; meal planning and prep are a separate
task. Each answer names real dishes first, then adds the one tip that matters.
"""

from ._shared import HEALTHY, HOWTO, KIDS, NOT_FOOD_FOR, PICKS, QUICK, first

# "What should I eat before a run / when I have a cold / to lose weight?" are Fitness and Health asks.
NOT_HEALTH = ["workout", "work out", "working out", "gym", "run", "running", "race", "marathon", "exercise",
              "training", "practice", "match", "sick", "flu", "a cold", "upset stomach", "stomach ache", "diarrhea",
              "nausea", "nauseous", "hangover", "hungover", "diabetes", "diabetic", "diabetics", "lose weight",
              "losing weight", "weight loss", "gain weight", "muscle", "bulk", "bulking", "before bed", "at night",
              "before sleep", "late at night", "surgery", "blood pressure", "cholesterol", "blood sugar", "iron",
              "anemia", "anemic", "vitamin", "vitamins", "keto", "low carb", "acid reflux", "heartburn", "ibs",
              "gluten", "celiac", "lactose", "intolerant", "fasting", "period", "headache", "migraine", "exam",
              "test"]

# Medical diets need their own answer even for breakfast.
NOT_MEDICAL = ["sick", "flu", "upset stomach", "nausea", "diabetes", "diabetic", "diabetics", "blood sugar",
               "cholesterol", "blood pressure", "surgery", "acid reflux", "heartburn", "ibs", "celiac", "lactose",
               "intolerant", "fasting"]

CUISINE_WORDS = ["italian", "mexican", "japanese", "indian", "chinese", "thai", "french", "greek", "korean",
                 "vietnamese", "spanish", "turkish", "lebanese", "german", "british", "english", "american",
                 "brazilian", "peruvian", "moroccan", "ethiopian", "filipino", "jamaican", "caribbean", "russian",
                 "polish", "irish", "swedish", "swiss", "mediterranean", "middle eastern", "asian", "southern",
                 "cajun", "tex mex", "persian", "pakistani", "indonesian", "malaysian"]

# ---- breakfast ----------------------------------------------------------------------------------------------------

_BREAKFAST_DEFAULT = (
    "Popular breakfast picks include eggs (scrambled, fried or in an omelet), pancakes and waffles, oatmeal with "
    "fruit, yogurt with granola, avocado toast and breakfast burritos. For a quick but filling start, try overnight "
    "oats or eggs on whole-grain toast; some protein in the morning keeps you full longer.")

_BREAKFAST_VARIANTS = [
    (("brunch",),
     "Brunch favorites: eggs Benedict, French toast, shakshuka (eggs poached in spiced tomato sauce), a vegetable "
     "frittata, avocado toast with poached eggs, and pancakes with berries and bacon, with mimosas or fresh orange "
     "juice. A make-ahead breakfast casserole is great for a crowd."),
    (HEALTHY + ("protein", "high protein", "filling", "energy", "fuel", "workout", "gym"),
     "A good healthy breakfast pairs protein with fiber: eggs with spinach on whole-grain toast, Greek yogurt with "
     "berries and nuts, oatmeal topped with banana and peanut butter, or cottage cheese with fruit. Aim for about 20 "
     "to 30 grams of protein and go easy on sugary cereals and pastries."),
    (KIDS,
     "Kid-friendly breakfasts: banana pancakes, scrambled eggs with toast soldiers, oatmeal with berries and a drizzle "
     "of honey, yogurt parfaits, whole-grain cereal with milk, peanut butter on toast, or mini breakfast muffins you "
     "can make ahead for the week."),
    (QUICK + ("on the go", "on the run", "grab", "commute", "before work", "before school", "morning rush"),
     "Quick options you can make in five minutes or less: overnight oats prepared the night before, a yogurt "
     "parfait, peanut butter on toast with a banana, hard-boiled eggs made ahead, a smoothie, or a frozen breakfast "
     "burrito you reheat in 2 minutes."),
    (("sweet",),
     "Sweet breakfast ideas: pancakes or waffles with berries and maple syrup, French toast, cinnamon rolls, banana "
     "bread, crêpes with Nutella, or overnight oats with cocoa and banana."),
]

# Narrower than a plain breakfast list: these win over the examples module's breakfast rows.
BREAKFAST_KINDS = ["brunch", "for brunch", "brunch ideas", "brunch food", "brunch menu", "brunch recipes",
                   "brunch dishes", "sweet", "sweet breakfast"] + list(KIDS)

# ---- lunch and dinner ---------------------------------------------------------------------------------------------

_LUNCH = (
    "Easy lunches that travel well: a grain bowl with rice or quinoa, roasted vegetables, chickpeas and a lemony "
    "dressing; a wrap with hummus, chicken or falafel and greens; pasta salad; last night's leftovers; or soup or "
    "chili in a thermos. Add a piece of fruit and some nuts to round it out.")
_QUICK = (
    "Fast, easy meals: a veggie omelet or frittata, quesadillas with cheese and beans, pasta aglio e olio (garlic, "
    "olive oil and chili flakes, done in 15 minutes), a stir-fry with egg and frozen vegetables over rice or noodles, "
    "a loaded baked potato from the microwave, or a grain bowl with canned beans, avocado and salsa.")
_DINNER = (
    "Reliable dinner ideas: sheet-pan chicken thighs with potatoes and vegetables, spaghetti bolognese, tacos or "
    "burrito bowls, salmon with rice and green beans, a stir-fry, homemade pizza, or a big pot of chili. Pick a "
    "protein, a starch and a vegetable, and dinner mostly plans itself.")
_HEALTHY_MEALS = (
    "Healthy meals that are still easy: salmon with brown rice and steamed broccoli, a chickpea and spinach curry, "
    "turkey or black bean tacos with salsa and lettuce, a big salad with chicken, eggs or tuna, or whole-wheat pasta "
    "with cherry tomatoes and white beans. Fill half the plate with vegetables and you're most of the way there.")
_BUDGET = (
    "Cheap, filling meals: rice and beans, lentil soup or dal, pasta with tomato sauce and vegetables, egg fried rice, "
    "baked potatoes with toppings, chili, and vegetable stir-fries. Dried beans, lentils, eggs, oats and frozen "
    "vegetables give the most food for the money.")
_PARTY_DINNER = (
    "For a dinner party, choose dishes you can make ahead: a braise like coq au vin or short ribs, a big lasagna, a "
    "roast chicken with vegetables, or a risotto finished at the last minute. Start with a simple salad or bruschetta "
    "and end with tiramisu or a fruit tart, so you can spend the evening with your guests.")
_DATE_DINNER = (
    "For a date-night dinner at home: steak with a pan sauce and roasted potatoes, shrimp scampi with linguine, "
    "salmon with lemon butter and asparagus, or homemade pasta with a simple tomato sauce. Finish with chocolate lava "
    "cakes or strawberries dipped in chocolate.")
# A dinner for guests or a date: narrower than any dinner-ideas list.
SPECIAL_DINNER = ["dinner party", "dinner guests", "guests", "hosting", "host a dinner", "entertaining", "impress",
                  "date night", "romantic", "anniversary", "valentine", "valentines", "for two"]
NOT_PARTY_PLANNING = ["wear", "wearing", "outfit", "dress", "invite", "invites", "invitation", "invitations", "decorate",
                      "decorations", "decor", "games", "music", "playlist", "conversation", "etiquette", "seating",
                      "table setting", "set the table", "thank you", "host gift", "hostess gift", "as a guest", "gift",
                      "gifts"]

# Occasions with their own menus in pybot/knowledge/cooking/hosting.py (barbecue, brunch, a crowd, birthdays,
# holidays), in family.celebrate (Thanksgiving) or in party_food below (appetizers).
NOT_OCCASION_MENU = ["barbecue", "bbq", "cookout", "brunch", "appetizer", "appetizers", "starter", "starters",
                     "hors d oeuvres", "canapes", "finger food", "finger foods", "christmas", "easter",
                     "thanksgiving", "hanukkah", "new year's", "new years", "birthday", "crowd", "large group",
                     "big group", "family reunion"]

_MEAL_VARIANTS = [
    (("dinner party", "dinner guests", "guests", "hosting", "host a dinner", "entertaining", "impress"), _PARTY_DINNER),
    (("date night", "date", "romantic", "anniversary", "valentine", "valentines", "for two"), _DATE_DINNER),
    (("cheap", "budget", "inexpensive", "affordable", "low cost", "on a budget", "save money", "broke",
      "student", "students"), _BUDGET),
    (HEALTHY, _HEALTHY_MEALS),
    (("lunch", "lunches", "work lunch", "packed lunch"), _LUNCH),
    (QUICK + ("hungry", "starving", "something to eat", "what to eat", "what should i eat", "what can i eat"), _QUICK),
    (("dinner", "dinners", "supper", "tonight"), _DINNER),
]


def _meal(turn, ctx):
    return first(turn, _MEAL_VARIANTS, _QUICK)


# ---- vegetarian and vegan -----------------------------------------------------------------------------------------

# ---- one idea ("I'm looking for a simple breakfast idea"): one concrete dish and how to make it ----------------------

ONE_IDEA = [
    (("breakfast", "brunch"),
     "Try scrambled eggs on toast: whisk two eggs with a pinch of salt, cook them gently in a little butter over low "
     "heat, stirring, and take them off while still glossy, about 3 minutes. Add spinach or cheese if you like; for a "
     "no-cook option, Greek yogurt with berries and granola works too."),
    (("lunch",),
     "Try a loaded wrap: spread hummus on a tortilla, add sliced chicken or falafel, spinach, cucumber and tomato, roll "
     "it tight and cut it in half. It takes 5 minutes, packs well, and a piece of fruit on the side makes it a meal."),
    (("dinner", "supper"),
     "Try a one-pan chicken dinner: toss chicken thighs, potato chunks and broccoli with olive oil, garlic, paprika and "
     "salt on a sheet pan and roast at 425 F (220 C) for about 30 minutes, adding the broccoli for the last 15. One "
     "pan, almost no washing up."),
    (("dessert", "sweet"),
     "Try a mug brownie: stir 4 tablespoons each of flour and sugar, 2 of cocoa, a pinch of salt, 3 tablespoons of "
     "milk and 2 of oil together in a big mug, then microwave for about a minute. Top it with a scoop of vanilla ice "
     "cream."),
    (("snack",),
     "Apple slices with a spoonful of peanut butter: sweet, crunchy and filling thanks to the protein and fiber, and "
     "ready in a minute. Greek yogurt with honey or a small handful of almonds are good alternatives."),
]
_IDEA_MEALS = ["breakfast", "brunch", "lunch", "dinner", "supper", "dessert", "snack"]
ONE_IDEA_ASKS = (["a %s %s idea" % (adj, meal) for adj in ("simple", "quick", "easy", "good", "healthy", "fast")
                  for meal in _IDEA_MEALS]
                 + ["an easy %s idea" % meal for meal in _IDEA_MEALS]
                 + ["a %s idea" % meal for meal in _IDEA_MEALS]
                 + ["something %s for %s" % (adj, meal) for adj in ("simple", "quick", "easy", "fast")
                    for meal in ("breakfast", "brunch", "lunch", "dinner", "supper", "dessert")]
                 + ["one %s idea" % meal for meal in _IDEA_MEALS] + ["a simple snack", "a quick snack",
                                                                     "an easy snack", "a simple dessert",
                                                                     "a quick dessert", "an easy dessert"])


# ---- ideas for one ingredient ("what can I make with chicken?") ------------------------------------------------------

_LEFTOVER_POULTRY = (
    "Leftover chicken or turkey is great in quesadillas, fried rice, soup, chicken salad sandwiches, pot pie, "
    "enchiladas or a pasta bake. Use cooked poultry within 3 to 4 days, or freeze it.")

INGREDIENTS = [
    (("leftover chicken", "leftover turkey", "cooked chicken", "rotisserie chicken", "turkey"), _LEFTOVER_POULTRY),
    (("chicken", "chicken breast", "chicken breasts", "chicken thighs", "chicken thigh"),
     "Chicken is endlessly versatile: a stir-fry with vegetables and a soy-ginger sauce, fajitas, chicken curry, "
     "creamy chicken and mushroom pasta, sheet-pan chicken thighs with potatoes and lemon, chicken Caesar wraps, or a "
     "quick soup with noodles. Thighs stay juicier than breasts and forgive a little overcooking."),
    (("ground beef", "minced beef", "mince", "hamburger meat", "ground meat", "ground turkey", "minced meat"),
     "Ground beef makes tacos, spaghetti bolognese, burgers, chili con carne, meatballs, cottage pie, stuffed peppers "
     "or a quick beef and broccoli stir-fry. Brown it in a hot pan in batches so it sears instead of steaming."),
    (("salmon",),
     "Salmon is great baked with lemon and dill, glazed with honey, soy and garlic, in a poke or rice bowl, as salmon "
     "cakes, tossed into a creamy pasta, or flaked over a salad. Bake fillets at 400 F (200 C) for about 12 to 15 "
     "minutes."),
    (("shrimp", "prawns", "prawn"),
     "Shrimp scampi with linguine, garlic butter shrimp, shrimp tacos with slaw, a stir-fry, Cajun shrimp and grits, "
     "coconut shrimp curry or shrimp fried rice. Shrimp cook in 2 to 3 minutes a side, so add them last and pull them "
     "when they turn pink and curl into a C."),
    (("pork", "pork chops", "pork chop", "pork loin", "pork tenderloin", "pork shoulder"),
     "Pork chops pan-seared with apples, pulled pork in the slow cooker, a ginger pork stir-fry, carnitas tacos, "
     "pork tenderloin roasted with mustard and herbs, or sweet and sour pork. Cook chops to 145 F (63 C) and rest them "
     "3 minutes so they stay juicy."),
    (("ham",),
     "Leftover ham goes into split pea soup, ham and cheese omelets or quiche, fried rice, scalloped potatoes, ham and "
     "bean soup, or sandwiches with mustard. It keeps 3 to 5 days in the fridge."),
    (("tofu",),
     "Try crispy pan-fried or baked tofu with a soy-garlic glaze, mapo tofu, a vegetable stir-fry, tofu scramble for "
     "breakfast, Thai red curry with tofu, or tofu tacos. Press firm tofu for 15 minutes first so it browns and soaks "
     "up flavor."),
    (("leftover rice", "cooked rice", "rice"),
     "Leftover rice is perfect for fried rice (day-old rice fries best), stuffed peppers, burrito bowls, rice "
     "pudding, arancini or a quick congee. Refrigerate cooked rice within an hour and eat it within a day or two."),
    (("eggs", "egg"),
     "Eggs make a meal in minutes: a veggie omelet or frittata, shakshuka (eggs poached in spiced tomato sauce), egg "
     "fried rice, a breakfast burrito, quiche, egg salad sandwiches, or a soft-boiled egg on a bowl of ramen."),
    (("potatoes", "potato", "sweet potatoes", "sweet potato"),
     "Potatoes can be mashed, roasted with rosemary and garlic, baked and loaded with toppings, turned into soup, a "
     "Spanish tortilla, hash browns, potato salad or a creamy gratin. Waxy potatoes hold their shape in salads; "
     "floury ones like Russets make the fluffiest mash."),
    (("chickpeas", "chickpea", "beans", "black beans", "kidney beans", "lentils", "lentil", "canned beans"),
     "Beans, chickpeas and lentils make chili, hummus, chana masala, black bean burgers, burritos, minestrone, lentil "
     "soup or dal, and crunchy roasted chickpeas for snacking. Rinse canned beans to cut the extra salt."),
    (("bananas", "banana", "ripe bananas", "overripe bananas"),
     "Overripe bananas are perfect for banana bread or muffins, pancakes, smoothies, banana 'nice cream', or frozen "
     "chocolate-dipped banana pops. The spottier the peel, the sweeter they bake; peel and freeze them if you can't "
     "use them yet."),
    (("stale bread", "bread"),
     "Stale bread is great for French toast, croutons, bread pudding, panzanella (Italian bread salad), breadcrumbs, "
     "a savory strata or garlic bread. Day-old bread actually works better than fresh for most of these."),
    (("zucchini", "zucchinis", "courgette", "courgettes"),
     "Zucchini works in fritters, zucchini bread, 'zoodles' with pesto, stuffed zucchini boats, ratatouille, or simply "
     "grilled with olive oil, lemon and Parmesan. Salt and squeeze grated zucchini before frying fritters so they "
     "crisp up."),
    (("tortillas", "tortilla", "wraps"),
     "Tortillas make quesadillas, wraps, enchiladas, tacos, homemade baked chips, breakfast burritos or crispy tortilla "
     "pizzas. Warm them in a dry pan for a few seconds a side so they don't crack."),
    (("spinach", "kale"),
     "Leafy greens go into omelets and frittatas, smoothies (you won't taste spinach), saag paneer, spinach and "
     "ricotta pasta or lasagna, spinach-artichoke dip, or a quick sauté with garlic and lemon. A big bag cooks down to "
     "a few spoonfuls, so use more than you think."),
    (("avocado", "avocados"),
     "Avocados make guacamole, avocado toast with an egg, smoothies, salads, sushi rolls, chocolate avocado mousse, or "
     "a creamy pasta sauce blended with basil and lemon. Squeeze lime on a cut half and press plastic wrap against it "
     "to slow browning."),
    (("apples", "apple"),
     "Apples are great in pie, crumble or crisp, baked apples with cinnamon, applesauce, apple muffins, pork chops "
     "with apples, or sliced into a salad with walnuts and cheddar. Tart Granny Smiths hold their shape best in "
     "baking."),
    (("vegetables", "veggies", "vegetable", "leftover vegetables"),
     "Mixed vegetables make a stir-fry, a frittata, a roasted tray bake with olive oil and herbs, minestrone, fried "
     "rice, pasta primavera or a curry. Roast hard ones like carrots and squash at 425 F (220 C) and add soft ones "
     "later."),
]
INGREDIENT_WORDS = sorted({w for words, _ in INGREDIENTS for w in words})
WITH_INGREDIENT_NOT = (["how long", "how much", "how many", "temperature", "substitute", "instead of", "store",
                        "storing", "freeze", "freezing", "reheat", "go bad", "safe", "expire", "expired", "allergy",
                        "allergic", "calories", "why", "wash", "washing", "dishwasher", "dish soap", "satellite dish",
                        "petri dish", "egg allergy", "chicken pox", "chickens", "hens", "coop", "garden", "grow",
                        "growing", "plant", "planting", "seeds"]
                       + NOT_FOOD_FOR + NOT_HEALTH)


def _ingredient(turn, ctx):
    return first(turn, INGREDIENTS, _QUICK)


def _veg(turn, ctx):
    if turn.has_any(("protein", "proteins", "enough protein")):
        return ("Good vegetarian protein sources: lentils (about 18 g per cooked cup), chickpeas and beans, tofu and "
                "tempeh, eggs, Greek yogurt and cottage cheese, edamame, quinoa, and nuts and seeds. Eating beans and "
                "grains over the day covers all the essential amino acids.")
    if turn.has_any(("vegan", "plant based", "dairy free")):
        return ("Satisfying vegan mains: a lentil and sweet potato curry with coconut milk, black bean tacos with "
                "guacamole, chickpea and spinach stew, tofu stir-fry with peanut sauce, falafel wraps with tahini, and "
                "pasta with a creamy cashew or white bean sauce. Lentils, beans, tofu and tempeh cover the protein.")
    return ("Hearty vegetarian mains: vegetable lasagna, chickpea curry (chana masala), black bean burgers or tacos, "
            "mushroom risotto, eggplant parmesan, stuffed peppers with rice and beans, and a tofu and vegetable "
            "stir-fry. Beans, lentils, eggs, tofu or cheese give each one enough protein to keep you full.")


SOUP_SICK = ["have a cold", "with a cold", "got a cold", "had a cold", "cold or flu", "cold and flu", "flu", "sick",
             "sore throat", "under the weather", "feeling ill"]
SOUP_WINTER = ["winter", "cold", "chilly", "cold weather", "hearty", "filling", "warm", "warming"]


def _soup(turn, ctx):
    if turn.has_any(SOUP_SICK):
        return ("Chicken noodle soup is the classic when you're sick: the warm broth soothes your throat and keeps you "
                "hydrated. Ginger and garlic soups, miso soup, Vietnamese pho with lots of chili and lime, and a simple "
                "lentil soup are good too.")
    if turn.has_any(SOUP_WINTER):
        return ("Hearty winter soups: beef and barley, minestrone, split pea with ham, potato leek, French onion with "
                "melted cheese, lentil and sausage, and chicken and dumplings. Serve with crusty bread and they're a "
                "full meal.")
    return ("Classic soups: chicken noodle, tomato (perfect with grilled cheese), minestrone, French onion, butternut "
            "squash, lentil, potato leek and clam chowder; from further afield, Vietnamese pho, Japanese miso and "
            "ramen, Thai tom yum and Mexican tortilla soup.")


def _salad(turn, ctx):
    if turn.has_any(("dressing", "dressings", "vinaigrette")):
        return ("Classic dressings: a vinaigrette (3 parts oil to 1 part vinegar or lemon, with a little mustard and "
                "salt), ranch, Caesar, blue cheese, honey mustard, balsamic, and sesame-ginger for Asian-style salads. "
                "Shake a vinaigrette in a jar and it keeps a week in the fridge.")
    return ("Popular salads: Caesar (romaine, Parmesan, croutons and a creamy anchovy dressing), Greek, Cobb, caprese "
            "(tomato, mozzarella and basil), Waldorf, niçoise and a simple garden salad. To make one a meal, add "
            "protein like grilled chicken, chickpeas, salmon or a boiled egg.")


def _pasta(turn, ctx):
    if turn.has_any(("shape", "shapes", "types of pasta", "kinds of pasta", "type of pasta", "kind of pasta")):
        return ("Common pasta shapes: long ones like spaghetti, linguine and fettuccine for smooth or oily sauces; "
                "tubes like penne and rigatoni for chunky ones and bakes; twists like fusilli for pesto and pasta "
                "salad; plus farfalle (bow ties), shells, orecchiette and tiny orzo for soups.")
    return ("Favorite pasta dishes: spaghetti bolognese, carbonara, lasagna, fettuccine Alfredo, pesto Genovese, penne "
            "arrabbiata (spicy tomato), cacio e pepe (pecorino and black pepper) and baked mac and cheese. Long pasta "
            "suits smooth or oily sauces; tubes and shells hold chunky ones.")


def _pizza(turn, ctx):
    if turn.has_any(HEALTHY + ("alternative", "alternatives", "swap", "swaps")):
        lead = "Yes: try" if turn.qtype == "yesno" or turn.has_any(("are there", "is there")) else "Try"
        return (lead + " a thin whole-wheat or cauliflower crust, load it with vegetables like peppers, mushrooms, "
                "spinach and onions, go lighter on cheese (or use part-skim mozzarella), and choose grilled chicken "
                "instead of pepperoni. Pita or naan pizzas made at home are quick and easy to keep light.")
    if turn.has_any(("style", "styles", "types of pizza", "kinds of pizza", "type of pizza", "kind of pizza")):
        return ("Main pizza styles: Neapolitan (thin, soft and blistered from a very hot oven), New York (big, foldable "
                "slices), Chicago deep dish (a tall, buttery crust filled with cheese and chunky sauce), Detroit "
                "(square with crispy, cheesy edges), Sicilian (thick and airy) and Roman al taglio, sold by the slice.")
    return ("Pepperoni is the most popular topping in the US, followed by sausage, mushrooms, extra cheese, onions, "
            "bacon, green peppers and black olives. Classic combos: margherita (tomato, mozzarella and basil), "
            "Hawaiian (ham and pineapple), supreme, BBQ chicken and meat lovers.")


NOT_SOUP = HOWTO + NOT_FOOD_FOR + CUISINE_WORDS + ["soup kitchen", "alphabet soup", "too salty", "thicken", "thick",
                                                 "watery", "bland", "freeze", "chicken soup for the soul", "stock",
                                                 "broth"]

ENTRIES = [
    {"id": "food.meals.breakfast",
     "any": ["breakfast", "breakfasts", "brunch", "breakfast ideas", "breakfast foods", "breakfast food",
             "breakfast options", "brunch ideas", "breakfast recipes"],
     "also": [PICKS + ["eat", "have", "make", "cook", "food", "foods", "something", "morning", "start the day",
                       "start my day"]],
     "not": HOWTO + NOT_FOOD_FOR + NOT_MEDICAL + CUISINE_WORDS + BREAKFAST_KINDS + [
         "skip", "skipping", "skipped", "bed and breakfast", "breakfast nook", "breakfast bar", "breakfast table",
         "breakfast tea", "breakfast club", "most important meal"],
     "weight": -0.1,
     "answers": [lambda turn, ctx: first(turn, _BREAKFAST_VARIANTS, _BREAKFAST_DEFAULT)]},
    {"id": "food.meals.ideas",
     "any": ["quick meal", "quick meals", "easy meal", "easy meals", "fast meal", "fast meals", "simple meal",
             "simple meals", "quick dinner", "quick dinners", "easy dinner", "easy dinners", "simple dinner",
             "quick lunch", "quick lunches", "easy lunch", "easy lunches", "quick recipe", "quick recipes",
             "easy recipe", "easy recipes", "simple recipes", "quick and easy", "something quick", "something easy",
             "meal ideas", "meal idea", "dinner ideas", "dinner idea", "lunch ideas", "lunch idea", "supper ideas",
             "what should i eat", "what can i eat", "what to eat", "what should i make for dinner",
             "what should i make for lunch", "what should i cook", "what to cook", "what to make for dinner",
             "what can i cook", "make for dinner", "cook for dinner", "have for dinner", "make for lunch",
             "have for lunch", "dinner tonight", "dinner for tonight", "meal for tonight", "meals for tonight",
             "meal tonight", "cook tonight", "make tonight", "eat tonight", "lunch for work", "work lunch", "work lunches", "packed lunch",
             "packed lunches", "dinner party", "dinner party menu", "dinner party food", "dinner guests", "date night dinner",
             "romantic dinner", "cheap meals", "cheap meal", "budget meals", "budget meal", "healthy meals",
             "healthy meal", "healthy dinner", "healthy dinners", "healthy lunch", "healthy lunches", "hungry",
             "starving"],
     "not": HOWTO + NOT_FOOD_FOR + NOT_HEALTH + CUISINE_WORDS + [
         "breakfast", "brunch", "snack", "snacks", "dessert", "desserts", "vegetarian", "vegan", "plant based",
         "meatless", "always hungry", "still hungry", "hungry all the time", "hungry after", "hungry at night",
         "hunger", "appetite", "hungry games", "hunger games", "restaurant", "restaurants", "near me", "order",
         "delivery", "takeout", "meal prep", "meal plan", "meal planning", "plan meals", "plan my meals", "chicken",
         "beef", "pork", "salmon", "fish", "shrimp", "tofu", "pasta", "rice", "eggs", "potatoes", "leftover",
         "leftovers", "soup", "salad", "sandwich", "pizza", "baby", "toddler", "family", "families", "picky",
         "where to start", "where do i start", "not sure where", "tips", "advice", "how do i"] + NOT_PARTY_PLANNING
        + SPECIAL_DINNER + list(KIDS),
     "weight": -0.1,
     "answers": [_meal]},
    {"id": "food.meals.one_idea",
     "any": ONE_IDEA_ASKS,
     "also": [_IDEA_MEALS + ["sweet"]],
     "not": NOT_FOOD_FOR + NOT_HEALTH + CUISINE_WORDS + SPECIAL_DINNER + ["ideas", "options", "list", "some",
                                                                         "a few", "several", "week", "weekly"],
     "weight": 0.16,
     "answers": [lambda turn, ctx: first(turn, ONE_IDEA, ONE_IDEA[0][1])]},
    {"id": "food.meals.special_dinner",
     "any": SPECIAL_DINNER,
     "also": [["dinner", "dinners", "meal", "meals", "cook", "make", "menu", "dish", "dishes", "food", "serve",
               "main course", "recipe", "recipes"]],
     "not": HOWTO + NOT_FOOD_FOR + NOT_HEALTH + CUISINE_WORDS + NOT_PARTY_PLANNING + [
         "restaurant", "restaurants", "near me", "reservation", "dessert", "desserts", "drinks", "wine",
         "make with", "cook with", "do with", "use up", "using up", "leftover", "leftovers", "tips", "tip",
         "advice", "presentation", "present", "plating", "plate", "plates", "garnish", "budget", "how much food",
         "how many", "vegetarian", "vegan", "meatless", "plant based"] + NOT_OCCASION_MENU,
     "weight": 0.16,
     "answers": [_meal]},
    {"id": "food.meals.breakfast_kind",
     "any": BREAKFAST_KINDS,
     "also": [["breakfast", "breakfasts", "brunch"]],
     "not": HOWTO + NOT_FOOD_FOR + NOT_MEDICAL + CUISINE_WORDS + ["skip", "skipping", "skipped", "bed and breakfast",
                                                                  "breakfast tea", "most important meal",
                                                                  "sweet potato", "sweet potatoes"],
     "weight": 0.16,
     "answers": [lambda turn, ctx: first(turn, _BREAKFAST_VARIANTS, _BREAKFAST_DEFAULT)]},
    # An ask to make something from the ingredient outranks that ingredient's recipe or technique entry.
    {"id": "food.meals.with_ingredient",
     "any": ["what can i make with", "what can i cook with", "what to make with", "what to cook with",
             "what should i make with", "what should i cook with", "what can i do with", "what to do with",
             "what should i do with", "what else can i make with", "ways to use", "use up", "using up"],
     "also": [INGREDIENT_WORDS],
     "not": WITH_INGREDIENT_NOT,
     "answers": [_ingredient]},
    # General dish and meal words stay below the examples lists, which answer plain list asks.
    {"id": "food.meals.with_ingredient_dishes",
     "any": ["recipes with", "recipe ideas", "dishes with", "meals with", "dinner with", "ways to cook", "leftover",
             "leftovers", "dinner ideas", "meal ideas", "lunch ideas", "dishes", "meals", "recipes", "dish"],
     "also": [INGREDIENT_WORDS],
     "not": WITH_INGREDIENT_NOT,
     "weight": -0.1,
     "answers": [_ingredient]},
    {"id": "food.meals.vegetarian",
     "any": ["vegetarian", "vegan", "veggie meal", "veggie meals", "veggie dinner", "veggie dish", "veggie dishes",
             "meatless", "meat free", "plant based meal", "plant based meals", "plant based dinner",
             "plant based recipes", "vegetarian protein", "vegetarian main", "vegetarian mains"],
     "also": [PICKS + ["meal", "meals", "dish", "dishes", "dinner", "dinners", "lunch", "lunches", "main", "mains",
                       "main course", "main courses", "entree", "entrees", "recipe", "recipes", "food", "foods",
                       "protein", "proteins", "cook", "make"]],
     "not": HOWTO + NOT_FOOD_FOR + CUISINE_WORDS + [
         "diet", "become", "becoming", "going vegan", "go vegan", "going vegetarian", "go vegetarian", "turn vegan",
         "restaurant", "restaurants", "near me", "leather", "shoes", "cosmetics", "makeup", "dessert", "desserts",
         "difference", "vs", "versus", "snack", "snacks", "breakfast", "cheese", "baking", "bake"],
     "weight": -0.1,
     "answers": [_veg]},
    {"id": "food.meals.comfort",
     "any": ["comfort food", "comfort foods", "comfort meal", "comfort meals", "comforting meal", "comforting food",
             "comforting dinner", "cozy dinner", "cozy meal", "cozy meals"],
     "also": [PICKS + ["eat", "make", "cook", "craving", "rainy", "cold", "winter", "bad day"]],
     "not": ["what is comfort food", "emotional eating", "stress eating"] + NOT_FOOD_FOR,
     "weight": -0.1,
     "answers": ["Mac and cheese, chicken noodle soup, mashed potatoes with gravy, grilled cheese with tomato soup, "
                 "lasagna, chili, pot pie and meatloaf top most comfort food lists; for something sweet, warm brownies, "
                 "apple crumble or a mug of hot chocolate."]},
    {"id": "food.meals.soups",
     "any": ["soup", "soups", "types of soup", "kinds of soup", "soup ideas", "soup recipes"],
     "also": [PICKS + ["make", "cook"]],
     "not": NOT_SOUP + SOUP_SICK + SOUP_WINTER,
     "weight": -0.1,
     "answers": [_soup]},
    {"id": "food.meals.soup_kind",
     "any": SOUP_SICK + SOUP_WINTER,
     "also": [["soup", "soups"]],
     "not": NOT_SOUP,
     "weight": 0.16,
     "answers": [_soup]},
    {"id": "food.meals.salads",
     "any": ["salad", "salads", "salad dressing", "salad dressings", "types of salad", "salad ideas"],
     "also": [PICKS + ["make", "lunch", "dinner", "side"]],
     "not": HOWTO + NOT_FOOD_FOR + CUISINE_WORDS + ["dressing", "dressings", "vinaigrette", "fruit salad", "word salad", "potato salad", "pasta salad",
                                                    "egg salad", "tuna salad", "chicken salad", "wilted", "soggy",
                                                    "wash", "washing", "spinner"],
     "weight": -0.1,
     "answers": [_salad]},
    {"id": "food.meals.salad_dressing",
     "any": ["dressing", "dressings", "salad dressing", "salad dressings", "vinaigrette"],
     "also": [["salad", "salads", "greens", "lettuce", "vinaigrette"]],
     "not": HOWTO + NOT_FOOD_FOR + ["window dressing", "wound", "dressing room", "cross dressing"],
     "weight": 0.16,
     "answers": [_salad]},
    {"id": "food.meals.sandwiches",
     "any": ["sandwich", "sandwiches", "types of sandwiches", "sandwich ideas", "sandwich fillings", "wraps",
             "panini"],
     "also": [PICKS + ["lunch", "make", "fillings", "filling", "picnic"]],
     "not": HOWTO + NOT_FOOD_FOR + CUISINE_WORDS + ["sandwich generation", "ice cream sandwich", "subway",
                                                    "subscription", "subtitle", "subtitles", "sub teacher",
                                                    "substitute teacher", "sub for", "gift wrap", "wrapping",
                                                    "soggy", "near me"],
     "weight": -0.1,
     "answers": ["Classic sandwiches: the BLT, club sandwich, grilled cheese, Reuben (corned beef, sauerkraut and Swiss "
                 "on rye), Philly cheesesteak, Cuban, Vietnamese banh mi and the humble PB&J. For a fresh twist, try a "
                 "caprese on ciabatta or a chicken pesto panini."]},
    {"id": "food.meals.pasta",
     "any": ["pasta", "pasta dish", "pasta dishes", "pasta recipes", "pasta shapes", "types of pasta",
             "kinds of pasta", "pasta sauces", "pasta sauce", "pasta ideas"],
     "also": [PICKS + ["dish", "dishes", "recipe", "recipes", "sauce", "sauces", "shape", "shapes", "make",
                       "dinner"]],
     "not": HOWTO + NOT_FOOD_FOR + ["boil", "boiling", "al dente", "stick", "sticks", "sticking", "water", "salt",
                                    "overcooked", "mushy", "homemade pasta", "fresh pasta", "pasta maker",
                                    "pasta machine", "gluten", "pasta salad", "healthy", "healthier", "calories",
                                    "carbs", "leftover"],
     "weight": -0.1,
     "answers": [_pasta]},
    {"id": "food.meals.pizza",
     "any": ["pizza", "pizzas", "pizza toppings", "pizza topping", "types of pizza", "pizza styles",
             "kinds of pizza"],
     "also": [PICKS + ["topping", "toppings", "style", "styles", "alternative", "alternatives", "healthier",
                       "healthy", "swap", "swaps", "order", "get"]],
     "not": HOWTO + NOT_FOOD_FOR + ["dough", "oven", "bake", "baking", "stone", "crust recipe", "near me",
                                    "deliver", "delivery", "place", "places", "restaurant", "restaurants", "pizzeria",
                                    "frozen pizza", "reheat", "leftover", "slice of", "cutter"],
     "weight": -0.1,
     "answers": [_pizza]},
    {"id": "food.meals.party_food",
     "any": ["appetizer", "appetizers", "finger food", "finger foods", "party food", "party foods", "party snacks",
             "snacks for a party", "food for a party", "food for the party", "food for my party", "hors d oeuvres",
             "canapes", "nibbles", "party appetizers", "game day food", "game day snacks",
             "super bowl food", "super bowl snacks", "potluck", "pot luck", "bring to a potluck",
             "bring to a party", "food for a crowd", "feed a crowd"],
     "also": [PICKS + ["make", "serve", "bring", "food", "dish", "dishes", "snack", "snacks", "party", "crowd",
                       "guests", "menu"]],
     "not": HOWTO + NOT_FOOD_FOR + ["conversation starter", "conversation starters", "starter kit", "starter pack",
                                    "sourdough starter", "fire starter", "dessert", "desserts"],
     "weight": -0.1,
     "answers": [lambda turn, ctx: (
         "Good potluck dishes travel well and feed a crowd: a baked pasta or mac and cheese, chili in a slow cooker, a "
         "big grain or pasta salad, enchiladas, a fruit platter, or brownies and cookies. Bring a serving spoon, and "
         "label it if it contains nuts."
         if turn.has_any(("potluck", "pot luck")) else
         "Crowd-pleasing party bites: sliders, chicken wings, a cheese and charcuterie board, caprese skewers, deviled "
         "eggs, spinach-artichoke dip with chips, pigs in a blanket, bruschetta and a big bowl of guacamole with salsa. "
         "Choose a few you can make ahead so you can enjoy the party too.")]},
    {"id": "food.meals.picnic",
     "any": ["picnic", "picnics"],
     "also": [["food", "foods", "eat", "bring", "pack", "snack", "snacks", "ideas", "idea", "menu", "what should",
               "what to", "make", "sandwiches", "dishes"]],
     "not": ["picnic table", "picnic blanket", "picnic tables", "spot", "spots", "park near", "where", "weather",
             "rain", "ants"] + NOT_FOOD_FOR,
     "weight": -0.1,
     "answers": ["Good picnic food travels well and tastes good cold: sandwiches or wraps, pasta or potato salad, a "
                 "cheese, cracker and grape board, watermelon and berries, veggie sticks with hummus, cookies or "
                 "brownies, and lemonade or iced tea. Keep anything with mayo, meat or dairy in a cooler with ice "
                 "packs."]},
]
