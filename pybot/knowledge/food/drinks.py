"""Drinks: juices, herbal and true teas, smoothies, coffee drinks, mocktails, cocktails, wine pairing
and styles, beer styles, hot drinks, summer drinks and swaps for soda.

"What is a latte / matcha / kombucha?" is the glossary's (pybot/glossary/food_cooking.py), and
"latte vs cappuccino" belongs to comparisons, so these entries keep "difference" and "vs" in `not`.
"""

from ._shared import HEALTHY, NOT_FOOD_FOR, PICKS, first

NOT_COMPARE = ["difference", "differences", "vs", "versus", "compared", "same as", "same thing"]

# ---- juice --------------------------------------------------------------------------------------------------------

JUICE_HEALTH = list(HEALTHY) + ["healthiest", "vitamin", "vitamins", "nutrients", "sugar"]
_JUICE = ("Orange juice is the classic, followed by apple, grape, cranberry, pineapple and grapefruit. For something "
          "fresher, try a green juice (apple, cucumber, celery and spinach), carrot and ginger, or watermelon in "
          "summer; tropical blends of mango, passion fruit and guava are popular too.")
_JUICE_HEALTHY = ("The most nutritious picks are vegetable-based or low in sugar: tomato or mixed vegetable juice, beet, "
                  "green juices with cucumber and celery, or tart cherry and pomegranate. Fruit juice keeps much of the "
                  "sugar but little of the fiber, so stick to a small glass (about 150 ml) a day.")
NOT_JUICE = ["juicer", "juicers", "lemon juice", "lime juice", "juice cleanse", "juice fast", "battery", "phone",
             "juice wrld", "juice box", "pickle juice", "instead of", "substitute", "marinade", "cooking", "recipe for"]


# ---- tea ----------------------------------------------------------------------------------------------------------

_TEA_DEFAULT = (
    "The main types of tea all come from one plant, Camellia sinensis: black (fully oxidized, like Assam, Darjeeling "
    "and Earl Grey), green (like sencha and matcha), oolong (partly oxidized), white (the most delicate) and aged "
    "pu-erh. Herbal teas like chamomile, peppermint, rooibos and hibiscus are infusions with no tea leaves and no "
    "caffeine.")
_HERBAL = (
    "Popular herbal teas: chamomile (mild, floral and calming before bed), peppermint (refreshing and good after a big "
    "meal), rooibos (naturally sweet and nutty), hibiscus (tart, ruby red and lovely iced), ginger (warming and kind "
    "to the stomach) and lemon balm. All are caffeine-free, so a sampler box is an easy way to find a favorite.")

_TEA_VARIANTS = [
    (("sleep", "asleep", "fall asleep", "sleepy", "sleeping", "bed", "bedtime", "before bed", "insomnia", "relax", "relaxing", "calm", "calming", "stress",
      "anxiety", "wind down", "unwind", "evening", "night"),
     "For winding down, chamomile is the classic, with lavender, lemon balm, passionflower and valerian root (the "
     "strongest, with an earthy taste) close behind; many bedtime blends mix several. Drink it 30 to 60 minutes "
     "before bed, and skip black, green and mate teas in the evening because they contain caffeine."),
    (("stomach", "digestion", "digestive", "bloating", "bloated", "gas", "indigestion", "nausea", "after meals",
      "after a meal", "after dinner"),
     "Peppermint is the go-to for bloating and an upset stomach, ginger for nausea, and fennel or chamomile for gas and "
     "cramps after a heavy meal. Steep 5 to 10 minutes with a lid on to keep the oils in."),
    (("have a cold", "with a cold", "got a cold", "for a cold", "colds", "sore throat", "throat", "cough", "flu",
      "congestion", "sick", "stuffy nose"),
     "For a cold or sore throat, try ginger tea with lemon and honey, chamomile, peppermint (its menthol helps a "
     "stuffy nose), or licorice root. Drink it warm rather than scalding; the honey does a lot of the soothing."),
    (("caffeine", "energy", "morning", "wake up", "awake", "focus", "boost"),
     "For a morning boost, black teas like English breakfast and Assam have the most caffeine, about 40 to 70 mg a "
     "cup (roughly half a coffee), followed by oolong, then green tea and matcha, whose L-theanine gives a calmer "
     "focus. Yerba mate is the strongest of the tea-like drinks."),
    (("green tea", "green teas"),
     "Popular green teas: Japanese sencha (grassy and fresh), matcha (powdered, rich and frothy), genmaicha (with "
     "toasted rice), and Chinese dragon well (longjing, nutty and smooth) and jasmine green tea. Brew with water around "
     "80 C (175 F), not boiling, for 2 to 3 minutes so it doesn't turn bitter."),
    (("herbal", "herb", "caffeine free", "decaf", "tisane", "tisanes", "chamomile", "peppermint", "rooibos",
      "hibiscus", "fruit tea", "fruit teas"), _HERBAL),
]


_HERBAL_WORDS = ("herbal", "herb", "caffeine free", "decaf", "tisane", "tisanes", "chamomile", "peppermint",
                 "rooibos", "hibiscus", "fruit tea", "fruit teas")
TEA_NEEDS = sorted({p for phrases, _ in _TEA_VARIANTS[:-1] for p in phrases})
TEA_WORDS = ["tea", "teas", "herbal tea", "herbal teas", "herb tea", "tisane", "tisanes", "chamomile", "rooibos",
             "peppermint tea", "hibiscus tea", "green tea", "green teas"]
NOT_TEA = NOT_FOOD_FOR + NOT_COMPARE + ["tea party", "tea tree", "tea towel", "tea towels", "tea light", "tea lights",
                                        "bubble tea", "boba", "kombucha", "tea bag", "tea bags", "teapot", "kettle",
                                        "stain", "stains", "iced tea", "sweet tea", "high tea", "afternoon tea",
                                        "milk tea", "chai", "matcha latte", "how long", "how much", "how many cups",
                                        "too much", "pregnant", "boston tea"]


def _tea(turn, ctx):
    return _HERBAL if turn.has_any(_HERBAL_WORDS) else _TEA_DEFAULT


# ---- smoothies ----------------------------------------------------------------------------------------------------

SMOOTHIE_NEEDS = ["protein", "post workout", "after a workout", "after workout", "gym", "muscle", "green", "spinach",
                  "kale", "vegetable", "vegetables", "veggies", "greens"]


def _smoothie(turn, ctx):
    if turn.has_any(("protein", "post workout", "after a workout", "after workout", "gym", "muscle")):
        return ("For a protein smoothie, blend a banana, a handful of berries, a cup of milk or soy milk and Greek "
                "yogurt, a scoop of protein powder or 2 tablespoons of peanut butter; that lands around 20 to 30 grams "
                "of protein. Add a spoon of oats to make it a full breakfast.")
    if turn.has_any(("green", "spinach", "kale", "vegetable", "vegetables", "veggies", "greens")):
        return ("Start with a mild green smoothie: a big handful of spinach (you won't taste it) blended with banana, "
                "pineapple or mango and a cup of milk or coconut water. Kale is stronger, so use less, and a squeeze of "
                "lemon or a little ginger brightens it.")
    return ("Bananas are the base of most smoothies because they make them creamy, followed by strawberries, "
            "blueberries, mango, pineapple and peaches. Favorite combos: strawberry-banana, mango-pineapple with "
            "coconut milk, blueberry-banana with oats, or peanut butter, banana and cocoa. Frozen fruit with about a "
            "cup of milk or juice makes it thick without ice.")


# ---- wine ---------------------------------------------------------------------------------------------------------

WINE_PAIRINGS = [
    (("steak", "beef", "lamb", "burger", "burgers", "ribs", "brisket", "red meat", "bbq", "barbecue", "venison"),
     "A bold red stands up to red meat: Cabernet Sauvignon, Malbec or Syrah with steak and lamb, or a juicy Zinfandel "
     "with barbecue. For leaner cuts, Merlot or Pinot Noir is smoother."),
    (("salmon", "tuna"),
     "Salmon is rich enough for a light red like Pinot Noir, or try a dry rosé or an oaked Chardonnay."),
    (("fish", "seafood", "shrimp", "oysters", "mussels", "scallops", "lobster", "crab", "sushi"),
     "Crisp whites suit fish and seafood: Sauvignon Blanc, Pinot Grigio, Albariño or Chablis; a dry sparkling wine is "
     "lovely with oysters and fried fish."),
    (("pasta", "pizza", "tomato", "lasagna", "spaghetti", "italian"),
     "Italian reds match tomato sauces: Chianti (Sangiovese), Barbera or Montepulciano. With creamy or pesto pasta, "
     "try a Pinot Grigio or a light Chardonnay."),
    (("chicken", "turkey", "pork", "thanksgiving"),
     "Chicken, turkey and pork go with either color: Chardonnay with roast chicken or creamy sauces, Pinot Noir or "
     "Beaujolais for roasted or herby dishes, and a dry Riesling or rosé with pork."),
    (("spicy", "curry", "thai", "indian", "chinese", "mexican"),
     "An off-dry Riesling or Gewürztraminer cools spicy food; avoid high-alcohol, tannic reds, which make the heat "
     "burn more. A cold lager works too."),
    (("cheese", "cheeses", "charcuterie"),
     "For a cheese board: Sauvignon Blanc with goat cheese, Champagne with brie, Cabernet or Rioja with aged cheddar "
     "and Manchego, and port with blue cheese like Stilton."),
    (("dessert", "desserts", "chocolate", "cake"),
     "With dessert, the wine should be sweeter than the dish: port or Banyuls with dark chocolate, Moscato d'Asti with "
     "fruit desserts, and Sauternes or a late-harvest Riesling with crème brûlée or tarts."),
]


def _wine(turn, ctx):
    return first(turn, WINE_PAIRINGS,
                 "The main styles: reds (Cabernet Sauvignon, Merlot, Pinot Noir, Malbec, Syrah), whites (Chardonnay, "
                 "Sauvignon Blanc, Pinot Grigio, Riesling), rosé, sparkling (Champagne, Prosecco, Cava) and dessert "
                 "wines like port. A simple rule: match the wine's weight to the dish, red with red meat and crisp "
                 "white with fish.")


DRINK_WORDS = ["drink", "drinks", "beverage", "beverages", "something to drink", "something to sip", "sip on"]
# Drinks with their own entries: "a hot tea for winter" is a tea ask, "iced coffee" a coffee one.
NOT_DRINK_KIND = ["tea", "teas", "coffee", "smoothie", "smoothies", "juice", "juices", "wine", "beer", "water bottle",
                  "mocktail", "mocktails", "difference", "vs"]

NOT_SMOOTHIE = ["blender", "blenders", "bad for", "too thick", "too thin", "freeze", "how long", "store"]

ENTRIES = [
    {"id": "food.drinks.juice",
     "any": ["juice", "juices", "juice options", "types of juice", "juice flavors", "fruit juice", "fruit juices"],
     "also": [PICKS + ["flavor", "flavors", "flavour", "flavours", "drink", "thirsty", "breakfast", "try", "buy"]],
     "not": NOT_FOOD_FOR + NOT_COMPARE + NOT_JUICE + JUICE_HEALTH,
     "weight": -0.1,
     "answers": [_JUICE]},
    {"id": "food.drinks.healthy_juice",
     "any": JUICE_HEALTH,
     "also": [["juice", "juices", "fruit juice", "fruit juices"]],
     "not": NOT_FOOD_FOR + NOT_COMPARE + NOT_JUICE,
     "weight": 0.16,
     "answers": [_JUICE_HEALTHY]},
    {"id": "food.drinks.tea",
     "any": TEA_WORDS + ["types of tea", "kinds of tea"],
     "also": [PICKS + ["try", "drink", "flavor", "flavors"]],
     "not": NOT_TEA + TEA_NEEDS,
     "weight": -0.1,
     "answers": [_tea]},
    {"id": "food.drinks.tea_for",
     "any": TEA_NEEDS,
     "also": [TEA_WORDS],
     "not": NOT_TEA,
     "weight": 0.16,
     "answers": [lambda turn, ctx: first(turn, _TEA_VARIANTS, _TEA_DEFAULT)]},
    {"id": "food.drinks.smoothies",
     "any": ["smoothie", "smoothies", "smoothie ideas", "smoothie recipes", "smoothie bowl", "smoothie bowls"],
     "also": [PICKS + ["fruit", "fruits", "ingredient", "ingredients", "combo", "combos", "combination",
                       "combinations", "recipe", "recipes", "add", "put", "make", "blend", "flavor", "flavors",
                       "breakfast"]],
     "not": NOT_FOOD_FOR + NOT_COMPARE + NOT_SMOOTHIE + SMOOTHIE_NEEDS,
     "weight": -0.1,
     "answers": [_smoothie]},
    {"id": "food.drinks.smoothie_kind",
     "any": SMOOTHIE_NEEDS,
     "also": [["smoothie", "smoothies", "shake", "shakes"]],
     "not": NOT_FOOD_FOR + NOT_COMPARE + NOT_SMOOTHIE + ["protein powder brand", "milkshake"],
     "weight": 0.16,
     "answers": [_smoothie]},
    {"id": "food.drinks.coffee",
     "any": ["coffee drink", "coffee drinks", "espresso drink", "espresso drinks", "types of coffee",
             "kinds of coffee", "coffee order", "coffee orders", "coffee shop drinks", "coffee options",
             "coffee flavors", "popular coffee", "coffee to order", "coffee to try", "coffee should i order",
             "coffee should i get", "coffee should i try"],
     "not": NOT_FOOD_FOR + NOT_COMPARE + ["coffee table", "coffee maker", "coffee machine", "grinder", "caffeine",
                                          "quit", "quitting", "too much", "pregnant", "near me", "sleep", "beans",
                                          "brand", "brands"],
     "weight": -0.1,
     "answers": ["Popular coffee drinks: espresso (a strong 1-ounce shot), americano (espresso topped up with hot "
                 "water), cappuccino (espresso with equal parts steamed milk and foam), latte (more milk, a thin layer "
                 "of foam), flat white (a stronger, velvety latte), mocha (with chocolate) and macchiato (espresso "
                 "marked with a little foam). In summer, cold brew and iced lattes rule."]},
    {"id": "food.drinks.mocktails",
     "any": ["mocktail", "mocktails", "non alcoholic drink", "non alcoholic drinks", "nonalcoholic drink",
             "nonalcoholic drinks", "alcohol free drink", "alcohol free drinks", "virgin drink", "virgin drinks",
             "drinks without alcohol", "drink without alcohol", "non alcoholic cocktail", "non alcoholic cocktails",
             "alcohol free cocktail", "alcohol free cocktails", "virgin cocktail", "virgin cocktails",
             "sober drinks", "zero proof"],
     "not": NOT_FOOD_FOR + ["what is a mocktail", "beer", "wine"],
     "weight": -0.1,
     "answers": ["Good alcohol-free drinks: a virgin mojito (lime, mint, a little sugar and soda water), a Shirley "
                 "Temple, a virgin piña colada, sparkling lemonade with crushed berries, a cucumber and mint cooler, or "
                 "iced hibiscus tea with orange. Serve them in nice glasses with plenty of ice and a garnish so they "
                 "feel special."]},
    {"id": "food.drinks.cocktails",
     "any": ["cocktail", "cocktails", "mixed drink", "mixed drinks", "cocktail ideas", "cocktail recipes"],
     "also": [PICKS + ["drink", "make", "order", "bar", "party", "try"]],
     "not": NOT_FOOD_FOR + NOT_COMPARE + ["mocktail", "mocktails", "non alcoholic", "nonalcoholic", "alcohol free",
                                          "virgin", "cocktail dress", "cocktail dresses", "cocktail attire",
                                          "cocktail party attire", "molotov", "cocktail of", "medication",
                                          "medications", "pills", "drugs", "chemical", "chemicals", "wear"],
     "weight": -0.1,
     "answers": ["Classic cocktails worth knowing: the margarita (tequila, lime, triple sec), mojito (rum, mint, lime, "
                 "soda), old fashioned (whiskey, sugar, bitters), martini, negroni (gin, Campari, sweet vermouth), "
                 "Moscow mule (vodka, ginger beer, lime), daiquiri and Aperol spritz. A margarita or mojito is the "
                 "easiest to start making at home."]},
    {"id": "food.drinks.wine",
     "any": ["wine", "wines", "types of wine", "kinds of wine", "wine pairing", "wine pairings", "pair wine",
             "wine with", "wine for", "wine goes", "wine go", "red or white"],
     "also": [PICKS + ["pair", "pairs", "pairing", "pairings", "goes with", "go with", "goes well", "go well",
                       "serve with", "drink with", "match", "with", "for"]],
     "not": NOT_FOOD_FOR + NOT_COMPARE + ["stain", "stains", "spilled", "cooking wine", "instead of", "substitute",
                                          "wine glass", "wine glasses", "wine rack", "wine fridge", "winery near",
                                          "near me", "hangover", "headache", "pregnant", "too much", "calories",
                                          "store", "storing", "open bottle", "opened", "cork", "how long",
                                          "vinegar", "cooking", "cook with", "antibiotics", "medication",
                                          "medicine", "pills", "health", "healthy", "heart", "a day", "every day",
                                          "making wine", "make wine", "gift", "price", "cheap", "expensive",
                                          "wine region", "wine regions", "wine country", "wine tour", "wine tours",
                                          "wine trip", "worth a trip", "worth visiting", "vineyard", "vineyards"],
     "answers": [_wine]},
    {"id": "food.drinks.beer",
     "any": ["beer", "beers", "types of beer", "kinds of beer", "beer styles", "craft beer", "craft beers"],
     "also": [PICKS + ["styles", "style", "try", "beginner", "beginners", "start with", "order", "pair", "goes with"]],
     "not": NOT_FOOD_FOR + NOT_COMPARE + ["root beer", "beer belly", "beer pong", "drunk", "hangover", "quit",
                                          "quitting", "brew", "brewing", "homebrew", "home brew", "too much",
                                          "pregnant", "calories", "gluten", "ginger beer", "near me"],
     "answers": ["The two big families are lagers (crisp and clean, like pilsner, helles and Mexican lager) and ales "
                 "(fuller and fruitier: pale ale, IPA, brown ale, stout and porter, Belgian ales and wheat beers like "
                 "hefeweizen). For a beginner, a pilsner, wheat beer or amber ale is easy to like; IPAs are hoppy and "
                 "bitter, and stouts taste roasty, like coffee."]},
    {"id": "food.drinks.hot",
     "any": ["hot", "warm", "cozy", "cosy", "winter", "fall", "autumn", "cold day", "cold days", "cold weather",
             "chilly", "warming", "hot drink", "hot drinks", "warm drink", "warm drinks", "winter drinks"],
     "also": [DRINK_WORDS],
     "not": NOT_FOOD_FOR + NOT_DRINK_KIND + ["cup holder", "thermos", "mug warmer", "hot water", "warm water",
                                             "hot tub", "sore throat", "cold or flu", "have a cold", "with a cold",
                                             "got a cold", "sick", "sleep",
                                             "warm milk", "hot dog", "hot sauce", "spicy", "too hot", "while hot"],
     "weight": 0.16,
     "answers": ["Cozy picks: hot chocolate (try it with a pinch of cinnamon or chili), chai latte, matcha latte, "
                 "mulled cider or mulled wine, golden milk (warm milk with turmeric, ginger and honey), and herbal teas "
                 "like peppermint or rooibos. A London fog, Earl Grey with steamed milk and vanilla, is a nice change."]},
    {"id": "food.drinks.summer",
     "any": ["summer", "summertime", "refreshing", "hot day", "hot days", "hot weather", "heatwave", "heat wave",
             "cool down", "cool off", "thirst quenching", "thirst quencher", "iced", "cold drink", "cold drinks",
             "summer drinks", "refreshing drinks"],
     "also": [DRINK_WORDS],
     "not": NOT_FOOD_FOR + NOT_DRINK_KIND + ["alcohol", "alcoholic", "cocktail", "cocktails", "sore throat", "teeth",
                                             "tooth", "sensitive", "dehydrat", "dehydrated", "dehydration",
                                             "electrolyte", "electrolytes", "hydrated", "hydration", "sports drink",
                                             "heat stroke", "heatstroke"],
     "weight": 0.16,
     "answers": ["Refreshing summer drinks: fresh lemonade (try it with mint or strawberries), iced tea, agua fresca "
                 "(watermelon or cantaloupe blended with lime and water), cucumber-mint infused water, iced coffee or "
                 "cold brew, and coconut water. Frozen fruit makes great ice cubes that don't water things down."]},
    {"id": "food.drinks.soda_swaps",
     "any": ["instead of soda", "alternative to soda", "alternatives to soda", "soda alternative", "soda alternatives",
             "replace soda", "instead of pop", "alternatives to pop", "instead of coke", "quit soda", "quitting soda",
             "stop drinking soda", "cut out soda", "cut back on soda", "healthy drink", "healthy drinks",
             "healthier drink", "healthier drinks", "healthy beverage", "healthy beverages", "healthiest drink",
             "healthiest drinks", "instead of sugary drinks", "sugary drinks", "instead of soft drinks",
             "alternative to soft drinks", "alternatives to soft drinks", "cut out soft drinks", "quit soft drinks",
             "stop drinking soft drinks", "cut back on soft drinks", "cut down on soft drinks", "fewer soft drinks",
             "less soft drinks", "drink less soda", "drinking less soda", "less soda", "cut down on soda",
             "addicted to soda"],
     "not": NOT_FOOD_FOR + ["baby", "toddler", "kids", "teeth"],
     "weight": 0.05,
     "answers": ["Sparkling water with a squeeze of lime or a splash of juice gives you the fizz without the sugar. "
                 "Unsweetened iced tea, kombucha, water infused with cucumber, berries or mint, and coconut water are "
                 "good swaps too. Cutting one can of soda a day saves about 35 to 40 grams of sugar."]},
]
