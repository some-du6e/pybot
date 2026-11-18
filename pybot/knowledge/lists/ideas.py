"""Ideas and activities: seasons, dates, weekends, parties, holidays and meals to cook."""

# "Inspiration for my winter wardrobe. Any ideas?" asks about clothes (knowledge/fashion/inspiration.py).
WARDROBE = ["wardrobe", "style", "styles", "stylish", "clothing", "dress", "dresses", "look", "looks"]

_BUDGET_MEALS = ("Cheap, filling meals are bean chili, lentil soup, pasta with tomato sauce and veggies, fried rice "
                 "with eggs, baked potatoes with toppings, homemade pizza, chicken thigh traybakes and oatmeal for "
                 "breakfast. Beans, rice, eggs, oats and frozen vegetables stretch any budget.")

LISTS = [
    # ---- seasonal activities
    {"id": "ideas.fall_activities",
     "any": ["activit*", "things to do", "thing to do", "ideas", "fun things", "traditions"],
     "also": [["fall", "autumn"]],
     "not": ["fashion", "wear", "outfit*", "color*", "colour*", "decor*", "recipe*", "food*", "dish*",
             "destination*", "getaway*", "travel*", "trip*", "vacation*"] + WARDROBE,
     "answers": ["Fun fall activities are apple picking, visiting a pumpkin patch and carving jack-o'-lanterns, "
                 "corn mazes and hayrides, leaf-peeping hikes, baking apple pie or pumpkin bread, a bonfire with "
                 "s'mores, a cozy movie night, and fall festivals or football games."]},
    {"id": "ideas.winter_activities",
     "any": ["activit*", "things to do", "thing to do", "ideas", "fun things"],
     "also": [["winter", "snow", "snowy", "cold days"]],
     "not": ["fashion", "wear", "outfit*", "clothes", "sport*", "color*", "decor*", "recipe*", "food*",
             "warm", "warmer", "sunny", "tropical", "destination*", "getaway*", "travel*", "trip*"] + WARDROBE,
     "answers": ["Fun winter activities are sledding, building a snowman, ice skating, skiing or snowshoeing, "
                 "baking cookies, a hot chocolate bar, holiday light tours, board game nights, cozy movie "
                 "marathons and a winter picnic by a fire. Even a short walk in the snow lifts the mood."]},
    {"id": "ideas.summer_activities",
     "any": ["activit*", "things to do", "thing to do", "ideas", "fun things", "bucket list"],
     "also": [["summer", "summertime", "hot day*", "school holidays", "summer break", "summer vacation"]],
     "not": ["fashion", "wear", "outfit*", "clothes", "color*", "decor*", "recipe*", "food*", "job*", "camp*",
             "destination*", "getaway*", "travel*", "abroad", "trip", "trips", "road trip*", "lake vacation*",
             "lake trip*", "lake getaway*", "beach vacation*", "beach trip*"] + WARDROBE,
     "answers": ["Fun summer activities are beach or lake days, picnics in the park, barbecues, swimming, bike "
                 "rides, camping, outdoor movies and concerts, berry picking, water balloon fights, stargazing and "
                 "homemade ice cream or popsicles. Early mornings and evenings are best for active plans."]},
    {"id": "ideas.spring_activities",
     "any": ["activit*", "things to do", "thing to do", "ideas", "fun things"],
     "also": [["spring", "springtime"]],
     "not": ["fashion", "wear", "outfit*", "clothes", "color*", "decor*", "clean*", "break",
             "destination*", "getaway*", "travel*", "trip*", "vacation*"] + WARDROBE,
     "answers": ["Fun spring activities are planting a garden, visiting a botanical garden or cherry blossoms, "
                 "hiking to see wildflowers, picnics, bike rides, farmers markets, flying a kite, birdwatching "
                 "and an Easter egg hunt. Spring cleaning and decluttering feel great too."]},
    {"id": "ideas.date_ideas",
     "any": ["date idea*", "date night idea*", "things to do on a date", "date night*", "dates", "date"],
     "also": [["date", "dates", "date night", "romantic", "girlfriend", "boyfriend", "wife", "husband",
               "partner", "anniversary"]],
     "not": ["movie*", "film*", "release date*", "up to date", "due date", "date of", "dates of"],
     "answers": ["Fun date ideas are cooking a new recipe together, a picnic in the park, a cooking or pottery "
                 "class, mini golf or bowling, a concert or comedy show, a scenic hike with a view, a wine or "
                 "coffee tasting, a museum night and stargazing. Trying something new together makes it "
                 "memorable."]},
    {"id": "ideas.weekend",
     "any": ["things to do", "thing to do", "activit*", "ideas", "fun things", "plans"],
     "also": [["weekend", "saturday", "sunday", "day off", "free day"]],
     "not": ["family", "kids", "children", "rain*", "weekend away", "destination*", "getaway*", "travel*", "trip*", "vacation*",
             "outfit*", "what to wear", "clothes", "clothing", "fashion"],  # "casual outfit ideas for the weekend"
     "answers": ["Fun weekend ideas are a hike or bike ride, a farmers market and brunch, a museum or gallery "
                 "visit, a day trip to a nearby town, trying a new recipe or restaurant, a movie or game night "
                 "with friends, a class like pottery or climbing, or a slow day with a good book."]},
    {"id": "ideas.party_food",
     "any": ["party food*", "finger food*", "appetizer*", "snack*", "food*", "dish*", "nibbles", "hors d'oeuvres"],
     "also": [["party", "parties", "gathering*", "get together", "potluck*", "game night", "guests", "crowd"]],
     "not": ["birthday cake*", "kid*", "child*", "super bowl", "game day"],
     "answers": ["Crowd-pleasing party foods are sliders, chicken wings, a cheese and charcuterie board, "
                 "caprese skewers, guacamole and salsa with chips, spinach-artichoke dip, deviled eggs, mini "
                 "quiches, pigs in a blanket and a big platter of cut fruit. Make-ahead dips and skewers free you "
                 "up to enjoy the party."]},
    {"id": "ideas.potluck",
     "any": ["dish*", "food*", "something to bring", "thing* to bring", "what to bring", "bring"],
     "also": [["potluck*", "bring a dish", "family gathering", "family reunion", "barbecue", "bbq", "cookout"]],
     "answers": ["Great dishes to bring to a potluck are pasta salad, a big green salad, baked mac and cheese, "
                 "chili or meatballs in a slow cooker, deviled eggs, a fruit platter, cornbread, brownies or "
                 "cookies. Dishes that travel well and taste good at room temperature are easiest."]},
    {"id": "ideas.thanksgiving",
     "any": ["dish*", "food*", "side*", "recipe*", "dessert*", "menu"],
     "also": [["thanksgiving"]],
     "answers": ["Classic Thanksgiving dishes are roast turkey, stuffing, mashed potatoes with gravy, cranberry "
                 "sauce, green bean casserole, sweet potato casserole, roasted Brussels sprouts, dinner rolls and "
                 "pumpkin, apple or pecan pie. Most sides can be made a day ahead."]},
    {"id": "ideas.christmas_food",
     "any": ["dish*", "food*", "recipe*", "dessert*", "treat*", "cookie*", "menu", "dinner*"],
     "also": [["christmas", "xmas", "holiday season", "festive"]],
     "answers": ["Classic Christmas foods are roast turkey or ham, prime rib, roast potatoes and vegetables, "
                 "stuffing, gingerbread cookies, sugar cookies, Christmas pudding or yule log, mince pies, eggnog "
                 "and hot chocolate. Baking cookies together is a favorite tradition."]},
    {"id": "ideas.halloween",
     "any": ["activit*", "things to do", "ideas", "fun things", "party idea*", "games"],
     "also": [["halloween"]],
     "not": ["costume*"],
     "answers": ["Fun Halloween ideas are carving pumpkins, trick-or-treating, a costume party, a scary movie "
                 "night, a haunted house or hayride, bobbing for apples, a mummy wrap race, decorating cookies "
                 "and making a spooky treat like caramel apples."]},
    {"id": "ideas.christmas_activities",
     "any": ["activit*", "things to do", "ideas", "fun things", "games"],
     "also": [["christmas", "xmas", "holiday season"]],
     "not": ["gift*", "present*", "food*", "dish*", "movie*", "film*", "song*", "tradition*"],
     "answers": ["Fun Christmas activities are decorating the tree, baking and decorating cookies, driving around "
                 "to see the lights, watching holiday movies, making gingerbread houses, ice skating, caroling, "
                 "a Secret Santa swap and volunteering or donating toys."]},
    {"id": "ideas.new_years",
     "any": ["activit*", "things to do", "ideas", "party idea*", "traditions", "resolution*", "goals"],
     "also": [["new year*"]],
     "not": ["chinese", "lunar"],
     "answers": ["Fun New Year's ideas are a party with a countdown and sparkling drinks, a game night, watching "
                 "fireworks, a cozy movie marathon, writing down highlights of the past year, and setting a few "
                 "resolutions. Popular resolutions are exercising more, eating better, saving money and reading "
                 "more."]},
    # ---- meals to cook
    {"id": "meals.quick_dinners",
     "any": ["meal*", "dinner*", "supper*", "recipe*", "dish*"],
     "also": [["quick", "easy", "fast", "simple", "weeknight*", "busy", "minute*", "lazy"]],
     "not": ["kid*", "child*", "family", "camp*", "breakfast*", "lunch*", "dessert*", "vegan*", "vegetarian*",
             "healthy", "healthier", "budget", "cheap", "baking", "cake*", "beginner*", "new to cooking",
             "learn to cook", "learning to cook", "first time cooking", "never cooked", "novice"],
     "answers": ["Quick dinners you can make in about 20 minutes are stir-fry with rice or noodles, pasta with "
                 "garlic, olive oil and veggies, quesadillas, omelets, fried rice, tacos, grain bowls with canned "
                 "beans, and a rotisserie chicken with a bagged salad. Keeping eggs, pasta and frozen veggies on "
                 "hand makes it easy."]},
    {"id": "meals.family_dinners",
     "any": ["meal*", "dinner*", "supper*", "recipe*", "dish*"],
     "also": [["family", "families", "kid*", "child*", "picky"]],
     "not": ["camp*", "breakfast*", "lunch*", "dessert*", "thanksgiving", "christmas", "budget", "cheap", "picnic*",
             "phone", "phones", "screens", "tablets", "devices", "glued to"],
     "answers": ["Family-friendly dinners are spaghetti bolognese, homemade pizza, tacos, chicken stir-fry, "
                 "baked salmon with potatoes, chili, sheet-pan fajitas and mac and cheese with peas. Letting kids "
                 "build their own tacos or pizzas gets picky eaters to try new things."]},
    {"id": "meals.budget",
     "any": ["meal*", "dinner*", "recipe*", "dish*", "food*"],
     "also": [["cheap", "budget", "affordable", "inexpensive", "low cost", "on a budget", "save money"]],
     "not": ["restaurant*", "eat out", "takeout", "dog*", "cat*", "pet*"],
     "answers": [_BUDGET_MEALS]},
    # "I cook for four on a tight budget. Any cheap options?": "options" names the meals only when the
    # message is about food, not "I need a new watch. Any cheap options?"
    {"id": "meals.budget_options",
     "any": ["option*"],
     "also": [["cheap", "budget", "affordable", "inexpensive", "low cost", "on a budget", "save money"],
              ["meal*", "dinner*", "lunch*", "breakfast*", "recipe*", "dish*", "food*", "cook*", "eat", "eating",
               "grocer*"]],
     "not": ["restaurant*", "eat out", "takeout", "dog*", "cat*", "pet*"],
     "answers": [_BUDGET_MEALS]},
    {"id": "meals.healthy_dinners",
     "any": ["meal*", "dinner*", "supper*", "recipe*", "dish*"],
     "also": [["healthy", "healthier", "nutritious", "light", "low calorie", "clean"]],
     "not": ["kid*", "child*", "breakfast*", "lunch*", "dessert*", "snack*", "dog*", "cat*", "pet*"],
     "answers": ["Healthy dinner ideas are baked salmon with roasted vegetables, chicken and veggie stir-fry with "
                 "brown rice, turkey chili, lentil curry, grain bowls with quinoa, greens and chickpeas, "
                 "sheet-pan chicken fajitas, and whole-wheat pasta with lots of vegetables. Fill half the plate "
                 "with vegetables."]},
    {"id": "meals.beginner_recipes",
     "any": ["recipe*", "dish*", "meal*", "things to cook", "things to make", "food*"],
     "also": [["beginner*", "learn to cook", "learning to cook", "new to cooking", "first time", "novice",
               "can not cook", "easy to make"]],
     "not": ["baking", "bake", "cake*", "bread*", "dessert*", "kid*", "child*"],
     "answers": ["Easy recipes for beginners are scrambled eggs or an omelet, pasta with tomato sauce, a "
                 "vegetable stir-fry with rice, sheet-pan chicken and vegetables, chili, tacos and a simple soup. "
                 "They teach the basic skills, chopping, sauteing, boiling and roasting, without much risk."]},
    {"id": "meals.baking_beginners",
     "any": ["recipe*", "thing* to bake", "baked goods", "baking project*", "bake", "baking", "dessert*", "treat*"],
     "also": [["beginner*", "easy", "simple", "first time", "new to baking", "start*", "learn*"]],
     "not": ["bread machine*"],
     "answers": ["Easy things to bake as a beginner are chocolate chip cookies, banana bread, brownies, muffins, "
                 "scones, a simple sponge or snack cake, and no-knead bread. Measure carefully (a kitchen scale "
                 "helps) and use room-temperature butter and eggs."]},
    {"id": "meals.chicken",
     "any": ["chicken dish*", "chicken recipe*", "chicken meal*", "ways to cook chicken", "chicken dinner*",
             "things to make with chicken", "dish*", "recipe*", "meal*"],
     "also": [["chicken"]],
     "not": ["soup", "pet*", "coop", "backyard", "safe*", "temperature*"],
     "answers": ["Popular chicken dishes are roast chicken with lemon and herbs, chicken parmesan, butter chicken, "
                 "chicken stir-fry, fajitas, chicken curry, fried chicken, chicken Caesar salad, chicken pot pie "
                 "and grilled chicken skewers. Thighs stay juicier than breasts and are hard to overcook."]},
    {"id": "meals.beef",
     "any": ["dish*", "recipe*", "meal*", "ways to cook"],
     "also": [["beef", "ground beef", "mince", "steak*"]],
     "not": ["side*"],
     "answers": ["Popular beef dishes are spaghetti bolognese, beef tacos, burgers, beef stew, chili, beef "
                 "stroganoff, lasagna, shepherd's or cottage pie, beef stir-fry with broccoli, and a pan-seared "
                 "steak. Ground beef is the most versatile for quick weeknight meals."]},
    {"id": "meals.seafood",
     "any": ["dish*", "recipe*", "meal*", "ways to cook"],
     "also": [["seafood", "fish", "salmon", "shrimp", "prawn*", "tuna", "cod"]],
     "not": ["pet*", "aquarium*", "tank*"],
     "answers": ["Popular seafood dishes are grilled or baked salmon, fish tacos, shrimp scampi, fish and chips, "
                 "paella, garlic butter shrimp, tuna steaks, clam chowder, sushi and seafood linguine. Salmon "
                 "baked at 200C (400F) for 12 to 15 minutes is the easiest start."]},
    {"id": "meals.potatoes",
     "any": ["dish*", "recipe*", "ways to cook", "ways to make", "things to make", "side*"],
     "also": [["potato*"]],
     "answers": ["Popular potato dishes are mashed potatoes, roast potatoes, baked potatoes with toppings, "
                 "French fries, potato salad, scalloped potatoes or gratin, hash browns, potato wedges, gnocchi "
                 "and potato soup. Roast potatoes get crispiest if you parboil them first."]},
    {"id": "meals.eggs",
     "any": ["dish*", "recipe*", "ways to cook", "ways to make", "things to make", "meal*"],
     "also": [["egg", "eggs"]],
     "not": ["easter", "egg hunt*", "dye*", "paint*"],
     "answers": ["Popular ways to cook eggs are scrambled, fried (sunny side up or over easy), boiled (soft or "
                 "hard), poached, as an omelet or frittata, shakshuka (eggs in spiced tomato sauce), eggs "
                 "Benedict, quiche and egg fried rice."]},
    {"id": "meals.rice",
     "any": ["dish*", "recipe*", "ways to cook", "ways to make", "things to make", "meal*"],
     "also": [["rice"]],
     "answers": ["Popular rice dishes are fried rice, risotto, paella, biryani, jambalaya, rice and beans, sushi, "
                 "stuffed peppers, chicken and rice soup, and rice pudding for dessert. Day-old cold rice makes "
                 "the best fried rice."]},
    {"id": "meals.slow_cooker",
     "any": ["recipe*", "meal*", "dish*", "dinner*", "things to make"],
     "also": [["slow cooker", "crock pot", "crockpot", "instant pot", "pressure cooker"]],
     "answers": ["Great slow cooker recipes are beef stew, chili, pulled pork, chicken tikka masala, white chicken "
                 "chili, pot roast with vegetables, black bean soup, carnitas and lentil curry. Brown the meat "
                 "first for deeper flavor, and add delicate vegetables near the end."]},
    {"id": "meals.air_fryer",
     "any": ["recipe*", "meal*", "dish*", "food*", "things to make", "things to cook"],
     "also": [["air fryer", "airfryer"]],
     "answers": ["Popular air fryer foods are chicken wings, crispy potatoes and fries, salmon fillets, chicken "
                 "thighs, roasted vegetables like broccoli and Brussels sprouts, frozen snacks, falafel, "
                 "reheated pizza and even cookies. Don't overcrowd the basket, and shake it halfway through."]},
    {"id": "meals.meal_prep",
     "any": ["meal prep*", "recipe*", "meal*", "dish*", "food*", "idea*"],
     "also": [["meal prep*", "prep ahead", "make ahead", "batch cook*", "for the week", "freezer"]],
     "answers": ["Great meal-prep dishes are chicken, rice and roasted vegetable bowls, turkey chili, burrito "
                 "bowls, pasta salad, overnight oats, egg muffins, lentil soup and sheet-pan sausage and veggies. "
                 "Cook two proteins and two grains on Sunday and mix them through the week."]},
    {"id": "meals.dips",
     "any": ["dip", "dips", "sauce*", "spread*"],
     "not": ["skinny", "chocolate", "pool", "hot tub", "stock*"],
     "answers": ["Popular dips are guacamole, salsa, hummus, spinach-artichoke dip, queso, French onion dip, "
                 "tzatziki, baba ganoush and buffalo chicken dip. Hummus and guacamole are the quickest to make "
                 "from scratch."]},
    {"id": "meals.grill_foods",
     "any": ["food*", "thing* to grill", "recipe*", "dish*", "meal*", "idea*"],
     "also": [["grill*", "barbecue*", "bbq", "cookout"]],
     "not": ["potluck*", "bring"],
     "answers": ["Popular foods to grill are burgers, hot dogs and sausages, steak, chicken thighs and wings, "
                 "ribs, salmon and shrimp skewers, corn on the cob, peppers, zucchini and halloumi, and even "
                 "pineapple or peaches for dessert."]},
    {"id": "meals.kid_meals",
     "any": ["meal*", "food*", "recipe*", "dish*", "dinner*", "snack*"],
     "also": [["picky eater*", "toddler*", "kid friendly", "for kids", "my kids", "children"]],
     "not": ["lunch*", "family", "pet*", "party", "parties"],
     "answers": ["Kid-friendly meals are mini pizzas on English muffins, chicken tenders baked in the oven, mac "
                 "and cheese with peas, quesadillas, pasta with meatballs, fish sticks, build-your-own tacos and "
                 "smoothies or yogurt parfaits. Serving one familiar food alongside a new one helps picky "
                 "eaters."]},
    {"id": "meals.gluten_free",
     "any": ["food*", "meal*", "recipe*", "option*", "snack*", "dish*", "alternative*"],
     "also": [["gluten free", "celiac", "gluten", "wheat free"]],
     "answers": ["Naturally gluten-free foods are rice, potatoes, corn, quinoa, oats labeled gluten-free, meat, "
                 "fish, eggs, dairy, beans, nuts, fruit and vegetables. Easy gluten-free meals are tacos on corn "
                 "tortillas, stir-fry with rice and tamari, baked potatoes, risotto and chili."]},
    {"id": "meals.dairy_free",
     "any": ["alternative*", "substitute*", "option*", "food*", "milk*"],
     "also": [["dairy free", "lactose", "non dairy", "plant milk*", "milk alternative*", "vegan milk"]],
     "answers": ["Popular dairy-free milks are oat milk (creamy and great in coffee), almond milk (light and low "
                 "calorie), soy milk (the most protein), coconut milk and cashew milk. For cheese and yogurt, try "
                 "coconut or almond yogurts, nutritional yeast for a cheesy flavor, and cashew-based cheeses."]},
    {"id": "meals.whole_grains",
     "any": ["whole grain*", "grains", "healthy carb*", "good carb*", "complex carb*"],
     "answers": ["Good whole grains are oats, brown rice, quinoa, whole-wheat bread and pasta, barley, bulgur, "
                 "farro, buckwheat and popcorn. Swapping white rice and bread for these adds fiber that keeps you "
                 "full longer."]},
    {"id": "meals.low_carb",
     "any": ["food*", "meal*", "recipe*", "snack*", "option*", "dish*"],
     "also": [["low carb", "keto", "ketogenic", "no carb", "carb free"]],
     "answers": ["Good low-carb foods are eggs, meat and fish, cheese, Greek yogurt, avocados, nuts and seeds, "
                 "olive oil, and non-starchy vegetables like leafy greens, broccoli, cauliflower, zucchini and "
                 "peppers. Easy meals: omelets, lettuce-wrap burgers, salmon with greens and cauliflower rice "
                 "bowls."]},
    {"id": "meals.dinner_ideas",
     "any": ["dinner*", "supper*", "for dinner", "evening meal*"],
     "not": ["party", "parties", "date", "romantic", "thanksgiving", "christmas", "family", "kid*", "child*",
             "healthy", "healthier", "cheap", "budget", "quick", "easy", "fast", "simple", "camp*"],
     "weight": -0.02,
     "answers": ["Easy dinner ideas are a stir-fry with rice, pasta with garlic, olive oil and vegetables, tacos, "
                 "sheet-pan chicken and veggies, homemade pizza, chili, salmon with roasted potatoes and a salad, "
                 "or breakfast for dinner with omelets. Pick one with what's already in your fridge."]},
]
