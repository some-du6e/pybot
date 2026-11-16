"""Popular dishes by cuisine: "What's a popular Thai dish?", "What should I order at an Indian
restaurant?", "Any traditional Greek desserts?", "What's a typical Japanese breakfast?".

Entries match the adjective ("thai", "greek") with a food word. Country names ("food in Japan") are
answered by the travel destinations module at 0.8, and "what is Thai cuisine?" by the glossary, so
these entries take the remaining asks: popular dishes, desserts and breakfasts. Each row gives three
or more named dishes with a few words on each.

Each cuisine becomes up to three entries: dishes (weight -0.1 where pybot/knowledge/lists/food.py has
a row for the cuisine, so the examples module answers plain list asks), and desserts and breakfast
(+0.12, narrower than any generic dessert or breakfast list).
"""

from ._shared import NOT_FOOD_FOR

FOOD_WORDS = ["dish", "dishes", "food", "foods", "cuisine", "cuisines", "meal", "meals", "recipe", "recipes",
              "cooking", "cook", "restaurant", "restaurants", "menu", "specialty", "specialties", "speciality",
              "specialities", "delicacy", "delicacies", "eat", "eating", "takeout", "take out", "takeaway",
              "street food", "snack", "snacks", "lunch", "dinner", "like"]
SWEET_WORDS = ["dessert", "desserts", "sweets", "pastry", "pastries", "cake", "cakes", "treat", "treats", "cookies",
               "sweet tooth", "something sweet", "sweet dish", "sweet dishes", "sweet food", "sweet foods"]
BREAKFAST_WORDS = ["breakfast", "breakfasts", "brunch"]
NOT_SWEET = ["sweet and sour", "sweet potato", "sweet potatoes", "sweet chili", "sweet corn", "sweet soy"]
# Cuisines with their own row in pybot/knowledge/lists/food.py (examples module, 0.72 on list asks): our
# dishes entry yields to it there and still answers other phrasings ("what's Thai food like?").
COVERED = {"spanish", "italian", "mexican", "japanese", "chinese", "indian", "thai", "french", "greek", "korean",
           "american"}
# Words for a language, not a cuisine: "I'm learning Spanish, what words should I know?"
LANG = ["language", "languages", "speak", "speaking", "speaker", "speakers", "lesson", "lessons", "word", "words",
        "phrase", "phrases", "say", "translate", "translation", "fluent", "verb", "verbs", "grammar", "pronounce",
        "pronunciation", "accent", "subtitles", "class", "classes", "teacher", "course", "duolingo", "learn to speak"]
# How-to asks ("how do I cook pad thai?") want steps, not a list of dishes.
NOT_CUISINE = ["dog food", "cat food", "pet food", "how do i", "how to", "how can i", "how long", "recipe for"]

# (key, adjectives, dishes, desserts or None, breakfast or None, extra not-phrases)
CUISINES = [
    ("spanish", ["spanish"],
     "Paella is the famous one: saffron rice cooked in a wide pan with seafood, chicken or rabbit, from Valencia. "
     "Also try tortilla española (a thick potato and onion omelet), gazpacho (chilled tomato soup), patatas bravas "
     "with spicy sauce, and tapas like garlic shrimp (gambas al ajillo) or jamón ibérico.",
     "Churros dipped in thick hot chocolate are the classic, along with flan (caramel custard), crema catalana "
     "(Spain's citrus and cinnamon take on crème brûlée), tarta de Santiago (an almond cake from Galicia) and "
     "turrón, the almond nougat eaten at Christmas.",
     "A Spanish breakfast is light: pan con tomate (toast rubbed with tomato, olive oil and salt), a slice of "
     "tortilla española, or churros with hot chocolate, with a café con leche. Lunch comes late, around 2 pm, so "
     "many people add a mid-morning snack.",
     LANG + ["spanish rice"]),
    ("italian", ["italian"],
     "Pizza and pasta lead the way: Neapolitan pizza margherita, spaghetti carbonara (egg, pecorino and crispy "
     "guanciale), lasagna alla bolognese and creamy risotto alla milanese. Also try osso buco (braised veal shanks), "
     "eggplant parmigiana, and bruschetta or arancini (fried risotto balls) to start.",
     "Tiramisu (coffee-soaked ladyfingers layered with mascarpone cream) is the best known, followed by gelato, "
     "panna cotta (a silky set cream, often with berry sauce), cannoli from Sicily filled with sweet ricotta, and "
     "crunchy almond biscotti for dunking in coffee.",
     "Italians keep breakfast small and sweet: a cappuccino with a cornetto (the Italian croissant, often filled "
     "with jam or custard), or biscotti dunked in coffee, often standing at a bar counter. Savory breakfasts are rare.",
     LANG + ["italian dressing", "italian seasoning", "italian sausage", "italian greyhound", "italian greyhounds",
             "italian ice", "italian bread", "italian beef"]),
    ("mexican", ["mexican"],
     "Tacos are the icon, especially tacos al pastor (spit-roasted pork with pineapple). Also try enchiladas, "
     "tamales (corn dough steamed in husks), chiles rellenos, pozole (a hearty hominy stew) and mole poblano, a rich "
     "sauce of chilies, spices and a little chocolate. Fresh guacamole with chips is a must.",
     "Churros with cinnamon sugar, flan, tres leches cake (sponge soaked in three kinds of milk), arroz con leche "
     "(cinnamon rice pudding) and conchas, sweet buns with a crackly shell-patterned top. On a hot day, paletas, "
     "fresh fruit ice pops, are perfect.",
     "Mexican breakfasts are hearty: huevos rancheros (fried eggs on tortillas with salsa), chilaquiles (tortilla "
     "chips simmered in red or green salsa, topped with egg, cream and cheese), breakfast tamales, or molletes, "
     "toasted rolls with beans and cheese, with hot chocolate or café de olla.",
     []),
    ("japanese", ["japanese"],
     "Sushi and ramen are the famous ones, followed by tempura (light, crispy battered shrimp and vegetables), "
     "teriyaki chicken, tonkatsu (breaded pork cutlet), okonomiyaki (a savory cabbage pancake) and udon noodle soup. "
     "A bowl of miso soup with rice and pickles is the everyday staple.",
     "Mochi (chewy rice cakes, often filled with sweet red bean paste or ice cream), dorayaki (two pancakes around "
     "red bean paste), matcha treats like matcha ice cream, taiyaki (fish-shaped cakes) and fluffy Japanese "
     "cheesecake, which is much lighter than the New York kind.",
     "A traditional Japanese breakfast is a savory set: steamed rice, miso soup, grilled salmon or mackerel, "
     "pickles, and often natto (fermented soybeans) or tamagoyaki, a slightly sweet rolled omelet. On busy mornings "
     "many people just have toast and coffee.",
     LANG + ["japanese maple", "japanese beetle", "japanese beetles", "japanese knotweed", "japanese garden",
             "japanese knife", "japanese knives"]),
    ("indian", ["indian"],
     "Butter chicken and chicken tikka masala are the crowd favorites, along with biryani (spiced layered rice), "
     "palak paneer (spinach with fresh cheese), chana masala (chickpea curry), dal and crispy samosas. Scoop it all "
     "up with warm naan, and try a mango lassi on the side.",
     "Gulab jamun (soft fried milk balls in rose and cardamom syrup), rasmalai (cheese patties in sweet saffron "
     "milk), kheer (rice pudding with cardamom), jalebi (crisp, syrupy spirals) and kulfi, a dense Indian ice cream "
     "flavored with pistachio or mango.",
     "Breakfast varies by region: idli (steamed rice cakes) and dosa (crispy rice and lentil crepes) with sambar and "
     "chutney in the south, aloo paratha (potato-stuffed flatbread) with yogurt in the north, and poha (flattened "
     "rice with onion, turmeric and peanuts) in the west, usually with masala chai.",
     ["american indian", "native american", "indian ocean", "indian summer", "west indian", "indian head"]),
    ("chinese", ["chinese"],
     "Try Peking duck with thin pancakes, kung pao chicken (with peanuts and dried chilies), mapo tofu from Sichuan, "
     "sweet and sour pork, chow mein and egg fried rice. Dumplings (jiaozi) and dim sum, like har gow shrimp "
     "dumplings and fluffy char siu bao buns, are perfect for sharing.",
     "Egg tarts with flaky pastry, mooncakes for the Mid-Autumn Festival, tangyuan (sweet glutinous rice balls in "
     "syrup), red bean buns, mango pudding and sesame balls are the classics, though many meals simply end with "
     "fresh fruit.",
     "A classic Chinese breakfast is congee (silky rice porridge) with youtiao (fried dough sticks) and warm soy "
     "milk, or steamed baozi buns, jianbing (a crispy savory crepe) from a street stall, and in the south, dim sum "
     "with tea.",
     LANG + ["new year", "zodiac", "checkers", "medicine", "herbs"]),
    ("thai", ["thai"],
     "Pad thai (stir-fried rice noodles with egg, peanuts and lime) is the famous one, along with green curry, "
     "massaman curry, tom yum (hot and sour shrimp soup), pad kra pao (holy basil stir-fry with a fried egg) and "
     "som tam, a spicy green papaya salad. Ask for mild if you're new to the heat.",
     "Mango sticky rice is the classic: sweet coconut sticky rice with ripe mango. Also try khanom krok (little "
     "coconut pancakes), bananas simmered in coconut milk, coconut ice cream, and tub tim grob, crunchy water "
     "chestnut 'rubies' in sweet coconut milk.",
     "Thai breakfasts are often savory: jok (rice porridge with pork and ginger), khao tom (rice soup), grilled pork "
     "skewers with sticky rice, or patongo (fried dough) with soy milk or a sweet Thai iced coffee.",
     LANG + ["massage", "boxing", "muay thai"]),
    ("french", ["french"],
     "Coq au vin (chicken braised in red wine), beef bourguignon, ratatouille, quiche Lorraine, French onion soup "
     "and steak frites are the classics. For something lighter, try a croque monsieur or a salade niçoise, and save "
     "room for the cheese course.",
     "Crème brûlée, chocolate mousse, crêpes, macarons, éclairs and tarte Tatin (an upside-down caramelized apple "
     "tart) are the classics, plus profiteroles filled with cream and drizzled with chocolate. A good pâtisserie "
     "will have most of them.",
     "The French keep breakfast simple and sweet: a croissant or pain au chocolat, or a tartine (a slice of "
     "baguette with butter and jam), with a café au lait or hot chocolate. Eggs and savory dishes are more of a "
     "brunch thing.",
     LANG + ["french fries", "french fry", "french toast", "french press", "french bread", "french braid",
             "french braids", "french door", "french doors", "french bulldog", "french bulldogs", "frenchie",
             "french horn", "french manicure", "french tip", "french tips", "french dressing", "french onion dip",
             "french kiss", "french vanilla"]),
    ("greek", ["greek"],
     "Moussaka (layers of eggplant, spiced meat and béchamel), souvlaki and gyros, spanakopita (spinach and feta "
     "pie), dolmades (stuffed vine leaves) and a Greek salad of tomato, cucumber, olives and a slab of feta. Scoop "
     "it up with warm pita and tzatziki, a garlicky yogurt and cucumber dip.",
     "Baklava (layers of filo, nuts and honey syrup) is the best known, followed by loukoumades (little honey-soaked "
     "doughnuts), galaktoboureko (custard baked in crisp filo), Greek yogurt with honey and walnuts, and "
     "koulourakia, buttery twisted cookies made at Easter.",
     None,
     LANG + ["greek yogurt", "greek yoghurt", "greek god", "greek gods", "greek goddess", "greek myth",
             "greek myths", "mythology", "greek alphabet", "greek letter", "greek letters", "fraternity",
             "sorority", "greek life"]),
    ("korean", ["korean"],
     "Bibimbap (rice topped with vegetables, egg and spicy gochujang), Korean barbecue like bulgogi and pork belly "
     "(samgyeopsal), kimchi jjigae (kimchi stew), japchae (stir-fried glass noodles) and crispy Korean fried "
     "chicken. Tteokbokki, chewy rice cakes in a sweet and spicy sauce, is the favorite street snack.",
     "Bingsu (fluffy shaved milk ice piled with red bean, fruit or mango) is the big one, along with hotteok "
     "(pancakes filled with brown sugar and cinnamon), yakgwa (honey cookies), songpyeon (rice cakes made for "
     "Chuseok) and bungeoppang, fish-shaped pastries filled with red bean.",
     "A traditional Korean breakfast looks like any other meal: rice, a soup or stew (often doenjang or seaweed "
     "soup), kimchi and a few banchan side dishes, sometimes with grilled fish or a rolled omelet. Gyeran-ppang, a "
     "sweet egg bread, is a popular street breakfast.",
     LANG + ["skincare", "skin care", "drama", "dramas", "k pop", "kpop"]),
    ("vietnamese", ["vietnamese"],
     "Pho (beef or chicken noodle soup with fresh herbs, lime and chili) is the classic, along with banh mi (a "
     "baguette sandwich with pickled vegetables), fresh spring rolls with peanut sauce, bun cha (grilled pork with "
     "rice noodles) and com tam, broken rice with a grilled pork chop. Finish with a Vietnamese iced coffee.",
     "Che (sweet soups and puddings with beans, jelly, fruit and coconut milk) is the everyday treat, along with "
     "banh flan (caramel custard, often with coffee), xoi (sweet sticky rice), banh chuoi (banana cake) and coconut "
     "jelly. Vietnamese iced coffee with condensed milk works as dessert too.",
     "Vietnamese breakfast is usually something hot from a street stall: a bowl of pho, banh mi, xoi (sticky rice "
     "with toppings) or banh cuon (steamed rice rolls with pork), with strong iced coffee and condensed milk.",
     LANG),
    ("middle_eastern", ["middle eastern", "lebanese", "levantine", "syrian", "palestinian", "jordanian", "arab"],
     "Hummus, falafel, shawarma and tabbouleh (a parsley and bulgur salad) are the classics, along with baba "
     "ganoush (smoky eggplant dip), fattoush, kibbeh and grilled kebabs. A mezze spread with warm pita is the best "
     "way to taste a bit of everything.",
     "Baklava, knafeh (warm cheese pastry soaked in syrup), maamoul (date or nut-filled semolina cookies), Turkish "
     "delight and basbousa, a syrup-soaked semolina cake. They're usually served with strong coffee or mint tea.",
     "Breakfast is a spread: labneh (thick strained yogurt) with olive oil, ful medames (stewed fava beans), hummus, "
     "manakish (flatbread with za'atar or cheese), olives, tomatoes and cucumber, with sweet tea.",
     LANG),
    ("turkish", ["turkish"],
     "Kebabs are the stars (döner, Adana and İskender), along with lahmacun (a thin flatbread topped with spiced "
     "meat), pide (boat-shaped pizza), manti (tiny dumplings with garlic yogurt) and a meze spread of stuffed vine "
     "leaves and dips. Finish with a small glass of strong black tea.",
     "Baklava with pistachios, Turkish delight (lokum), künefe (crispy shredded pastry with melted cheese and "
     "syrup), sütlaç (baked rice pudding) and dondurma, a stretchy, chewy ice cream. Pair any of them with a Turkish "
     "coffee.",
     "Turkish breakfast (kahvaltı) is a feast of small plates: white cheese, olives, tomatoes and cucumbers, honey "
     "with kaymak (clotted cream), jams, simit (sesame bread rings) and menemen, eggs scrambled with tomatoes and "
     "peppers, all with endless glasses of tea.",
     LANG + ["turkish airlines", "turkish bath", "turkish towel", "turkish towels", "turkish rug", "turkish carpet"]),
    ("american", ["american"],
     "Burgers, hot dogs, fried chicken, mac and cheese and barbecue are the icons, and each region has its own: "
     "brisket in Texas, pulled pork in the Carolinas, gumbo in Louisiana, clam chowder in New England, deep-dish "
     "pizza in Chicago and cheesesteaks in Philadelphia.",
     "Apple pie is the classic, along with chocolate chip cookies, brownies, New York cheesecake, pumpkin pie at "
     "Thanksgiving, key lime pie from Florida, s'mores around a campfire, and banana splits.",
     "The classic American breakfast is eggs any style with bacon or sausage, hash browns and toast, or a stack of "
     "pancakes or waffles with maple syrup. Diners add biscuits and gravy, breakfast burritos and French toast.",
     ["american cheese", "american football", "native american", "native americans", "american indian",
      "african american", "latin american", "south american", "central american", "north american",
      "american girl", "american idol", "american airlines", "american express", "american revolution",
      "american history", "american flag", "asian american"]),
    ("british", ["british", "english"],
     "Fish and chips, a full English breakfast, a Sunday roast with Yorkshire puddings, shepherd's pie, bangers and "
     "mash and a Cornish pasty are the classics, and chicken tikka masala is a modern British favorite too.",
     "Sticky toffee pudding, apple crumble with custard, Victoria sponge, trifle, Eton mess (meringue, cream and "
     "strawberries), bread and butter pudding, and scones with clotted cream and jam at afternoon tea.",
     "A full English breakfast is fried eggs, bacon, sausages, baked beans, grilled tomato, mushrooms, toast or "
     "fried bread, and often black pudding, with a mug of tea. On weekdays most people keep it to toast, cereal or "
     "porridge.",
     LANG + ["english muffin", "english muffins", "english breakfast tea", "english channel", "english literature",
             "english homework", "english bulldog", "english bulldogs", "english garden", "english ivy",
             "english major", "british shorthair", "british airways", "british museum", "british history"]),
    ("german", ["german"],
     "Bratwurst and other sausages, schnitzel (a breaded, pan-fried cutlet), sauerbraten (marinated pot roast), "
     "soft pretzels, spätzle (little egg noodles, great baked with cheese as käsespätzle), potato salad and "
     "sauerkraut. In Bavaria, try a roast pork knuckle with a beer.",
     "Black Forest cake (chocolate sponge, cherries, kirsch and whipped cream), apple strudel, Bienenstich ('bee "
     "sting' cake with a honey-almond top), German cheesecake made with quark, and Christmas treats like stollen "
     "and lebkuchen.",
     "German breakfast centers on fresh bread rolls (Brötchen) with butter, cold cuts, cheese, jam or honey, plus a "
     "soft-boiled egg and coffee. Weekend breakfasts get bigger, with muesli, yogurt and smoked salmon.",
     LANG + ["german shepherd", "german shepherds", "german measles", "german car", "german cars"]),
    ("moroccan", ["moroccan"],
     "Tagine is the signature: lamb or chicken slow-cooked in a cone-lidded clay pot with apricots, olives or "
     "preserved lemon. Also try couscous with seven vegetables, harira (a tomato, lentil and chickpea soup), "
     "pastilla (a sweet and savory pie) and sweet mint tea with everything.",
     "Chebakia (sesame cookies fried and soaked in honey), m'hencha (a coiled 'snake' pastry filled with almond "
     "paste), ghriba cookies, sellou (toasted flour with sesame and almonds), and simply fresh dates or oranges with "
     "cinnamon, always with mint tea.",
     None, ["moroccan rug", "moroccan rugs", "moroccan oil"]),
    ("ethiopian", ["ethiopian", "eritrean"],
     "Everything comes on injera, a spongy, slightly sour flatbread made from teff that you tear and use to scoop. "
     "Try doro wat (spicy chicken stew with a boiled egg), misir wat (red lentils in berbere spice), tibs (sautéed "
     "beef or lamb) and shiro (a chickpea stew); a vegetarian combo platter is a great introduction.",
     None, None, []),
    ("brazilian", ["brazilian"],
     "Feijoada (black bean stew with pork, served with rice, greens and orange slices) is the national dish. Also "
     "try pão de queijo (chewy cheese bread), churrasco (grilled meats carved at the table), moqueca (fish stew with "
     "coconut milk) and coxinha, fried chicken croquettes.",
     "Brigadeiros (chocolate fudge balls rolled in sprinkles) are the party classic, along with pudim (caramel "
     "flan), quindim (a glossy coconut and egg yolk custard), beijinhos (coconut truffles) and açaí bowls topped "
     "with banana and granola.",
     None, ["brazilian wax", "jiu jitsu", "blowout"]),
    ("peruvian", ["peruvian"],
     "Ceviche (fresh raw fish cured in lime juice with chili and red onion) is the star, plus lomo saltado (a beef "
     "stir-fry with tomatoes and fries), ají de gallina (chicken in a creamy yellow chili sauce), anticuchos "
     "(grilled skewers) and causa, layered mashed potato with chicken or tuna. Try it all with a pisco sour.",
     "Picarones (squash and sweet potato doughnuts with fig syrup), suspiro a la limeña (caramel custard topped with "
     "meringue), alfajores (cookies filled with dulce de leche), mazamorra morada (purple corn pudding) and arroz "
     "con leche.",
     None, []),
    ("caribbean", ["jamaican", "caribbean", "west indian", "trinidadian"],
     "Jerk chicken (marinated with scotch bonnet peppers and allspice, then grilled) is the famous one, along with "
     "ackee and saltfish (Jamaica's national dish), curry goat, oxtail stew, rice and peas cooked in coconut milk, "
     "and beef patties. Fried sweet plantains go with everything.",
     "Rum cake, sweet potato pudding, gizzada (coconut tarts), coconut drops, and fried plantains with brown sugar; "
     "at Christmas, black cake, a rich fruitcake soaked in rum.",
     None, ["cruise", "cruises", "island", "islands"]),
    ("filipino", ["filipino", "philippine", "pinoy"],
     "Adobo (chicken or pork braised in vinegar, soy sauce, garlic and bay leaf) is the national favorite, along "
     "with sinigang (a sour tamarind soup), lechon (whole roast pig with crackling skin), pancit (stir-fried "
     "noodles), kare-kare (oxtail in peanut sauce) and lumpia, crispy spring rolls.",
     "Halo-halo (shaved ice layered with sweet beans, fruit, jelly, ube and leche flan) is the classic, along with "
     "leche flan, ube halaya (purple yam jam), bibingka (coconut rice cake baked in banana leaves) and turon, banana "
     "spring rolls with caramelized sugar.",
     None, LANG),
    ("indonesian", ["indonesian"],
     "Nasi goreng (fried rice with sweet soy sauce and a fried egg) is the national favorite, along with satay "
     "skewers with peanut sauce, beef rendang slow-cooked in coconut milk and spices, gado-gado (vegetables, tofu "
     "and egg with peanut sauce) and soto ayam, a fragrant turmeric chicken soup.",
     "Klepon (pandan rice balls filled with palm sugar), martabak manis (a thick sweet pancake stuffed with "
     "chocolate, cheese or peanuts), es campur (shaved ice with fruit and jelly) and kue lapis, a layered steamed "
     "cake.",
     None, LANG),
    ("malaysian", ["malaysian", "singaporean"],
     "Nasi lemak (coconut rice with sambal, fried anchovies, peanuts and egg) is the national dish, along with roti "
     "canai with curry, char kway teow (smoky fried flat noodles), laksa (spicy coconut noodle soup), Hainanese "
     "chicken rice and satay with peanut sauce.",
     "Cendol (shaved ice with pandan jelly, coconut milk and palm sugar syrup), ais kacang (shaved ice with beans, "
     "corn and syrup), kuih (colorful bite-size cakes, many made with coconut and pandan) and pisang goreng, crispy "
     "fried bananas.",
     None, LANG),
    ("russian", ["russian"],
     "Borscht (beet soup with sour cream, shared with Ukraine), pelmeni (meat dumplings), beef stroganoff, blini "
     "(thin pancakes with sour cream, jam or caviar), pirozhki (stuffed buns) and Olivier salad, a potato salad "
     "that's a must at New Year.",
     "Syrniki (sweet farmer's cheese pancakes), medovik (a layered honey cake), ptichye moloko ('bird's milk' cake "
     "with a soft soufflé filling), pryaniki (spiced honey cookies) and blini with jam or condensed milk.",
     None, LANG + ["russian twist", "russian twists", "russian roulette", "russian doll", "russian dolls",
                   "russian blue"]),
    ("ukrainian", ["ukrainian"],
     "Borscht is the national dish: beet soup with sour cream, served with garlicky bread rolls called pampushky. "
     "Also try varenyky (dumplings filled with potato, cheese or cherries), holubtsi (stuffed cabbage rolls), deruny "
     "(potato pancakes) and chicken Kyiv.",
     None, None, LANG),
    ("polish", ["polish"],
     "Pierogi (dumplings filled with potato and cheese, sauerkraut and mushroom, or meat) are the best known, along "
     "with bigos (hunter's stew of sauerkraut and meats), żurek (sour rye soup with sausage and egg), gołąbki "
     "(stuffed cabbage rolls) and kielbasa sausage.",
     "Pączki (jam or rose-filled doughnuts, eaten on Fat Thursday), sernik (Polish cheesecake), szarlotka (apple "
     "cake), makowiec (poppy seed roll) and kremówka, a cream-filled puff pastry.",
     None, LANG + ["nail polish", "shoe polish", "polish my", "polish the", "polish it", "polishing", "polish off"]),
    ("irish", ["irish"],
     "Irish stew (lamb with potatoes, onions and carrots), colcannon (mashed potatoes with cabbage or kale), soda "
     "bread, boxty (potato pancakes), bacon and cabbage, and coddle, a Dublin sausage and potato stew. A full Irish "
     "breakfast adds black and white pudding.",
     "Barmbrack (a tea-soaked fruit loaf), apple cake with custard, Irish cream cheesecake, Guinness chocolate cake "
     "and porter cake.",
     None, ["irish setter", "irish wolfhound", "irish dance", "irish dancing", "irish accent", "irish coffee"]),
    ("cuban", ["cuban"],
     "Ropa vieja (shredded beef in a tomato and pepper sauce) is the national dish, along with the Cuban sandwich "
     "(roast pork, ham, Swiss cheese, pickles and mustard, pressed), picadillo, moros y cristianos (black beans and "
     "rice) and fried sweet plantains.",
     "Flan, tres leches cake, pastelitos de guayaba (guava pastries), arroz con leche, and a sweet, strong cafecito "
     "to finish.",
     None, ["cuban cigar", "cuban cigars", "cuban link", "cuban missile"]),
    ("portuguese", ["portuguese"],
     "Bacalhau (salt cod, cooked in hundreds of ways), grilled sardines, caldo verde (a kale and potato soup), "
     "francesinha (Porto's meat-stuffed sandwich in beer sauce) and piri-piri chicken, with pastéis de nata, the "
     "famous custard tarts, for dessert.",
     "Pastéis de nata (flaky custard tarts with caramelized tops) are the must-try, along with arroz doce (cinnamon "
     "rice pudding), bolo de bolacha (a biscuit and coffee cream cake), pão de ló (sponge cake) and ovos moles from "
     "Aveiro.",
     None, LANG + ["portuguese water dog"]),
    ("argentinian", ["argentinian", "argentine", "argentinean"],
     "Asado (a slow wood-fired barbecue of beef cuts and chorizo) with chimichurri is the heart of it, along with "
     "empanadas, milanesa (a breaded cutlet), provoleta (grilled provolone) and locro, a hearty corn and meat stew.",
     "Anything with dulce de leche: alfajores (cookie sandwiches), panqueques con dulce de leche, flan topped with "
     "it, plus facturas (sweet pastries) with a cup of mate.",
     None, ["tango"]),
    ("colombian", ["colombian"],
     "Bandeja paisa (beans, rice, ground beef, chicharrón, chorizo, a fried egg, plantain and avocado on one plate), "
     "arepas (corn cakes, often with cheese), ajiaco (a chicken and potato soup with corn), sancocho (a hearty stew) "
     "and empanadas.",
     "Obleas (thin wafers with arequipe caramel), buñuelos (cheese fritters at Christmas), natilla, arroz con leche, "
     "and bocadillo, guava paste served with fresh cheese.",
     None, ["colombian coffee"]),
    ("persian", ["persian", "iranian"],
     "Kebabs like koobideh (minced lamb or beef) and joojeh (saffron chicken) with fluffy saffron rice, ghormeh "
     "sabzi (an herb and kidney bean stew), fesenjan (chicken in pomegranate and walnut sauce) and tahdig, the prized "
     "crispy rice from the bottom of the pot.",
     "Saffron and rosewater ice cream (bastani sonnati), sholeh zard (saffron rice pudding), faloodeh (frozen rose "
     "noodles), gaz (pistachio nougat) and Persian-style baklava with almonds and cardamom.",
     None, LANG + ["persian cat", "persian cats", "persian rug", "persian rugs", "persian carpet", "persian empire",
                   "persian gulf"]),
    ("west_african", ["nigerian", "west african", "ghanaian"],
     "Jollof rice (rice cooked in a spicy tomato and pepper sauce) is the famous one, along with suya (spiced grilled "
     "beef skewers), egusi soup (ground melon seeds with greens) with pounded yam, moi moi (steamed bean pudding) "
     "and fried plantains (dodo).",
     "Puff-puff (fluffy fried dough balls), chin chin (crunchy fried dough bites), coconut candy, and kelewele, "
     "spicy fried plantain cubes, a sweet-and-spicy street snack in Ghana.",
     None, []),
    ("swedish", ["swedish"],
     "Swedish meatballs with lingonberry jam, cream sauce and mashed potatoes are the classic, along with gravlax "
     "(cured salmon with dill), pickled herring, toast skagen (shrimp on toast) and Janssons frestelse, a creamy "
     "potato and anchovy bake.",
     "Kanelbullar (cinnamon buns, a must with coffee at fika), princess cake (sponge, cream and custard under green "
     "marzipan), semlor (cardamom buns filled with almond paste and cream) and kladdkaka, a gooey chocolate cake.",
     None, LANG + ["swedish massage", "swedish death cleaning"]),
    ("nordic", ["scandinavian", "nordic", "norwegian", "danish food", "danish cuisine", "danish dishes", "finnish"],
     "Nordic food is built on fish, rye and berries: open-faced sandwiches (smørrebrød), cured salmon (gravlax), "
     "pickled herring, Swedish meatballs with lingonberries, Norwegian fish soup and dense rye bread, plus cardamom "
     "and cinnamon pastries with coffee.",
     "Cinnamon and cardamom buns, Danish pastries, æbleskiver (round Danish pancake puffs), Norwegian waffles with "
     "brown cheese, and berry desserts like lingonberry or cloudberry with cream.",
     None, LANG + ["design", "furniture", "interior"]),
    ("swiss", ["swiss"],
     "Cheese fondue and raclette (melted cheese scraped over potatoes and pickles) are the icons, along with rösti (a "
     "crispy potato cake), Zürcher Geschnetzeltes (veal in a creamy mushroom sauce) and älplermagronen, Alpine "
     "macaroni with potatoes, cheese and applesauce. And of course, Swiss chocolate.",
     "Swiss chocolate is the star, plus Zuger kirschtorte (cherry brandy cake), Basler läckerli (spiced honey "
     "biscuits), meringues with double cream from Gruyères, and Engadiner nusstorte, a caramel walnut tart.",
     None, ["swiss cheese", "swiss army", "swiss chard", "swiss bank", "swiss roll"]),
    ("belgian", ["belgian"],
     "Moules-frites (mussels with fries) is the national dish, along with carbonnade flamande (beef stewed in "
     "beer), waterzooi (a creamy chicken or fish stew) and fries served in a paper cone with mayonnaise. Then "
     "there's the chocolate and the beer.",
     "Belgian waffles (light Brussels waffles or chewy, caramelized Liège ones), pralines from a chocolatier, and "
     "speculoos, the spiced biscuits that also come as a spread.",
     None, ["belgian malinois"]),
    ("canadian", ["canadian"],
     "Poutine (fries with cheese curds and gravy) is the icon, along with tourtière (a spiced meat pie from Quebec), "
     "Montreal smoked meat and bagels, peameal bacon sandwiches, lobster rolls in the Maritimes and wild salmon on "
     "the west coast.",
     "Butter tarts, Nanaimo bars (a no-bake layered bar with custard), maple taffy pulled on snow, BeaverTails "
     "pastries and sugar pie (tarte au sucre) from Quebec.",
     None, ["canada goose", "canadian goose"]),
    ("hawaiian", ["hawaiian"],
     "Poke (marinated raw tuna over rice), kalua pig (slow-roasted in an underground oven), loco moco (rice, a "
     "burger patty, a fried egg and gravy), the plate lunch with macaroni salad, spam musubi and saimin noodle soup.",
     "Shave ice with tropical syrups, haupia (coconut pudding), malasadas (Portuguese-style doughnuts), butter mochi "
     "and chocolate-covered macadamia nuts.",
     None, ["hawaiian pizza", "hawaiian shirt", "hawaiian shirts", "hawaiian roll", "hawaiian rolls"]),
    ("cajun", ["cajun", "creole"],
     "Gumbo (a dark roux stew with sausage, chicken or seafood over rice), jambalaya, crawfish étouffée, red beans "
     "and rice, boudin sausage and po' boy sandwiches stuffed with fried shrimp or oysters.",
     "Beignets dusted with powdered sugar, bread pudding with bourbon sauce, bananas Foster, pralines, and king cake "
     "at Mardi Gras.",
     None, LANG + ["cajun seasoning", "creole seasoning"]),
    ("southern", ["southern", "soul food"],
     "Fried chicken, biscuits and gravy, shrimp and grits, barbecue, collard greens, cornbread, mac and cheese, fried "
     "green tomatoes and hush puppies, with sweet tea to drink.",
     "Peach cobbler, pecan pie, banana pudding, red velvet cake, sweet potato pie and hummingbird cake.",
     "A Southern breakfast is big: biscuits with sausage gravy, grits, eggs, country ham or bacon, and fried apples "
     "or hash browns, with plenty of coffee.",
     ["hemisphere", "accent", "lights", "california", "europe", "spain", "italy", "france", "india", "china",
      "italian", "indian", "chinese", "french", "spanish", "thai", "mexican", "european", "asian", "african",
      "southern states"]),
    ("tex_mex", ["tex mex"],
     "Tex-Mex classics: sizzling fajitas, nachos with melted cheese, chili con carne, queso dip, crunchy tacos with "
     "ground beef, cheesy enchiladas with chili gravy and chimichangas, with a frozen margarita on the side.",
     "Sopapillas with honey, churros, tres leches cake and pecan pralines.",
     None, []),
    ("southeast_asian", ["southeast asian", "south east asian"],
     "Southeast Asian food balances sweet, sour, salty and spicy: try Thai pad thai and green curry, Vietnamese pho "
     "and banh mi, Malaysian nasi lemak and laksa, Indonesian nasi goreng and beef rendang, and Filipino adobo.",
     "Mango sticky rice (Thailand), che (Vietnam), cendol (Malaysia), halo-halo (Philippines) and klepon "
     "(Indonesia) make a great tour of Southeast Asian sweets.",
     None, []),
    ("asian", ["asian"],
     "It's a huge range, but popular starting points are Japanese sushi and ramen, Chinese dumplings and kung pao "
     "chicken, Thai pad thai and green curry, Vietnamese pho, Korean bibimbap and barbecue, and Indian butter "
     "chicken with naan.",
     "Mango sticky rice (Thailand), mochi (Japan), egg tarts (Hong Kong), bingsu shaved ice (Korea), halo-halo (the "
     "Philippines) and gulab jamun (India) are a good tour of Asian desserts.",
     None, ["asian american", "asian americans", "southeast asian", "south east asian", "south asian"]),
    ("mediterranean", ["mediterranean"],
     "Mediterranean food is built on olive oil, vegetables, beans, fish and grains: try Greek salad and souvlaki, "
     "hummus and falafel with pita, grilled fish with lemon and herbs, shakshuka (eggs poached in spiced tomato "
     "sauce), Spanish paella, and Italian pasta with tomatoes and basil.",
     "Baklava, Greek yogurt with honey and walnuts, Italian panna cotta, Spanish flan, Turkish delight, and fresh "
     "figs or oranges with a drizzle of honey.",
     None, ["diet", "mediterranean sea", "climate", "cruise", "cruises"]),
    ("pakistani", ["pakistani"],
     "Biryani, nihari (slow-cooked beef stew eaten at breakfast), haleem (a thick lentil and meat stew), chicken "
     "karahi, and seekh and chapli kebabs with fresh naan, washed down with sweet lassi or chai.",
     "Kheer (rice pudding), gulab jamun, jalebi, gajar ka halwa (warm carrot pudding with cardamom and nuts) and "
     "kulfi.",
     None, []),
]


# Key flavors and ingredients, for "what spices are in Indian food?", "is Thai food spicy?", "what are the main
# ingredients in Mexican cooking?". Each starts with the base flavors, then the heat level.
FLAVORS = {
    "italian": "Italian cooking is built on a few great ingredients: olive oil, garlic, tomatoes, basil and oregano, "
               "Parmesan and mozzarella, cured meats and good bread or pasta. In the north, butter, rice and cream "
               "are more common. It's rarely spicy, apart from chili flakes in dishes like arrabbiata.",
    "mexican": "Mexican food's base is corn, beans, chilies, tomatoes, onion, garlic, lime and cilantro, with cumin, "
               "oregano and dried chilies like ancho and chipotle for depth. Heat varies a lot: many dishes are mild "
               "and the spice comes from salsas you add yourself.",
    "japanese": "Japanese cooking is about clean, savory umami: soy sauce, miso, dashi (kelp and bonito broth), mirin, "
                "rice vinegar, sake, seaweed and fresh fish, with ginger, wasabi and sesame as accents. It's rarely "
                "spicy, apart from wasabi and shichimi chili pepper.",
    "indian": "Indian cooking layers spices: cumin, coriander, turmeric, garam masala, cardamom, cloves, cinnamon, "
              "mustard seeds and chili, usually fried in oil or ghee with onion, garlic and ginger to start. Heat "
              "ranges from mild kormas to fiery vindaloos, so you can ask for mild.",
    "chinese": "Chinese cooking relies on soy sauce, ginger, garlic, scallions, rice wine, sesame oil and vinegar, "
               "with oyster and hoisin sauce, star anise and five-spice. Heat depends on the region: Cantonese food "
               "is mild, while Sichuan and Hunan dishes are very spicy, with numbing Sichuan pepper.",
    "thai": "Thai food balances sweet, sour, salty and spicy in every dish, using fish sauce, lime, palm sugar, "
            "chilies, lemongrass, galangal, kaffir lime leaves, Thai basil and coconut milk. Much of it is quite "
            "spicy, but most restaurants will make it mild if you ask.",
    "french": "French cooking leans on butter, cream, wine, shallots, garlic and fresh herbs like thyme, tarragon and "
              "parsley (fines herbes), with rich stocks and classic sauces like béchamel and hollandaise. Southern "
              "French food uses more olive oil, tomatoes and herbes de Provence. It's almost never spicy.",
    "greek": "Greek food is built on olive oil, lemon, garlic, oregano, dill and mint, with feta, yogurt, olives, "
             "tomatoes, eggplant and grilled meat or fish. It's fresh and herby rather than spicy.",
    "korean": "Korean cooking is bold and savory-spicy: gochujang (chili paste), gochugaru (chili flakes), doenjang "
              "(soybean paste), soy sauce, garlic, sesame oil and scallions, with kimchi at almost every meal. Many "
              "dishes are spicy, but barbecue, bibimbap without the sauce and japchae are mild.",
    "vietnamese": "Vietnamese food is fresh and bright: fish sauce, lime, rice noodles, and piles of fresh herbs like "
                  "mint, cilantro and Thai basil, with lemongrass, garlic and chili. It's usually mild, with chili "
                  "and sauces on the table so you choose the heat.",
    "spanish": "Spanish cooking runs on olive oil, garlic, smoked paprika (pimentón), saffron, tomatoes, peppers and "
               "onions, with cured ham, chorizo and seafood. It's flavorful but rarely spicy hot.",
    "middle_eastern": "Middle Eastern cooking uses olive oil, lemon, garlic, tahini, chickpeas, parsley and mint, with "
                      "spices like cumin, coriander, sumac, za'atar and cinnamon. It's aromatic rather than hot.",
    "turkish": "Turkish cooking uses olive oil, yogurt, tomatoes, peppers, eggplant, mint and parsley, with spices "
               "like cumin, sumac, paprika and pul biber (mild chili flakes). Some kebabs, like Adana, are spicy, but "
               "most dishes are gently seasoned.",
    "moroccan": "Moroccan food is warmly spiced rather than hot: cumin, cinnamon, ginger, turmeric, paprika and saffron "
                "(often blended as ras el hanout), with preserved lemons, olives, dried fruit, honey, mint and "
                "cilantro. Harissa adds heat on the side.",
    "ethiopian": "Ethiopian food gets its flavor from berbere, a fiery blend of chilies, fenugreek, cardamom, "
                 "coriander and other spices, and niter kibbeh, spiced clarified butter. Many stews are spicy, while "
                 "alicha dishes are mild and turmeric-based.",
    "caribbean": "Caribbean food is bold and often spicy: scotch bonnet peppers, allspice, thyme, garlic, scallions "
                 "and ginger, with coconut milk, lime, rice and beans and plantains. Jerk seasoning is the famous "
                 "fiery one.",
    "cajun": "Cajun and Creole cooking starts with the 'holy trinity' of onion, celery and bell pepper, plus garlic, "
             "a dark roux and spices like cayenne, paprika, thyme and black pepper. It's flavorful and can be "
             "quite spicy.",
    "persian": "Persian cooking is fragrant rather than hot: saffron, dried lime, turmeric, cinnamon and rose water, "
               "with lots of fresh herbs, pomegranate, walnuts, dried fruit and fluffy basmati rice.",
    "west_african": "West African cooking builds on tomatoes, onions and hot peppers like scotch bonnet, with palm "
                    "oil, ginger, garlic, peanuts and smoked fish or crayfish for depth. Many dishes are spicy.",
    "peruvian": "Peruvian food mixes Andean, Spanish, Chinese and Japanese influences: ají amarillo (a fruity yellow "
                "chili), lime, red onion, cilantro, potatoes and corn. Ají peppers give a gentle to medium heat.",
    "brazilian": "Brazilian food centers on black beans, rice, cassava, coconut milk, dendê (palm) oil, lime and "
                 "grilled meats, with garlic and onion as the base. It's generally mild, with hot pepper sauce on "
                 "the side.",
    "filipino": "Filipino cooking balances sour, salty and sweet: vinegar, soy sauce, calamansi (a small citrus), "
                "garlic, onion, bay leaves, fish sauce (patis) and coconut milk. It's usually mild.",
    "indonesian": "Indonesian food uses sweet soy sauce (kecap manis), sambal chili paste, shallots, garlic, "
                  "lemongrass, galangal, turmeric, coconut milk and peanuts. Sambal on the side brings plenty of heat.",
    "malaysian": "Malaysian cooking mixes Malay, Chinese and Indian flavors: coconut milk, lemongrass, chili sambal, "
                 "belacan (shrimp paste), tamarind, pandan and curry spices. Many dishes are spicy.",
    "german": "German cooking is hearty and mild: pork, potatoes, cabbage, bread and sausages, seasoned with mustard, "
              "caraway, juniper, marjoram, dill and vinegar for tang. It's almost never spicy.",
    "british": "British cooking is simple and mild: roast meats with gravy, potatoes, root vegetables and peas, with "
               "mustard, horseradish, mint sauce, thyme and sage as the main seasonings.",
    "american": "American food draws on many cuisines; the core flavors are smoky barbecue, butter, cheese, black "
                "pepper, garlic and ketchup-sweet sauces, with regional heat from Cajun spice, Tex-Mex chilies and "
                "Nashville hot chicken.",
    "mediterranean": "Mediterranean cooking is built on olive oil, lemon, garlic, tomatoes, beans, whole grains, fish "
                     "and fresh herbs like oregano, basil, parsley and mint. It's fresh and mild, and one of the "
                     "healthiest ways to eat.",
    "tex_mex": "Tex-Mex leans on cumin, chili powder, garlic, yellow cheese, beef, flour tortillas and canned or fresh "
               "chilies, heavier and cheesier than food in Mexico. Heat ranges from mild queso to spicy salsas.",
    "southern": "Southern cooking uses butter, bacon fat, buttermilk, cornmeal, smoked pork, black pepper and hot "
                "sauce, with greens, beans and biscuits. It's comforting more than spicy.",
}
# Mild dishes for "I don't like spicy food" asks about the spicier cuisines.
MILD = {
    "thai": "For mild Thai food, try pad see ew (wide noodles with soy and Chinese broccoli), pad thai, massaman curry, "
            "chicken satay with peanut sauce, cashew chicken, khao pad (fried rice) or tom kha gai (coconut chicken "
            "soup), and ask for \"no chili\" or \"mai pet.\" Mango sticky rice is a safe, sweet finish.",
    "indian": "For mild Indian food, go for butter chicken, chicken korma, tikka masala, dal makhani, palak paneer, "
              "biryani and tandoori chicken, with naan and a cooling raita or mango lassi. Ask for mild, since most "
              "restaurants adjust the heat.",
    "korean": "For mild Korean food, try bulgogi, galbi (barbecued short ribs), japchae, bibimbap with the gochujang on "
              "the side, Korean fried chicken in soy garlic sauce, and kimbap (rice rolls).",
    "mexican": "Most Mexican food can be mild: try tacos with grilled chicken or carne asada, quesadillas, enchiladas "
               "with green sauce, tamales, pozole and guacamole, and add salsa only to taste.",
    "chinese": "For mild Chinese food, try Cantonese dishes like sweet and sour chicken, char siu (barbecue pork), "
               "beef with broccoli, chow mein, fried rice, wonton soup and dim sum, and skip the Sichuan and Hunan "
               "specials.",
}
MILD_WORDS = ("mild", "not spicy", "do not like spicy", "do not like spice", "is not spicy", "are not spicy",
              "less spicy", "without spice", "no spice", "cannot handle spice", "cannot handle spicy", "not too spicy",
              "nothing spicy", "do not eat spicy", "hate spicy", "sensitive to spice")


def _flavor_answer(key, text):
    mild = MILD.get(key)
    if not mild:
        return text
    return lambda turn, ctx: mild if turn.has_any(MILD_WORDS) else text


FLAVOR_WORDS = ["mild", "ingredient", "ingredients", "spice", "spices", "spicy", "spiciness", "hot", "heat", "flavor",
                "flavors", "flavour", "flavours", "seasoning", "seasonings", "herbs", "taste", "tastes",
                "season their food", "staples", "pantry"]


def _entries(key, names, dishes, sweets, breakfast, extra_not):
    """Dishes, desserts and breakfast entries for one cuisine. Desserts and breakfast are narrower than any
    list row, so they carry +0.12 and win over a generic dessert or breakfast list."""
    phrases = list(names)
    for n in names:
        if len(n.split()) == 1:
            phrases += [n + " food", n + " foods", n + " dish*", n + " cuisine", n + " restaurant*", n + " dessert*",
                        n + " breakfast", n + " meal*", n + " cooking", n + " recipe*", n + " sweets",
                        n + " street food", n + " specialt*", n + " pastr*", n + " cake*"]
    nots = NOT_FOOD_FOR + NOT_CUISINE + list(extra_not)
    flavors = FLAVORS.get(key)
    out = [{"id": "food.cuisine." + key,
            "any": phrases,
            "also": [FOOD_WORDS],
            "not": nots + SWEET_WORDS + BREAKFAST_WORDS + (FLAVOR_WORDS if flavors else []),
            "weight": -0.1 if key in COVERED else 0.0,
            "answers": [dishes]}]
    if sweets:
        out.append({"id": "food.cuisine." + key + ".sweets", "any": phrases, "also": [SWEET_WORDS + ["sweet"]],
                    "not": nots + BREAKFAST_WORDS + NOT_SWEET, "weight": 0.16, "answers": [sweets]})
    if breakfast:
        out.append({"id": "food.cuisine." + key + ".breakfast", "any": phrases, "also": [BREAKFAST_WORDS],
                    "not": nots, "weight": 0.16, "answers": [breakfast]})
    if flavors:
        out.append({"id": "food.cuisine." + key + ".flavors", "any": phrases, "also": [FLAVOR_WORDS],
                    "not": nots + ["hot dog", "hot dogs", "hot pot", "too spicy", "spicy food make", "heartburn",
                                   "stomach", "allergy"], "weight": 0.16, "answers": [_flavor_answer(key, flavors)]})
    return out


ENTRIES = [e for row in CUISINES for e in _entries(*row)]

ENTRIES += [
    {"id": "food.cuisine.types",
     "any": ["types of cuisine", "kinds of cuisine", "type of cuisine", "kind of cuisine", "styles of cuisine",
             "world cuisine", "world cuisines", "international cuisine", "international cuisines", "cuisines",
             "different cuisines", "types of food from", "foods from around the world", "food from around the world",
             "dishes from around the world", "ethnic food", "ethnic foods", "international food", "international foods",
             "foreign food", "foreign foods", "cuisine to try", "new cuisine"],
     "also": [["popular", "common", "types", "type", "kinds", "kind", "different", "try", "new", "best", "favorite",
               "favourite", "good", "famous", "world", "around the world", "international", "some", "recommend*",
               "suggest*", "list", "which", "what"]],
     "not": ["your favorite", "your favourite", "your fav", "you like", "difference", "vs", "versus"] + NOT_FOOD_FOR,
     "weight": -0.1,
     "answers": ["Some of the most loved cuisines are Italian (pizza, pasta, risotto), Chinese (dumplings, stir-fries, "
                 "Peking duck), Japanese (sushi, ramen, tempura), Mexican (tacos, enchiladas, mole), Indian (curries, "
                 "biryani, naan), Thai (pad thai, green curry), French (coq au vin, pastries) and Mediterranean "
                 "cooking like Greek and Lebanese mezze."]},
    {"id": "food.cuisine.most_popular",
     "any": ["most popular cuisine", "most popular cuisines", "most popular food in the world", "most loved cuisine",
             "most famous cuisine", "best cuisine in the world", "best food in the world", "most popular type of food",
             "most popular kind of food", "most eaten food", "most popular dish in the world",
             "most famous dish in the world", "world's most popular food", "worlds most popular food"],
     "not": ["your favorite", "your favourite", "you like"] + NOT_FOOD_FOR,
     "weight": -0.1,
     "answers": ["Italian is usually named the world's favorite cuisine in international surveys, thanks to pizza and "
                 "pasta, with Chinese and Japanese close behind and Mexican, Indian and Thai near the top too. As single "
                 "dishes, pizza, pasta, sushi, burgers and fried rice are eaten almost everywhere."]},
]
