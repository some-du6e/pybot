"""Cooking for someone with a diet or an allergy (task #152): nut, egg, dairy and shellfish allergies,
celiac disease, keto, diabetes, kosher, halal, pescatarian guests, and mixed dietary needs at one table.

Each answer names a few dishes that are naturally safe, then the one thing to watch (hidden ingredients,
cross-contact, the rule that matters). The diet word alone is not enough: the message must also be about
cooking, serving or hosting (COOKING), so asks about symptoms, tests or the diet itself stay with the
health and glossary entries. Swap asks ("what can I use instead of eggs") belong to swaps.py and the
baking substitutes, and dessert asks to the dessert entries, so those words are in the `not` lists.
Plain gluten-free and vegan asks keep the list rows (meals.gluten_free, food.vegan); celiac disease gets
its own entry because crumbs and shared toasters matter there.
"""

from ._shared import NOT_FOOD_FOR, is_yesno

COOKING = ["cook", "cooks", "cooking", "make", "making", "bake", "baking", "dinner", "dinners", "lunch",
           "lunches", "breakfast", "brunch", "meal", "meals", "dish", "dishes", "recipe", "recipes", "menu",
           "serve", "serving", "food", "foods", "snack", "snacks", "potluck", "barbecue", "bbq", "cookout",
           "host", "hosting", "guest", "guests", "coming over", "come over", "feed", "feeding"]

NOT_MEDICAL = ["symptom*", "test", "tests", "tested", "testing", "cure", "cured", "treatment*", "medication*",
               "medicine*", "insulin", "epipen*", "epi pen*", "anaphyla*", "outgrow*", "doctor*", "allergist*",
               "rash", "hives", "diagnos*", "caused by", "what causes", "school", "daycare", "restaurant*",
               "eat out", "eating out", "near me", "takeout", "take out", "order", "flight", "travel*"]

# Swap and dessert asks have their own entries (swaps.py, baking substitutes, food desserts).
NOT_SWAP = ["instead of", "substitut*", "replace*", "replacement*", "swap*", "alternative*", "in place of",
            "ran out", "run out", "out of", "dessert*", "cake*", "cookie*", "cupcake*", "brownie*"]

NOT_ALL = NOT_FOOD_FOR + NOT_MEDICAL

BAKED = ["bake", "baking", "baked", "flour", "flours", "cookie", "cookies", "cake", "cakes", "cupcake", "cupcakes",
         "muffin", "muffins", "brownie", "brownies", "bread", "breads", "loaf", "pizza dough", "pizza crust",
         "pie crust", "pastry", "pancake", "pancakes", "waffle", "waffles", "biscuit", "biscuits", "scone",
         "scones", "dough", "banana bread", "cinnamon rolls"]


def _gluten_free_baking(turn, ctx):
    lead = "Yes, regular flour has gluten" if is_yesno(turn) else "Regular flour has gluten"
    return (lead + ", so use a gluten-free all-purpose blend like Bob's Red Mill 1-to-1 or King Arthur Measure "
            "for Measure, which swaps cup for cup in cookies, cakes, muffins and brownies. If your blend has no "
            "xanthan gum, add about 1/2 teaspoon per cup to bind it, and let the dough rest 30 minutes so it "
            "isn't gritty.")


ENTRIES = [
    # Any baked good made without gluten: the flour is what changes, whatever is being baked.
    {"id": "cooking.diet.gluten_free_baking",
     "any": ["gluten free", "without gluten", "no gluten", "celiac", "coeliac", "gluten intolerance",
             "gluten intolerant", "gluten allergy", "allergic to gluten", "can not eat gluten", "can not have gluten"],
     "also": [BAKED],
     "not": NOT_FOOD_FOR + ["bakery", "bakeries", "near me", "restaurant*", "buy", "store bought", "brand*",
                            "symptom*", "what is gluten", "bread crumbs", "breadcrumbs", "healthy", "healthier",
                            "healthiest", "bad for", "good for", "calorie*"],
     "weight": 0.15,
     "answers": [_gluten_free_baking],
     "ask": ""},
    {"id": "cooking.diet.nut_allergy",
     "any": ["nut allergy", "nut allergies", "peanut allergy", "peanut allergies", "tree nut allergy",
             "allergic to nuts", "allergic to peanuts", "allergic to tree nuts", "nut free", "peanut free",
             "can not eat nuts", "can not have nuts", "can not eat peanuts"],
     "also": [COOKING],
     "not": NOT_ALL + ["dessert*", "cake*", "cookie*", "butter"],
     "weight": 0.15,
     "answers": ["Plenty of meals are naturally nut-free: roast chicken with potatoes and vegetables, pasta "
                 "with tomato sauce, tacos or chili. Check the labels on anything packaged, like pesto, "
                 "granola, cereal bars, sauces, baked goods and some cooking oils, and skip bakery desserts, "
                 "which often share equipment with nuts."],
     "ask": "Is it peanuts, tree nuts, or both?"},
    {"id": "cooking.diet.egg_allergy",
     "any": ["egg allergy", "egg allergies", "allergic to eggs", "allergic to egg", "egg free",
             "can not eat eggs", "can not have eggs"],
     "also": [COOKING],
     "not": NOT_ALL + NOT_SWAP,
     "weight": 0.15,
     "answers": ["Most dinners are easy without eggs: stir-fries, curries, tacos, roast meat or fish, and "
                 "dried pasta, which is usually egg-free. Watch for hidden egg in fresh pasta, mayonnaise "
                 "and aioli, breaded or battered food, meatballs and most baked goods; a fruit crumble or "
                 "sorbet makes an easy dessert."],
     "ask": "Are you planning a main dish or something baked?"},
    {"id": "cooking.diet.dairy_free",
     "any": ["lactose intolerant", "lactose intolerance", "dairy allergy", "dairy allergies", "milk allergy",
             "allergic to dairy", "allergic to milk", "dairy free", "no dairy", "can not have dairy",
             "can not eat dairy", "can not do dairy", "avoids dairy", "does not eat dairy"],
     "also": [COOKING],
     "not": NOT_ALL + NOT_SWAP + ["milk*", "coffee", "latte*", "creamer", "cheese*", "yogurt*", "ice cream"],
     "weight": 0.15,
     "answers": ["Plenty of dishes never needed dairy: a stir-fry, a coconut-milk curry, tacos with guacamole "
                 "instead of cheese, or roast chicken with olive-oil potatoes and vegetables. Cook with olive "
                 "oil instead of butter and check labels for milk in bread, sauces and sausages. With lactose "
                 "intolerance, aged cheeses like Parmesan are often fine, but ask first."],
     "ask": ""},
    {"id": "cooking.diet.celiac",
     "any": ["celiac", "coeliac", "celiac disease", "coeliac disease", "celiacs", "coeliacs"],
     "also": [COOKING],
     "not": NOT_ALL + NOT_SWAP + BAKED,  # baking for celiac disease is the gluten-free baking entry
     "weight": 0.15,
     "answers": ["Build the meal around foods that are naturally gluten-free, like roast chicken or salmon "
                 "with potatoes and vegetables, a rice stir-fry made with tamari instead of soy sauce, or "
                 "tacos on corn tortillas. With celiac disease even crumbs matter, so check labels on stock, "
                 "sauces and spice mixes, and use a clean cutting board, pans and toaster."],
     "ask": "Are you cooking a main dish or baking something?"},
    {"id": "cooking.diet.keto",
     "any": ["keto", "ketogenic", "keto diet", "on keto", "eats keto", "keto friendly"],
     "also": [COOKING],
     "not": NOT_ALL + NOT_SWAP + ["lose weight", "losing weight", "weight loss", "keto flu", "ketosis",
                                  "is keto", "start keto", "starting keto", "bread*", "flour*"],
     "weight": 0.15,
     "answers": ["Keto means very few carbs, so skip bread, pasta, rice, potatoes and sugar and build the "
                 "plate from protein, fat and low-carb vegetables: steak or salmon with garlic butter and "
                 "asparagus, chicken thighs in a creamy spinach sauce, or burgers in lettuce wraps. "
                 "Cauliflower rice and zucchini noodles stand in for the starches."],
     "ask": ""},
    {"id": "cooking.diet.diabetic",
     "any": ["diabetic", "diabetics", "diabetes", "type 2 diabetes", "type 1 diabetes", "blood sugar"],
     "also": [COOKING],
     "not": NOT_ALL + NOT_SWAP + ["gestational", "pregnan*", "sugar substitute*", "sweetener*", "candy",
                                  "fruit", "fruits", "what can diabetics eat", "can diabetics eat",
                                  "should diabetics eat"],
     "weight": 0.15,
     "answers": ["Make a balanced plate rather than special diet food: half non-starchy vegetables, a quarter "
                 "lean protein like grilled chicken, fish or beans, and a quarter whole grains such as brown "
                 "rice or whole-wheat pasta. Go easy on sugary sauces, white bread and juice, and serve water "
                 "or unsweetened drinks."],
     "ask": "What kinds of food do they usually enjoy?"},
    {"id": "cooking.diet.kosher",
     "any": ["keeps kosher", "keep kosher", "keeping kosher", "eats kosher", "eat kosher", "kosher guest*",
             "kosher friend*", "kosher meal*", "kosher dinner*", "kosher food*", "kosher diet", "kosher rules",
             "kosher kitchen", "kosher household", "kosher family", "kosher style", "is kosher", "are kosher"],
     "also": [COOKING],
     "not": NOT_ALL + ["kosher salt", "salt", "pickle*", "dill", "what does kosher mean", "what is kosher"],
     "weight": 0.15,
     "answers": ["Keeping kosher means no pork or shellfish, meat only from a kosher butcher, and never "
                 "serving meat and dairy in the same meal, so no butter or cheese with a meat main. Someone "
                 "who keeps strictly kosher may only eat from a kosher kitchen, so ask first; food from a "
                 "kosher caterer or bakery, on disposable plates, is a respectful option."],
     "ask": ""},
    {"id": "cooking.diet.halal",
     "any": ["halal", "eats halal", "eat halal", "halal guest*", "halal friend*", "halal food", "halal meal*"],
     "also": [COOKING],
     "not": NOT_ALL + ["halal cart*", "halal guys", "certif*", "buy", "buying", "butcher*", "store*", "shop*",
                       "what does halal mean", "what is halal"],
     "weight": 0.2,  # one-word trigger: above the dinner-party entry (0.73)
     "answers": ["Halal means no pork and no alcohol, including wine or beer in sauces, and meat from a halal "
                 "butcher. The easiest route is a fish or vegetarian main, like grilled salmon, a chickpea "
                 "curry or a vegetable lasagna. Check labels for gelatin, and for pork or alcohol in "
                 "sausages, stock and desserts."],
     "ask": "Do you know how strictly they observe it?"},
    {"id": "cooking.diet.shellfish_allergy",
     "any": ["shellfish allergy", "shellfish allergies", "allergic to shellfish", "allergic to shrimp",
             "seafood allergy", "seafood allergies", "allergic to seafood", "can not eat shellfish",
             "can not have shellfish"],
     "also": [COOKING],
     "not": NOT_ALL,
     "weight": 0.15,
     "answers": ["Skip shrimp, crab, lobster, clams, mussels and scallops, and watch for hidden shellfish in "
                 "oyster sauce, shrimp paste, some curry pastes, paella and seafood stock. Roast chicken, "
                 "steak, pasta or a vegetable curry are safe bets, and use clean pans and utensils, since "
                 "cross-contact can be enough for a reaction."],
     "ask": ""},
    {"id": "cooking.diet.pescatarian",
     "any": ["pescatarian", "pescetarian", "pescatarians", "pescetarians"],
     "also": [COOKING],
     "not": NOT_ALL + ["what is a pescatarian", "what does pescatarian mean", "becom*", "go pescatarian",
                       "going pescatarian"],
     "weight": 0.2,  # one-word trigger: above the dinner-party entry (0.73)
     "answers": ["Pescatarians eat fish and seafood but no meat or poultry, so a fish main is the easy choice: "
                 "baked salmon with lemon and herbs, shrimp tacos or a seafood pasta. Vegetarian dishes work "
                 "too; just check that the stock, gravy and sauces aren't made from chicken or beef."],
     "ask": ""},
    {"id": "cooking.diet.mixed_needs",
     "any": ["dietary restriction*", "dietary requirement*", "dietary need*", "dietary preference*",
             "food allergies", "food allergy", "food intolerance*", "special diet*", "different diets",
             "allergies and diets", "diets and allergies"],
     "also": [COOKING],
     "not": NOT_ALL + ["dog*", "cat*", "baby", "babies", "kids lunch*"],
     "weight": 0.1,
     "answers": ["Ask your guests about allergies and diets when you invite them, then build the meal around "
                 "one main everyone can eat, like a grain bowl, a taco bar or roast chicken with vegetables, "
                 "with sauces and toppings on the side. Label each dish and give allergen foods their own "
                 "bowls and serving spoons."],
     "ask": ""},
]
