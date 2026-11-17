"""More food lists for the examples module: soft drinks, exotic fruits, burger and pancake toppings, fast
food chains, sauces and hot sauces, sushi rolls, fish to eat, rice and apple varieties, candy, chip
flavors and crunchy snacks. Each row is narrower than the general rows in food.py ("fruits", "drinks",
"snacks"), so it wins on the asks it names.
"""

_FOOD_PETS = ["dog", "dogs", "puppy", "cat", "cats", "kitten", "pet", "pets", "bird", "birds", "hamster",
              "rabbit", "guinea pig", "baby", "babies", "toddler"]

LISTS = [
    {"id": "food.soft_drinks",
     "any": ["soft drink", "soft drinks", "soda", "sodas", "fizzy drink", "fizzy drinks", "carbonated drink",
             "carbonated drinks", "soda brand", "soda brands", "cola", "colas"],
     "not": _FOOD_PETS + ["instead", "alternative", "alternatives", "swap", "swaps", "quit", "stop", "cut",
                          "healthy", "healthier", "healthiest", "sugar", "diet", "less", "fewer", "reduce", "addicted",
                          "habit", "teeth", "baking soda", "soda water",
                          "club soda", "caustic soda", "washing soda"],
     "answers": ["The best-selling soft drinks are Coca-Cola and Pepsi, followed by Diet Coke, Dr Pepper, Sprite, "
                 "Mountain Dew and Fanta. Ginger ale, root beer, cream soda and lemon-lime sodas like 7UP are "
                 "classics too, and flavored sparkling waters like LaCroix are popular sugar-free picks."]},

    {"id": "food.exotic_fruits",
     "any": ["exotic fruit", "exotic fruits", "tropical fruit", "tropical fruits", "unusual fruit", "unusual fruits",
             "rare fruit", "rare fruits", "uncommon fruit", "uncommon fruits", "weird fruits", "strange fruits"],
     "not": _FOOD_PETS + ["grow", "growing", "plant", "plants", "tree", "trees", "garden", "smoothie", "smoothies"],
     "answers": ["Exotic fruits worth trying include dragon fruit (mild and speckled with seeds), lychee and rambutan "
                 "(sweet, floral and juicy), mangosteen, passion fruit, star fruit, jackfruit, guava, persimmon and "
                 "durian, famous for its strong smell. Asian and Latin American grocery stores usually have the "
                 "best selection."]},

    {"id": "food.burger_toppings",
     "any": ["burger topping", "burger toppings", "hamburger topping", "hamburger toppings", "toppings for burgers",
             "toppings for a burger", "toppings on a burger", "put on a burger", "put on burgers",
             "cheeseburger toppings"],
     "answers": ["Classic burger toppings are cheese (American, cheddar or Swiss), lettuce, tomato, onion (raw, "
                 "grilled or caramelized), pickles, ketchup, mustard and mayo. For something extra, try bacon, "
                 "avocado or guacamole, a fried egg, sauteed mushrooms, jalapenos, barbecue sauce or blue cheese."]},

    {"id": "food.pancake_toppings",
     "any": ["pancake topping", "pancake toppings", "toppings for pancakes", "topping for pancakes",
             "waffle topping", "waffle toppings", "toppings for waffles", "put on pancakes", "put on waffles",
             "french toast toppings"],
     "answers": ["Classic pancake toppings are butter and maple syrup, fresh berries, sliced bananas, whipped cream, "
                 "chocolate chips, Nutella, peanut butter, honey and powdered sugar. Lemon juice and sugar, a fruit "
                 "compote, or Greek yogurt with granola are lovely too, with bacon on the side for something "
                 "savory."]},

    {"id": "food.fast_food_chains",
     "any": ["fast food chain", "fast food chains", "fast food restaurant", "fast food restaurants",
             "fast food place", "fast food places", "fast food joint", "fast food joints", "fast food brand",
             "fast food brands", "fast food"],
     # "I'm trying to eat less fast food" wants help cutting back, not a list of chains.
     "not": _FOOD_PETS + ["healthy", "healthier", "healthiest", "bad for", "calories", "job", "jobs", "work at",
                          "working at", "hiring", "less", "cut", "cutting", "stop", "stopping", "quit", "quitting",
                          "avoid", "instead", "alternative", "alternatives", "addicted", "craving", "cravings",
                          "too much", "every day", "habit", "eat out", "eating out", "money", "budget"],
     "answers": ["The biggest fast food chains are McDonald's, Starbucks, Chick-fil-A, Taco Bell, Wendy's, Burger "
                 "King, Subway, Domino's, Dunkin' and Chipotle. Chick-fil-A and Popeyes are known for chicken, "
                 "In-N-Out and Five Guys for burgers, and Chipotle and Panera for fresher fast-casual meals."]},

    {"id": "food.sauces",
     # Beats meals.dips ("sauce*"), whose answer is dips, on asks for sauces.
     "weight": 0.05,
     "any": ["sauce", "sauces", "condiment", "condiments"],
     "not": _FOOD_PETS + ["hot sauce", "hot sauces", "pasta sauce", "pasta sauces", "spaghetti sauce", "recipe",
                          "recipes", "how to make", "make a", "thicken", "too salty", "too spicy", "last",
                          "expire", "fridge", "soy sauce", "apple sauce", "applesauce"],
     "answers": ["Popular sauces include ketchup, mayonnaise, mustard, barbecue sauce, hot sauces like Sriracha and "
                 "Tabasco, soy and teriyaki sauce, pesto, marinara, Alfredo, salsa, ranch, hollandaise and "
                 "chimichurri. A good hot sauce, a barbecue sauce and a jar of pesto cover a lot of meals."]},

    {"id": "food.hot_sauces",
     # Beats meals.dips ("sauce*"), whose answer is dips, on asks for sauces.
     "weight": 0.05,
     "any": ["hot sauce", "hot sauces", "chili sauce", "chili sauces", "spicy sauce", "spicy sauces"],
     "not": _FOOD_PETS + ["recipe", "recipes", "how to make", "make my own", "last", "expire", "fridge", "burn",
                          "burning", "too spicy"],
     "answers": ["Popular hot sauces are Sriracha, Tabasco, Frank's RedHot (the classic for buffalo wings), Cholula, "
                 "Valentina, Tapatio, Crystal and Huy Fong chili garlic sauce. For real heat, try a habanero sauce "
                 "like El Yucateco, and for flavor over fire, a Korean gochujang or a Chinese chili crisp."]},

    {"id": "food.sushi_rolls",
     "any": ["sushi roll", "sushi rolls", "sushi", "maki", "maki rolls"],
     "not": _FOOD_PETS + ["how to make", "make sushi", "making sushi", "recipe", "safe", "pregnant", "pregnancy",
                          "raw", "healthy", "healthier", "calories", "last", "fridge", "rice", "restaurant near",
                          "chopsticks", "etiquette"],
     "answers": ["The most popular sushi rolls are the California roll (crab, avocado and cucumber), spicy tuna, "
                 "salmon avocado, the Philadelphia roll (salmon and cream cheese), shrimp tempura, the dragon roll "
                 "(eel and avocado on top) and the rainbow roll topped with assorted fish. A California or cucumber "
                 "roll is a great start if you're new to sushi."]},

    {"id": "food.fish_to_eat",
     "any": ["types of fish", "kinds of fish", "type of fish", "kind of fish", "fish to eat", "fish to cook",
             "fish to try", "fish to buy", "white fish", "fish varieties", "fish"],
     "also": [["eat", "eating", "cook", "cooking", "dinner", "meal", "meals", "recipe", "recipes", "buy", "grocery",
               "market", "taste", "tasty", "mild", "healthy", "healthier", "diet", "grill", "grilling", "bake",
               "baking", "order", "restaurant", "seafood"]],
     "not": _FOOD_PETS + ["aquarium", "tank", "goldfish", "betta", "fishing", "catch", "caught", "lake", "river",
                          "ocean", "sea creatures", "species", "pond", "fish oil", "fish sauce", "fish and chips",
                          "smell", "smells", "fresh", "last", "fridge", "mercury", "pregnant", "how long",
                          "temperature", "done"],
     "answers": ["Popular fish to eat are salmon, tuna, cod, tilapia, halibut, trout, mahi-mahi, sea bass, catfish and "
                 "sardines. If you're new to fish, mild white fish like cod, tilapia or halibut are the easiest to "
                 "like, while salmon, trout and sardines are the richest in omega-3s."]},

    {"id": "food.rice_varieties",
     "any": ["types of rice", "kinds of rice", "rice varieties", "varieties of rice", "type of rice", "kind of rice",
             "rice to buy", "rice to cook", "best rice"],
     "not": _FOOD_PETS + ["how to cook", "how much water", "cooker", "how long", "fried rice", "rice cake",
                          "rice cakes", "rice krispies", "rice paper"],
     "answers": ["Popular rice varieties are long-grain white rice, fragrant basmati (great with Indian dishes) and "
                 "jasmine (Thai), short-grain sushi rice, arborio for risotto, and brown, wild and black rice for "
                 "more fiber. Long-grain rice cooks up fluffy and separate, while short-grain is stickier."]},

    {"id": "food.apple_varieties",
     "any": ["types of apples", "types of apple", "kinds of apples", "kinds of apple", "apple varieties",
             "varieties of apples", "apple variety", "type of apple", "kind of apple", "best apples",
             "apples for baking", "apples for pie", "baking apples", "eating apples"],
     "not": ["phone", "iphone", "mac", "macbook", "watch", "laptop", "computer", "tv", "airpods", "stock"],
     "answers": ["Popular apples are Honeycrisp (very crisp and sweet), Gala and Fuji (sweet and mild), Granny Smith "
                 "(tart and green), Pink Lady, Red Delicious, Golden Delicious, McIntosh and Braeburn. For pies and "
                 "baking choose firm, tart ones like Granny Smith, Honeycrisp or Braeburn, which hold their "
                 "shape."]},

    {"id": "food.candy",
     "any": ["candy", "candies", "candy bar", "candy bars", "chocolate bar", "chocolate bars", "sweets", "gummies"],
     "not": _FOOD_PETS + ["healthy", "healthier", "alternative", "alternatives", "instead", "bad for", "calories",
                          "sugar", "teeth", "cavities", "make", "making", "recipe", "cotton candy", "candy crush",
                          "eye candy", "candle", "candles", "store", "shop", "shops"],
     "answers": ["Top-selling candies include Reese's Peanut Butter Cups, M&M's, Snickers, Kit Kat, Hershey's bars, "
                 "Twix, Skittles, Sour Patch Kids, Starburst and gummy bears. For something different, try Japanese "
                 "Pocky or Hi-Chew, a British Cadbury Dairy Milk, or Swedish Fish and licorice."]},

    {"id": "food.chip_flavors",
     "any": ["chip flavor", "chip flavors", "chips flavors", "flavors of chips", "potato chip flavors",
             "crisp flavours", "crisps flavours", "flavours of crisps", "brands of chips", "chip brands"],
     "answers": ["Classic chip flavors are plain salted, sour cream and onion, barbecue, salt and vinegar, cheddar "
                 "and jalapeno. The best-known brands are Lay's, Doritos (Nacho Cheese and Cool Ranch), Pringles, "
                 "Ruffles, Kettle Brand, Cheetos and Tostitos for tortilla chips."]},

    # "I'm craving something spicy. What do you recommend?": ideas that fit the craving, not tips to resist it.
    {"id": "food.craving_spicy",
     "any": ["something spicy", "spicy food", "spicy foods", "spicy dish", "spicy dishes", "spicy snack",
             "spicy snacks", "spicy meal", "spicy meals", "spicy"],
     "not": _FOOD_PETS + ["less spicy", "too spicy", "not spicy", "make it", "bad for", "healthy", "stomach",
                          "heartburn", "reflux", "do you like", "tolerance", "handle", "why", "sauce", "sauces",
                          "pepper", "peppers", "mild"],
     "answers": ["For real heat, try Thai green curry or som tam, Sichuan mapo tofu or dan dan noodles, Indian vindaloo, "
                 "Korean tteokbokki or spicy ramen, Nashville hot chicken or buffalo wings, and anything with "
                 "jalapenos, chipotle or a good hot sauce. Keep milk or yogurt handy to cool things down."]},
    {"id": "food.craving_savory",
     "any": ["something savory", "something savoury", "savory snack", "savory snacks", "savoury snacks",
             "savory food", "savory foods", "savory dish", "savory dishes", "something salty and savory"],
     "not": _FOOD_PETS + ["breakfast", "pancakes", "crepes", "muffins", "pie", "recipe"],
     "answers": ["Savory cravings love salt and umami: a grilled cheese or quesadilla, ramen with a soft egg, a bowl of "
                 "chili, garlic bread, nachos, popcorn with Parmesan, cheese and crackers, roasted nuts, or hummus with "
                 "pita. For something lighter, try miso soup, edamame or olives."]},
    {"id": "food.craving_cheesy",
     "any": ["something cheesy", "cheesy food", "cheesy foods", "cheesy dish", "cheesy dishes", "cheesy snack",
             "cheesy snacks", "cheesy"],
     "not": _FOOD_PETS + ["joke", "jokes", "pickup line", "pickup lines", "movie", "movies", "song", "songs",
                          "romantic", "line", "lines"],
     "answers": ["Cheesy comfort picks: mac and cheese, a grilled cheese sandwich, pizza, nachos with queso, "
                 "quesadillas, cheesy garlic bread, lasagna, fondue, French onion soup or a baked brie. For a quick "
                 "fix, melt cheddar on toast or have cheese and crackers."]},
    {"id": "food.craving_sour",
     "any": ["something sour", "sour candy", "sour candies", "sour snack", "sour snacks", "sour food", "sour foods"],
     "not": _FOOD_PETS + ["milk", "smell", "smells", "stomach", "taste in my mouth", "mouth"],
     "answers": ["Sour fixes: sour candy like Sour Patch Kids or Warheads, pickles, green apples, grapefruit, lemon "
                 "water, sour cherries, tamarind candy, kimchi or sauerkraut, plain yogurt, and salt and vinegar "
                 "chips."]},

    {"id": "food.crunchy_snacks",
     "any": ["something crunchy", "crunchy snack", "crunchy snacks", "crunchy food", "crunchy foods", "crunchy",
             "something with crunch"],
     "not": _FOOD_PETS + ["cereal", "how to make", "keep crunchy", "stay crunchy", "soggy", "fries", "chicken",
                          "cookies", "crust", "noise", "knee", "joint", "bread"],
     "answers": ["For a crunchy fix try apple slices, carrot or celery sticks with peanut butter or hummus, "
                 "air-popped popcorn, pretzels, a handful of almonds, roasted chickpeas, rice cakes, snap peas, or "
                 "whole-grain crackers with cheese. Kettle chips and tortilla chips with salsa are the classic "
                 "treats."]},
]
