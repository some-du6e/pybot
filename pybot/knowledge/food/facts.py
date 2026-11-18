"""Food facts: where foods come from and who invented them ("Where did pizza come from?", "Who invented
the sandwich?", "What's the history of sushi?"), and food superlatives (the hottest pepper, the most
expensive spice, the most eaten meat).

Origin entries carry +0.2: "what is the origin of sushi?" reads as a definition ask to the glossary,
whose definition says what sushi is but not where it came from.
"""

from ._shared import NOT_FOOD_FOR

ORIGIN_ASK = ["where", "origin", "origins", "originate", "originated", "originally from", "come from", "comes from",
              "came from", "invented", "invent", "inventor", "invention", "history", "first made", "created",
              "who made", "started", "begin", "began", "birthplace", "native to", "which country", "what country",
              "how old"]
NOT_ORIGIN = NOT_FOOD_FOR + ["how to make", "how do i make", "recipe", "near me", "where can i", "where to buy",
                             "where do i buy", "where should i", "where to get", "where can i get", "where to eat",
                             "where to find", "where do i find", "where is the best", "where do you buy", "store",
                             "storing", "shop", "delivery", "order", "where do you get", "where do i get",
                             "where to go", "where do i start", "where do i begin", "where to start", "where to begin",
                             "where do we start", "where do you start", "go bad", "goes bad", "stale", "moldy", "expired", "last", "career",
                             "nba", "basketball", "player", "steph", "stephen", "company", "brand", "iphone",
                             "coffee table*",
                             # "coffee naps, where you drink coffee right before napping" is a sleep ask
                             "nap", "naps", "napping", "napped"]

# (key, names, answer)
ORIGINS = [
    ("pizza", ["pizza", "pizzas"],
     "Pizza comes from Naples, Italy, where flatbreads with tomato were cheap street food by the 1700s. The "
     "Margherita, with tomato, mozzarella and basil in the colors of the Italian flag, is said to have been made for "
     "Queen Margherita in 1889, and Italian immigrants brought pizza to New York in the early 1900s."),
    ("pasta", ["pasta", "spaghetti", "macaroni"],
     "Pasta as we know it comes from Italy, where dried pasta was being made in Sicily by the 1100s; the story that "
     "Marco Polo brought it back from China is a myth. Noodles were eaten in China thousands of years earlier, so the "
     "two traditions grew up separately."),
    ("sushi", ["sushi"],
     "Sushi began in Southeast Asia and China as a way of preserving fish in fermented rice. In Japan it evolved, and "
     "in the 1820s Tokyo street stalls started serving nigiri, fresh fish on vinegared rice eaten right away. It "
     "spread worldwide from the 1970s, helped by the California roll."),
    ("hamburger", ["hamburger", "hamburgers", "burger", "burgers", "cheeseburger"],
     "The hamburger is named after Hamburg, Germany, whose minced beef steaks came to the US with German immigrants. "
     "Several American cooks claim to have first put the patty in a bun between about 1885 and 1904, and White Castle, "
     "founded in 1921, made burgers a fast-food staple."),
    ("hot_dog", ["hot dog", "hot dogs", "frankfurter"],
     "Hot dogs come from German sausages like the frankfurter (from Frankfurt) and the wiener (from Vienna), brought "
     "to the US by immigrants in the 1800s. Selling them in a bun took off at Coney Island in New York, where Nathan's "
     "opened in 1916."),
    ("fries", ["french fries", "fries"],
     "French fries most likely come from Belgium or France in the late 1700s; Belgians say villagers fried potatoes "
     "when the river froze and they couldn't catch fish. The name \"French fries\" probably spread after American "
     "soldiers ate them in French-speaking Belgium during World War I."),
    ("croissant", ["croissant", "croissants"],
     "The croissant grew out of the Austrian kipferl, a crescent-shaped bread brought to Paris by Viennese bakers in "
     "the 1830s. French bakers made it with flaky, buttery laminated dough in the early 1900s, and it became a symbol "
     "of the French breakfast."),
    ("bagel", ["bagel", "bagels"],
     "Bagels come from the Jewish communities of Poland, first recorded in Kraków in 1610. Immigrants brought them to "
     "New York in the late 1800s; boiling the dough before baking gives the classic chewy crust."),
    ("ice_cream", ["ice cream"],
     "Frozen sweet treats go back to ancient Persia and China, where snow was mixed with fruit and syrups. Ice cream "
     "made with milk and cream developed in Italy and France in the 1600s, and it became an everyday treat in the "
     "1800s after the hand-cranked ice cream maker was invented in 1843."),
    ("chocolate", ["chocolate", "cacao", "cocoa"],
     "Chocolate comes from the cacao tree, native to Central and South America. The Olmecs, Maya and Aztecs drank it "
     "as a bitter, spiced drink thousands of years ago; Spanish explorers brought it to Europe in the 1500s, where "
     "sugar was added, and the first chocolate bar was made in England in 1847."),
    ("coffee", ["coffee"],
     "Coffee comes from Ethiopia, where, legend says, a goatherd named Kaldi noticed his goats got lively after "
     "eating the berries. By the 1400s it was brewed in Yemen's Sufi monasteries, and it spread through the Middle "
     "East to Europe's coffeehouses in the 1600s."),
    ("tea", ["tea"],
     "Tea comes from China, where legend credits Emperor Shen Nung with discovering it around 2737 BC, when leaves "
     "blew into his boiling water. It spread across Asia, reached Europe with Dutch and Portuguese traders in the "
     "1600s, and became Britain's national drink."),
    ("ketchup", ["ketchup", "catsup"],
     "Ketchup started as a fermented fish sauce called kê-tsiap in southern China. British traders brought the idea "
     "home in the 1700s and made versions from mushrooms and walnuts; tomato ketchup appeared in the US in the early "
     "1800s, and Heinz made it a staple from 1876."),
    ("sandwich", ["sandwich", "sandwiches"],
     "The sandwich is named after John Montagu, the 4th Earl of Sandwich, who in the 1760s reportedly asked for meat "
     "between slices of bread so he could eat without leaving the card table. People ate food on bread long before, "
     "but his name stuck."),
    ("tacos", ["taco", "tacos"],
     "Tacos come from Mexico, where people have eaten food wrapped in corn tortillas for thousands of years; the word "
     "\"taco\" became common in the 1800s. Tacos al pastor, with spit-roasted pork, were created by Lebanese "
     "immigrants in Mexico City in the 1900s."),
    ("burrito", ["burrito", "burritos"],
     "Burritos come from northern Mexico, where flour tortillas are common, and became popular in the US Southwest in "
     "the early 1900s. The big Mission-style burrito, stuffed with rice and beans, was born in San Francisco in the "
     "1960s."),
    ("curry", ["curry", "curries"],
     "Curry dishes come from the Indian subcontinent, where spiced stews have been cooked for thousands of years. The "
     "word probably comes from the Tamil \"kari\" (sauce); British traders spread it worldwide, and curry powder "
     "itself is a British invention."),
    ("ramen", ["ramen"],
     "Ramen came to Japan from China in the late 1800s, through Chinese immigrants in port cities like Yokohama. It "
     "became a national favorite after World War II, and in 1958 Momofuku Ando invented instant ramen."),
    ("dumplings", ["dumpling", "dumplings"],
     "Dumplings are thought to have been invented in China about 1,800 years ago; legend credits the physician Zhang "
     "Zhongjing with wrapping meat and herbs in dough to warm people in winter. Today almost every cuisine has its "
     "own, from pierogi to ravioli."),
    ("potato_chips", ["potato chips", "potato chip", "crisps"],
     "Potato chips are often credited to George Crum, a chef in Saratoga Springs, New York, who in 1853 supposedly "
     "sliced potatoes paper-thin to annoy a picky customer. The story is probably exaggerated, but they were sold as "
     "\"Saratoga chips\" by the 1870s."),
    ("peanut_butter", ["peanut butter"],
     "The Aztecs ground peanuts into a paste, but modern peanut butter was patented in Canada by Marcellus Gilmore "
     "Edson in 1884 and promoted as a health food by John Harvey Kellogg in the 1890s. It took off after the 1904 St. "
     "Louis World's Fair."),
    ("chocolate_chip_cookie", ["chocolate chip cookie", "chocolate chip cookies"],
     "The chocolate chip cookie was invented in the 1930s by Ruth Wakefield at the Toll House Inn in Massachusetts, "
     "who chopped up a Nestlé chocolate bar and stirred it into her butter cookie dough."),
    ("donut", ["donut", "donuts", "doughnut", "doughnuts"],
     "Doughnuts came to America with Dutch settlers as olykoeks, \"oily cakes.\" The ring shape is credited to a sea "
     "captain, Hanson Gregory, who said he punched a hole in the middle in 1847 so the dough would cook evenly."),
    ("pretzel", ["pretzel", "pretzels"],
     "Pretzels are said to have been invented by European monks in the early Middle Ages, who twisted dough into the "
     "shape of arms crossed in prayer as a treat for children. They became a symbol of German bakeries, and German "
     "immigrants brought them to Pennsylvania."),
    ("popcorn", ["popcorn"],
     "Popcorn is one of the oldest snacks: popped corn found in Peru is about 6,700 years old. In the US it became a "
     "movie-theater staple during the Great Depression because it was cheap."),
    ("caesar_salad", ["caesar salad"],
     "The Caesar salad was invented in 1924 by Caesar Cardini, an Italian-American restaurant owner in Tijuana, Mexico, "
     "who put it together from what was left in the kitchen on a busy holiday weekend. It has nothing to do with "
     "Julius Caesar."),
    ("nachos", ["nachos"],
     "Nachos were invented in 1943 by Ignacio \"Nacho\" Anaya, a maître d' in Piedras Negras, Mexico, who topped "
     "fried tortilla chips with cheese and jalapeños for a group of visitors when the kitchen was closed."),
    ("paella", ["paella"],
     "Paella comes from Valencia, Spain, where farm workers cooked rice in a wide, shallow pan over an open fire in "
     "the 1800s with rabbit, chicken, snails and beans; seafood paella came later along the coast. \"Paella\" means "
     "pan in Valencian."),
    ("tiramisu", ["tiramisu"],
     "Tiramisu was created in the Veneto region of Italy, most often credited to the restaurant Le Beccherie in "
     "Treviso in the late 1960s or early 1970s. The name means \"pick me up,\" for its coffee and sugar."),
    ("cheesecake", ["cheesecake"],
     "Cheesecake goes back to ancient Greece, where a cake of cheese, honey and wheat was served to athletes at the "
     "first Olympic Games in 776 BC. The creamy New York version came after cream cheese was invented in 1872."),
    ("pho", ["pho"],
     "Pho comes from northern Vietnam in the early 1900s, around Hanoi, shaped by French beef-eating habits and Chinese "
     "noodle soups. It spread south after 1954 and around the world with Vietnamese refugees after 1975."),
    ("kimchi", ["kimchi"],
     "Kimchi goes back more than 2,000 years in Korea as a way to keep vegetables through winter by salting and "
     "fermenting them. The spicy red version came after chili peppers reached Korea in the late 1500s."),
    ("fried_chicken", ["fried chicken"],
     "Southern fried chicken grew out of Scottish frying traditions and West African seasoning brought by enslaved "
     "cooks in the American South. It spread nationwide in the 1900s, and Colonel Sanders sold his first Kentucky "
     "Fried Chicken franchise in 1952."),
    ("mac_and_cheese", ["mac and cheese", "macaroni and cheese", "mac n cheese"],
     "Macaroni and cheese recipes go back to a 14th-century English cookbook, and Thomas Jefferson helped make it "
     "popular in the US after tasting pasta in Europe. Kraft's boxed version arrived in 1937."),
    ("brownies", ["brownie", "brownies"],
     "The brownie was created at the Palmer House Hotel in Chicago for the 1893 World's Fair, when Bertha Palmer "
     "asked for a dessert ladies could eat from a boxed lunch; it had walnuts and an apricot glaze."),
    ("hummus", ["hummus"],
     "Hummus comes from the Middle East; the earliest known written recipes are from 13th-century Cairo, and today "
     "Lebanon, Syria, Israel and others all claim it."),
    ("guacamole", ["guacamole"],
     "Guacamole was first made by the Aztecs in Mexico, who called it ahuacamolli, \"avocado sauce.\""),
    ("bread", ["bread"],
     "Bread is one of the oldest foods: flatbreads were baked from wild grains about 14,000 years ago in what is now "
     "Jordan, before farming began, and leavened bread was developed in ancient Egypt."),
    ("cereal", ["breakfast cereal", "cereal", "cornflakes", "corn flakes"],
     "Breakfast cereal was invented in the US in the late 1800s as a health food: James Caleb Jackson made Granula in "
     "1863, and John Harvey Kellogg and his brother Will created cornflakes in 1894."),
    ("fortune_cookie", ["fortune cookie", "fortune cookies"],
     "Fortune cookies aren't from China: they came from Japanese bakers in California in the early 1900s and became "
     "linked to Chinese restaurants in the US after World War II."),
    ("pad_thai", ["pad thai"],
     "Pad thai was promoted as a national dish in the late 1930s and 1940s by Thai prime minister Plaek "
     "Phibunsongkhram, to build national pride and save rice by encouraging rice noodles."),
    ("potatoes", ["potato", "potatoes"],
     "Potatoes come from the Andes of Peru and Bolivia, where they were first farmed about 7,000 to 10,000 years ago. "
     "Spanish explorers brought them to Europe in the 1500s, and they became a staple food across the world."),
    ("tomatoes", ["tomato", "tomatoes"],
     "Tomatoes come from western South America and were first farmed in Mexico. Spanish explorers took them to Europe "
     "in the 1500s, where many people thought they were poisonous at first; Italy only embraced them in the 1700s."),
    ("chili_peppers", ["chili pepper", "chili peppers", "chilli peppers", "hot peppers"],
     "Chili peppers come from the Americas, first farmed in Mexico about 6,000 years ago. Portuguese and Spanish "
     "traders spread them in the 1500s, and they became central to Indian, Thai, Korean and Sichuan cooking."),
    ("bananas", ["banana", "bananas"],
     "Bananas come from Southeast Asia and Papua New Guinea, where they were first farmed about 7,000 years ago. "
     "Traders carried them to Africa and the Middle East, and Portuguese sailors took them to the Americas."),
    ("vanilla", ["vanilla"],
     "Vanilla comes from an orchid native to Mexico, first used by the Totonac people and the Aztecs to flavor "
     "chocolate. Most vanilla now comes from Madagascar, where the flowers are pollinated by hand."),
]


def _origin_entry(key, names, answer):
    phrases = list(names)
    for n in names:
        phrases += ["origin of " + n, "history of " + n, n + " come from", n + " originate", n + " originated",
                    "invented " + n, "invented the " + n]
    return {"id": "food.facts.origin." + key, "any": phrases, "also": [ORIGIN_ASK], "not": NOT_ORIGIN, "weight": 0.2,
            "answers": [answer]}


ENTRIES = [_origin_entry(*row) for row in ORIGINS]

ENTRIES += [
    {"id": "food.facts.hottest_pepper",
     "any": ["hottest pepper", "hottest peppers", "spiciest pepper", "spiciest peppers", "hottest chili",
             "spiciest chili", "hottest chilli", "spiciest chilli", "carolina reaper", "pepper x", "hottest chile",
             "spiciest thing", "spiciest food in the world", "hottest pepper in the world"],
     "not": NOT_FOOD_FOR + ["grow", "growing", "plant", "seeds", "where can i buy"],
     "answers": ["Pepper X took the record as the world's hottest pepper in 2023, at about 2.7 million Scoville heat "
                 "units, beating the Carolina Reaper (about 1.6 million) that held it for a decade. For comparison, a "
                 "jalapeño measures 2,500 to 8,000 and a habanero 100,000 to 350,000."]},
    {"id": "food.facts.expensive_spice",
     "any": ["most expensive spice", "priciest spice", "most valuable spice", "costliest spice", "why is saffron",
             "saffron so expensive", "saffron expensive"],
     "not": NOT_FOOD_FOR,
     "answers": ["Saffron is the most expensive spice, often thousands of dollars per kilogram, because each crocus "
                 "flower gives only three red threads (stigmas), picked by hand; it takes about 150,000 flowers to make "
                 "one kilo. Vanilla is usually second."]},
    {"id": "food.facts.most_eaten_meat",
     "any": ["most eaten meat", "most popular meat", "most consumed meat", "most common meat", "meat eaten the most",
             "meat do people eat the most"],
     "not": NOT_FOOD_FOR,
     "answers": ["Poultry and pork are the two most eaten meats in the world, with poultry now slightly ahead and "
                 "growing fastest; beef is a distant third. Pork leads in China and much of Europe, while chicken is "
                 "number one in the US."]},
    {"id": "food.facts.most_popular_fruit",
     "any": ["most popular fruit", "most eaten fruit", "most consumed fruit", "most common fruit",
             "most produced fruit", "fruit eaten the most"],
     "not": NOT_FOOD_FOR + ["your favorite", "your favourite"],
     "answers": ["Bananas are the world's most popular fruit by most measures and the most eaten fresh fruit in the "
                 "US; by tonnage grown, the top fruits are bananas, watermelons, apples and oranges (and tomatoes, if "
                 "you count them as a fruit, as botanists do)."]},
    {"id": "food.facts.most_consumed_drink",
     "any": ["most popular drink", "most consumed drink", "most consumed beverage", "most popular beverage",
             "most drunk drink", "most common drink"],
     "not": NOT_FOOD_FOR + ["cocktail", "cocktails", "alcoholic", "your favorite", "your favourite"],
     "answers": ["After water, tea is the most consumed drink in the world, with billions of cups drunk every day, "
                 "followed by coffee and then beer, the most popular alcoholic drink."]},
]
