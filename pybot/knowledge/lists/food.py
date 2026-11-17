"""Food and drink: dishes, cuisines, drinks, snacks and healthy foods."""

_HEALTHY = ["healthy", "healthier", "healthiest", "nutritious", "nutrient*", "balanced diet", "good for me",
            "good for you", "eat better", "eat well", "eating well", "eat clean*", "low calorie", "wholesome"]

LISTS = [
    {"id": "food.breakfast",
     "any": ["breakfast*", "brunch*"],
     "not": ["cereal*", "granola", "muesli"],
     "answers": ["Popular breakfast foods include eggs (scrambled, fried or in an omelet), pancakes and "
                 "waffles, oatmeal, yogurt with granola and fruit, avocado toast, bacon or sausage, and "
                 "breakfast burritos. For something quick and filling, Greek yogurt with berries or peanut "
                 "butter on whole-grain toast is hard to beat."]},
    {"id": "food.breakfast_healthy",
     "any": ["breakfast*"],
     "also": [_HEALTHY + ["protein", "diet", "weight", "energy"]],
     "answers": ["Good healthy breakfasts are oatmeal topped with fruit and nuts, Greek yogurt with berries, "
                 "eggs with whole-grain toast, a veggie omelet, chia pudding, and a smoothie with spinach, "
                 "banana and yogurt. Aim for some protein and fiber, which keep you full until lunch."]},
    {"id": "food.cakes",
     "any": ["cake", "cakes", "types of cake*", "kinds of cake*"],
     "not": ["ingredient*", "decorat*", "frosting*", "icing*", "pan", "pans", "pancake*", "cupcake*"],
     "answers": ["Popular cakes include chocolate cake, red velvet, carrot cake with cream cheese frosting, "
                 "cheesecake, lemon drizzle, Victoria sponge, tiramisu and Black Forest cake. For a "
                 "crowd-pleaser you can't go wrong with chocolate or carrot cake."]},
    {"id": "food.cake_ingredients",
     "any": ["ingredient*", "what i need", "need to make"],
     "also": [["cake", "cakes", "sponge"]],
     "answers": ["A basic cake needs flour, sugar, eggs, butter or oil, a raising agent like baking powder, a "
                 "pinch of salt and usually milk and vanilla. A classic sponge is equal weights of butter, "
                 "sugar, eggs and self-raising flour, so it's easy to scale up or down."]},
    {"id": "food.cupcakes",
     "any": ["cupcake*"],
     "answers": ["Favorite cupcake flavors are vanilla with buttercream, chocolate, red velvet with cream "
                 "cheese frosting, lemon, salted caramel, strawberry, cookies and cream, and carrot cake. "
                 "Vanilla and chocolate are the easiest bases to dress up with sprinkles or fruit."]},
    {"id": "food.desserts",
     "any": ["dessert*", "sweet treat*", "sweets", "something sweet", "pudding*"],
     "not": ["fruit*", "berry", "berries", "healthy", "healthier", "low sugar", "vegan", "christmas", "no bake"],
     "answers": ["Popular desserts include ice cream, chocolate brownies, cheesecake, apple pie, tiramisu, "
                 "chocolate chip cookies, creme brulee and chocolate lava cake. If you want something quick to "
                 "make, brownies or a no-bake cheesecake are easy wins."]},
    {"id": "food.fruit_desserts",
     "any": ["dessert*", "sweet treat*", "pudding*", "treat*"],
     "also": [["fruit*", "berry", "berries", "apple*", "peach*", "lemon*", "strawberr*"]],
     "answers": ["Fruit desserts people love include apple pie or apple crumble, strawberry shortcake, peach "
                 "cobbler, lemon tart, banana bread, pavlova topped with berries, fruit sorbet and "
                 "chocolate-dipped strawberries. A crumble is the easiest: fruit topped with a butter, flour "
                 "and oat crumb."]},
    {"id": "food.healthy_desserts",
     "any": ["dessert*", "sweet treat*", "sweets", "something sweet", "treat*"],
     "also": [_HEALTHY + ["low sugar", "less sugar", "guilt free", "diet"]],
     "answers": ["Healthier desserts include Greek yogurt with honey and berries, dark chocolate (70% or more), "
                 "baked apples with cinnamon, banana 'nice cream' made from frozen bananas, chia pudding, "
                 "frozen grapes and fruit with a little whipped cream. They satisfy a sweet tooth with far "
                 "less sugar."]},
    {"id": "food.ice_cream",
     "any": ["ice cream*", "gelato*"],
     "answers": ["The most popular ice cream flavors are vanilla, chocolate, cookies and cream, mint chocolate "
                 "chip, strawberry, cookie dough, butter pecan and salted caramel. Vanilla is the all-time "
                 "best seller, mostly because it goes with everything."]},
    {"id": "food.cookies",
     "any": ["cookie*", "biscuit*"],
     "not": ["browser", "internet", "website*", "data"],
     "answers": ["Popular cookies include chocolate chip, oatmeal raisin, peanut butter, snickerdoodles, sugar "
                 "cookies, shortbread, double chocolate and macarons. Chocolate chip is the all-time favorite "
                 "and an easy first bake."]},
    {"id": "food.pastries",
     "any": ["pastr*"],
     "answers": ["Popular pastries include croissants, pain au chocolat, Danish pastries, cinnamon rolls, "
                 "eclairs, cream puffs, baklava and apple turnovers. A good bakery croissant, flaky outside "
                 "and soft inside, is the classic to judge the rest by."]},
    {"id": "food.breads",
     "any": ["bread", "breads", "types of bread*", "loaf", "loaves"],
     "not": ["banana bread", "bread maker*", "machine*"],
     "answers": ["Popular breads include sourdough, baguette, whole wheat, rye, ciabatta, brioche, focaccia, "
                 "pita and naan. Sourdough is loved for its tangy flavor, and focaccia is one of the easiest "
                 "breads to bake at home."]},
    {"id": "food.juices",
     "any": ["juice*"],
     "answers": ["Popular juices are orange, apple, grape, cranberry, pineapple and tomato, plus fresh blends "
                 "like carrot-apple-ginger or a green juice with spinach, cucumber and apple. Orange juice is "
                 "the classic, but it is high in sugar, so a splash of sparkling water makes a lighter drink."]},
    {"id": "food.smoothies",
     "any": ["smoothie*"],
     "answers": ["The most popular smoothie fruits are bananas (for creaminess), strawberries, blueberries, "
                 "mango, pineapple and peaches, and frozen fruit makes it thick without ice. A classic combo "
                 "is banana, strawberries and yogurt; add a handful of spinach for a green smoothie you'll "
                 "barely taste."]},
    {"id": "food.herbal_teas",
     "any": ["herbal tea*", "herb tea*", "tisane*", "caffeine free tea*", "decaf tea*", "herbal infusion*"],
     "answers": ["Popular herbal teas are chamomile (calming before bed), peppermint (good for digestion), "
                 "ginger (warming and settles the stomach), rooibos (naturally sweet and caffeine-free), "
                 "hibiscus (tart and fruity) and lemon balm. Chamomile and peppermint are the easiest to love "
                 "if you're new to herbal tea."]},
    {"id": "food.teas",
     "any": ["tea", "teas", "types of tea", "kinds of tea"],
     "not": ["herbal", "party", "parties", "tea towel*", "iced tea brand*"],
     "answers": ["The main types of tea are black (English Breakfast, Earl Grey, Assam), green (sencha, "
                 "matcha), white, oolong and pu-erh, all from the same Camellia sinensis plant, plus "
                 "caffeine-free herbal teas like chamomile and peppermint. Green tea is lighter and grassy, "
                 "while black tea is stronger and pairs well with milk."]},
    {"id": "food.coffee_drinks",
     "any": ["coffee*", "espresso drink*", "cafe drink*", "coffee shop drink*"],
     "not": ["maker*", "machine*", "grinder*", "table*", "shop near*", "brand*", "bean*", "roast*"],
     "answers": ["Popular coffee drinks are espresso, americano (espresso and hot water), cappuccino (espresso, "
                 "steamed milk and thick foam), latte (more milk, less foam), flat white, mocha (with "
                 "chocolate), macchiato and cold brew. A latte is the gentlest start if you're new to "
                 "coffee."]},
    {"id": "food.cocktails",
     "any": ["cocktail*", "mixed drink*", "alcoholic drink*"],
     "answers": ["Classic cocktails include the margarita, mojito, old fashioned, martini, pina colada, "
                 "cosmopolitan, Moscow mule, negroni and Aperol spritz. A mojito or margarita is easy to make "
                 "at home with just a few ingredients."]},
    {"id": "food.mocktails",
     "any": ["mocktail*", "non alcoholic drink*", "alcohol free drink*", "virgin drink*", "drinks without alcohol"],
     "answers": ["Popular mocktails are the virgin mojito (lime, mint, sugar and soda water), Shirley Temple, "
                 "virgin pina colada, sparkling lemonade, cucumber-mint cooler, and the Arnold Palmer (half "
                 "iced tea, half lemonade). Serve them in nice glasses with lots of ice and fresh garnish."]},
    {"id": "food.drinks",
     "any": ["drink*", "beverage*"],
     "not": ["energy drink*", "alcohol*", "cocktail*", "sleep*", "bed*", "night", "sport*", "protein*",
             "drinking water", "how much"],
     "weight": -0.03,
     "answers": ["Popular drinks include coffee drinks like lattes and cold brew, iced tea, lemonade, fruit "
                 "smoothies, sparkling water with fruit, hot chocolate and bubble tea. For something healthy "
                 "and refreshing, try water infused with cucumber and mint or a homemade iced green tea."]},
    {"id": "food.cuisines",
     "any": ["cuisine*", "type of food", "types of food", "kinds of food", "foods from around the world",
             "international food*", "world food*", "ethnic food*", "food culture*"],
     "not": ["spanish", "spain", "italian", "italy", "mexican", "mexico", "japanese", "japan", "chinese",
             "china", "indian", "india", "thai", "thailand", "french", "france", "greek", "greece", "korean",
             "korea", "vietnam*", "dog", "cat", "pet*"],
     "answers": ["Some of the world's best-loved cuisines are Italian (pasta, pizza), Chinese (dumplings, "
                 "stir-fries), Mexican (tacos, enchiladas), Japanese (sushi, ramen), Indian (curries, "
                 "biryani), Thai (pad thai, green curry) and French (croissants, coq au vin). Italian and "
                 "Mexican usually top the lists worldwide."]},
    {"id": "food.spanish",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "tapas", "thing* to eat", "eat"],
     "also": [["spanish", "spain", "madrid", "barcelona", "seville"]],
     "answers": ["Paella is Spain's most famous dish: saffron rice cooked with seafood, chicken or rabbit. "
                 "Other favorites are tortilla espanola (potato omelet), gazpacho (cold tomato soup), patatas "
                 "bravas, croquetas, jamon iberico and churros with hot chocolate. Ordering a few tapas to "
                 "share is the best way to try them."]},
    {"id": "food.italian",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat"],
     "also": [["italian", "italy", "rome", "florence", "venice", "naples", "milan", "sicily", "tuscany"]],
     "answers": ["Classic Italian dishes include pizza Margherita (from Naples), spaghetti carbonara, lasagna, "
                 "risotto alla milanese, ossobuco, gnocchi, bruschetta and tiramisu or gelato for dessert. "
                 "Each region has its own specialties, like pesto in Genoa and cacio e pepe in Rome."]},
    {"id": "food.mexican",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat"],
     "also": [["mexican", "mexico", "tex mex", "cancun", "oaxaca"]],
     "answers": ["Popular Mexican dishes are tacos (al pastor is a favorite), enchiladas, tamales, chiles "
                 "rellenos, mole poblano, pozole, quesadillas and guacamole with chips. For dessert, try "
                 "churros or tres leches cake."]},
    {"id": "food.japanese",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat"],
     "also": [["japanese", "japan", "tokyo", "kyoto", "osaka"]],
     "answers": ["Must-try Japanese foods are sushi and sashimi, ramen, tempura, udon and soba noodles, "
                 "okonomiyaki (savory pancake), takoyaki (octopus balls), yakitori and katsu curry. In Japan, "
                 "convenience-store onigiri and department-store food halls are great cheap treats too."]},
    {"id": "food.chinese",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat"],
     "also": [["chinese", "china", "beijing", "shanghai", "cantonese", "sichuan"]],
     "answers": ["Popular Chinese dishes include Peking duck, dumplings (jiaozi), xiaolongbao soup dumplings, "
                 "kung pao chicken, mapo tofu, sweet and sour pork, chow mein, hot pot and dim sum. Sichuan "
                 "food is famously spicy, while Cantonese dishes are milder."]},
    {"id": "food.indian",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat", "curr*"],
     "also": [["indian", "india", "delhi", "mumbai", "punjabi"]],
     "answers": ["Popular Indian dishes are butter chicken, chicken tikka masala, biryani, palak paneer, chana "
                 "masala, dal, samosas, dosa and naan bread. If you're new to Indian food, butter chicken or "
                 "a korma is mild and creamy."]},
    {"id": "food.thai",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat"],
     "also": [["thai", "thailand", "bangkok", "phuket"]],
     "answers": ["Popular Thai dishes are pad thai, green and red curry, tom yum soup, massaman curry, som tam "
                 "(papaya salad), pad see ew and mango sticky rice for dessert. Pad thai and massaman curry "
                 "are the mildest places to start."]},
    {"id": "food.french",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat"],
     "also": [["french", "france", "paris", "lyon", "provence"]],
     "not": ["fries", "toast"],
     "answers": ["Classic French dishes include coq au vin, beef bourguignon, ratatouille, croque monsieur, "
                 "quiche Lorraine, bouillabaisse, French onion soup and crepes, with croissants and macarons "
                 "from the bakery. A simple steak frites in a bistro is a must."]},
    {"id": "food.greek",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat"],
     "also": [["greek", "greece", "athens", "santorini", "crete"]],
     "not": ["yogurt"],
     "answers": ["Popular Greek dishes are moussaka, souvlaki, gyros, Greek salad with feta, spanakopita "
                 "(spinach pie), dolmades (stuffed vine leaves), tzatziki and baklava. Grilled fish by the sea "
                 "is a highlight on the islands."]},
    {"id": "food.korean",
     "any": ["dish*", "food*", "cuisine*", "meal*", "recipe*", "thing* to eat", "eat"],
     "also": [["korean", "korea", "seoul"]],
     "answers": ["Popular Korean dishes are bibimbap (rice bowl with vegetables and egg), Korean barbecue like "
                 "bulgogi and samgyeopsal, kimchi, tteokbokki (spicy rice cakes), japchae (glass noodles), "
                 "Korean fried chicken and kimchi jjigae stew."]},
    {"id": "food.american",
     "any": ["dish*", "food*", "cuisine*", "meal*", "thing* to eat"],
     "also": [["american", "america", "usa", "united states"]],
     "not": ["latin america*", "south america*", "central america*", "mexican", "native american"],
     "answers": ["Classic American foods include burgers, hot dogs, barbecue ribs and brisket, fried chicken, "
                 "mac and cheese, clam chowder, buffalo wings, apple pie and chocolate chip cookies. Regional "
                 "favorites are New York pizza, Philly cheesesteaks and Texas barbecue."]},
    {"id": "food.street_food",
     "any": ["street food*", "food truck*", "street snack*"],
     "answers": ["Famous street foods include tacos in Mexico, banh mi in Vietnam, pad thai in Bangkok, falafel "
                 "and shawarma in the Middle East, crepes in Paris, hot dogs and pretzels in New York, and "
                 "takoyaki in Japan. Follow the longest line of locals for the best stall."]},
    {"id": "food.restaurants",
     "any": ["restaurant*", "place to eat", "places to eat", "eatery", "eateries", "dining option*"],
     "answers": ["Common types of restaurants are fast food (burgers, fried chicken), fast casual (order at the "
                 "counter, like Chipotle), casual dining (family chains and diners), fine dining, cafes and "
                 "bistros, buffets, and cuisine-specific spots like Italian, Mexican, Chinese, Thai or "
                 "Indian. Food trucks and food halls are great for trying lots of things cheaply."]},
    {"id": "food.pizza",
     "any": ["pizza*"],
     "not": _HEALTHY + ["alternative*", "lighter", "low carb", "keto", "gluten free"],
     "answers": ["The most popular pizzas are Margherita, pepperoni, Hawaiian (ham and pineapple), BBQ "
                 "chicken, meat lovers, veggie supreme and four cheese. Favorite toppings are pepperoni, "
                 "mushrooms, onions, sausage, bacon, olives and green peppers."]},
    {"id": "food.pizza_healthy",
     "any": ["pizza*"],
     "also": [_HEALTHY + ["alternative*", "lighter", "low carb", "keto", "gluten free", "instead of"]],
     "answers": ["Healthier pizza options include a thin whole-wheat crust, cauliflower crust, flatbread or pita "
                 "pizzas, or portobello mushroom caps as the base. Load it with vegetables, use less cheese or "
                 "part-skim mozzarella, and choose lean toppings like grilled chicken instead of pepperoni."]},
    {"id": "food.pasta",
     "any": ["pasta*"],
     "not": ["ramen", "instant"],
     "answers": ["Popular pasta shapes are spaghetti, penne, fusilli, rigatoni, farfalle (bow ties), "
                 "linguine, fettuccine and orzo. Long thin pasta suits oily or light tomato sauces, while "
                 "tubes and twists like penne and fusilli hold chunky or creamy sauces better."]},
    {"id": "food.pasta_dishes",
     "any": ["pasta dish*", "pasta recipe*", "pasta meal*"],
     "answers": ["Favorite pasta dishes include spaghetti bolognese, carbonara, lasagna, fettuccine Alfredo, "
                 "penne arrabbiata, pesto pasta, cacio e pepe and mac and cheese. Carbonara and pesto pasta "
                 "take under 20 minutes."]},
    {"id": "food.cheeses",
     "any": ["cheese", "cheeses", "types of cheese"],
     "not": ["mac and cheese", "grilled cheese", "macaroni"],
     "answers": ["Popular cheeses include cheddar, mozzarella, Parmesan, brie, gouda, feta, Swiss, blue cheese "
                 "and goat cheese. For a cheese board, pick one soft (brie), one hard (aged cheddar or "
                 "manchego) and one blue for variety."]},
    {"id": "food.sandwiches",
     "any": ["sandwich*"],
     "answers": ["Classic sandwiches include the BLT, grilled cheese, club sandwich, turkey and Swiss, Reuben, "
                 "tuna melt, Philly cheesesteak, the Cuban and banh mi. For packed lunches, turkey and cheese "
                 "or chicken salad travel well."]},
    {"id": "food.soups",
     "any": ["soup*", "stew*"],
     "answers": ["Popular soups include chicken noodle, tomato, minestrone, French onion, clam chowder, "
                 "butternut squash, lentil and miso soup. Tomato soup with a grilled cheese sandwich is the "
                 "classic comfort combo."]},
    {"id": "food.salads",
     "any": ["salad*"],
     "answers": ["Popular salads include Caesar, Greek, Cobb, caprese, garden salad, Waldorf, Nicoise and "
                 "quinoa or grain salads. Adding a protein like grilled chicken, chickpeas or salmon turns any "
                 "of them into a full meal."]},
    {"id": "food.comfort_food",
     "any": ["comfort food*", "comfort meal*", "comfort dish*", "cozy meal*", "cozy food*"],
     "answers": ["Classic comfort foods include mac and cheese, mashed potatoes, chicken noodle soup, grilled "
                 "cheese with tomato soup, lasagna, meatloaf, chili and pot pie. On a cold night, a big bowl of "
                 "chili or a chicken pot pie is hard to beat."]},
    {"id": "food.snacks",
     "any": ["snack*", "munchies", "nibbles"],
     "not": _HEALTHY + ["dog*", "cat*", "pet*", "puppy", "kitten*", "protein", "diabet*"],
     "answers": ["Popular snacks include popcorn, chips and salsa, pretzels, cheese and crackers, trail mix, "
                 "fruit, granola bars and hummus with veggie sticks. For something healthier that still "
                 "fills you up, try apple slices with peanut butter or Greek yogurt with berries."]},
    {"id": "food.healthy_snacks",
     "any": ["snack*"],
     "also": [_HEALTHY + ["diet", "weight", "protein", "low sugar", "work", "school", "office"]],
     "not": ["dog*", "cat*", "pet*", "puppy", "kitten*"],
     "answers": ["Good healthy snacks are apple slices with peanut butter, Greek yogurt with berries, a handful "
                 "of almonds, hummus with carrot and cucumber sticks, hard-boiled eggs, air-popped popcorn, "
                 "and cheese with whole-grain crackers. Pairing protein with fiber keeps you full longer."]},
    {"id": "food.healthy_foods",
     "any": ["food*", "things to eat", "things i should eat", "superfood*", "what to eat"],
     "also": [_HEALTHY + ["diet", "health"]],
     "not": ["dog*", "cat*", "pet*", "puppy", "kitten*", "baby", "babies", "breakfast*", "snack*", "fast food*"],
     "weight": -0.03,
     "answers": ["Some of the most nutritious foods are leafy greens like spinach and kale, berries, salmon and "
                 "other oily fish, eggs, beans and lentils, nuts and seeds, sweet potatoes, broccoli, oats and "
                 "Greek yogurt. Building meals around vegetables, a lean protein and a whole grain covers the "
                 "basics of a balanced diet."]},
    {"id": "food.fruits",
     "any": ["fruit", "fruits"],
     "not": ["smoothie*", "dessert*", "tree*", "grow*", "dog*", "cat*", "pet*", "fly", "flies"],
     "answers": ["Some of the healthiest fruits are berries (blueberries, strawberries, raspberries), apples, "
                 "bananas, oranges, kiwis, avocados, grapes and pomegranates. Eating a mix of colors gives you "
                 "the widest range of vitamins and antioxidants."]},
    {"id": "food.vegetables",
     "any": ["vegetable*", "veggie*", "greens"],
     "not": ["grow*", "garden*", "plant*", "dog*", "cat*", "pet*"],
     "answers": ["Some of the most nutritious vegetables are spinach, kale, broccoli, carrots, sweet potatoes, "
                 "bell peppers, Brussels sprouts and tomatoes. Roasting them with olive oil and a pinch of salt "
                 "is the easiest way to make them taste great."]},
    {"id": "food.vegetarian",
     "any": ["vegetarian*", "meatless", "meat free", "plant based", "veggie main*", "veggie meal*"],
     "not": ["vegan*"],
     "answers": ["Popular vegetarian mains include vegetable lasagna, mushroom risotto, chickpea curry, black "
                 "bean burgers, eggplant parmesan, tofu stir-fry and stuffed peppers. Lentil bolognese and "
                 "halloumi fajitas are hearty enough that meat-eaters love them too."]},
    {"id": "food.vegan",
     "any": ["vegan*"],
     "answers": ["Popular vegan dishes include chickpea curry, lentil soup, tofu stir-fry, black bean tacos, "
                 "vegetable chili, falafel wraps, pasta with roasted vegetables and peanut noodles. Beans, "
                 "lentils, tofu and nuts give you plenty of protein."]},
    {"id": "food.proteins",
     "any": ["protein*", "source* of protein", "protein source*", "high protein food*"],
     "not": ["powder*", "shake*", "bar", "bars", "dog*", "cat*", "pet*", "cell*", "dna", "vegetarian*", "vegan*",
             "plant based", "meat free", "without meat", "no meat"],
     "answers": ["Good protein sources are chicken breast, fish like salmon and tuna, eggs, Greek yogurt, "
                 "cottage cheese, lean beef, tofu and tempeh, lentils, chickpeas, beans and nuts. Vegetarians "
                 "can mix beans, lentils, tofu and dairy to get plenty."]},
    {"id": "food.fiber",
     "any": ["fiber*", "fibre*", "high fiber food*", "high fibre food*"],
     "not": ["optic*", "internet", "fabric*", "broadband"],
     "answers": ["Foods high in fiber include beans and lentils, oats, whole-grain bread and pasta, berries, "
                 "apples and pears with the skin on, broccoli, avocados, chia seeds and almonds. Add fiber "
                 "gradually and drink plenty of water so your stomach can adjust."]},
    {"id": "food.iron",
     "any": ["iron"],
     "also": [["food*", "source*", "rich", "eat", "diet"]],
     "answers": ["Foods rich in iron include red meat, liver, chicken and turkey, fish and shellfish, beans and "
                 "lentils, tofu, spinach, fortified cereals and pumpkin seeds. Eating them with vitamin C, "
                 "like orange juice or peppers, helps your body absorb the iron from plants."]},
    {"id": "food.calcium",
     "any": ["calcium"],
     "also": [["food*", "source*", "rich", "eat", "diet"]],
     "answers": ["Good sources of calcium are milk, yogurt and cheese, fortified plant milks, tofu made with "
                 "calcium, canned sardines and salmon with bones, almonds, broccoli, kale and bok choy. Vitamin "
                 "D from sunlight or food helps your body use it."]},
    {"id": "food.vitamin_c",
     "any": ["vitamin c"],
     "also": [["food*", "source*", "rich", "eat", "fruit*"]],
     "answers": ["Foods high in vitamin C include oranges and other citrus, strawberries, kiwis, bell peppers "
                 "(red ones have the most), broccoli, Brussels sprouts, tomatoes and guava. One orange or half "
                 "a red pepper covers most of a day's needs."]},
    {"id": "food.healthy_fats",
     "any": ["healthy fat*", "good fat*", "omega 3*", "unsaturated fat*"],
     "answers": ["Good sources of healthy fats are avocados, olive oil, nuts like almonds and walnuts, seeds "
                 "such as chia and flax, oily fish like salmon, mackerel and sardines, and peanut butter. They "
                 "support your heart and brain, so swap them in for butter and fried foods."]},
    {"id": "food.spices",
     "any": ["spice*", "seasoning*", "herbs and spices"],
     "not": ["spice girls"],
     "answers": ["Essential spices for a home kitchen are black pepper, cumin, paprika (sweet and smoked), "
                 "chili flakes, cinnamon, garlic powder, oregano, ground ginger and turmeric. With those you "
                 "can cook Mexican, Indian, Italian and Middle Eastern dishes."]},
    {"id": "food.herbs",
     "any": ["herb", "herbs", "cooking herb*", "fresh herb*", "culinary herb*"],
     "not": ["herbal", "tea*", "medicin*", "remed*"],
     "answers": ["Popular cooking herbs are basil, parsley, cilantro (coriander), rosemary, thyme, mint, "
                 "oregano, dill and chives. Basil, mint and parsley are also easy to grow on a sunny "
                 "windowsill."]},
    {"id": "food.cereals",
     "any": ["cereal*", "granola*", "muesli"],
     "not": ["granola bar", "granola bars", "cereal bar", "cereal bars"],
     "answers": ["Popular breakfast cereals include Cheerios, Honey Nut Cheerios, Frosted Flakes, Cinnamon Toast "
                 "Crunch, Lucky Charms, Froot Loops, Special K, Raisin Bran and granola or muesli. For a healthier "
                 "bowl, pick one with at least 3 grams of fiber and under 10 grams of sugar, or try plain oats "
                 "with fruit."]},
    {"id": "food.coffee_beans",
     "any": ["bean*", "roast*"],
     "also": [["coffee"]],
     "answers": ["The two main coffee beans are Arabica (smoother and sweeter, about 60% of the world's coffee) "
                 "and Robusta (stronger and more bitter, with nearly twice the caffeine), plus rarer Liberica and "
                 "Excelsa. Beans are also sold by roast: light (bright and fruity), medium, and dark (bold and "
                 "smoky)."]},
    {"id": "food.vegetarian_protein",
     "any": ["protein*", "source* of protein", "protein source*"],
     "also": [["vegetarian*", "vegan*", "plant based", "meat free", "without meat", "no meat", "plant protein*"]],
     "answers": ["Great vegetarian protein sources are lentils, chickpeas and beans, tofu, tempeh and edamame, "
                 "eggs, Greek yogurt and cottage cheese, quinoa, nuts and seeds, and peanut butter. Pairing beans "
                 "with grains, like rice and beans, gives you all the essential amino acids."]},
    {"id": "food.lunch",
     "any": ["lunch*"],
     "not": ["kid*", "child*", "school", "break*"],
     "answers": ["Easy lunch ideas are grain bowls with rice or quinoa, roasted veggies and chicken or chickpeas, "
                 "wraps with hummus and turkey, pasta salad, soup in a thermos, leftovers from dinner, bento-style "
                 "boxes with cheese, crackers, fruit and veggies, and big salads topped with a protein so they keep "
                 "you full."]},
    {"id": "food.kids_lunch",
     "any": ["lunch*", "lunchbox*", "lunch box*"],
     "also": [["kid*", "child*", "school", "son", "daughter", "toddler*"]],
     "answers": ["Kid-friendly packed lunches are mini sandwiches or wraps, pasta salad, cheese cubes with "
                 "crackers, cucumber and carrot sticks with hummus, apple slices or grapes, yogurt tubes, "
                 "homemade muffins, and leftover pizza or quesadillas. Bento-style boxes with a little of "
                 "everything get picky eaters to try more."]},
    {"id": "food.picnic",
     "any": ["food*", "snack*", "thing* to bring", "dish*", "idea*", "recipe*", "what to bring", "bring"],
     "also": [["picnic*"]],
     "answers": ["Great picnic foods are sandwiches or wraps, pasta or grain salads, cheese and crackers, cut "
                 "fruit like grapes and watermelon, veggies with hummus, chips, deviled eggs, cookies or brownies, "
                 "and lemonade or iced tea. Pack a cooler with ice packs and skip mayonnaise-heavy dishes on hot "
                 "days."]},
    {"id": "food.camping_food",
     "any": ["recipe*", "food*", "meal*", "dish*", "snack*", "breakfast*", "dinner*"],
     "also": [["camping", "campfire", "camp", "campsite"]],
     "answers": ["Easy camping meals are foil-packet dinners (sausage or chicken with potatoes and veggies), "
                 "campfire chili, hot dogs and burgers, breakfast burritos made ahead, one-pot pasta, skillet "
                 "quesadillas, and s'mores or banana boats for dessert. Chop and pack everything at home to save "
                 "time at camp."]},
    {"id": "food.side_dishes",
     "any": ["side dish*", "sides", "side*"],
     "not": ["steak*", "side effect*", "side hustle*", "side job*", "outside", "side of the"],
     "answers": ["Popular side dishes include roasted vegetables, mashed potatoes, rice pilaf, a garden salad, "
                 "garlic bread, corn on the cob, coleslaw, mac and cheese and green beans with almonds. Roasting "
                 "any vegetable at high heat with olive oil and salt is the easiest crowd-pleaser."]},
    {"id": "food.steak_sides",
     "any": ["side dish*", "sides", "side*", "goes with", "go with", "serve with"],
     "also": [["steak*"]],
     "answers": ["Great sides for steak are baked or mashed potatoes, crispy roast potatoes or fries, creamed "
                 "spinach, garlic butter mushrooms, grilled asparagus, a wedge or Caesar salad, mac and cheese, "
                 "and corn on the cob. A simple green salad balances a rich steak nicely."]},
    {"id": "food.oatmeal_toppings",
     "any": ["topping*", "add in*", "mix in*"],
     "also": [["oatmeal", "oats", "porridge", "overnight oats"]],
     "answers": ["Popular oatmeal toppings are sliced banana, berries, a spoonful of peanut or almond butter, "
                 "chopped nuts, chia or flax seeds, cinnamon, a drizzle of honey or maple syrup, Greek yogurt, and "
                 "grated apple with cinnamon. Stirring in a scoop of protein powder or an egg white adds staying "
                 "power."]},
    {"id": "food.sports_drinks",
     "any": ["sports drink*", "electrolyte drink*", "electrolyte*", "hydration drink*"],
     "answers": ["Popular sports drinks are Gatorade, Powerade, BodyArmor and electrolyte mixes like Liquid I.V., "
                 "Nuun and LMNT. For workouts under an hour plain water is enough; sports drinks help in long, hot "
                 "or very sweaty sessions."]},
    {"id": "food.energy_drinks",
     "any": ["energy drink*"],
     "answers": ["Popular energy drinks are Red Bull, Monster, Celsius, Rockstar and Bang, with roughly 80 to 300 "
                 "mg of caffeine a can. Keep it to one a day at most, avoid them late in the day, and never mix "
                 "them with alcohol."]},
]
