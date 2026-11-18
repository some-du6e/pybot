"""Second asks about everyday food topics that got a fallback or a neighbouring answer: hot chocolate
from scratch, for a crowd or dairy-free, where coupons come from, sangria, ratatouille and French
onion soup, nut-free bars and snacks for school, charcoal or gas, resting meat, juice pulp and juice
cleanses, shopping hungry, waffles from pancake mix, keeping a batch warm, cutting for a stir-fry, a
cake made ahead, frosted smooth or from a box, cookies that burn underneath, Subway as fast food,
freezing berries, apple slices that stay white, smoothies for protein, weight loss or a bowl,
healthier pizza toppings and dough rising, tofu with flavor, hash browns, ginger tea, loose leaf or
bags, splitting the bill, cheese boards, protein or granola bars and freezer breakfast sandwiches.

Each entry needs the food word plus a word for the aspect, so the broad entries keep the broad asks.
Kept apart from food/meal_asks.py and kitchen_asks.py, which hold the other half of these asks.
"""

from ._shared import first

_NUT_FREE_BARS = (
    "MadeGood granola bars are the easy pick: they're made in a nut-free facility and most nut-free schools allow "
    "them. Enjoy Life chewy bars, 88 Acres seed bars and That's It fruit bars are also free of peanuts and tree nuts. "
    "Check for 'made in a nut-free facility' on the label, since many bars without nuts are made on shared lines.")

_NUT_FREE_SNACKS = (
    "Good nut-free picks are fruit, cheese sticks, yogurt tubes, veggie sticks with hummus, popcorn, pretzels, and "
    "crackers or apple slices with sunflower seed butter. For bars, MadeGood and Enjoy Life are made in nut-free "
    "facilities, so most nut-free schools allow them; check labels for 'made in a nut-free facility'.")

ENTRIES = [
    {"id": "food.hot_chocolate.scratch",
     "any": ["hot chocolate", "hot cocoa", "drinking chocolate"],
     "also": [["scratch", "homemade", "home made", "packet", "packets", "envelope", "envelopes", "make my own",
               "make your own", "make it myself", "real cocoa", "cocoa powder"]],
     "not": ["mexican", "bomb", "bombs", "topping", "toppings", "watery", "thin", "richer", "creamier", "vs",
             "versus", "difference", "calories", "dog", "dogs", "cat", "cats", "starbucks", "brand", "brands",
             "buy", "store bought", "best mix", "healthy", "healthier", "sugar", "nutrition"],
     "answers": ["Whisk 2 tablespoons each of unsweetened cocoa powder and sugar with a pinch of salt and a splash of "
                 "milk into a smooth paste in a small pan, then whisk in 1 cup (240 ml) of milk and heat it until "
                 "steaming, not boiling. A drop of vanilla or a square of dark chocolate melted in makes it even "
                 "richer, and it takes about 5 minutes."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.coupons.where_to_find",
     "any": ["coupon", "coupons", "couponing", "couponer", "grocery coupons", "food coupons", "store coupons",
             "digital coupons", "printable coupons", "paper coupons"],
     "also": [["where do i find", "where can i find", "where to find", "where do people find", "where do you find",
               "where do i get", "where can i get", "where to get", "where do people get", "where do you get",
               "find coupons", "finding coupons", "get coupons", "getting coupons",
               "best sources", "best source", "look for coupons", "come from", "best place to find",
               "best places to find", "best place to get", "best places to get", "good place to find",
               "find grocery coupons", "find good coupons"]],
     "not": ["extreme", "stack", "stacking", "organize", "organized", "organizing", "binder", "expired", "expire",
             "code", "codes", "promo", "online shopping", "amazon", "clothes", "clothing", "restaurant", "pizza"],
     "answers": ["Start with your grocery store's app and loyalty card, where digital coupons clip in one tap and "
                 "come off at checkout. Then check the Sunday newspaper inserts, the store's weekly flyer, printable "
                 "coupons on Coupons.com and brand websites, and cash-back apps like Ibotta or Fetch that pay you "
                 "after you scan the receipt."],
     "ask": "",
     "weight": 0.15},

    {"id": "food.spanish.sangria",
     "any": ["sangria", "sangrias"],
     "not": ["restaurant", "near me", "calories", "dog", "dogs"],
     "answers": ["Sangria is a Spanish wine punch: red wine with chopped oranges, lemons and apples, a splash of "
                 "brandy, a little sugar or orange juice, and soda water added just before serving. Let it sit in "
                 "the fridge for 2 to 4 hours so the fruit flavors the wine, and serve it over ice. Sangria blanca "
                 "uses white wine with peaches or green apples."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.french.ratatouille",
     "any": ["ratatouille"],
     "not": ["movie", "film", "pixar", "remy", "disney", "watch", "rat"],
     "answers": ["Ratatouille is a Provençal stew of summer vegetables: eggplant, zucchini, bell peppers, tomatoes, "
                 "onion and garlic, cooked slowly in olive oil with thyme or herbes de Provence. Brown each vegetable "
                 "separately so it keeps its shape, then simmer them together for about 30 minutes. Serve it warm or "
                 "at room temperature with crusty bread, rice or grilled meat."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.french.onion_soup",
     "any": ["french onion soup", "onion soup"],
     "not": ["packet", "dip", "mix", "calories", "dog", "dogs"],
     "answers": ["The secret is patience with the onions: cook about 2 pounds (1 kg) of sliced onions in butter over "
                 "medium-low heat for 45 to 60 minutes, stirring now and then, until they're deep brown and sweet. "
                 "Add a splash of sherry or wine, beef stock and thyme, simmer 20 minutes, then top each bowl with "
                 "toasted baguette and Gruyère and broil until the cheese bubbles."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.granola_bars.nut_free",
     "any": ["nut free", "no nuts", "without nuts", "nut allergy", "nut allergies", "peanut free",
             "allergic to nuts", "allergic to peanuts", "tree nut", "tree nuts", "peanut allergy"],
     "also": [["granola bar", "granola bars", "bar", "bars", "snack", "snacks", "lunchbox", "lunch box"]],
     "not": ["dog", "dogs", "cat", "cats", "bar mitzvah", "restaurant"],
     "answers": [lambda turn, ctx: first(turn, [(("bar", "bars", "granola"), _NUT_FREE_BARS)], _NUT_FREE_SNACKS)],
     "ask": "",
     "weight": 0.2},

    {"id": "food.grill.charcoal_or_gas",
     "any": ["charcoal"],
     "also": [["gas", "propane"]],
     "not": ["fireplace", "drawing", "art", "filter", "teeth", "mask", "face", "activated", "pencil"],
     "answers": ["Charcoal gives a smokier flavor and a hotter sear, but it takes 15 to 20 minutes to get going and "
                 "leaves ash to clean up. Gas lights in a minute and holds a steady heat, so it's easier on "
                 "weeknights. For burgers and steaks both work well; if you love that smoky backyard taste, go "
                 "charcoal, and if you grill often and want it easy, go gas."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.meat.resting",
     "any": ["rest", "resting", "let it sit", "let them sit", "sit before"],
     "also": [["burger", "burgers", "steak", "steaks", "meat", "roast", "pork chop", "pork chops", "brisket",
               "chicken breast", "chicken breasts", "lamb"],
              ["how long", "minutes", "should i", "do i need", "why", "before cutting", "before slicing",
               "before serving", "after grilling", "after cooking", "after cooking it"]],
     "not": ["rest of", "whole chicken", "turkey", "carve", "carving", "dough", "rest day", "rest days", "workout", "gym",
             "dog", "dogs", "sleep", "marinate", "marinating", "thaw"],
     "answers": ["Rest burgers about 5 minutes, steaks and chops 5 to 10, and big roasts 15 to 20, loosely covered "
                 "with foil. The juices settle back into the meat instead of running onto the board, and the "
                 "temperature rises another few degrees, so pull it from the heat just short of your target."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.juice.pulp",
     "any": ["pulp"],
     "also": [["juice", "juicer", "juicing", "juiced", "leftover", "leftovers"]],
     "not": ["orange juice with pulp", "no pulp", "pulp fiction", "out of", "remove", "removing", "strain", "get rid", "paper", "tooth", "teeth", "dentist"],
     "answers": ["Don't toss it: stir fruit pulp into muffins, pancakes, oatmeal or smoothies, and add vegetable pulp "
                 "to soups, pasta sauce, veggie burgers or meatballs. You can also bake it into crackers, freeze it in "
                 "ice cube trays for later, or compost it."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.grocery.shopping_hungry",
     "any": ["hungry", "on an empty stomach", "empty stomach", "starving"],
     "also": [["shop", "shopping", "grocery", "groceries", "supermarket", "store"],
              ["spend", "spending", "buy more", "impulse", "really", "does", "is it true", "why", "bad idea"]],
     "not": ["dog", "dogs", "cat", "cats", "baby", "toddler", "kids", "always hungry"],
     "answers": ["Yes: studies find hungry shoppers buy more and reach for higher-calorie snacks and treats they "
                 "didn't plan on. Eat a meal or a snack before you go, bring a list, and stick to it, and you'll "
                 "usually spend less."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.waffles.pancake_mix",
     "any": ["pancake mix", "bisquick"],
     "also": [["waffle", "waffles"]],
     "answers": ["Yes. Add extra fat so they crisp: for each cup of mix, use about 2 tablespoons of melted butter or "
                 "oil and one egg, with a little less liquid than for pancakes. Heat the waffle iron fully and cook "
                 "until the steam stops, about 4 to 5 minutes."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.keep_batch_warm",
     "any": ["waffle", "waffles", "pancake", "pancakes", "french toast", "crepe", "crepes"],
     "also": [["keep warm", "keep them warm", "keep it warm", "stay warm", "warm while", "warm until",
               "keep them hot", "keep them crispy", "keep them crisp", "stay crispy"],
              ["batch", "batches", "rest", "while", "until", "everyone", "serve", "serving", "crowd", "guests"]],
     "answers": ["Set a wire rack on a baking sheet in a 200 F (95 C) oven and lay each one on it in a single layer as "
                 "it comes off the pan. The air under them keeps them from steaming and going soft, so don't stack "
                 "them or cover them with foil."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.stir_fry.cutting",
     "any": ["stir fry", "stir fries", "stir frying", "stirfry"],
     "also": [["cut", "cutting", "chop", "chopping", "slice", "slicing", "bite size", "pieces", "chunks", "evenly", "same time",
               "at the same rate"]],
     "not": ["meat", "beef", "chicken", "pork", "steak", "tough", "chewy", "tender", "shrimp", "tofu", "board"],
     "answers": ["Cut everything into thin, bite-size pieces of about the same size, and slice dense vegetables like "
                 "carrots and broccoli stems thinner, on a diagonal. Then add them in order: hard ones first, like "
                 "carrots and broccoli, then peppers, snap peas and mushrooms, and leafy greens, garlic and ginger in "
                 "the last minute."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.cake.make_ahead",
     "any": ["cake", "cakes"],
     "also": [["ahead", "in advance", "days before", "day before", "night before", "how far ahead",
               "how early"]],
     "not": ["cupcake", "cupcakes", "pancake", "pancakes", "dog", "dogs", "order", "bakery"],
     "answers": ["Bake the layers 1 to 2 days ahead: cool them completely, wrap them tightly in plastic and keep them "
                 "at room temperature, or freeze them for up to a month, and they're easier to frost. Frost it the "
                 "day before or that morning; a buttercream cake keeps at room temperature for a day, but whipped "
                 "cream or fresh fruit goes on the day you serve it."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.cake.frost_smooth",
     "any": ["frost", "frosting", "ice", "icing", "buttercream"],
     "also": [["cake", "cakes", "layer cake"],
              ["smooth", "smoothly", "neat", "neatly", "professional", "even", "evenly", "crumbs", "crumb",
               "look nice", "looks nice", "look good", "looks good", "pretty"]],
     "not": ["cupcake", "cupcakes", "cookie", "cookies", "ice cream", "recipe", "melting", "melts", "runny", "too sweet"],
     "answers": ["Start with a crumb coat: spread a thin layer of frosting over the cooled cake to trap the crumbs, "
                 "then chill it for 20 to 30 minutes. Add a thicker second coat with an offset spatula, and smooth "
                 "the sides with a bench scraper while you turn the cake, ideally on a turntable. Dipping the "
                 "spatula in hot water and wiping it dry gives the last pass a clean finish."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.fast_food.subway",
     "any": ["subway"],
     "also": [["fast food", "sandwich", "sandwiches", "sub", "subs", "footlong", "footlongs", "healthy", "healthier",
               "healthiest", "calories", "order", "ordering", "menu", "eat at", "lunch"]],
     "not": ["station", "stations", "train", "trains", "ride", "riding", "metro", "commute", "commuting", "nyc",
             "new york", "map", "fare", "fares", "card", "line", "lines"],
     "answers": ["It can be: a 6-inch turkey, chicken or veggie sub on whole wheat, piled with vegetables and dressed "
                 "with mustard or vinegar, is around 300 to 400 calories with real protein and fiber. But a footlong "
                 "with cheese, mayo and meatballs or salami tops 1,000 calories and most of a day's salt, so the "
                 "order matters more than the chain."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.freezing.berries",
     "any": ["berries", "strawberries", "blueberries", "raspberries", "blackberries", "cherries", "grapes"],
     "also": [["freeze", "freezing", "freezer", "frozen"],
              ["clump", "clumping", "stick together", "sticking together", "block", "lump", "how do i", "how to",
               "how should i", "best way", "tips"]],
     "not": ["dog", "dogs", "cat", "cats", "smoothie", "smoothies", "buy", "fresh or frozen", "frozen or fresh",
             "plant", "plants", "bush", "frost"],
     "answers": ["Wash them and dry them well, then spread them in a single layer on a parchment-lined baking sheet "
                 "and freeze until hard, about 2 hours. Move them into freezer bags with the air pressed out, and "
                 "they stay loose, so you can pour out a handful at a time, for up to 6 to 12 months."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.apples.browning",
     "any": ["brown", "browning", "turning brown", "go brown", "turn brown", "oxidiz*"],
     "also": [["apple", "apples", "apple slices", "sliced apples", "pear", "pears", "pear slices"],
              ["keep", "stop", "prevent", "how do i", "how to", "how can i", "way to", "without"]],
     "not": ["brown sugar", "brown rice", "brown spots", "dog", "dogs", "leaves", "tree", "trees", "plant", "banana",
             "bananas", "avocado", "avocados", "whole apples", "bruise", "bruised"],
     "answers": ["Dip the slices in a quick bath of water with a squeeze of lemon juice, or 1/2 teaspoon of salt per "
                 "cup of water, for a few minutes, then rinse and pat them dry. Packed in an airtight container or "
                 "bag with the air pressed out, they stay white until lunch."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.smoothie.protein_no_powder",
     "any": ["protein"],
     "also": [["smoothie", "smoothies", "shake", "shakes"],
              ["without powder", "without protein powder", "no powder", "no protein powder", "without using powder",
               "natural", "naturally", "real food", "whole food", "whole foods", "powder free"]],
     "answers": ["Blend in Greek yogurt (about 15 g of protein a cup), a few spoonfuls of cottage cheese, milk or soy "
                 "milk, peanut or almond butter, silken tofu, or hemp hearts, chia seeds and oats. Greek yogurt with "
                 "milk and a spoon of nut butter alone gets a smoothie past 25 g."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.pizza.healthy_toppings",
     "any": ["topping", "toppings"],
     "also": [["pizza", "pizzas"],
              ["healthy", "healthier", "healthiest", "lighter", "low calorie", "nutritious", "lean", "veggie",
               "vegetable", "vegetables"]],
     "not": ["dog", "dogs", "frozen pizza brand"],
     "answers": ["Load it with vegetables, like spinach, mushrooms, bell peppers, onions, tomatoes, artichokes and "
                 "zucchini, and pick lean proteins such as grilled chicken, shrimp or turkey sausage over pepperoni. "
                 "Go easy on the cheese, or use part-skim mozzarella or a little feta, and finish with fresh basil or "
                 "arugula."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.tofu.flavor",
     "any": ["tofu"],
     "also": [["bland", "taste good", "tastes good", "taste better", "flavor", "flavour", "flavorful", "tasteless",
               "no taste", "boring", "season", "seasoning", "marinate", "marinade"]],
     "not": ["dog", "dogs", "cat", "cats", "smoothie", "dessert"],
     "answers": ["Press it first: wrap extra-firm tofu in a towel under something heavy for 20 to 30 minutes, so it "
                 "can soak up flavor. Then marinate the cubes in soy sauce, garlic, ginger and a little maple syrup "
                 "or sesame oil for 30 minutes, toss them in cornstarch and pan-fry or bake at 400 F (200 C) until "
                 "crisp, and finish with a bold sauce."],
     "ask": "",
     "weight": 0.2},
    {"id": "food.breakfast.hash_browns",
     "any": ["hash brown", "hash browns", "hashbrown", "hashbrowns"],
     "not": ["mcdonald's", "mcdonalds", "calories", "healthy", "healthier", "nutrition", "frozen", "dog", "dogs"],
     "answers": ["The trick is getting the water out: grate russet potatoes, rinse them, then squeeze them hard in a "
                 "clean towel until they're dry. Season with salt, spread them thin in a hot skillet with plenty of "
                 "oil or butter, and leave them alone for 4 to 5 minutes until deep golden before flipping once."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.juice.cleanse",
     "any": ["juice cleanse", "juice cleanses", "juice detox", "juice fast", "juice fasting", "juicing cleanse",
             "juice diet"],
     "answers": ["Not really: your liver and kidneys already do the detoxing, and a juice-only cleanse is low in "
                 "protein and fiber and high in sugar, so it leaves you hungry and tired. The weight it takes off is "
                 "mostly water that comes back. You'll get more from adding vegetables, fruit and water to normal "
                 "meals."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.tea.fresh_ginger",
     "any": ["ginger tea"],
     "also": [["fresh ginger", "fresh", "root", "make", "making", "how do i", "how to", "recipe", "scratch",
               "homemade", "brew"]],
     "not": ["pregnan*", "nausea", "cold", "sore throat", "benefits", "good for", "bag", "bags"],
     "answers": ["Slice or grate a thumb-size piece of fresh ginger, about an inch (2 to 3 cm), with no need to peel "
                 "it, and simmer it in 2 cups (500 ml) of water for 10 to 15 minutes; longer makes it spicier. "
                 "Strain it and add honey and a squeeze of lemon to taste."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.tea.loose_vs_bags",
     "any": ["loose leaf", "loose tea", "loose leaves"],
     "also": [["tea bag", "tea bags", "bagged", "bags", "bag", "teabag", "teabags"]],
     "answers": ["Usually, for flavor: loose leaf is whole or large leaves with room to unfurl, so it brews a fuller, "
                 "more complex cup, while most tea bags hold small broken pieces that brew fast but can taste flat or "
                 "bitter. Bags win on convenience, pyramid bags with whole leaves are a good middle ground, and loose "
                 "leaf is often cheaper per cup since good leaves can be steeped twice."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.eating_out.split_bill",
     "any": ["split the bill", "split the check", "separate checks", "separate bills", "split bill", "split check",
             "splitting the bill", "splitting the check", "pay separately", "split the tab", "separate check"],
     "not": ["roommate", "roommates", "rent", "utilities", "electric", "app", "venmo"],
     "answers": ["Not at all, it's common. Ask when you order, 'Could we have separate checks?', so the server can ring "
                 "things up as you go. For a big group, splitting the total evenly or onto a few cards is easier on "
                 "the server than item by item, and some restaurants limit how many cards they'll take for large "
                 "parties."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.cheese.board",
     "any": ["cheese board", "cheese boards", "cheese plate", "cheese platter", "charcuterie board",
             "charcuterie boards", "charcuterie"],
     "not": ["french", "france", "dog", "dogs", "wood", "wooden", "clean", "cleaning", "oil", "cutting board"],
     "answers": ["Mix textures and milks with three to five cheeses: a soft one like Brie, an aged hard one like aged "
                 "cheddar, Manchego or Gouda, a blue like Gorgonzola, and a goat cheese. Add crackers or baguette, "
                 "cured meats, grapes, apples or figs, nuts and a little honey or jam, and plan on about 2 oz (55 g) "
                 "of cheese per person."],
     "ask": "",
     "weight": 0.1},

    {"id": "food.cookies.burn_bottom",
     "any": ["cookie", "cookies"],
     "also": [["burn", "burns", "burnt", "burned", "burning", "too dark", "too brown", "dark bottoms", "dark on the bottom",
               "brown on the bottom"]],
     "not": ["dog", "dogs", "browser", "website"],
     "answers": ["Usually it's a dark pan or a rack too low: dark nonstick sheets soak up heat, so switch to a "
                 "light-colored aluminum sheet lined with parchment and bake on the middle rack. Let the sheet cool "
                 "between batches, and check your oven with a thermometer, since many run 25 F hot; stacking two "
                 "sheets together also shields the bottoms."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.cake.box_mix_upgrade",
     "any": ["box mix", "boxed mix", "cake mix", "box cake", "boxed cake", "cake from a box", "box of cake mix"],
     "also": [["homemade", "better", "taste", "tastes", "upgrade", "doctor", "fancy", "bakery", "moist", "moister",
               "richer", "improve", "elevate", "fancier"]],
     "not": ["cookies", "dog", "dogs", "calories", "expired", "gluten free"],
     "answers": ["Swap the water for milk or buttermilk, use melted butter instead of the oil, add an extra egg or "
                 "yolk, and stir in a teaspoon of vanilla and a pinch of salt. A few spoonfuls of sour cream make it "
                 "extra moist, and homemade buttercream on top does the rest."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.bars.protein_vs_granola",
     "any": ["protein bar", "protein bars"],
     "also": [["granola bar", "granola bars", "granola", "cereal bar", "cereal bars"]],
     "answers": ["Granola bars are mostly oats, sweeteners and nuts, so they're a carb snack with about 2 to 5 g of "
                 "protein in 100 to 200 calories. Protein bars are built around whey, soy or egg whites, with 10 to "
                 "20 g of protein and often more calories. Grab a granola bar for quick energy, and a protein bar "
                 "after a workout or to hold you between meals."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.pizza.dough_rise",
     "any": ["pizza dough", "pizza crust", "dough for pizza"],
     "also": [["rise", "rising", "proof", "proofing", "double", "doubled", "ferment", "fermenting", "overnight",
               "puff up", "let it sit", "rest"]],
     "not": ["bake", "baking time", "oven temperature", "dog", "dogs", "store bought"],
     "answers": ["Let it rise at room temperature for 1 to 2 hours, until it's about doubled. For more flavor and an "
                 "easier stretch, rest it in the fridge for 24 to 72 hours instead, then take it out 1 to 2 hours "
                 "before shaping. It's ready when a fingertip dent springs back slowly."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.smoothie.weight_loss",
     "any": ["smoothie", "smoothies"],
     "also": [["lose weight", "losing weight", "weight loss", "slim down", "fat loss", "lose fat",
               "cut calories", "fewer calories", "low calorie", "fattening"]],
     "not": ["dog", "dogs", "bowl"],
     "answers": ["They can, if one replaces a meal instead of joining it: blend in protein, like Greek yogurt or "
                 "protein powder, fiber from spinach, oats, chia or berries, and keep the fruit to about a cup. Skip "
                 "juice, honey and sweetened yogurt, since store-bought smoothies often run 400 to 600 calories."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.smoothie.bowl",
     "any": ["smoothie bowl", "smoothie bowls", "acai bowl", "acai bowls"],
     "not": ["dog", "dogs", "calories", "near me"],
     "answers": ["Use mostly frozen fruit, like frozen banana with acai or berries, and only a splash of liquid, about "
                 "1/4 cup, then blend on low, stopping to scrape the sides or using the tamper. Frozen avocado or "
                 "Greek yogurt thickens it more. Top it with granola, sliced fruit, coconut, chia and a drizzle of nut "
                 "butter."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.hot_chocolate.crowd",
     "any": ["hot chocolate", "hot cocoa"],
     "also": [["crowd", "party", "big batch", "large batch", "slow cooker", "crockpot", "crock pot", "group",
               "lots of people", "a lot of people", "guests", "bar", "station"]],
     "not": ["bombs", "bomb", "dog", "dogs"],
     "answers": ["Make it in a slow cooker: whisk 8 cups (2 liters) of milk with 1/2 cup each of cocoa powder and "
                 "sugar, 1 1/2 cups of chocolate chips and a splash of vanilla, and heat on low for about 2 hours, "
                 "stirring now and then. Then keep it on warm and set out marshmallows, whipped cream, peppermint "
                 "sticks and cinnamon. That serves about 10."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.hot_chocolate.dairy_free",
     "any": ["hot chocolate", "hot cocoa"],
     "also": [["dairy free", "non dairy", "nondairy", "vegan", "without milk", "no milk", "lactose", "oat milk",
               "almond milk", "plant milk", "soy milk", "coconut milk", "plant based"]],
     "not": ["dog", "dogs"],
     "answers": ["Use a creamy plant milk: oat and soy make the richest cup, while almond and rice milk run thinner. "
                 "Whisk in cocoa powder with sugar or maple syrup, and melt in a square of dark chocolate, which is "
                 "often dairy-free (check the label). A spoonful of coconut cream or cashew butter adds body."],
     "ask": "",
     "weight": 0.2},

    {"id": "food.breakfast.freeze_sandwiches",
     "any": ["breakfast sandwich", "breakfast sandwiches", "breakfast burrito", "breakfast burritos"],
     "also": [["freeze", "freezing", "frozen", "freezer", "make ahead", "ahead", "batch", "meal prep", "reheat",
               "reheating"]],
     "not": ["dog", "dogs", "buy", "brand", "brands", "store bought"],
     "answers": ["Yes, they freeze well. Bake the eggs in a sheet pan or muffin tin, build the sandwiches on English "
                 "muffins with cheese and cooked sausage or ham, let them cool, then wrap each one in foil or "
                 "parchment and freeze for up to 2 months. To reheat, unwrap, wrap in a paper towel and microwave "
                 "1 to 2 minutes, flipping halfway."],
     "ask": "",
     "weight": 0.2},
]
