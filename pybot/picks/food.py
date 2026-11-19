"""Picks among drinks, snacks, fruits, oils, cooking methods, cuisines and treats."""

_JUICE = ["juice", "juices", "drink", "drinks", "lemonade"]
_BARS = ["bar", "bars", "granola", "snack", "snacks"]
_OILS = ["oil", "oils"]
_TEA = ["tea", "teas"]
_COFFEE = ["coffee", "espresso", "latte", "cappuccino", "drinks"]

PICKS = [
    {"id": "food.juice.summer",
     "domain": ["juice", "juices"],
     "items": ["watermelon", "lemonade", "pineapple", "limeade"], "with": _JUICE,
     "traits": ["summer", "hot", "refreshing", "cool", "cooling", "heat", "beach", "picnic"],
     "answers": ["In summer, watermelon juice and lemonade are the classic coolers, with pineapple and orange "
                 "juice over ice close behind. They're refreshing but sugary, so topping them up with sparkling "
                 "water keeps them light."]},
    {"id": "food.juice.healthiest",
     "domain": ["juice", "juices"],
     "items": ["green juice", "vegetable juice", "tomato juice", "carrot"],
     "with": _JUICE,
     "traits": ["healthiest"],
     "answers": ["Green and vegetable juices are the healthiest: spinach, cucumber, celery or carrot bring "
                 "vitamins with far less sugar than fruit juice. Of the fruit juices, orange is the best for "
                 "vitamin C, but a small glass a day is plenty."]},
    {"id": "food.juice.orange",
     "domain": ["juice", "juices"],
     "items": ["orange juice", "orange"], "with": _JUICE,
     "traits": ["popular", "breakfast", "vitamin"],
     "answers": ["Orange juice is the most popular by far, the classic breakfast juice, and it's also one of the "
                 "best for vitamin C: a small glass covers most of a day's needs. Apple juice comes second."]},

    {"id": "food.bars.larabar",
     "domain": ["granola bar", "granola bars", "snack bar", "snack bars", "protein bar", "protein bars"],
     "items": ["larabar", "lara bar", "larabars"], "with": _BARS,
     "traits": ["healthiest", "natural", "ingredient"],
     "answers": ["Larabar is usually the healthiest: most flavors are just dates, nuts and fruit, with no added "
                 "sugar. KIND bars made mostly of whole nuts are a good second, while chewy granola and Clif "
                 "bars carry more added sugar."]},
    {"id": "food.bars.kind",
     "domain": ["granola bar", "granola bars", "snack bar", "snack bars", "protein bar", "protein bars"],
     "items": ["kind bar", "kind bars"], "with": _BARS,
     "traits": ["healthiest", "protein", "nut"],
     "answers": ["KIND bars are one of the healthiest picks, built mostly from whole nuts with about 5 to 8 grams "
                 "of sugar in the nut-based flavors, so they keep you full longer than a chewy granola bar."]},
    {"id": "food.bars.clif",
     "domain": ["granola bar", "granola bars", "snack bar", "snack bars", "protein bar", "protein bars"],
     "items": ["clif", "clif bar", "clif bars"], "with": _BARS,
     "traits": ["calories", "energy", "hiking", "hike", "endurance", "workout", "filling", "biking"],
     "answers": ["Clif bars are the best for energy: about 250 calories of oats and carbs each, made for long "
                 "hikes, bike rides and endurance workouts rather than a light snack."]},
    {"id": "food.bars.nature_valley",
     "domain": ["granola bar", "granola bars", "snack bar", "snack bars", "protein bar", "protein bars"],
     "items": ["nature valley"], "with": _BARS,
     "traits": ["popular", "cheapest", "crunchy"],
     "answers": ["Nature Valley is the best-known supermarket staple, with its crunchy oats-and-honey bars in "
                 "nearly every store and at a low price; Quaker Chewy is the popular soft pick for kids."]},

    {"id": "food.fruit.berries",
     "domain": ["fruit", "fruits"],
     "items": ["berries", "blueberries", "strawberries", "raspberries"],
     "with": ["fruit", "fruits"],
     "traits": ["healthiest", "antioxidant", "sugar"],
     "answers": ["Berries are among the healthiest fruits: blueberries, strawberries and raspberries are low in "
                 "sugar and packed with fiber, vitamin C and antioxidants. Apples, oranges and kiwis are close "
                 "behind, and a mix of colors covers the most nutrients."]},
    {"id": "food.fruit.banana", "items": ["banana", "bananas"], "with": ["fruit", "fruits", "snack", "snacks"],
     "traits": ["energy", "workout", "potassium", "run", "running", "gym"],
     "answers": ["A banana is the best for quick energy: it's easy to digest, full of natural carbs and "
                 "potassium, and comes in its own wrapper, which is why runners and cyclists grab one before a "
                 "workout."]},
    {"id": "food.veg.leafy_greens",
     "domain": ["vegetable", "vegetables", "veggies"],
     "items": ["spinach", "kale", "leafy greens", "broccoli"],
     "with": ["vegetable", "vegetables", "veggies", "greens"],
     "traits": ["healthiest"],
     "answers": ["Dark leafy greens like spinach and kale are the healthiest, with vitamins A, C and K, folate, "
                 "iron and fiber for very few calories. Broccoli and other cabbage-family vegetables come "
                 "next."]},
    {"id": "food.nuts.almonds",
     "domain": ["nut", "nuts"],
     "items": ["almonds", "almond"], "with": ["nut", "nuts"],
     "traits": ["healthiest", "fiber"],
     "answers": ["Almonds are often named the healthiest all-rounder, with the most fiber, vitamin E and calcium "
                 "of the common nuts, while walnuts lead on omega-3 fats. A small handful, about 30 g a day, is "
                 "the sweet spot."]},

    {"id": "food.oil.olive",
     "domain": ["cooking oil", "cooking oils", "oils"],
     "items": ["olive oil", "olive"], "with": _OILS,
     "traits": ["healthiest", "salad", "dressing"],
     "answers": ["Extra virgin olive oil is the healthiest everyday oil: it's rich in monounsaturated fat and "
                 "antioxidants and is the base of the Mediterranean diet. For high-heat searing, avocado oil "
                 "copes with the heat better."]},
    {"id": "food.oil.avocado",
     "domain": ["cooking oil", "cooking oils", "oils"],
     "items": ["avocado oil"], "with": _OILS,
     "traits": ["frying", "fry", "heat", "searing", "sear", "smoke"],
     "answers": ["Avocado oil is the best for high heat, with a smoke point around 270°C (520°F), so it's ideal "
                 "for searing and stir-frying; refined peanut oil is a cheaper choice for deep frying."]},
    {"id": "food.method.steaming",
     "domain": ["cooking method", "cooking methods", "ways to cook"],
     "items": ["steaming", "steamed", "steam"],
     "with": ["cook", "cooking", "method", "methods", "boiling", "frying", "roasting", "grilling"],
     "traits": ["healthiest"],
     "answers": ["Steaming is the healthiest: the food never sits in water, so it keeps more of its vitamins, and "
                 "it needs no oil. Baking, grilling and stir-frying with a little oil are good too, while deep "
                 "frying adds the most fat."]},
    {"id": "food.rice.brown",
     "domain": ["rice"],
     "items": ["brown rice"], "with": ["rice"],
     "traits": ["healthiest", "fiber"],
     "answers": ["Brown rice is the healthiest everyday choice: it keeps the bran and germ, so it has more fiber, "
                 "magnesium and B vitamins than white rice and a gentler effect on blood sugar. Wild and black "
                 "rice are just as good."]},

    {"id": "food.tea.black",
     "domain": ["tea", "teas"],
     "items": ["black tea", "black"], "with": _TEA,
     "traits": ["caffeine", "strongest", "energy", "morning"],
     "answers": ["Black tea has the most caffeine, about 40 to 70 mg a cup, against 20 to 45 mg in green or white "
                 "tea, while herbal teas like chamomile and peppermint have none."]},
    {"id": "food.tea.green",
     "domain": ["tea", "teas"],
     "items": ["green tea", "green"], "with": _TEA,
     "traits": ["healthiest", "antioxidant"],
     "answers": ["Green tea is usually called the healthiest: it's rich in antioxidants called catechins, has a "
                 "gentle dose of caffeine, and studies link it to better heart health."]},
    {"id": "food.tea.chamomile",
     "domain": ["tea", "teas"],
     "items": ["chamomile"], "with": _TEA,
     "traits": ["sleep", "bedtime", "relax", "relaxing", "calm", "calming", "night", "evening", "stress"],
     "answers": ["Chamomile is the classic tea for sleep: it's caffeine-free and its mild, apple-like flavor "
                 "makes a calming bedtime ritual. Lavender, lemon balm and rooibos are other caffeine-free "
                 "picks."]},
    {"id": "food.coffee.espresso",
     "domain": ["coffee drink", "coffee drinks", "kinds of coffee", "types of coffee"],
     "items": ["espresso"], "with": _COFFEE,
     "traits": ["strongest", "caffeine"],
     "answers": ["Espresso is the strongest in taste, but a big mug of drip coffee or cold brew holds more "
                 "caffeine in total: about 95 mg in a cup of drip coffee against 65 mg in a single shot."]},
    {"id": "food.coffee.black",
     "domain": ["coffee drink", "coffee drinks", "kinds of coffee", "types of coffee"],
     "items": ["americano", "black coffee", "drip coffee"], "with": _COFFEE,
     "traits": ["healthiest", "calories", "lightest"],
     "answers": ["An Americano or plain black coffee is the healthiest, with almost no calories; a latte or "
                 "cappuccino adds milk, and a mocha or frappuccino with syrup and cream can top 300 calories."]},

    {"id": "food.pizza.pepperoni",
     "domain": ["pizza topping", "pizza toppings"],
     "items": ["pepperoni"], "with": ["pizza", "pizzas", "topping", "toppings"],
     "traits": ["popular"],
     "answers": ["Pepperoni is the most popular pizza topping in the US by a wide margin, followed by sausage, "
                 "mushrooms and extra cheese."]},
    {"id": "food.ice_cream.vanilla",
     "domain": ["ice cream flavor", "ice cream flavors", "ice cream flavour", "ice cream flavours"],
     "items": ["vanilla"],
     "with": ["ice cream", "flavor", "flavors", "flavour", "flavours", "gelato"],
     "traits": ["popular"],
     "answers": ["Vanilla is the most popular ice cream flavor, as it has been for decades, with chocolate a close "
                 "second; cookies and cream, mint chocolate chip and strawberry round out most top-five lists."]},
    {"id": "food.cuisine.italian",
     "domain": ["cuisine", "cuisines"],
     "items": ["italian"], "with": ["cuisine", "cuisines", "food", "foods", "restaurant"],
     "traits": ["popular"],
     "answers": ["Italian is the most popular cuisine in worldwide surveys, thanks to pizza and pasta, with "
                 "Chinese and Japanese close behind."]},
    {"id": "food.cuisine.spicy",
     "domain": ["cuisine", "cuisines"],
     "items": ["thai", "sichuan", "szechuan"],
     "with": ["cuisine", "cuisines", "food", "foods", "restaurant", "dishes"],
     "traits": ["hottest"],
     "answers": ["Thai and Sichuan food are usually the spiciest, with plenty of fresh chilies and, in Sichuan "
                 "dishes, numbing Sichuan peppercorns; fiery Indian curries like vindaloo can match them. Ask for "
                 "mild if you're unsure."]},
]
