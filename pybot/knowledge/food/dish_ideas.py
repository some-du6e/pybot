"""What goes on, in or with one dish: flavors, toppings, fillings, add-ins, sauces and kinds.

These asks want options for a dish the user already has in mind, where the cooking files answer
how to make it. Each row needs the dish and one of its facet words, and answers only the kinds of
ask that want options (understanding/ask_kinds.py): `qtypes` keeps a row off how-to, how-long, why,
when and yes/no asks, which stay with the cooking entries. Rows whose usual phrasing is a how-to
ask ("make it fancier") also take howto, and their facet words are upgrade words only.

Weight 0.12 puts a row above the recipe or technique entry for the same dish (0.57 to 0.59), and
above the examples module's general lists (0.52 to 0.67, and they win ties), whose rows for burger
and pancake toppings and for dips are left alone here.
"""

from ._shared import NOT_FOOD_FOR

# Asks that want options: the parser's labels for them, plus the derived "ideas" kind.
OPTION_ASKS = ["advice", "list", "fact", "opinion", "request", "statement", "ideas"]
UPGRADE_ASKS = OPTION_ASKS + ["howto"]

# Problems, storage, swaps and buying are other asks about the same dish.
NOT_OPTIONS = (["instead of", "substitute", "substitutes", "store", "storing", "freeze", "freezing", "reheat",
               "reheating", "go bad", "calories", "allergy", "allergic", "restaurant", "restaurants", "near me",
               "store bought", "too salty", "too sweet", "too dry", "too thick", "too thin", "too runny", "burnt",
               "burned", "soggy", "fix", "wrong", "mistake", "mistakes", "recipe", "leftover", "leftovers"]
               + NOT_FOOD_FOR)

# A bare "ideas" or "suggestions" is no facet: after a dish it often asks for tips. "<dish> ideas" is one.
FLAVORS = ["flavor", "flavors", "flavour", "flavours", "kinds", "types", "varieties", "variations", "flavor ideas"]
ADD_INS = ["add ins", "add in", "mix ins", "mix in", "what to add", "what can i add", "what should i add",
           "what else can i add", "what could i add", "things to add"]
TOPPINGS = ["topping", "toppings", "top it with", "top them with", "top with", "to top", "put on", "put on top",
            "goes on", "go on", "goes on top", "go on top"]
FILLINGS = ["filling", "fillings", "put in", "goes in", "go in", "goes inside", "go inside", "filling ideas"]
UPGRADES = ["fancier", "fancy", "gourmet", "upgrade", "upgraded", "jazz up", "jazz it up", "elevate", "tastier",
            "more flavorful", "more flavor", "more interesting", "dress up", "spice up", "next level"]

# (id, dish phrases, facet phrases, answer, extra not words, kinds of ask)
_ROWS = [
    ("muffin_flavors", ["muffin", "muffins"], FLAVORS + ADD_INS,
     "Favorite muffin flavors are blueberry, banana nut, chocolate chip, lemon poppy seed, apple cinnamon, pumpkin "
     "spice, cranberry orange and double chocolate. Toss berries or chips in a spoonful of flour before folding them "
     "in so they don't sink, and a crumb or coarse sugar topping gives them a bakery look.",
     ["english muffin", "english muffins", "muffin top", "muffin tin", "muffin pan"], OPTION_ASKS),

    ("pasta_sauces", ["pasta", "spaghetti", "penne", "linguine", "fettuccine", "rigatoni", "gnocchi", "ravioli",
                      "tortellini"], ["sauce", "sauces"],
     "Easy pasta sauces to rotate: marinara (tomatoes, garlic and basil), creamy Alfredo, basil pesto, carbonara "
     "(eggs, Pecorino and pancetta), aglio e olio (garlic, olive oil and chili flakes), a slow meaty bolognese, or "
     "lemon, butter and Parmesan. Save a cup of the starchy pasta water: a splash helps any sauce cling.",
     ["jar", "jarred", "brand", "brands", "buy", "acidic", "bitter", "thin", "thick", "thicken", "watery", "bland",
      "spicy", "kids", "healthy", "healthier"], OPTION_ASKS),

    ("breakfast_toppings", ["waffle", "waffles", "french toast"], TOPPINGS + ["serve with", "eat with", "flavor",
                                                                          "flavors"],
     "Beyond butter and maple syrup, try fresh berries with whipped cream, sliced bananas with peanut butter or "
     "Nutella, warm cinnamon apples, lemon curd, Greek yogurt with granola, or a savory plate with bacon, a fried "
     "egg or fried chicken. Warm the syrup and the fruit for a brunch-cafe feel.",
     ["waffle maker", "waffle iron", "knit", "weave", "fabric", "towel", "texture", "shirt", "sweater", "fries"],
     OPTION_ASKS),

    ("taco_fillings", ["taco", "tacos"], FILLINGS + ["meat", "meats", "protein", "proteins", "kinds", "types",
                                                    "flavors"],
     "Taco fillings to try: seasoned ground beef, shredded chicken tinga, carnitas (slow-cooked pork), carne asada "
     "(grilled steak), al pastor, grilled fish or shrimp with cabbage slaw, or black beans with roasted sweet potato "
     "for a vegetarian version. Warm the tortillas in a dry pan so they bend without cracking.",
     ["topping", "toppings", "seasoning", "taco bell", "tuesday", "shell", "shells"], OPTION_ASKS),

    ("quesadilla_fillings", ["quesadilla", "quesadillas"], FILLINGS + ADD_INS + ["kinds", "types"],
     "Good quesadilla fillings: shredded chicken with peppers and onions, black beans and corn, steak fajita strips, "
     "chorizo and potato, spinach and mushrooms, or leftover pulled pork with barbecue sauce, always with a good "
     "melting cheese like Monterey Jack or Oaxaca. Keep the filling thin so the cheese melts before the tortilla "
     "burns.", [], OPTION_ASKS),

    ("omelet_fillings", ["omelet", "omelets", "omelette", "omelettes"], FILLINGS + ADD_INS + ["kinds", "types",
                                                                                             "flavors"],
     "Classic omelet fillings are ham and cheddar, spinach and feta, mushrooms and Swiss, peppers, onions and ham "
     "for a Denver omelet, smoked salmon with chives, or tomato, basil and mozzarella. Cook watery vegetables like "
     "mushrooms and spinach first so the omelet doesn't turn soggy, and use about 1/3 cup of filling for 3 eggs.",
     ["flip", "fold", "pan"], OPTION_ASKS),

    ("stew_kinds", ["stew", "stews"], ["kinds", "types", "varieties", "what stew", "which stew",
                                       "different stews", "a good stew"],
     "Stews worth trying: classic beef stew with carrots and potatoes, French beef bourguignon in red wine, Irish "
     "lamb stew, Hungarian goulash with paprika, chicken and dumplings, Moroccan chickpea tagine, Brazilian "
     "feijoada, and a vegetarian lentil and sweet potato stew. Beef chuck turns tender after about 2 hours of gentle "
     "simmering.", ["let it stew", "stew over", "stewing", "tender", "thicken", "leftover", "leftovers"],
     OPTION_ASKS),

    ("curry_kinds", ["curry", "curries"], ["kinds", "types", "varieties", "what curry", "which curry",
                                           "different curries", "mildest", "mild", "popular"],
     "Popular curries include Indian butter chicken, chicken tikka masala, mild and creamy korma, fiery vindaloo and "
     "chickpea chana masala, Thai green, red and massaman curries made with coconut milk, and Japanese curry with "
     "its thick, sweet sauce. For a first one, a Thai green curry with store-bought paste takes about 20 minutes.",
     ["favor", "favour", "steph", "stephen", "seth", "powder", "paste", "leaves"], OPTION_ASKS),

    ("frosting_flavors", ["frosting", "frostings", "icing", "buttercream"], FLAVORS + ["goes with", "go with",
                                                                                    "pairs with", "pair with",
                                                                                    "goes well with"],
     "Classic frosting flavors are vanilla and chocolate buttercream, cream cheese (best on carrot cake and red "
     "velvet), salted caramel, peanut butter, lemon, strawberry, espresso and a glossy chocolate ganache. Chocolate "
     "cake pairs with nearly all of them; vanilla cake shines with strawberry, lemon or chocolate.",
     ["knee", "ankle", "injury", "injuries", "swelling", "sprain", "hockey", "pipe", "piping", "runny", "stiff",
      "melting", "without powdered sugar"], OPTION_ASKS),

    ("brownie_add_ins", ["brownie", "brownies"], ADD_INS + TOPPINGS + FLAVORS + ["put in"],
     "Fold in chopped walnuts or pecans, chocolate or peanut butter chips, a swirl of peanut butter, cream cheese or "
     "salted caramel, crushed Oreos or mini marshmallows, or a teaspoon of instant espresso to deepen the chocolate. "
     "A sprinkle of flaky sea salt on top before baking is the easiest upgrade.",
     ["points", "brownie points", "girl scout", "girl scouts", "scouts", "fudgy", "cakey", "chewy"], OPTION_ASKS),

    ("cheesecake_toppings", ["cheesecake", "cheesecakes"], TOPPINGS + FLAVORS + ["serve with"],
     "Classic cheesecake toppings are a strawberry or cherry sauce, blueberry compote, salted caramel, chocolate "
     "ganache, lemon curd, or fresh berries with whipped cream. For flavors baked into it, try pumpkin, lemon, "
     "Oreo, raspberry swirl or plain New York style. Add toppings after it has chilled so they stay fresh.",
     ["crack", "cracked", "cracking", "water bath", "sink", "sank", "factory", "jiggle"], OPTION_ASKS),

    ("mashed_potato_add_ins", ["mashed potatoes", "mashed potato"], ADD_INS + UPGRADES + ["flavor", "flavors",
                                                                                        "flavour"],
     "Mix in roasted garlic, sour cream or cream cheese, sharp cheddar or Parmesan, chives or green onions, crispy "
     "bacon, a spoon of horseradish or Dijon mustard, or browned butter. Warm the milk and butter before adding them "
     "so the potatoes stay hot and fluffy.",
     ["gluey", "gummy", "lumpy", "watery", "runny", "boil", "boiling", "make ahead", "instant"], UPGRADE_ASKS),

    ("baked_potato_toppings", ["baked potato", "baked potatoes", "jacket potato", "jacket potatoes",
                               "loaded potato", "loaded potatoes"], TOPPINGS + ["filling", "fillings"],
     "Load it with butter, sour cream, shredded cheddar, crispy bacon and chives, or try chili and cheese, broccoli "
     "with cheese sauce, pulled pork with barbecue sauce, tuna mayo with sweetcorn, or Greek yogurt and salsa for a "
     "lighter one. A baked-potato bar lets everyone build their own.",
     ["foil", "microwave", "air fryer", "oven", "crispy skin"], OPTION_ASKS),

    ("steak_sauces", ["steak", "steaks"], ["sauce", "sauces", "topping", "toppings", "compound butter",
                                           "goes on top", "go on top", "put on"],
     "Classic steak sauces are peppercorn sauce, chimichurri (parsley, garlic, vinegar and olive oil), bearnaise, a "
     "red wine or mushroom pan sauce, blue cheese sauce, and garlic herb butter melting on top. A pan sauce is "
     "quickest: pour wine or stock into the hot pan after the steak, add shallots and swirl in a knob of butter.",
     ["brand", "brands", "buy", "a1", "temperature", "doneness", "marinade"], OPTION_ASKS),

    ("fish_sauces", ["salmon", "cod", "tilapia", "halibut", "trout", "white fish", "fish fillet", "fish fillets"],
     ["sauce", "sauces", "glaze", "glazes", "topping", "toppings"],
     "For salmon or white fish, try lemon butter or lemon dill sauce, a honey garlic or teriyaki glaze, tartar "
     "sauce, a creamy dill and yogurt sauce, salsa verde, or a maple Dijon glaze. Brush sweet glazes on in the last "
     "few minutes so the sugar doesn't burn.", ["fish sauce", "smoked salmon", "canned"], OPTION_ASKS),

    ("chicken_sauces", ["chicken", "chicken breast", "chicken breasts", "chicken thighs", "grilled chicken",
                        "baked chicken"], ["sauce", "sauces", "glaze", "glazes"],
     "Chicken goes with a creamy mushroom or garlic Parmesan sauce, honey mustard, lemon butter, barbecue or "
     "teriyaki sauce, Thai peanut sauce, pesto, or tzatziki for grilled chicken. For a quick pan sauce after "
     "searing, add stock, garlic and a squeeze of lemon to the pan, then swirl in butter.",
     ["wings", "nuggets", "tenders", "soup", "pasta", "rice", "stir fry", "curry", "fried chicken", "dog", "dogs",
      "cat", "cats"], OPTION_ASKS),

    ("fish_to_cook", ["kind of fish", "kinds of fish", "type of fish", "types of fish", "which fish", "what fish",
                      "best fish", "easiest fish", "good fish"],
     ["cook", "cooking", "bake", "baking", "grill", "grilling", "fry", "frying", "pan fry", "for dinner",
      "beginner", "beginners", "easiest", "easy", "make"],
     "Salmon is the easiest fish to start with: its fat keeps it moist, and it bakes in 12 to 15 minutes at 400 F "
     "(200 C). Cod, tilapia and halibut are mild white fish that pan-fry or bake quickly, and tuna or swordfish "
     "steaks are great on the grill. Buy fillets of even thickness so they cook through evenly.",
     ["tank", "aquarium", "pet", "pets", "goldfish", "betta", "fishing", "catch", "bait", "pond", "keep", "mercury",
      "healthy", "healthiest", "omega", "eat", "eating", "sushi", "raw"], OPTION_ASKS),

    ("hummus_pairings", ["hummus"], ["goes with", "go with", "goes well with", "go well with", "eat with",
                                     "serve with", "dip in", "dip into", "dippers", "pair with", "pairs with",
                                     "have with", "eat hummus with"],
     "Hummus goes with warm pita or pita chips, carrot, cucumber and bell pepper sticks, cherry tomatoes, crackers, "
     "pretzels and falafel. It's also great spread in wraps and sandwiches, or under roasted vegetables or grilled "
     "chicken as a quick dinner.", [], OPTION_ASKS),

    ("grilled_cheese_upgrades", ["grilled cheese", "grilled cheeses"], UPGRADES + ADD_INS + FILLINGS
     + ["variations", "kinds", "types", "cheese to use", "best cheese"],
     "Mix cheeses, like cheddar with Gruyere or mozzarella, and add a filling: sliced tomato and basil, caramelized "
     "onions, bacon and apple, ham and Dijon, pesto, or kimchi. Spread mayonnaise instead of butter on the outside "
     "for an even golden crust, and cook it over medium-low heat so the cheese melts before the bread browns.",
     ["tomato soup"], UPGRADE_ASKS),

    ("rice_upgrades", ["rice", "white rice", "plain rice", "brown rice"], ADD_INS + UPGRADES + ["flavor",
                                                                                               "season",
                                                                                               "seasoning"],
     "Cook it in broth instead of water with a bay leaf or a smashed garlic clove, or toast the grains in butter "
     "first. Once it's done, stir in butter and herbs, lime juice with cilantro, soy sauce with sesame oil and "
     "green onions, or Parmesan and black pepper.",
     ["fried rice", "rice cooker", "rice cake", "rice cakes", "rice krispies", "rice pudding", "risotto", "sushi",
      "paddy", "farm", "grow"], UPGRADE_ASKS),
]



def _named_ideas(dish):
    """ "muffin ideas", "taco ideas": an ideas ask that names the dish."""
    return [d + " " + w for d in dish if not d.startswith(("kind", "type", "which", "what", "best", "easiest", "good"))
            for w in ("ideas", "idea")]


ENTRIES = [
    {"id": "food.dish_ideas." + rid,
     "any": dish,
     "also": [facets + _named_ideas(dish)],
     "not": NOT_OPTIONS + extra,
     "qtypes": kinds,
     "weight": 0.12,
     "answers": [answer]}
    for rid, dish, facets, answer, extra, kinds in _ROWS
]
