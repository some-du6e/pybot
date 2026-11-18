"""Second asks about everyday food topics that got a generic list or a neighbouring topic: verdicts
(orange juice, cauliflower crust, herbal tea every day), picks (filling low-calorie snacks, a healthy
work lunch, mild cuisines, coupon apps, hot chocolate toppings), a comparison (pound vs sponge cake),
bistro practicalities, and cooking fixes (thin smoothies, smoothies without yogurt, green yolks, dry
pork chops, dry grilled chicken, telling when a whole bird is done).

Each entry needs the food word plus a word for the ask, so the broad lists keep the broad asks.
"""

from ._shared import first

_HERBAL = ["herbal tea", "herbal teas", "chamomile", "peppermint tea", "rooibos", "hibiscus tea", "ginger tea",
           "mint tea", "fruit tea", "tisane", "tisanes"]

_BISTRO = [
    (("wear", "dress", "dress code", "dressy", "outfit", "jeans"),
     "Bistros are relaxed, so smart casual is plenty: jeans with a nice top or shirt fit right in. Only a "
     "brasserie in a grand hotel or a fine-dining room expects more, and even there a jacket is rarely required."),
    (("tip", "tipping", "service charge", "service included"),
     "In France service is included in the bill (service compris), so rounding up or leaving a euro or two for "
     "good service is plenty. At a bistro in the US, tip as you would at any sit-down restaurant, 15 to 20 "
     "percent."),
    (("cost", "price", "prices", "expensive", "cheap", "pricey", "how much"),
     "Bistros are mid-priced: expect roughly $20 to $35 for a main in the US, less at lunch, and a set two- or "
     "three-course menu is usually the best value. House wine by the glass or carafe keeps the bill down too."),
]

_BISTRO_DEFAULT = (
    "Usually not for a weeknight or lunch, since most bistros are casual and happy to take walk-ins. Popular ones "
    "fill up on Friday and Saturday evenings, though, so book or call ahead for a weekend dinner or a group, and "
    "go early if they don't take reservations.")

ENTRIES = [
    {"id": "food.drinks.orange_juice_verdict",
     "any": ["orange juice", "oj", "fruit juice", "apple juice"],
     "also": [["healthy", "healthier", "good for you", "bad for you", "unhealthy", "nutritious", "too much sugar",
               "every day", "daily", "worth", "how much", "a day"],
              ["juice", "juices", "oj", "drink", "drinking", "glass"]],
     "not": ["baby", "babies", "toddler", "toddlers", "dog", "dogs", "cat", "cats", "stain", "stains", "brand",
             "brands", "which juice", "what juice", "best juice"],
     "answers": ["In moderation, yes: a small glass of 100 percent juice, about 5 oz (150 ml), gives you a day's "
                 "vitamin C plus potassium and folate. But it has nearly as much sugar as soda and none of the "
                 "fiber of whole fruit, so it won't fill you up and is easy to overdo. Keep it to one small glass "
                 "a day, or eat the fruit instead."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.pizza.cauliflower_crust",
     "any": ["cauliflower crust", "cauliflower crusts", "cauliflower pizza", "cauliflower base",
             "cauliflower pizza crust"],
     "also": [["healthy", "healthier", "worth", "better", "good for you", "calories", "carbs", "low carb", "keto",
               "taste", "tastes", "any good"]],
     "answers": ["Somewhat: it has fewer carbs and more vegetables than a regular crust, but most store-bought ones "
                 "are bound with cheese, eggs and rice flour, so the calories can end up close to a thin wheat "
                 "crust. Check the label, or make your own from riced cauliflower, an egg and a little mozzarella. "
                 "The toppings matter as much as the crust."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.tea.herbal_daily",
     "any": _HERBAL,
     "also": [["every day", "everyday", "daily", "too much", "how many cups", "a day", "side effects",
               "safe to drink", "bad for you", "every night"]],
     "not": ["pregnan*", "baby", "babies", "toddler", "dog", "dogs", "cat", "cats"],
     "answers": ["For most people, yes: two to four cups a day of common herbal teas like chamomile, peppermint, "
                 "rooibos or ginger is fine and counts toward your fluids. Go easy on strong ones like licorice "
                 "root, which can raise blood pressure, and ask a doctor or pharmacist if you take medication, "
                 "since chamomile and a few other herbs can interact with blood thinners."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.snacks.filling_low_calorie",
     "any": ["snack", "snacks", "snacking"],
     "also": [["low calorie", "low cal", "low in calories", "few calories", "fewer calories", "under 100 calories",
               "under 200 calories", "not many calories", "light on calories", "cutting calories",
               "cut calories", "calorie deficit"]],
     "not": ["dog", "dogs", "cat", "cats", "puppy", "kitten"],
     "answers": ["Pick snacks with protein, fiber or lots of water: plain Greek yogurt (about 100 calories and 15 g "
                 "of protein a cup), a hard-boiled egg, 3 cups of air-popped popcorn for about 100 calories, an "
                 "apple with a tablespoon of peanut butter, baby carrots with hummus, cottage cheese with berries, "
                 "or a cup of edamame. They keep you full far longer than chips or crackers with the same "
                 "calories."],
     "ask": "",
     "weight": 0.12},

    {"id": "food.lunch.healthy_work",
     "any": ["lunch", "lunches"],
     "also": [["work", "office", "desk", "job", "bring", "pack", "packed"],
              ["healthy", "healthier", "nutritious", "balanced", "low calorie", "light", "clean"]],
     "not": ["kid", "kids", "child", "children", "school", "toddler", "microwave", "no fridge", "meeting",
             "client", "business lunch", "date"],
     "answers": ["A grain bowl is the easiest healthy work lunch: brown rice or quinoa, a protein like chicken, "
                 "eggs, tofu or chickpeas, plenty of vegetables, and a dressing kept separate until you eat. Big "
                 "salads with beans or salmon, whole-grain wraps with hummus and turkey, and lentil soup in a "
                 "thermos are good too, and cooking extra at dinner makes it nearly effortless."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.cuisine.mild",
     "any": ["not spicy", "no spice", "mild", "milder", "do not like spicy", "can not handle spicy",
             "cannot handle spicy", "can not handle spice", "cannot handle spice", "not a fan of spicy", "hate spicy",
             "without spice", "less spicy", "can not take spicy", "cannot take spicy", "low spice",
             "sensitive to spice", "do not like spice", "can not eat spicy", "cannot eat spicy"],
     "also": [["cuisine", "cuisines", "food", "foods", "dish", "dishes", "restaurant", "restaurants", "try", "order"]],
     "not": ["stomach", "ulcer", "reflux", "heartburn", "baby", "babies", "toddler", "pregnan*", "dog", "dogs", "cat",
             "cats", "salsa", "chili recipe", "weather", "winter", "climate", "allerg*", "cheese", "mild cheddar",
             "symptoms", "cold", "flu", "fever", "poisoning", "sick", "nausea", "diarrhea", "vomit*", "pain",
             "headache", "soap", "detergent", "shampoo"],
     "answers": ["Japanese is a great pick: sushi, teriyaki, tempura and ramen are full of flavor without heat. "
                 "Italian, Greek, French and Vietnamese food (try pho) are mild too. At Thai, Indian or Mexican "
                 "places, just ask for mild or order dishes like korma, butter chicken, pad see ew or quesadillas, "
                 "which have little or no heat."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.coupons.apps",
     "any": ["coupon app", "coupon apps", "couponing app", "couponing apps", "cashback app", "cashback apps",
             "cash back app", "cash back apps", "rebate app", "rebate apps", "ibotta", "fetch rewards", "checkout 51",
             "grocery app", "grocery apps", "savings app", "savings apps", "digital coupons"],
     "also": [["save", "saving", "savings", "best", "which", "worth", "use", "recommend*", "good", "actually",
               "work", "legit"]],
     "answers": ["Start with your supermarket's own app, since its digital coupons load straight onto your loyalty "
                 "card and save the most. Add a cash-back app like Ibotta, which pays you for specific items after "
                 "you scan the receipt, and Fetch, which gives points for any receipt. Flipp puts the weekly ads in "
                 "one place so you can compare sales before you go."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.hot_chocolate.toppings",
     "any": ["hot chocolate", "hot cocoa", "cocoa"],
     "also": [["topping", "toppings", "top it", "add", "add to", "put in", "mix in", "flavor", "flavors", "garnish",
               "jazz up", "dress up", "extras", "bar"]],
     "not": ["difference", "vs", "versus", "same", "powder", "baking", "brownies", "cake", "mexican"],
     "answers": ["Whipped cream and marshmallows are the classics, and toasting the marshmallows under the broiler "
                 "gives it a s'mores twist. Also try a sprinkle of cinnamon or a pinch of chili, a crushed candy "
                 "cane, a drizzle of caramel with a little sea salt, a spoon of peanut butter stirred in, or a splash "
                 "of Baileys for the grown-ups."],
     "ask": "",
     "weight": 0.12},

    {"id": "food.cake.pound_vs_sponge",
     "any": ["pound cake", "sponge cake", "sponge cakes", "chiffon cake", "angel food cake", "butter cake",
             "genoise"],
     "also": [["difference", "different", "vs", "versus", "compare", "compared", "same"]],
     "answers": ["Pound cake is dense and buttery: it was named for a pound each of butter, sugar, eggs and flour, "
                 "and creaming the butter with the sugar gives it a tight, moist crumb. Sponge cake gets its lift "
                 "from whipped eggs with little or no butter, so it's much lighter and springier, which is why it's "
                 "used for layer cakes, rolls and trifles. Chiffon sits in between, made with oil and whipped "
                 "whites."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.bistro.practical",
     "any": ["bistro", "bistros", "brasserie", "brasseries"],
     "also": [["reservation", "reservations", "reserve", "book", "booking", "walk in", "walk ins", "wear", "dress",
               "dress code", "dressy", "outfit", "tip", "tipping", "cost", "price", "prices", "expensive", "pricey",
               "how much"]],
     "not": ["table", "tables", "chair", "chairs", "lights", "patio", "balcony", "open a", "opening a", "start a"],
     "answers": [lambda turn, ctx: first(turn, _BISTRO, _BISTRO_DEFAULT)],
     "ask": "",
     "weight": 0.2},

    {"id": "food.smoothie.thicken",
     "any": ["smoothie", "smoothies", "smoothie bowl"],
     "also": [["thin", "watery", "runny", "thicken", "thicker", "too liquid", "creamier", "consistency",
               "like juice"]],
     "answers": ["Use frozen fruit instead of fresh, especially frozen banana or mango, and cut the liquid back to "
                 "about half a cup per serving, adding more only if the blender stalls. Greek yogurt, a spoon of "
                 "oats, chia seeds, nut butter or half an avocado all thicken it without watering it down the way "
                 "ice does."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.smoothie.no_yogurt",
     "any": ["smoothie", "smoothies"],
     "also": [["without yogurt", "no yogurt", "instead of yogurt", "replace yogurt", "dairy free", "without dairy",
               "no dairy", "without milk", "no milk", "instead of milk", "lactose"]],
     "answers": ["Yes: frozen banana gives the same creaminess, and a scoop of oats, a spoon of nut butter, half an "
                 "avocado or silken tofu add body and protein. For the liquid, oat, almond or soy milk all work, or "
                 "use coconut water or juice for a lighter, fruitier smoothie."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.eggs.green_yolk",
     "any": ["yolk", "yolks"],
     "also": [["green", "greenish", "gray", "grey", "greyish", "grayish", "dark ring", "ring"]],
     "answers": ["That green-gray ring is harmless: it's iron from the yolk reacting with sulfur from the white, and "
                 "it means the eggs cooked a bit too long or cooled too slowly. Simmer them 10 to 12 minutes rather "
                 "than boiling hard for longer, then move them straight into ice water for a few minutes, and the "
                 "yolks stay bright yellow."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.pork_chops.juicy",
     "any": ["pork chop", "pork chops", "pork loin", "pork tenderloin"],
     "also": [["dry", "dries out", "dried out", "drying out", "juicy", "juicier", "tough", "chewy", "moist",
               "rubbery", "leathery", "overcook*"]],
     "answers": ["Buy thick, bone-in chops, about an inch (2.5 cm) or more, and brine them for 30 minutes to an hour "
                 "in water with a little salt and sugar, or just salt them an hour ahead. Sear them over high heat, "
                 "finish over lower heat, and take them off at 140 F (60 C): they rise to the safe 145 F (63 C) "
                 "while resting for 5 minutes. Cooking past 150 F is the usual reason they go dry."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.grilled_chicken.juicy",
     "any": ["chicken", "chicken breast", "chicken breasts"],
     "also": [["grill", "grilled", "grilling", "bbq", "barbecue", "barbecued"],
              ["dry", "dries out", "dried out", "drying out", "juicy", "juicier", "tough", "chewy", "moist",
               "rubbery", "overcook*"]],
     "answers": ["Pound the breasts to an even thickness and brine them for 30 minutes, about a tablespoon of salt "
                 "per 4 cups of water, then pat them dry and oil them. Grill over medium-high heat with the lid "
                 "closed and pull them at 160 F (71 C); a 5-minute rest carries them to a safe 165 F (74 C) and "
                 "keeps the juices in. Thighs are far more forgiving if you'd rather skip the fuss."],
     "ask": "",
     "weight": 0.12},

    {"id": "food.whole_bird.done",
     "any": ["whole chicken", "whole chickens", "whole turkey", "whole bird", "roast chicken", "roasted chicken",
             "roasting a chicken", "roast turkey", "roasted turkey", "roasting a turkey", "thanksgiving turkey"],
     "also": [["done", "cooked", "ready", "cooked through", "finished"],
              ["tell", "know", "check", "without cutting", "thermometer", "how", "sure"]],
     "answers": ["Push an instant-read thermometer into the thickest part of the thigh without touching the bone: the "
                 "bird is done at 165 F (74 C). Without one, pierce the thigh and check that the juices run clear, "
                 "not pink, and that the leg wiggles loosely in its joint. Rest it 10 to 15 minutes before carving "
                 "so the juices settle."],
     "ask": "",
     "weight": 0.15},
    {"id": "food.vegetarian.protein",
     "any": ["vegetarian", "vegetarians", "vegan", "vegans", "plant based", "meatless", "no meat", "without meat",
             "do not eat meat", "stopped eating meat", "gave up meat", "quit meat"],
     "also": [["protein", "proteins"]],
     "not": ["dog", "dogs", "cat", "cats", "powder", "powders", "shake", "shakes"],
     "answers": ["Lentils, chickpeas and beans give about 15 to 18 g of protein a cooked cup, and tofu, tempeh and "
                 "edamame are just as good, with tempeh around 30 g a cup. If you eat dairy and eggs, Greek yogurt "
                 "(15 to 20 g a cup), cottage cheese and eggs (6 g each) make it easy, and quinoa, peanut butter, "
                 "nuts and seitan fill the gaps. Spread it over your meals rather than relying on one big serving."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.smoothie.frozen_fruit",
     "any": ["smoothie", "smoothies"],
     "also": [["frozen fruit", "frozen fruits", "frozen berries", "frozen banana", "frozen bananas", "frozen mango",
               "frozen"]],
     "not": ["thin", "watery", "runny", "thicken", "without yogurt", "no yogurt"],
     "answers": ["Yes, and it's often better: frozen fruit is picked ripe, costs less, and makes the smoothie thick "
                 "and cold without ice watering it down. Add the liquid first, then the frozen fruit, and use a "
                 "little more milk or juice than with fresh fruit so the blender can turn. Frozen banana chunks "
                 "give the creamiest result."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.drinks.fruit_vs_juice",
     "any": ["juice", "juices", "juicing"],
     "also": [["whole fruit", "eat fruit", "eating fruit", "eat the fruit", "fresh fruit", "the fruit itself",
               "fruit or", "or fruit", "fruit instead", "real fruit"],
              ["better", "healthier", "vs", "versus", "instead", "same", "as good"]],
     "answers": ["Eating the fruit is better: a whole orange or apple keeps its fiber, which slows the sugar down and "
                 "fills you up, while a glass of juice packs the sugar of three or four fruits with almost none of "
                 "the fiber. Juice still has vitamins, so a small glass is fine, but whole fruit is the better "
                 "habit."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.superfoods.worth",
     "any": ["superfood", "superfoods", "super food", "super foods"],
     "also": [["worth", "really", "actually", "hype", "overrated", "real", "money", "expensive", "need", "healthy",
               "healthier", "better"]],
     "answers": ["Mostly no: 'superfood' is a marketing word, not a nutrition category. Pricey picks like acai, goji "
                 "berries or chia are healthy, but everyday foods like blueberries, spinach, oats, beans, eggs, "
                 "frozen broccoli and canned salmon do just as much for a fraction of the price. A varied diet with "
                 "plenty of plants beats any single food."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.stir_fry.vegetables",
     "any": ["stir fry", "stir fries", "stir frying", "stir fried"],
     "also": [["vegetable", "vegetables", "veggies", "veg"],
              ["which", "what", "best", "good", "go", "use", "add", "put in", "kinds"]],
     "not": ["soggy", "sauce", "oil", "heat the pan", "hot enough", "crisp", "crispy"],
     "answers": ["Good stir-fry vegetables cook fast and stay crisp: broccoli, bell peppers, snap peas or snow peas, "
                 "carrots cut thin, bok choy, mushrooms, baby corn, zucchini and bean sprouts, with garlic, ginger "
                 "and scallions for flavor. Add the hard ones like carrots and broccoli first and the leafy or "
                 "tender ones in the last minute."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.roast_potatoes.parboil",
     "any": ["parboil", "parboiling", "parboiled", "par boil", "boil them first", "boil first", "boil before",
             "boil the potatoes first"],
     "also": [["roast", "roasting", "roasted", "oven", "potato", "potatoes"]],
     "answers": ["Yes, for the crispiest roast potatoes: boil the chunks in salted water for 7 to 10 minutes until "
                 "the edges soften, drain them, and shake them in the pot to rough up the outsides. Let them steam "
                 "dry for a few minutes, toss them in hot oil or fat, and roast at 425 F (220 C) for 40 to 50 "
                 "minutes, turning once."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.burgers.patties",
     "any": ["burger", "burgers", "patty", "patties", "hamburger", "hamburgers"],
     "also": [["thick", "thickness", "how big", "size", "flip", "flipping", "flip them", "press", "pressing",
               "smash", "dimple", "shape", "shaping", "form"]],
     "not": ["veggie burger", "veggie burgers", "bean burger", "black bean", "smash burger recipe", "restaurant",
             "order", "calories"],
     "answers": ["Make patties about 3/4 inch (2 cm) thick and a little wider than the bun, since they shrink, and "
                 "press a shallow dimple in the middle so they cook flat. Flip them only once, when they release "
                 "easily from the grate, after about 4 minutes, and don't press them down with the spatula: that "
                 "squeezes out the juices."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.desserts.no_chocolate",
     "any": ["not chocolate", "no chocolate", "without chocolate", "do not like chocolate", "does not like chocolate",
             "hate chocolate", "hates chocolate", "not into chocolate", "allergic to chocolate", "besides chocolate",
             "other than chocolate", "non chocolate", "not a chocolate", "not a fan of chocolate",
             "can not eat chocolate", "cannot eat chocolate", "can not have chocolate", "cannot have chocolate"],
     "also": [["dessert", "desserts", "sweet", "sweets", "treat", "treats", "cake", "cakes", "bake"]],
     "not": ["dog", "dogs", "cat", "cats"],
     "answers": ["Go fruity or creamy: lemon bars or a lemon tart, a berry pavlova, apple crisp, peach cobbler, "
                 "vanilla panna cotta, crème brûlée, carrot cake with cream cheese frosting, or a New York "
                 "cheesecake with a berry topping. Tart lemon and fresh fruit are the usual favorites with people "
                 "who skip chocolate."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.cookies.stay_soft",
     "any": ["cookie", "cookies"],
     "also": [["stay soft", "keep soft", "keep them soft", "stay fresh", "keep fresh", "keep them fresh", "store",
               "storing", "storage", "stale", "go hard", "goes hard", "get hard", "airtight", "tin", "container"]],
     "not": ["browser", "website", "websites", "web", "chrome", "safari", "firefox", "clear", "delete", "tracking",
             "privacy", "accept", "dough", "freeze", "freezing", "frozen", "store bought", "buy"],
     "answers": ["Keep them in an airtight container once they've cooled completely, and add a slice of bread: the "
                 "cookies draw moisture from it and stay soft for days (swap the bread when it goes hard). Store "
                 "crisp and soft cookies separately, since the soft ones make the crisp ones limp, and freeze any "
                 "you won't eat within 3 or 4 days."],
     "ask": "",
     "weight": 0.15},
]
