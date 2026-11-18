"""Food rows for pybot/modules/food_verdicts.py ("Are eggs good for you?"). No ENTRIES here, so the
knowledge module skips this file.

Each row is (names, kind, text, best, yesno):
- names: normalized phrases for the food (lowercase, as the user writes them).
- kind: the verdict, which picks the opener for a yes/no ask (OPENERS): G good, U usually good,
  M fine in moderation, L limit it. D (depends) gets no opener, so its text must stand alone.
- text: starts lowercase for G, U, M and L, since it follows "Yes, " or "No, "; capitalized for D.
  "{food}" is replaced by the name the user wrote.
- best: the answer to "what's the healthiest X?", or None to reuse `text`.
- yesno: False when a verdict cell in pybot/topics/verdicts/ already answers "Is X healthy?", so
  this row only answers "healthiest X" and "benefits of X" asks.
Leave out foods another module already judges: coffee, tea, juice, smoothies, nuts, popcorn, oils
(cooking/healthy.py), fruit in general.
"""

OPENERS = {
    "G": {"pos": "Yes, ", "neg": "No, "},
    "U": {"pos": "Usually, yes. ", "neg": "Usually not. "},
    "M": {"pos": "In moderation, yes. ", "neg": "Not in small amounts. "},
    "L": {"pos": "Not really. ", "neg": "In large amounts, yes. "},
}

FOODS = [
    # ---- good everyday foods ----
    (("eggs", "egg", "boiled eggs", "hard boiled eggs", "scrambled eggs", "egg yolks"), "G",
     "eggs are one of the most nutritious foods around: each has about 6 g of protein plus vitamin D, B12 and "
     "choline for roughly 70 calories. For most healthy people an egg or two a day is fine, since the cholesterol "
     "in eggs has little effect on blood cholesterol; boiled, poached or scrambled with a little butter is best.",
     None, True),
    (("avocado", "avocados"), "G",
     "avocados are very good for you: they're rich in heart-healthy monounsaturated fat, fiber (about 10 g in a "
     "whole one), potassium and vitamins K and E. They're also high in calories, around 250 each, so a third to "
     "half of one is a sensible portion.",
     None, True),
    (("banana", "bananas"), "G",
     "bananas are a healthy, filling fruit: a medium one has about 105 calories, 3 g of fiber and plenty of "
     "potassium and vitamin B6. They have more natural sugar than berries, so pairing one with peanut butter or "
     "yogurt keeps you full longer.",
     None, True),
    (("oatmeal", "oats", "porridge", "overnight oats", "rolled oats", "steel cut oats"), "G",
     "oatmeal is one of the healthiest breakfasts: oats are a whole grain rich in beta-glucan fiber, which helps "
     "lower cholesterol and keeps you full for hours. Plain rolled or steel-cut oats are best, since flavored "
     "instant packets often add 10 g or more of sugar; sweeten your own with fruit and cinnamon.",
     None, True),
    (("fish", "salmon", "sardines", "mackerel", "oily fish", "fatty fish", "trout", "seafood"), "G",
     "fish is one of the healthiest proteins, especially oily fish like salmon, sardines and trout, which are rich "
     "in omega-3 fats for your heart and brain, plus vitamin D. Guidelines suggest two portions a week, at least "
     "one of them oily; baked, grilled or poached keeps it light.",
     "The healthiest fish are oily ones that are low in mercury: salmon, sardines, Atlantic mackerel, herring, "
     "trout and anchovies, all rich in omega-3 fats. Cod, tilapia and shrimp are lean, low-mercury choices too; "
     "keep swordfish, shark and bigeye tuna, which carry the most mercury, for now and then.", True),
    (("tuna", "canned tuna", "tinned tuna", "tuna fish"), "G",
     "tuna is a healthy, lean protein, with about 20 to 25 g of protein in a can plus some omega-3s. Because it "
     "contains mercury, canned light tuna is the better everyday pick at 2 to 3 servings a week, while albacore "
     "and tuna steaks are best about once a week.",
     None, True),
    (("shrimp", "prawns"), "G",
     "shrimp is a healthy, lean protein: a 3 oz (85 g) serving has about 20 g of protein for around 85 calories, "
     "plus selenium and B12, and it's low in mercury. It's high in cholesterol, but like eggs that has little "
     "effect on most people's blood levels; grilled or sauteed beats breaded and fried.",
     None, True),
    (("chicken", "chicken breast", "chicken breasts", "turkey", "turkey breast"), "G",
     "chicken is a healthy, lean protein, especially skinless breast, with about 30 g of protein per 100 g cooked "
     "and little fat; turkey is similar. Grilled, baked or roasted is best, while fried chicken and breaded "
     "nuggets add a lot of fat and salt.",
     None, True),
    (("sweet potato", "sweet potatoes", "yams"), "G",
     "sweet potatoes are very nutritious: a medium one has more than a day's vitamin A, plus fiber, vitamin C and "
     "potassium, for about 100 calories. Baked or roasted with the skin on is best; fries and marshmallow-topped "
     "casseroles undo much of the good.",
     None, True),
    (("potato", "potatoes", "baked potato", "baked potatoes", "white potatoes", "mashed potatoes"), "G",
     "potatoes are healthier than their reputation: a medium baked potato has about 160 calories, 4 g of fiber "
     "with the skin, and more potassium than a banana. It's frying them or piling on butter, sour cream and cheese "
     "that makes them unhealthy.",
     None, True),
    (("beans", "lentils", "chickpeas", "black beans", "kidney beans", "legumes", "pulses"), "G",
     "beans and lentils are some of the healthiest foods you can eat: a cooked cup has around 15 g of protein and "
     "15 g of fiber, plus iron and folate, with almost no fat. They're cheap too, and rinsing canned ones cuts "
     "their salt by about 40%.",
     None, True),
    (("spinach", "kale", "leafy greens", "swiss chard", "collard greens", "arugula"), "G",
     "leafy greens like spinach and kale are among the most nutritious foods there are, packed with vitamins A, C "
     "and K, folate, iron and calcium for very few calories. Eat them raw in salads or wilted into pasta, soups "
     "and eggs; a little olive oil helps you absorb their vitamins.",
     None, True),
    (("broccoli", "cauliflower", "cabbage", "brussels sprouts", "bok choy"), "G",
     "broccoli and its cousins cauliflower, cabbage and Brussels sprouts are some of the healthiest vegetables: a "
     "cup of broccoli gives nearly a day's vitamin C plus vitamin K, folate and fiber for about 30 calories. "
     "Steaming or roasting keeps more of the vitamins than boiling.",
     None, True),
    (("carrots", "carrot"), "G",
     "carrots are very good for you: they're full of beta-carotene, which your body turns into vitamin A for your "
     "eyes and skin, plus fiber, for about 25 calories each. Cooking them lightly with a little fat actually "
     "helps you absorb more of the beta-carotene.",
     None, True),
    (("corn", "sweet corn", "corn on the cob"), "G",
     "corn is a healthy whole grain when you eat it plain or on the cob: an ear has about 90 calories plus fiber, "
     "B vitamins and antioxidants that support eye health. It's the butter and salt on top that add up.",
     None, True),
    (("berries", "blueberries", "strawberries", "raspberries", "blackberries"), "G",
     "berries are some of the healthiest fruits you can eat: they're high in fiber, vitamin C and antioxidants and "
     "low in sugar, with only about 50 calories in a cup of strawberries. Frozen berries are just as nutritious "
     "and much cheaper out of season.",
     None, True),
    (("apple", "apples"), "G",
     "apples are a great everyday fruit: a medium one has about 95 calories and 4 g of fiber, much of it in the "
     "skin, plus vitamin C. Eat them whole rather than as juice to keep the fiber that fills you up.",
     None, True),
    (("oranges", "grapes", "mangoes", "mangos", "pears", "cherries", "peaches", "plums", "kiwis", "melons",
      "pomegranates"), "G",
     "{food} are a healthy choice: like most fruit they give you fiber, vitamin C, potassium and antioxidants for "
     "few calories, and their natural sugar comes with water and fiber, so it doesn't act like added sugar. Two to "
     "three portions of fruit a day, eaten whole rather than juiced, is a good target.",
     None, True),
    (("watermelon", "pineapple", "mango", "grapefruit", "papaya", "cantaloupe", "kiwi"), "G",
     "{food} is a healthy choice: like most fruit it gives you fiber, vitamin C, potassium and antioxidants for "
     "few calories, and its natural sugar comes with water and fiber, so it doesn't act like added sugar. Two to "
     "three portions of fruit a day, eaten whole rather than juiced, is a good target.",
     None, True),
    (("dried fruit", "raisins", "dried mango", "dried apricots", "prunes"), "M",
     "dried fruit keeps the fiber, iron and potassium of fresh fruit, but with the water gone its sugar and "
     "calories are concentrated, about 130 calories in a small box of raisins. A small handful is a good snack; "
     "choose ones without added sugar.",
     None, True),
    (("quinoa",), "G",
     "quinoa is a healthy whole grain, technically a seed: a cooked cup has about 8 g of protein and 5 g of fiber, "
     "and it's one of the few plant foods with all nine essential amino acids. It's naturally gluten-free too; "
     "rinse it before cooking to wash off its bitter coating.",
     None, True),
    (("brown rice", "wild rice"), "G",
     "brown rice is a healthy whole grain: it keeps the bran and germ, so it has several times the fiber of white "
     "rice plus magnesium and B vitamins. A cooked cup has around 220 calories, so keep a portion to about a "
     "cupped handful.",
     None, True),
    (("whole wheat bread", "whole grain bread", "wholemeal bread", "whole grains", "whole grain", "whole wheat",
      "rye bread", "sprouted bread"), "G",
     "whole grains are among the best foods you can eat: they keep the bran and germ, so they have more fiber, B "
     "vitamins, iron and magnesium than white flour, and eating them is linked to lower rates of heart disease and "
     "type 2 diabetes. Look for '100% whole grain' or 'whole wheat' as the first ingredient.",
     None, True),
    (("sourdough", "sourdough bread"), "U",
     "sourdough is one of the better breads: its long fermentation makes it easier to digest and gentler on blood "
     "sugar than regular white bread. A whole-grain sourdough is the best of both, with more fiber.",
     None, True),
    (("tofu", "soy", "soya", "edamame", "tempeh"), "G",
     "tofu and other soy foods like edamame and tempeh are healthy proteins: they contain all the essential amino "
     "acids, about 10 g or more of protein per half cup, plus calcium and iron, with little saturated fat. Eating "
     "soy in normal amounts is linked to better heart health, not harm.",
     None, True),
    (("yogurt", "yoghurt", "greek yogurt", "greek yoghurt", "skyr"), "G",
     "plain yogurt is a healthy choice, especially Greek yogurt or skyr, which have about twice the protein of "
     "regular yogurt, around 15 to 20 g a serving, plus calcium and gut-friendly probiotics. Flavored ones can "
     "hide 15 g or more of added sugar, so buy plain and add your own fruit.",
     "Plain Greek yogurt or skyr is the healthiest pick: about 15 to 20 g of protein a serving, calcium and live "
     "cultures, with no added sugar. Choose plain over vanilla or fruit-on-the-bottom, which can carry 15 g or "
     "more of added sugar, and sweeten it yourself with berries.", True),
    (("cottage cheese",), "G",
     "cottage cheese is a healthy, high-protein food, with about 25 g of protein and plenty of calcium in a cup "
     "for around 180 to 220 calories. The one catch is salt, so look for a lower-sodium version.",
     None, True),
    (("milk", "dairy", "whole milk", "skim milk", "dairy milk"), "G",
     "milk is a good source of calcium, protein (about 8 g a cup), potassium and vitamin D, so it fits a healthy "
     "diet for most people. Low-fat or skim has the same protein and calcium with fewer calories, and if dairy "
     "upsets your stomach, lactose-free milk or fortified soy milk are good swaps.",
     None, True),
    (("almond milk", "oat milk", "soy milk", "plant milk", "plant based milk", "rice milk"), "D",
     "Plant milks vary: unsweetened almond milk is the lightest at about 30 to 40 calories a cup but has only 1 g "
     "of protein, oat milk is creamier with more carbs, and soy milk is closest to dairy with about 7 g of protein. "
     "Pick an unsweetened one fortified with calcium and vitamin D.",
     None, True),
    (("hummus",), "G",
     "hummus is a healthy dip: chickpeas, tahini, olive oil and lemon give it protein, fiber and healthy fats. It's "
     "fairly calorie-dense, about 50 to 70 calories per 2 tablespoons, so pair it with vegetables rather than a "
     "whole bag of pita chips.",
     None, True),
    (("chia seeds", "chia", "flax seeds", "flaxseed", "flaxseeds", "seeds", "pumpkin seeds", "sunflower seeds"), "G",
     "chia, flax and other seeds are very nutritious: two tablespoons of chia have about 10 g of fiber, 4 g of "
     "protein and plant omega-3 fats, and ground flaxseed is similar. Stir them into yogurt, oatmeal or "
     "smoothies; pumpkin and sunflower seeds add magnesium and zinc.",
     None, True),
    (("kombucha",), "G",
     "kombucha is generally a healthy drink: it's fermented tea with live probiotics and far less sugar than soda, "
     "often 4 to 8 g a cup. Check the label, since some brands add more, and start with a small glass if you're "
     "not used to fermented foods.",
     None, True),
    (("sparkling water", "carbonated water", "seltzer", "soda water", "fizzy water"), "G",
     "sparkling water is just as hydrating as still water, and plain versions have no sugar or calories. The "
     "bubbles make it slightly acidic, but it's far gentler on teeth than soda; just check flavored ones for added "
     "sugar or sweeteners.",
     None, True),
    (("salad", "salads"), "G",
     "salads are a great choice, but the toppings decide it: creamy dressings, croutons, bacon and lots of cheese "
     "can push a big restaurant salad past 1,000 calories. Build yours on leafy greens and plenty of vegetables "
     "with a lean protein like chicken, beans or eggs, and use a vinaigrette.",
     None, True),
    (("spicy food", "spicy foods", "chili peppers", "hot peppers", "spicy"), "U",
     "spicy food is fine, even good, for most people: capsaicin, the compound that makes chili peppers hot, is "
     "linked to less inflammation and a slightly faster metabolism. It can set off heartburn or an upset stomach in "
     "some people, so let how you feel be your guide.",
     None, True),
    (("sushi",), "U",
     "sushi is one of the lighter takeout options: fish gives you protein and omega-3s, seaweed adds minerals, and "
     "a typical roll has about 250 to 350 calories. Go easy on tempura, cream cheese and spicy-mayo rolls and on "
     "soy sauce, which is very salty; sashimi and simple fish or vegetable rolls are the lightest.",
     None, True),
    # ---- fine in moderation, or it depends ----
    (("dark chocolate",), "M",
     "dark chocolate with at least 70% cocoa is one of the healthier treats: it has antioxidants, iron and "
     "magnesium and less sugar than milk chocolate. It's still rich in calories and fat, so a square or two a "
     "day, about 1 oz (30 g), is plenty.",
     None, True),
    (("peanut butter", "almond butter", "nut butter"), "M",
     "peanut butter is a good source of protein and healthy fats, about 7 g of protein per 2 tablespoons, but "
     "it's also around 190 calories a serving. Pick one with just peanuts and salt, since many brands add sugar "
     "and palm oil, and stick to a tablespoon or two.",
     None, True),
    (("cheese", "cheeses", "cheddar", "mozzarella", "parmesan", "feta"), "M",
     "cheese gives you protein and calcium but is high in saturated fat and salt, so it's best in small amounts, "
     "about 1 oz (30 g), roughly the size of a matchbox. Strong cheeses like Parmesan and aged cheddar give more "
     "flavor per bite, while cottage cheese, feta and mozzarella are lighter.",
     "The healthiest cheeses are cottage cheese and ricotta, which are high in protein and lower in fat, feta and "
     "fresh mozzarella, which have fewer calories, and Swiss, which is low in salt. Strong cheeses like Parmesan "
     "and aged cheddar are fine in small amounts, since a little gives a lot of flavor.", True),
    (("pasta", "spaghetti", "noodles"), "D",
     "Pasta can be part of a healthy diet: a cup of cooked pasta has about 200 calories, and it's big portions and "
     "creamy sauces that cause trouble. Whole-wheat or chickpea pasta has two to three times the fiber, and a "
     "tomato sauce with plenty of vegetables keeps it light.",
     "Whole-wheat pasta and bean or lentil pastas, like chickpea or red lentil, are the healthiest, with two to "
     "three times the fiber of regular pasta and, for the bean ones, about twice the protein. Pair any pasta with "
     "a tomato or vegetable sauce and some protein rather than a heavy cream sauce.", True),
    (("rice", "white rice"), "D",
     "White rice is fine in normal portions, but brown, wild or black rice and other whole grains are healthier, "
     "with more fiber, magnesium and B vitamins. Keep a serving to about a cupped handful, around 3/4 cup cooked, "
     "and pair it with vegetables and a protein so it doesn't spike your blood sugar.",
     "Brown, black and wild rice are the healthiest, since they keep the bran with its fiber, B vitamins and "
     "magnesium; basmati is the best of the white rices, with a gentler effect on blood sugar. Whatever the kind, "
     "a cupped handful, about 3/4 cup cooked, is a good portion.", True),
    (("bread", "white bread", "toast"), "D",
     "It depends on the bread: 100% whole-grain, whole-wheat, rye and sprouted breads are healthy, with fiber, B "
     "vitamins and minerals, while white bread is mostly refined flour that digests quickly. Look for 'whole' as "
     "the first ingredient and at least 3 g of fiber per slice.",
     "The healthiest breads are 100% whole-grain or whole-wheat, rye, and sprouted-grain breads like Ezekiel, "
     "which keep the fiber, B vitamins and minerals that white bread loses; real sourdough is a good choice too. "
     "Look for 'whole' as the first ingredient and at least 3 g of fiber per slice.", False),
    (("cereal", "cereals", "breakfast cereal", "breakfast cereals"), "D",
     "It depends on the cereal: plain whole-grain ones like oats, shredded wheat, bran flakes and plain Cheerios "
     "are healthy, while many frosted and kids' cereals are about a third sugar. Look for at least 3 g of fiber and "
     "under 6 g of sugar per serving, and add fruit for sweetness.",
     "The healthiest cereals are plain whole-grain ones: oatmeal, shredded wheat, bran flakes, plain Cheerios, "
     "Weetabix and unsweetened muesli. Look for a whole grain as the first ingredient, at least 3 g of fiber and "
     "under 6 g of sugar per serving, and sweeten it with fresh fruit.", True),
    (("granola", "granola bars", "granola bar", "muesli"), "D",
     "Granola sounds healthy but is often high in sugar and calories, around 200 to 300 calories per half cup in "
     "many brands. It does have whole oats, nuts and fiber, so pick one with under 6 g of sugar per serving, or "
     "make your own, and use it as a topping for yogurt rather than a full bowl.",
     None, True),
    (("red meat", "beef", "steak", "steaks", "pork", "lamb", "ground beef"), "D",
     "Red meat like beef, pork and lamb gives you protein, iron, zinc and B12, but eating a lot of it is linked to "
     "heart disease and bowel cancer. Guidelines suggest about three portions, 350 to 500 g cooked, a week, "
     "choosing lean cuts, and having fish, chicken or beans on other days.",
     None, True),
    (("meat", "meats"), "D",
     "Unprocessed meat in sensible portions fits a healthy diet: chicken, turkey and fish are the leanest, while "
     "red meat is best kept to about three portions a week. Processed meats like bacon, sausages, ham and hot dogs "
     "are the ones to limit most, since eating them regularly is linked to bowel cancer.",
     "The healthiest meats are skinless chicken and turkey, fish, and lean cuts of pork and beef like pork "
     "tenderloin, sirloin and 90% lean ground beef. Processed meats like bacon, sausages, salami and hot dogs are "
     "the least healthy, so keep those for now and then.", True),
    (("butter",), "D",
     "Butter is fine in small amounts, but it's high in saturated fat, about 7 g per tablespoon, so health "
     "guidelines suggest olive or canola oil for most cooking and keeping butter for flavor. A thin spread on "
     "toast is no problem.",
     None, True),
    (("coconut oil",), "D",
     "Coconut oil isn't the superfood it's marketed as: it's about 80 to 90% saturated fat, more than butter, which "
     "raises LDL cholesterol. It's fine now and then for flavor, but olive, canola or avocado oil are better for "
     "everyday cooking.",
     None, True),
    (("honey", "maple syrup", "agave"), "D",
     "Honey is slightly better than white sugar, with traces of antioxidants and a stronger sweetness so you may "
     "use less, but your body treats it as sugar all the same, about 17 g per tablespoon; maple syrup and agave "
     "are the same story. Use them sparingly, like any sweetener.",
     None, True),
    (("pizza",), "D",
     "Pizza can be a reasonable meal: a slice of cheese pizza has about 250 to 300 calories, and a thin crust with "
     "vegetables, chicken or part-skim mozzarella keeps it light. Deep-dish, stuffed crust and toppings like "
     "pepperoni and sausage add a lot of fat and salt, so stick to a slice or two and add a salad.",
     None, True),
    (("diet soda", "diet sodas", "diet coke", "coke zero", "diet drinks", "zero sugar soda"), "D",
     "Diet soda has no sugar or calories, so it's a better choice than regular soda, and the sweeteners in it are "
     "considered safe in normal amounts. It's still acidic, which is hard on your teeth, so water, sparkling water "
     "or unsweetened tea are better everyday drinks.",
     None, True),
    (("carbs", "carb", "carbohydrates", "carbohydrate"), "D",
     "Carbs aren't bad: they're your body's main fuel and should make up about half your calories. The healthy "
     "ones come with fiber, like whole grains, beans, fruit, vegetables and potatoes with the skin, while white "
     "bread, pastries, sweets and sugary drinks are the ones to cut back on.",
     None, True),
    (("fat", "fats", "dietary fat"), "D",
     "Not all fat is bad: the unsaturated fats in olive oil, nuts, seeds, avocados and oily fish are good for your "
     "heart, while saturated fat from butter, fatty meat and cheese is best kept moderate and trans fats avoided. "
     "Fat also keeps you full and helps you absorb vitamins A, D, E and K.",
     None, True),
    (("gluten",), "D",
     "Gluten is only a problem if you have celiac disease, a wheat allergy or a diagnosed sensitivity; for everyone "
     "else, whole grains that contain it, like whole wheat, barley and rye, are healthy. Gluten-free breads and "
     "snacks are often lower in fiber and higher in sugar or fat, so they aren't automatically healthier.",
     None, True),
    (("salt", "sodium"), "D",
     "Salt is fine in normal amounts, but most people eat about one and a half times the limit of 2,300 mg of "
     "sodium, about a teaspoon of salt, a day, which raises blood pressure. Most of it comes from bread, cheese, "
     "deli meats, soups and takeout, so cooking at home and tasting before you salt help the most.",
     None, True),
    (("hot chocolate", "hot cocoa", "drinking chocolate"), "M",
     "a mug of hot chocolate is a fine treat: made with milk and a packet mix it has about 200 calories and 20 to "
     "25 g of sugar, while cocoa itself brings some antioxidants and the milk adds protein and calcium. Make it "
     "with unsweetened cocoa, a teaspoon or two of sugar and milk for a much lighter cup than packets or café "
     "versions with whipped cream, which can top 400 calories.",
     None, True),
    (("pancakes", "pancake", "waffles", "waffle", "french toast"), "M",
     "a stack of pancakes or waffles from white flour, with butter and syrup, is mostly refined carbs and sugar, "
     "often 500 calories or more, so it's best as a weekend breakfast. Make them with whole-wheat or oat flour, "
     "add eggs or Greek yogurt on the side for protein, and top them with fruit instead of a lot of syrup.",
     None, True),
    (("bagel", "bagels"), "M",
     "a plain bagel has about 270 to 300 calories, roughly what four slices of bread have, and little fiber "
     "unless it's whole wheat. Pick a whole-grain one or eat half, and top it with eggs, smoked salmon, peanut "
     "butter or hummus rather than a thick layer of cream cheese so it keeps you full.",
     None, True),
    # ---- best kept as treats ----
    (("muffin", "muffins", "blueberry muffins", "bran muffins"), "L",
     "most bakery and café muffins are closer to cake: a large one has 400 to 600 calories and 30 to 40 g of "
     "sugar, even the blueberry and bran ones. Homemade muffins made with whole-wheat flour or oats, less sugar "
     "and fruit, in a smaller size, make a much better breakfast.",
     None, True),
    (("sugar", "added sugar", "white sugar", "sugars"), "L",
     "added sugar has calories but no nutrients, and too much is linked to weight gain, type 2 diabetes, heart "
     "disease and tooth decay. The American Heart Association suggests at most about 25 g (6 teaspoons) a day for "
     "women and 36 g (9 teaspoons) for men; the natural sugar in whole fruit and plain milk isn't the problem.",
     None, True),
    (("candy", "candies", "sweets", "gummies", "gummy bears", "lollipops", "candy bars", "candy bar"), "L",
     "candy is almost pure sugar: a candy bar or a small bag of gummies has 25 to 50 g, around a day's recommended "
     "limit, with no fiber or protein to fill you up. Keep it as an occasional treat, and have it after a meal "
     "rather than on an empty stomach.",
     None, True),
    (("donuts", "doughnuts", "donut", "doughnut", "pastries", "pastry", "croissants"), "L",
     "donuts and pastries are mostly refined flour, sugar and fat, about 250 to 350 calories each with little "
     "fiber or protein, so they leave you hungry again soon. They're best as a weekend treat rather than an "
     "everyday breakfast.",
     None, True),
    (("chocolate", "milk chocolate", "chocolates"), "L",
     "chocolate is a treat: milk chocolate is mostly sugar and fat, about 230 calories in a 1.5 oz bar. If you want "
     "some every day, a square or two of dark chocolate with 70% cocoa or more gives you antioxidants and less "
     "sugar.",
     None, True),
    (("soda", "sodas", "soft drinks", "soft drink", "coke", "cola", "fizzy drinks", "sugary drinks"), "L",
     "soda is one of the easiest things to cut: a 12 oz can has about 39 g of sugar, close to 10 teaspoons, and no "
     "nutrients. Sparkling water with lemon or lime, unsweetened iced tea or water infused with fruit are good "
     "swaps.",
     None, True),
    (("energy drinks", "energy drink", "red bull", "monster energy"), "L",
     "energy drinks often pack 80 to 300 mg of caffeine and 25 to 60 g of sugar in one can, which can cause "
     "jitters, a racing heart and poor sleep. Adults should stay under about 400 mg of caffeine a day from all "
     "sources, and coffee, tea or water are better pick-me-ups.",
     None, True),
    (("bacon", "sausage", "sausages", "hot dog", "hot dogs", "salami", "pepperoni", "deli meat", "deli meats",
      "lunch meat", "lunch meats", "processed meat", "processed meats", "ham", "spam", "jerky", "beef jerky"), "L",
     "processed meats like bacon, ham, sausages and hot dogs are high in salt and saturated fat, and the WHO links "
     "eating them regularly to a higher risk of bowel cancer. Keep them as an occasional treat, and choose fresh "
     "chicken, fish, eggs or beans more often.",
     None, True),
    (("french fries", "fries"), "L",
     "fries are high in calories, fat and salt, especially from fast-food fryers, where a large order tops 450 "
     "calories. Have them as an occasional treat, or make oven or air-fried wedges with the skin on, which give "
     "you the crunch with far less oil.",
     None, True),
    (("fried food", "fried foods", "deep fried food", "deep fried foods", "fried chicken"), "L",
     "fried foods soak up a lot of oil, so they're high in calories and fat, and eating them often is linked to "
     "weight gain and heart disease. Enjoy them now and then, and try oven-baking or air-frying at home for the "
     "same crunch with a fraction of the oil.",
     None, True),
    (("potato chips", "chips", "crisps", "tortilla chips"), "L",
     "chips are high in calories, fat and salt and easy to overeat, about 150 calories in a small 1 oz handful. "
     "Air-popped popcorn, roasted chickpeas, nuts or veggie sticks with hummus scratch the same itch with more "
     "fiber and protein.",
     None, True),
    (("ice cream", "gelato"), "L",
     "ice cream is a treat: a half-cup scoop has about 140 to 270 calories and 14 to 20 g of sugar depending on the "
     "brand. A small bowl now and then is fine; frozen yogurt, sorbet, frozen banana 'nice cream' or Greek yogurt "
     "with berries are lighter everyday options.",
     None, True),
    (("instant noodles", "instant ramen", "ramen noodles", "cup noodles", "pot noodles"), "L",
     "instant noodles are fine once in a while, but a single pack can have well over half a day's sodium and "
     "little protein, fiber or vitamins. Use half the seasoning packet and add an egg, frozen vegetables or "
     "leftover chicken to make it a more balanced meal.",
     None, True),
    (("fast food", "takeout", "takeaway", "junk food"), "L",
     "fast food meals like a burger, fries and soda can top 1,000 calories and a day's worth of salt, so they're "
     "best as an occasional meal. When you do eat it, choose grilled over fried, skip the large sizes, swap fries "
     "for a side salad or fruit, and drink water.",
     None, True),
]

# Healthier alternatives, keyed by a row's first name: "What's a healthier alternative to chips?", "I love ice
# cream. Is there a healthier option?" Leave out foods another entry already swaps: soda (drinks.py), fries,
# fried food, pasta and burgers (cooking/healthy.py), white rice and sugar (cooking).
SWAPS = {
    "potato chips":
        "For the crunch, try air-popped popcorn, roasted chickpeas, baked kale or veggie chips, a small handful of "
        "nuts, or cucumber, carrot and bell pepper sticks with hummus or salsa. If you do want real chips, pour one "
        "serving into a bowl instead of eating from the bag.",
    "ice cream":
        "Try frozen bananas blended into 'nice cream', Greek yogurt or frozen yogurt with berries, fruit sorbet, "
        "frozen grapes or a smoothie bowl. Lighter ice creams like Halo Top or Yasso bars have about a third of the "
        "calories, and a small scoop in a cup instead of a bowl helps too.",
    "candy":
        "Reach for fruit first, like grapes, berries, dates or a frozen banana, or try a square or two of 70% dark "
        "chocolate, dried mango, or strawberries dipped in a little melted chocolate. Pairing something sweet with "
        "protein, like apple slices with peanut butter, keeps the craving away longer.",
    "chocolate":
        "Switch to dark chocolate with 70% cocoa or more, which has less sugar and more antioxidants, and enjoy a "
        "square or two after a meal. Cacao nibs in yogurt, cocoa-dusted almonds, strawberries dipped in melted dark "
        "chocolate, or hot cocoa made with unsweetened cocoa powder and milk hit the same spot.",
    "donuts":
        "Try a whole-grain English muffin or toast with peanut butter and banana, Greek yogurt with granola and "
        "berries, a homemade banana-oat muffin, or a baked apple with cinnamon. When only a donut will do, a donut "
        "hole or half of one with a coffee satisfies the craving.",
    "bacon":
        "Turkey or chicken sausage and lower-sodium turkey slices are lighter, though still processed. For a smoky, "
        "salty hit, try smoked salmon, roasted chickpeas or mushrooms with smoked paprika, or tempeh 'bacon', and "
        "keep the real thing for weekends.",
    "cereal":
        "Swap sugary cereal for oatmeal or overnight oats, plain shredded wheat, bran flakes or plain Cheerios with "
        "fresh fruit, or Greek yogurt with berries and a few nuts. Look for at least 3 g of fiber and under 6 g of "
        "sugar per serving, and add banana or cinnamon for sweetness.",
    "bread":
        "Swap white bread for 100% whole-wheat, whole-grain, rye or sprouted bread, which have more fiber and keep "
        "you fuller, or use whole-wheat pitas and tortillas, lettuce wraps or slices of roasted sweet potato. Look "
        "for 'whole' as the first ingredient and at least 3 g of fiber per slice.",
    "energy drinks":
        "Black coffee, green tea or matcha give you caffeine without the sugar, at roughly 95, 30 and 70 mg a cup. "
        "For energy without caffeine, try water with lemon, a protein snack like nuts or yogurt, a short walk "
        "outside, or more sleep, since tiredness is often dehydration or a skipped meal.",
    "pizza":
        "Build it on a thin whole-wheat crust or a cauliflower base, or use pita, naan or a portobello cap, then pile "
        "on vegetables like peppers, mushrooms, onions and spinach. Go lighter on the cheese with part-skim "
        "mozzarella, choose grilled chicken or turkey sausage over pepperoni, and add a side salad.",
    "instant noodles":
        "Make it a meal: cook the noodles in low-sodium broth with half the seasoning packet, then add an egg, "
        "frozen vegetables, spinach or leftover chicken. Or try soba, udon or rice noodles in a quick homemade broth "
        "with ginger, garlic and soy sauce, which takes about 10 minutes.",
}
