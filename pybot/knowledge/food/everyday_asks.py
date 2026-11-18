"""Everyday food asks that fell back or got a neighbouring topic: extreme couponing and coupon
stacking, a cheap lunch for the week, make-ahead breakfasts, meals with no cooking, iced tea, a bar
as a meal, what people eat for breakfast in another country, what to mix into burger meat, a
healthier homemade pizza, and foods for steady energy.

Each entry needs the food word plus a word for the ask, so the broad lists keep the broad asks.
"""

from ._shared import first

_COUNTRY_BREAKFAST = [
    (("spain", "spanish", "spaniards", "madrid", "barcelona"),
     "Spaniards keep breakfast light: a café con leche with toast rubbed with tomato and olive oil (pan con "
     "tomate), a croissant or a small sponge muffin called a magdalena, or churros dipped in thick hot chocolate "
     "on weekends. A bigger snack, often a slice of tortilla española or a small sandwich, follows around 11."),
    (("france", "french", "paris", "parisians"),
     "The French keep it simple and sweet: a croissant or pain au chocolat, or a tartine (a slice of baguette "
     "with butter and jam), with a café au lait or hot chocolate, sometimes in a bowl for dunking. Eggs and "
     "savory dishes are rare at breakfast and saved for brunch."),
    (("italy", "italian", "italians", "rome", "milan"),
     "Most Italians have a quick sweet breakfast standing at a bar: a cappuccino with a cornetto, the Italian "
     "croissant, often filled with jam or custard. At home it's biscotti or rusks with jam and coffee. Cappuccino "
     "is a morning drink; after about 11 Italians switch to espresso."),
    (("japan", "japanese", "tokyo"),
     "A traditional Japanese breakfast is a small savory meal: steamed rice, miso soup, grilled fish such as "
     "salmon, pickles, and often a rolled omelet (tamagoyaki) or natto (fermented soybeans). Many people now "
     "have toast and coffee on busy days, with the full spread on weekends or at hotels."),
    (("mexico", "mexican", "mexicans"),
     "Mexican breakfasts are hearty: chilaquiles (fried tortilla chips simmered in red or green salsa, topped "
     "with eggs, cream and cheese), huevos rancheros, eggs scrambled with chorizo, or tamales from a street cart, "
     "usually with coffee or atole. Sweet bread called pan dulce is the lighter option."),
    (("germany", "german", "germans", "berlin"),
     "Germans like a spread of fresh bread rolls (Brötchen) with butter, cheese, cold cuts, jam or honey, often "
     "with a soft-boiled egg and coffee. Muesli with yogurt is the lighter weekday version, and Sunday breakfast "
     "is a long, relaxed family meal."),
    (("china", "chinese", "beijing", "shanghai"),
     "Chinese breakfasts vary by region, but favorites are congee (rice porridge) with pickles or a salted egg, "
     "steamed buns (baozi), fried dough sticks (youtiao) dipped in warm soy milk, dumplings, or a savory crepe "
     "called jianbing from a street stall."),
    (("india", "indian", "indians"),
     "It depends on the region: in the south it's idli (steamed rice cakes) or dosa with sambar and coconut "
     "chutney; in the north, parathas (stuffed flatbreads) with yogurt and pickle; and poha (flattened rice with "
     "onion, peanuts and turmeric) is popular in the west. Most people drink chai with it."),
    (("turkey", "turkish", "istanbul"),
     "A Turkish breakfast (kahvaltı) is a big spread: white cheese, olives, tomatoes, cucumbers, honey with clotted "
     "cream, jams, eggs or menemen (eggs scrambled with tomato and peppers), and bread or simit, a sesame bread "
     "ring, all with small glasses of black tea."),
    (("netherlands", "dutch", "amsterdam"),
     "The Dutch eat bread for breakfast: slices with butter and cheese, or with hagelslag, the chocolate "
     "sprinkles that kids and adults both love, plus coffee or tea. Pancakes are saved for lunch or dinner."),
]

_COUNTRY_WORDS = sorted({p for phrases, _ in _COUNTRY_BREAKFAST for p in phrases})

_ICED_TEA = [
    (("herbal", "chamomile", "hibiscus", "peppermint", "mint", "rooibos", "fruit tea", "ginger"),
     "Steep twice the usual amount of herbal tea in just-boiled water for 5 to 10 minutes, then pour it over a "
     "glass packed with ice so it doesn't taste watery. Or cold-brew it: 4 to 6 tea bags in a quart (1 liter) of "
     "cold water in the fridge for 6 to 12 hours. Hibiscus, peppermint and rooibos are especially good iced, "
     "with a little honey or lemon."),
]

_ICED_TEA_DEFAULT = (
    "Brew it double strength: steep 4 to 6 black tea bags in 4 cups (1 liter) of just-boiled water for 4 to 5 "
    "minutes, stir in sugar while it's hot if you like it sweet, then add 4 cups of cold water and chill, or pour "
    "it over plenty of ice. Cold-brewing, 6 to 8 bags in 2 quarts of cold water in the fridge overnight, makes it "
    "smoother and never bitter.")

_VEG_MAINS = [
    (("vegan", "vegans", "plant based", "dairy free", "no dairy"),
     "Keep it fully plant-based: a black bean or three-bean chili, chickpea and spinach curry with rice, a tofu "
     "and vegetable stir-fry, lentil bolognese over pasta, or a lentil and walnut loaf with gravy. Beans, lentils, "
     "tofu and tempeh carry the protein, and nuts, seeds and avocado make the meal rich enough to keep everyone "
     "full."),
]

_VEG_MAINS_DEFAULT = (
    "Build them around beans, lentils, tofu or eggs: black bean chili topped with cheese and yogurt, lentil "
    "shepherd's pie, chickpea and spinach curry with rice, a tofu and vegetable stir-fry, bean and cheese "
    "enchiladas, or a mushroom and lentil bolognese. Pairing legumes with grains and a little dairy makes them as "
    "filling as a meat dish, at around 20 g of protein a serving.")

ENTRIES = [
    {"id": "food.coupons.extreme",
     "any": ["extreme couponing", "extreme coupon", "extreme couponer", "extreme couponers"],
     "answers": ["For most people, not the TV version: it takes hours a week of clipping, tracking sales and "
                 "stockpiling, and stores have since limited the stacking tricks those big hauls relied on. A light "
                 "version does pay off: load your store's digital coupons and match them with the weekly sale on "
                 "things you already buy, and you can save 10 to 20 percent in about 15 minutes a week."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.coupons.stacking",
     "any": ["stacking coupons", "stack coupons", "coupon stacking", "stacking", "stack", "combine coupons",
             "combining coupons"],
     "also": [["coupon", "coupons", "discount", "discounts", "offer", "offers", "deal", "deals", "rebate",
               "rebates", "sale", "sales"]],
     "not": ["percent", "off", "dishes", "plates", "wood", "firewood", "blocks", "tech stack", "pancakes", "chairs"],
     "answers": ["Stacking means using more than one discount on the same item: usually a manufacturer coupon plus "
                 "a store coupon on top of the sale price, then a cash-back app rebate after you pay. Most stores "
                 "accept one manufacturer and one store coupon per item, and the store's coupon policy, usually on "
                 "its website, spells out what it allows."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.lunch.cheap_week",
     "any": ["lunch", "lunches"],
     "also": [["cheap", "budget", "inexpensive", "affordable", "save money", "saving money", "frugal", "low cost",
               "on a budget", "cheaply"]],
     "not": ["near me", "restaurant", "restaurants", "eat out", "eating out", "order", "takeout", "delivery", "kid",
             "kids", "school", "toddler", "children"],
     "answers": ["Batch-cook one big, cheap base on Sunday and split it into five containers: a pot of chili or "
                 "lentil soup, chicken thighs with rice and roasted vegetables, or pasta salad with chickpeas, each "
                 "about $2 to $3 a serving. Add something fresh each day, like cheese, salsa, herbs or a piece of "
                 "fruit, and switch the base every week or two so it doesn't get boring."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.breakfast.make_ahead",
     "any": ["breakfast", "breakfasts"],
     "also": [["make ahead", "ahead of time", "the night before", "night before", "meal prep", "prep", "batch",
               "freezer", "grab and go", "busy mornings", "busy morning", "in advance", "for the week"]],
     "not": ["hotel", "restaurant", "kid", "kids", "school", "toddler", "dog", "dogs", "cat", "cats"],
     "answers": ["Overnight oats are the easiest: stir oats, milk and yogurt together in jars the night before and "
                 "add fruit in the morning. Egg muffins, whisked eggs with vegetables and cheese baked in a muffin "
                 "tin, keep 4 days in the fridge, and foil-wrapped breakfast burritos freeze for a month and reheat "
                 "in 2 minutes. Chia pudding and a tray of baked oatmeal work well too."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.meals.no_cook",
     "any": ["no cook", "no cooking required", "no cooking needed", "no cooking involved", "requires no cooking",
             "with no cooking", "needs no cooking", "without a stove", "no stove", "without using the stove",
             "do not want to cook", "too hot to cook", "do not feel like cooking", "without turning on the oven",
             "no oven"],
     "also": [["meal", "meals", "dinner", "dinners", "lunch", "lunches", "eat", "food", "idea", "ideas", "recipe",
               "recipes", "make"]],
     "not": ["dessert", "desserts", "cake", "cookies", "dog", "dogs", "cat", "cats", "camping", "baby", "toddler",
             "experience", "skills", "skill", "beginner", "learn", "picky", "plan", "planning", "different things",
             "separate meals"],
     "answers": ["A snack plate is the easiest: hummus, pita, cheese, olives, cucumber, tomatoes and fruit. Tuna or "
                 "chickpea salad in a wrap, a caprese salad with good bread, a rotisserie chicken salad, or a bean "
                 "salad with corn, tomatoes, avocado and lime all come together without turning on the stove."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.tea.iced",
     "any": ["iced tea", "iced teas", "iced herbal tea", "cold brew tea", "cold brewed tea", "cold brewing tea",
             "iced chamomile", "iced hibiscus", "iced peppermint", "sun tea", "sweet tea"],
     "also": [["make", "making", "how", "brew", "brewing", "recipe", "steep", "steeping"]],
     "not": ["bubble tea", "boba", "long island", "cocktail", "store bought", "brand", "brands", "calories"],
     "answers": [lambda turn, ctx: first(turn, _ICED_TEA, _ICED_TEA_DEFAULT)],
     "ask": "",
     "weight": 0.2},

    {"id": "food.bars.as_a_meal",
     "any": ["protein bar", "protein bars", "granola bar", "granola bars", "energy bar", "energy bars", "meal bar",
             "meal bars", "snack bar", "snack bars", "cereal bar", "cereal bars"],
     "also": [["meal replacement", "replace a meal", "replacing a meal", "instead of a meal", "instead of lunch",
               "instead of breakfast", "as a meal", "for a meal", "skip a meal", "replace lunch", "replace breakfast",
               "as breakfast", "as lunch", "for breakfast", "for lunch"]],
     "answers": ["Now and then, yes, but it's more a snack than a meal: most bars have 200 to 250 calories and little "
                 "fiber or vegetables, so you'll be hungry again soon. On a busy day pick one with at least 15 g of "
                 "protein and under 10 g of sugar, and add a piece of fruit or a yogurt to round it out."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.by_country",
     "any": _COUNTRY_WORDS,
     "also": [["breakfast", "breakfasts", "desayuno"],
              ["eat", "eats", "eaten", "have", "typical", "traditional", "usually", "what do", "like", "local"]],
     "not": ["hotel", "best place", "best places", "where to", "where can", "restaurant", "restaurants", "cafe",
             "cafes", "recipe", "recipes", "how do i make", "how to make", "turkey bacon", "turkey sausage",
             "ground turkey", "thanksgiving", "leftover", "leftovers", "roast", "deli", "french toast", "french press",
             "dutch baby", "dutch oven", "italian sausage", "shepherd", "dog", "dogs", "puppy", "cat", "cats"],
     "answers": [lambda turn, ctx: first(turn, _COUNTRY_BREAKFAST, _COUNTRY_BREAKFAST[0][1])],
     "ask": "",
     "weight": 0.2},

    {"id": "food.burgers.mix_ins",
     "any": ["burger", "burgers", "patty", "patties", "hamburger", "hamburgers", "burger meat"],
     "also": [["mix in", "mix into", "mixed in", "add to", "put in", "season", "seasoning", "seasonings", "spices",
               "binder", "breadcrumbs", "bread crumbs", "egg in", "an egg"]],
     "not": ["veggie burger", "veggie burgers", "bean burger", "restaurant", "order", "calories", "toppings"],
     "answers": ["For beef, less is more: 80/20 ground chuck needs only salt and pepper on the outside just before "
                 "cooking, because salt mixed in early makes burgers dense and springy. For extra flavor, work in a "
                 "little Worcestershire sauce, grated onion or garlic powder with a light hand. Leaner meat like "
                 "turkey stays juicier with an egg yolk or a spoonful of breadcrumbs soaked in milk."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.pizza.healthier_homemade",
     "any": ["pizza", "pizzas"],
     "also": [["healthier", "healthy", "lighter", "low calorie", "fewer calories", "less calories", "nutritious",
               "better for you"],
              ["homemade", "home made", "at home", "make", "making", "dough", "my own", "own pizza"]],
     "not": ["cauliflower", "frozen pizza", "frozen pizzas", "order", "delivery", "restaurant", "dominos",
             "pizza hut"],
     "answers": ["Start with the crust: a thin whole-wheat dough, or half whole-wheat flour, gives more fiber and "
                 "fewer calories than a thick white one. Spread a light layer of tomato sauce with no added sugar, use "
                 "about half the usual cheese (part-skim mozzarella plus a little Parmesan for flavor), and pile on "
                 "vegetables like peppers, mushrooms, spinach and onions. Chicken or turkey sausage is leaner than "
                 "pepperoni."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.energy.lasting",
     "any": ["energy", "energized", "energetic", "afternoon slump", "energy crash", "sugar crash"],
     "also": [["food", "foods", "eat", "eating", "snack", "snacks", "meal", "meals", "breakfast", "lunch", "diet"],
              ["lasting", "last", "all day", "steady", "sustained", "long lasting", "keep me going", "without crashing",
               "no crash", "slump", "boost", "more energy", "give you energy", "gives you energy", "give me energy",
               "best", "good for"]],
     "not": ["energy drink", "energy drinks", "red bull", "monster", "electricity", "solar", "renewable", "bill",
             "bills", "dog", "dogs", "cat", "cats", "puppy", "kitten", "energy bar", "energy bars", "calorie",
             "calories", "physics", "kinetic", "potential energy"],
     "answers": ["Pair slow carbs with protein, fat or fiber: oatmeal with nuts, eggs on whole-grain toast, Greek "
                 "yogurt with berries, brown rice or quinoa with beans or chicken, an apple with peanut butter, or a "
                 "handful of almonds. They release energy over hours, while sugary snacks and white bread spike and "
                 "crash. Drink enough water too, since mild dehydration feels a lot like tiredness."],
     "ask": "",
     "weight": 0.15},
    {"id": "food.drinks.low_sugar_juice",
     "any": ["juice", "juices"],
     "also": [["low sugar", "lower sugar", "lower in sugar", "less sugar", "least sugar", "low in sugar",
               "without much sugar", "sugar free", "cut back on sugar", "cutting back on sugar", "cut down on sugar",
               "cutting down on sugar", "not much sugar", "least sugary", "less sugary"],
              ["which", "what", "any", "best", "options", "kinds", "types", "pick", "picks", "recommend*",
               "suggest*", "naturally"]],
     "not": ["baby", "babies", "toddler", "dog", "dogs", "cat", "cats", "recipe", "recipes", "juicer", "juicers"],
     "answers": ["Vegetable juices are the lowest: tomato or mixed vegetable juice has about 6 to 10 g of sugar a "
                 "cup, against 20 to 35 g for orange, apple or grape. Celery, cucumber and green juices made mostly "
                 "of spinach or kale with just a little apple are low too. Or keep the flavor with a fraction of the "
                 "sugar: a splash of juice in sparkling water, or water with lemon or lime."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.vegetarian.filling_mains",
     "any": ["vegetarian", "vegetarians", "vegan", "vegans", "plant based", "meatless", "went vegetarian",
             "gone vegetarian", "going vegetarian"],
     "also": [["main", "mains", "main dish", "main dishes", "main course", "dinner", "dinners", "meal", "meals", "dish",
               "dishes"],
              ["protein", "filling", "hearty", "full", "keep us full", "keep me full", "satisfying", "meat eater",
               "meat eaters", "meat lover", "meat lovers", "substantial"]],
     "not": ["dog", "dogs", "cat", "cats", "restaurant", "restaurants", "order", "powder", "shake", "shakes",
             "thanksgiving", "christmas", "holiday", "holidays", "festive", "easter", "passover", "hanukkah"],
     "answers": [lambda turn, ctx: first(turn, _VEG_MAINS, _VEG_MAINS_DEFAULT)],
     "ask": "",
     "weight": 0.2},

    {"id": "food.stir_fry.soggy",
     "any": ["stir fry", "stir fries", "stir fried", "stir frying"],
     "also": [["soggy", "mushy", "limp", "watery", "steamed", "steaming", "not crisp", "not crispy", "go soft",
               "goes soft", "turn soft", "end up soft", "wet"]],
     "answers": ["Soggy stir-fry means the vegetables steamed instead of searing. Get the pan smoking hot before the "
                 "oil goes in, cook in small batches so it stays hot, and dry the vegetables well after washing. Add "
                 "dense ones like carrots and broccoli first and quick ones like peppers and snap peas later, and "
                 "pour in the sauce only in the last minute."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.tacos.beyond_ground_beef",
     "any": ["taco", "tacos"],
     "also": [["beyond ground beef", "besides ground beef", "other than ground beef", "instead of ground beef",
               "not ground beef", "no ground beef", "without ground beef", "traditional", "authentic",
               "real mexican", "street taco", "street tacos", "beyond beef", "besides beef", "other than beef"],
              ["filling", "fillings", "meat", "meats", "protein", "proteins", "make", "try", "serve", "ideas",
               "options", "kinds", "types", "what"]],
     "not": ["topping", "toppings", "salsa", "seasoning", "taco bell", "shell", "shells", "tuesday", "calories",
             "restaurant", "restaurants", "truck", "near me"],
     "answers": ["Go for the classics from Mexico: carnitas (pork slow-cooked until the edges crisp), al pastor "
                 "(chili-marinated pork with pineapple), carne asada (grilled marinated steak), chicken tinga in a "
                 "smoky chipotle-tomato sauce, and battered fish or grilled shrimp with cabbage slaw. For a vegetarian "
                 "option, try roasted sweet potato with black beans. Serve them on warm corn tortillas with onion, "
                 "cilantro and lime."],
     "ask": "",
     "weight": 0.15},
    {"id": "food.potatoes.cold_start",
     "any": ["potato", "potatoes"],
     "also": [["cold water", "boiling water", "cold or boiling", "start in cold", "already boiling", "water boils",
               "start them", "put them in"]],
     "not": ["peel", "peeling", "mash", "mashed", "how long", "salt", "salted"],
     "answers": ["Start them in cold, salted water and bring it to a boil together: the outside and the center then "
                 "cook at the same pace, so they don't go mushy outside while the middle is still hard. Dropping "
                 "potatoes into water that's already boiling only works for small new potatoes or chunks you'll "
                 "mash anyway."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.smoothie.combos",
     "any": ["smoothie", "smoothies"],
     "also": [["go well together", "go together", "goes well", "combo", "combos", "combination", "combinations",
               "pair", "pairs", "pairing", "pairings", "mix and match", "match"]],
     "answers": ["Combos that always work: strawberry and banana, mango and pineapple with coconut milk, blueberry "
                 "with banana and oats, peach and raspberry, and spinach with pineapple and banana for a mild green "
                 "one. A good rule is one creamy fruit, like banana, mango or avocado, plus one bright or tart one, "
                 "like berries, pineapple or citrus."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.seasonal.cheaper",
     "any": ["in season", "seasonal produce", "seasonal fruit", "seasonal fruits", "seasonal vegetables"],
     "also": [["cheaper", "cheap", "save money", "saving money", "less expensive", "lower price", "lower prices",
               "cost less", "costs less", "price", "prices", "worth it"]],
     "not": ["allerg*", "pollen", "flu", "fashion", "wear", "clothes", "flights", "hotel", "hotels", "travel"],
     "answers": ["Usually, yes: when a fruit or vegetable is in season locally there's more of it and it travels "
                 "less, so prices often drop by a third or more, and it tastes better too. Watch for big displays "
                 "and weekly sales on what's at its peak, like berries in early summer or apples in fall, and freeze "
                 "the extras."],
     "ask": "",
     "weight": 0.15},
]
