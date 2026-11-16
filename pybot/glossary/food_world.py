"""Food terms not in food_cooking.py: kinds of eateries and dining terms, dishes from around the
world, desserts and pastries, and drinks. One or two sentences each, with what it is made of and
where it comes from."""

_SWEET = ["dessert", "desserts", "sweet", "sweets", "bake", "baked", "baking", "recipe", "fruit", "peach", "berry",
          "berries", "apple", "food", "eat", "pie", "cake", "pudding", "chocolate", "cream", "tea", "cookie", "pastry"]
_DISH = ["food", "dish", "dishes", "sauce", "mexican", "chicken", "eat", "recipe", "cook", "cooking", "menu",
         "restaurant", "chocolate", "spicy", "poblano", "tacos", "enchiladas"]

TERMS = [
    # eateries and dining terms
    {"term": "bistro", "aka": ["bistrot"],
     "def": "A bistro is a small, casual restaurant, originally from Paris, serving simple, hearty dishes like steak "
            "frites, onion soup or coq au vin at moderate prices, often from a short chalkboard menu with house wine."},
    {"term": "brasserie",
     "def": "A brasserie is a large, lively French restaurant, originally tied to a brewery, that stays open long hours "
            "and serves a big menu of classics like seafood platters, choucroute and steak frites with beer or wine."},
    {"term": "trattoria",
     "def": "A trattoria is a casual, often family-run Italian restaurant serving home-style regional dishes like "
            "pasta, roast meats and simple vegetables, less formal and cheaper than a ristorante."},
    {"term": "osteria",
     "def": "An osteria is a simple, informal Italian eatery, traditionally a tavern serving local wine with a few "
            "rustic dishes; today many are relaxed restaurants with a short daily menu."},
    {"term": "ristorante",
     "def": "A ristorante is a full-service Italian restaurant, usually more formal than a trattoria, with a longer "
            "menu of courses: antipasto, a pasta course (primo), a main (secondo) and dessert (dolce)."},
    {"term": "gastropub", "aka": ["gastro pub"],
     "def": "A gastropub is a pub that serves high-quality, chef-made food, like slow-braised short ribs or fish "
            "with seasonal vegetables, alongside craft beer. The name first spread in London in the 1990s."},
    {"term": "diner",
     "def": "A diner is a casual American restaurant with booths and a long counter, serving comfort food like "
            "burgers, pancakes, eggs and milkshakes, often with breakfast all day and long opening hours."},
    {"term": "izakaya",
     "def": "An izakaya is a casual Japanese pub where friends share small plates like yakitori skewers, edamame, "
            "karaage fried chicken and sashimi with beer, sake or highballs after work."},
    {"term": "deli", "aka": ["delicatessen"],
     "def": "A deli (delicatessen) is a shop selling ready-to-eat foods like cold cuts, cheeses, salads and pickles, "
            "and usually made-to-order sandwiches such as pastrami on rye, often with a few tables."},
    {"term": "patisserie", "aka": ["pâtisserie"],
     "def": "A patisserie is a French-style pastry shop selling fine cakes, tarts and pastries like éclairs, macarons "
            "and fruit tarts, made by a trained pastry chef (pâtissier)."},
    {"term": "boulangerie",
     "def": "A boulangerie is a French bakery for bread, above all baguettes, plus croissants and other morning "
            "pastries; by French law it must bake its bread on site."},
    {"term": "cafeteria",
     "def": "A cafeteria is a self-service restaurant where you take a tray along a counter, choose dishes and pay for "
            "each item, common in schools, offices and hospitals."},
    {"term": "buffet",
     "def": "A buffet is a meal where dishes are laid out for everyone to serve themselves; at a buffet restaurant you "
            "usually pay one price and eat as much as you like."},
    {"term": "steakhouse", "aka": ["steak house"],
     "def": "A steakhouse is a restaurant specializing in steaks and chops, like ribeye, filet mignon and porterhouse, "
            "usually served with classic sides such as baked potatoes, creamed spinach and onion rings."},
    {"term": "food court", "aka": ["food hall"],
     "def": "A food court is an indoor area, usually in a mall or airport, with many food counters around shared "
            "seating; a food hall is the upscale version, with local vendors and artisan stalls."},
    {"term": "fine dining",
     "def": "Fine dining means an upscale restaurant experience: carefully plated, multi-course meals, attentive table "
            "service, a sommelier and wine list, and often reservations and a dress code."},
    {"term": "fast casual",
     "def": "Fast casual is a restaurant style between fast food and casual dining: you order at a counter, but the "
            "food is fresher and made to order, like burrito bowls, salads or gourmet burgers."},
    {"term": "a la carte", "aka": ["à la carte"],
     "def": "À la carte means ordering dishes individually from the menu, each with its own price, rather than a "
            "fixed set meal at one price."},
    {"term": "prix fixe", "aka": ["fixed price menu", "set menu"],
     "def": "A prix fixe (fixed price) menu is a set meal of two to four courses, often with a few choices for each, "
            "at one price; restaurants often offer one at lunch or before the evening rush."},
    {"term": "tasting menu", "aka": ["degustation menu", "degustation"],
     "def": "A tasting menu is a chef's sequence of many small courses, often eight to twelve, showing off the "
            "kitchen's best dishes, sometimes with a matching glass of wine for each course."},
    {"term": "omakase",
     "def": "Omakase, Japanese for \"I leave it up to you,\" is a meal where the chef chooses every course, most often "
            "a series of nigiri sushi served piece by piece at the counter."},
    {"term": "sommelier",
     "def": "A sommelier is a trained wine professional at a restaurant who builds the wine list and helps guests "
            "choose a wine to suit their food and budget."},
    {"term": "entree", "aka": ["entrée"],
     "def": "In the US and Canada, an entrée is the main course of a meal; in France and much of Europe, entrée means "
            "the starter that comes before the main."},
    {"term": "mezze", "aka": ["meze", "mezza"],
     "def": "Mezze are small shared dishes served at the start of a meal in the Eastern Mediterranean and Middle East, "
            "like hummus, baba ganoush, tabbouleh, olives, stuffed vine leaves and warm pita."},
    {"term": "antipasto", "aka": ["antipasti"],
     "def": "Antipasto is the Italian starter course: a platter of cured meats like prosciutto and salami, cheeses, "
            "olives, marinated vegetables and bread, served before the pasta."},
    {"term": "amuse bouche", "aka": ["amuse-bouche", "amuse bouches"],
     "def": "An amuse-bouche is a single bite-size treat sent out by the chef before the meal, free of charge, to wake "
            "up your appetite and show off the kitchen's style."},

    # dishes from around the world
    {"term": "moussaka",
     "def": "Moussaka is a Greek baked dish of layered eggplant, a spiced ground lamb or beef and tomato sauce, and a "
            "thick, creamy béchamel top, cut into squares like lasagna."},
    {"term": "souvlaki",
     "def": "Souvlaki is Greek grilled meat on skewers, usually pork or chicken marinated in lemon, olive oil and "
            "oregano, served with pita, tzatziki, tomatoes and onions."},
    {"term": "gyro", "aka": ["gyros"], "no_plural": True,
     "def": "A gyro is a Greek wrap of meat roasted on a vertical rotisserie, shaved thin and rolled in warm pita with "
            "tomato, onion and tzatziki, a cousin of Turkish döner and Arab shawarma."},
    {"term": "spanakopita",
     "def": "Spanakopita is a Greek savory pie of spinach and feta cheese baked between layers of crisp, buttery filo "
            "pastry, served warm as a snack or light meal."},
    {"term": "tzatziki",
     "def": "Tzatziki is a Greek dip and sauce of thick yogurt, grated cucumber, garlic, olive oil and dill or mint, "
            "served with pita, grilled meats and gyros."},
    {"term": "dolma", "aka": ["dolmas", "dolmades", "dolmathes", "stuffed grape leaves", "stuffed vine leaves"],
     "def": "Dolma are vine leaves (or vegetables) stuffed with seasoned rice, herbs and sometimes ground meat, rolled "
            "up and simmered, eaten across Greece, Turkey and the Middle East."},
    {"term": "bibimbap",
     "def": "Bibimbap is a Korean rice bowl topped with seasoned vegetables, a fried egg, often beef, and spicy "
            "gochujang paste, which you mix together before eating; the stone-bowl version gets a crispy rice crust."},
    {"term": "bulgogi",
     "def": "Bulgogi is Korean marinated beef, thinly sliced and soaked in soy sauce, sugar, sesame oil, garlic and "
            "pear, then grilled or stir-fried; it's often wrapped in lettuce with rice."},
    {"term": "tteokbokki", "aka": ["topokki", "ddukbokki"],
     "def": "Tteokbokki is a popular Korean street food of chewy cylinder-shaped rice cakes simmered in a sweet, spicy "
            "red gochujang sauce, often with fish cakes and boiled eggs."},
    {"term": "japchae",
     "def": "Japchae is a Korean dish of chewy sweet potato glass noodles stir-fried with vegetables, beef and sesame "
            "oil, slightly sweet and often served at celebrations."},
    {"term": "banh mi", "aka": ["bánh mì"],
     "def": "Banh mi is a Vietnamese sandwich on a light, crusty baguette, filled with grilled pork or other meats, "
            "pâté, pickled carrot and daikon, cucumber, cilantro and chili, a mix of French and Vietnamese food."},
    {"term": "tom yum", "aka": ["tom yum goong", "tom yam"],
     "def": "Tom yum is a hot and sour Thai soup flavored with lemongrass, galangal, kaffir lime leaves, lime juice, "
            "fish sauce and chili, most often made with shrimp."},
    {"term": "green curry", "aka": ["thai green curry"],
     "def": "Thai green curry is a coconut milk curry made with a paste of green chilies, lemongrass, galangal and "
            "herbs, usually with chicken, Thai eggplant and basil; it's often the spiciest Thai curry."},
    {"term": "massaman curry", "aka": ["massaman"],
     "def": "Massaman curry is a mild, rich Thai curry with Persian and Indian influences, made with coconut milk, "
            "cinnamon, cardamom, potatoes and peanuts, usually with beef or chicken."},
    {"term": "tikka masala", "aka": ["chicken tikka masala"],
     "def": "Chicken tikka masala is grilled, yogurt-marinated chicken (tikka) in a creamy, spiced tomato sauce. It "
            "was popularized in British Indian restaurants and is often called a national dish of the UK."},
    {"term": "butter chicken", "aka": ["murgh makhani"],
     "def": "Butter chicken (murgh makhani) is a mild North Indian curry of tandoori chicken in a silky tomato, butter "
            "and cream sauce, first made in Delhi in the 1950s; it's great with naan."},
    {"term": "samosa",
     "def": "A samosa is a crisp, fried triangular pastry filled with spiced potatoes and peas, or sometimes meat, "
            "popular as a snack across India and served with tamarind or mint chutney."},
    {"term": "naan", "aka": ["nan bread", "naan bread"],
     "def": "Naan is a soft, chewy leavened flatbread baked against the wall of a hot tandoor oven, often brushed with "
            "butter or garlic, and used to scoop up curries."},
    {"term": "dal", "aka": ["daal", "dhal", "lentil dal"],
     "def": "Dal is the Indian word for dried lentils, peas and beans, and for the comforting stew made from them, "
            "cooked with turmeric and finished with spices fried in ghee; it's eaten daily with rice or roti."},
    {"term": "paneer",
     "def": "Paneer is a fresh, mild Indian cheese that doesn't melt, made by curdling milk with lemon juice; it's "
            "cubed into dishes like palak paneer (with spinach) and paneer tikka."},
    {"term": "tandoori",
     "def": "Tandoori food is cooked in a tandoor, a very hot clay oven; tandoori chicken is marinated in yogurt and "
            "spices like chili, cumin and garam masala, which gives it its red color and smoky char."},
    {"term": "vindaloo",
     "def": "Vindaloo is a fiery curry from Goa, India, made with chilies, vinegar and garlic, a dish rooted in a "
            "Portuguese pork recipe; in Western restaurants it's usually one of the hottest on the menu."},
    {"term": "korma",
     "def": "Korma is a mild, creamy curry from Mughal cooking, made with yogurt, cream or ground nuts and gentle "
            "spices like cardamom, a good first curry for people who don't like heat."},
    {"term": "pierogi", "aka": ["pierogies", "perogies", "pierogis"], "no_plural": True,
     "def": "Pierogi are Polish dumplings of unleavened dough filled with potato and cheese, sauerkraut and mushroom, "
            "meat or fruit, boiled and often pan-fried with butter and onions."},
    {"term": "goulash",
     "def": "Goulash is a Hungarian stew of beef, onions and plenty of paprika, simmered until tender; the original is "
            "a soupy dish, while American goulash is a pasta and ground beef casserole."},
    {"term": "schnitzel", "aka": ["wiener schnitzel"],
     "def": "Schnitzel is a thin cutlet, traditionally veal (Wiener schnitzel) or pork, pounded flat, breaded and "
            "fried until golden, served in Austria and Germany with lemon and potato salad."},
    {"term": "bratwurst", "aka": ["brat", "brats"], "no_plural": True,
     "sense": ["sausage", "sausages", "grill", "grilling", "german", "food", "eat", "beer", "cook", "bun", "hot dog"],
     "def": "Bratwurst is a German sausage of finely ground pork (sometimes veal) seasoned with spices like nutmeg and "
            "marjoram, usually grilled and served with mustard, sauerkraut or a bread roll."},
    {"term": "poutine",
     "def": "Poutine is a Canadian dish from Quebec: french fries topped with squeaky fresh cheese curds and hot brown "
            "gravy that softens the curds."},
    {"term": "ceviche", "aka": ["cebiche", "seviche"],
     "def": "Ceviche is Peru's national dish: raw fish cut into chunks and cured in fresh lime juice with chili, red "
            "onion and cilantro, so the acid firms it up; it's served with sweet potato and corn."},
    {"term": "empanada", "aka": ["empanadas"], "no_plural": True,
     "def": "An empanada is a baked or fried pastry turnover filled with seasoned meat, cheese or vegetables, eaten "
            "across Spain and Latin America, especially Argentina."},
    {"term": "arepa", "aka": ["arepas"], "no_plural": True,
     "def": "An arepa is a round corn cake from Venezuela and Colombia, grilled or fried and split open to stuff with "
            "cheese, shredded beef, avocado or black beans."},
    {"term": "tamale", "aka": ["tamales", "tamal"], "no_plural": True,
     "def": "A tamale is a Mexican dish of corn dough (masa) filled with meat, cheese or chilies, wrapped in a corn "
            "husk or banana leaf and steamed; families often make big batches for Christmas."},
    {"term": "mole", "aka": ["mole poblano", "mole sauce"], "sense": _DISH,
     "def": "Mole is a rich Mexican sauce made from dried chilies, spices, nuts, seeds and often a little chocolate; "
            "mole poblano from Puebla is the best known, usually served over chicken or turkey."},
    {"term": "pozole", "aka": ["posole"],
     "def": "Pozole is a hearty Mexican soup of hominy (big puffed corn kernels) and pork or chicken in a red or green "
            "chili broth, topped with cabbage, radish, oregano and lime."},
    {"term": "quesadilla", "aka": ["quesadillas"], "no_plural": True,
     "def": "A quesadilla is a tortilla folded around melted cheese, and often chicken, beans or vegetables, cooked "
            "in a pan until crisp and served with salsa, guacamole or sour cream."},
    {"term": "nachos",
     "def": "Nachos are tortilla chips topped with melted cheese and jalapeños, often with beans, meat, salsa, "
            "guacamole and sour cream; they were invented in 1943 in Piedras Negras, Mexico."},
    {"term": "fajitas", "aka": ["fajita"], "no_plural": True,
     "def": "Fajitas are a Tex-Mex dish of grilled strips of marinated beef or chicken with peppers and onions, "
            "served sizzling on a hot plate with warm tortillas to wrap them in."},
    {"term": "chimichanga",
     "def": "A chimichanga is a deep-fried burrito, crisp outside and filled with meat, beans and cheese, a Tex-Mex "
            "favorite usually credited to Tucson, Arizona."},
    {"term": "chili con carne", "aka": ["chilli con carne"],
     "def": "Chili con carne is a spicy stew of ground or chopped beef, chili peppers, tomatoes and usually beans, "
            "the official state dish of Texas, where many cooks leave the beans out."},
    {"term": "jambalaya",
     "def": "Jambalaya is a Louisiana Creole and Cajun rice dish cooked in one pot with smoked sausage, chicken or "
            "shrimp, peppers, onion and celery, and plenty of spice."},
    {"term": "gumbo",
     "def": "Gumbo is a Louisiana stew built on a dark roux, with the \"holy trinity\" of onion, celery and bell pepper, "
            "plus sausage, chicken or seafood and okra or filé, served over rice."},
    {"term": "etouffee", "aka": ["étouffée", "crawfish etouffee"],
     "def": "Étouffée is a Cajun and Creole dish of shellfish, usually crawfish or shrimp, smothered in a thick, "
            "buttery, roux-based sauce and served over rice."},
    {"term": "po boy", "aka": ["po' boy", "po boys", "poboy"], "no_plural": True,
     "def": "A po' boy is a New Orleans sandwich on crisp, airy French bread, classically stuffed with fried shrimp or "
            "oysters, or roast beef with gravy, and \"dressed\" with lettuce, tomato and pickles."},
    {"term": "tempura",
     "def": "Tempura is Japanese battered and deep-fried seafood and vegetables, like shrimp, sweet potato and "
            "eggplant, in a very light, crisp batter, served with a dipping sauce of dashi and soy."},
    {"term": "teriyaki",
     "def": "Teriyaki is a Japanese cooking style where meat or fish is grilled or pan-fried and glazed with a sauce "
            "of soy sauce, mirin and sugar, giving it a shiny, sweet-savory coating."},
    {"term": "udon",
     "def": "Udon are thick, chewy Japanese wheat noodles, usually served in a hot dashi broth with toppings like "
            "tempura or a soft egg, or chilled with a dipping sauce in summer."},
    {"term": "soba",
     "def": "Soba are thin Japanese noodles made from buckwheat flour, nutty and slightly earthy, eaten cold with a "
            "dipping sauce or hot in broth."},
    {"term": "onigiri", "aka": ["rice ball", "rice balls"],
     "def": "Onigiri are Japanese rice balls, often triangle-shaped and wrapped in a strip of nori seaweed, with a "
            "filling like salmon, tuna mayo or pickled plum; they're a classic lunchbox and convenience store snack."},
    {"term": "tonkatsu", "aka": ["katsu"],
     "def": "Tonkatsu is a Japanese breaded, deep-fried pork cutlet coated in crunchy panko, sliced and served with "
            "shredded cabbage, rice and a thick, tangy tonkatsu sauce; chicken katsu is the chicken version."},
    {"term": "okonomiyaki",
     "def": "Okonomiyaki is a savory Japanese pancake of batter and shredded cabbage with fillings like pork, squid or "
            "cheese, topped with a sweet brown sauce, mayonnaise and bonito flakes; the name means \"grilled as you "
            "like it.\""},
    {"term": "takoyaki",
     "def": "Takoyaki are Japanese street-food balls of batter filled with pieces of octopus, cooked in a special "
            "round-molded pan and topped with sauce, mayo and bonito flakes; they're a specialty of Osaka."},
    {"term": "yakitori",
     "def": "Yakitori are Japanese skewers of bite-size chicken pieces grilled over charcoal and seasoned with salt "
            "or a sweet soy glaze (tare), a classic izakaya dish with beer."},
    {"term": "gyoza", "aka": ["potstickers", "pot stickers", "potsticker"],
     "def": "Gyoza are Japanese pan-fried dumplings filled with pork, cabbage, garlic and ginger, crisp on the bottom "
            "and steamed on top; Chinese potstickers (guotie) are the original."},
    {"term": "bao", "aka": ["bao buns", "bao bun", "baozi", "steamed buns", "char siu bao"],
     "def": "Bao are fluffy Chinese steamed buns, either filled and closed, like char siu bao with sweet barbecue "
            "pork, or folded open around fillings like braised pork belly (gua bao)."},
    {"term": "peking duck",
     "def": "Peking duck is a famous Beijing dish of roast duck with very thin, crispy, lacquered skin, carved at the "
            "table and wrapped in thin pancakes with scallions, cucumber and sweet hoisin sauce."},
    {"term": "kung pao chicken", "aka": ["kung pao"],
     "def": "Kung pao chicken is a Sichuan stir-fry of diced chicken with peanuts, dried red chilies and Sichuan "
            "peppercorns in a sweet, sour and savory sauce."},
    {"term": "chow mein",
     "def": "Chow mein is a Chinese stir-fried noodle dish with vegetables and meat or seafood; the noodles are fried "
            "until crisp or lightly browned, while lo mein noodles are boiled and tossed in sauce."},
    {"term": "lo mein",
     "def": "Lo mein is a Chinese dish of soft boiled egg noodles tossed with vegetables, meat or shrimp and a savory "
            "soy-based sauce, softer and saucier than crispy chow mein."},
    {"term": "spring roll", "aka": ["spring rolls"],
     "def": "Spring rolls are thin wrappers rolled around vegetables and often meat or shrimp; Chinese ones are fried "
            "until crisp, while Vietnamese fresh spring rolls use rice paper and are served cold with peanut sauce."},
    {"term": "egg roll", "aka": ["egg rolls"],
     "def": "An egg roll is an American Chinese snack: a thick wheat wrapper rolled around cabbage, pork and carrots, "
            "deep-fried until bubbly and crunchy, bigger and chewier than a spring roll."},
    {"term": "wonton", "aka": ["wontons", "won ton"], "no_plural": True,
     "def": "Wontons are small Chinese dumplings with a thin wrapper around a pork or shrimp filling, boiled and served "
            "in a clear broth as wonton soup, or deep-fried as a snack."},
    {"term": "hot pot", "aka": ["hotpot"],
     "def": "Hot pot is a Chinese way of eating where a simmering pot of broth sits in the middle of the table and "
            "everyone cooks thin slices of meat, seafood, tofu and vegetables in it, then dips them in sauces."},
    {"term": "congee", "aka": ["jook", "rice porridge"],
     "def": "Congee is a silky Asian rice porridge, cooked with lots of water until the grains break down, eaten for "
            "breakfast or when sick, topped with scallions, ginger, egg, pork or fried dough sticks."},
    {"term": "mapo tofu",
     "def": "Mapo tofu is a Sichuan dish of soft tofu and ground pork in a fiery, oily sauce of chili bean paste and "
            "Sichuan peppercorns, which give it a numbing, tingly heat."},
    {"term": "laksa",
     "def": "Laksa is a spicy noodle soup from Malaysia and Singapore, made with rice noodles in a rich coconut curry "
            "broth (curry laksa) or a sour tamarind fish broth (asam laksa), topped with shrimp, tofu and egg."},
    {"term": "rendang", "aka": ["beef rendang"],
     "def": "Rendang is an Indonesian and Malaysian dish of beef slow-cooked for hours in coconut milk and spices like "
            "lemongrass, galangal and chili, until the liquid is gone and the meat is dark, tender and rich."},
    {"term": "satay", "aka": ["sate"],
     "def": "Satay is Southeast Asian skewers of marinated chicken, beef or pork grilled over charcoal and served with "
            "a peanut dipping sauce, popular in Indonesia, Malaysia, Singapore and Thailand."},
    {"term": "nasi goreng",
     "def": "Nasi goreng is Indonesian fried rice cooked with sweet soy sauce (kecap manis), shallots, garlic and "
            "chili, often topped with a fried egg and served with prawn crackers."},
    {"term": "nasi lemak",
     "def": "Nasi lemak is Malaysia's national dish: rice cooked in coconut milk and pandan, served with spicy sambal, "
            "fried anchovies, peanuts, cucumber and a boiled or fried egg."},
    {"term": "adobo", "aka": ["chicken adobo", "pork adobo"],
     "def": "Adobo is the Philippines' best-known dish: chicken or pork braised in vinegar, soy sauce, garlic, bay "
            "leaves and black peppercorns until tender, served with rice. In Spanish and Mexican cooking, adobo is a "
            "chili marinade."},
    {"term": "lumpia",
     "def": "Lumpia are Filipino spring rolls, thin wrappers rolled around ground pork and vegetables, fried until "
            "crisp and dipped in sweet chili sauce; they're a must at parties."},
    {"term": "jollof rice", "aka": ["jollof"],
     "def": "Jollof rice is a West African one-pot dish of rice cooked in a spicy tomato, pepper and onion sauce, a "
            "party staple in Nigeria, Ghana and Senegal, which all claim the best version."},
    {"term": "injera",
     "def": "Injera is a spongy, slightly sour Ethiopian and Eritrean flatbread made from fermented teff flour; it "
            "lines the platter and you tear pieces off to scoop up stews."},
    {"term": "tagine", "aka": ["tajine"],
     "def": "A tagine is a North African cone-lidded clay pot, and the slow-cooked stew made in it, like Moroccan lamb "
            "with apricots or chicken with preserved lemon and olives."},
    {"term": "shakshuka", "aka": ["shakshouka"],
     "def": "Shakshuka is a North African and Middle Eastern dish of eggs poached in a spiced tomato and pepper sauce "
            "with cumin and paprika, cooked in one pan and eaten with bread for breakfast or brunch."},
    {"term": "harissa",
     "def": "Harissa is a hot North African chili paste from Tunisia, made with roasted red peppers, dried chilies, "
            "garlic, olive oil and spices like caraway and cumin, used in stews, marinades and couscous."},
    {"term": "tabbouleh", "aka": ["tabouli", "tabouleh"],
     "def": "Tabbouleh is a fresh Lebanese salad of finely chopped parsley, mint, tomato and onion with a little "
            "bulgur wheat, dressed with lemon juice and olive oil."},
    {"term": "baba ganoush", "aka": ["baba ghanoush", "baba ghanouj"],
     "def": "Baba ganoush is a smoky Middle Eastern dip of roasted or charred eggplant mashed with tahini, lemon juice "
            "and garlic, served with pita as part of a mezze spread."},
    {"term": "fattoush",
     "def": "Fattoush is a Lebanese salad of chopped vegetables, herbs and crisp pieces of toasted or fried pita, "
            "dressed with lemon, olive oil and tangy sumac."},
    {"term": "kibbeh", "aka": ["kibbe", "kebbeh"],
     "def": "Kibbeh is a Levantine dish of bulgur wheat and minced lamb or beef, most often shaped into torpedoes, "
            "stuffed with spiced meat and pine nuts, and fried; it's Lebanon's national dish."},
    {"term": "borscht", "aka": ["borsch", "borshch"],
     "def": "Borscht is a sour beet soup from Ukraine, eaten across Eastern Europe, with cabbage, potatoes and often "
            "beef, served hot with sour cream and dill, though a cold summer version exists too."},
    {"term": "beef stroganoff", "aka": ["stroganoff"],
     "def": "Beef stroganoff is a Russian dish of strips of beef and mushrooms in a sour cream sauce, served over egg "
            "noodles or rice, named after the 19th-century Stroganov family."},
    {"term": "pelmeni",
     "def": "Pelmeni are small Russian dumplings of thin dough filled with minced meat, boiled and served with butter, "
            "sour cream or in broth."},
    {"term": "blini", "aka": ["blinis", "bliny"], "no_plural": True,
     "def": "Blini are thin Russian pancakes, like crêpes, eaten with sour cream, jam or smoked salmon; small, thick "
            "buckwheat blini are the classic base for caviar."},
    {"term": "tortilla espanola", "aka": ["tortilla española", "spanish omelette", "spanish omelet", "spanish tortilla"],
     "def": "Tortilla española is a thick Spanish omelet of eggs, potatoes and often onion, slowly cooked in olive oil "
            "and flipped, served in wedges warm or at room temperature as tapas."},
    {"term": "patatas bravas",
     "def": "Patatas bravas are a Spanish tapa of crispy fried potato cubes topped with a spicy tomato and paprika "
            "sauce, and often garlic aioli."},
    {"term": "osso buco", "aka": ["ossobuco"],
     "def": "Osso buco is a Milanese dish of cross-cut veal shanks braised with white wine, broth and vegetables until "
            "the meat falls off the bone, topped with gremolata and served with saffron risotto."},
    {"term": "arancini", "aka": ["arancino"],
     "def": "Arancini are Sicilian rice balls of risotto stuffed with ragù, peas or mozzarella, coated in "
            "breadcrumbs and deep-fried; the name means \"little oranges.\""},
    {"term": "focaccia",
     "def": "Focaccia is a flat Italian bread from Liguria, thick, soft and airy, baked in a pan with plenty of olive "
            "oil and dimpled on top, often with rosemary and sea salt."},
    {"term": "ciabatta",
     "def": "Ciabatta is a flat, oval Italian bread with a crisp crust and an open, chewy, holey crumb, made from a "
            "very wet dough in the 1980s; it's perfect for paninis."},
    {"term": "calzone",
     "def": "A calzone is a folded Italian pizza: dough wrapped in a half-moon around fillings like mozzarella, "
            "ricotta, ham or salami, then baked or fried."},
    {"term": "caprese salad", "aka": ["caprese", "insalata caprese"],
     "def": "Caprese salad is a simple Italian salad from Capri of sliced tomatoes, fresh mozzarella and basil leaves, "
            "dressed with olive oil and salt, in the colors of the Italian flag."},
    {"term": "minestrone",
     "def": "Minestrone is a thick Italian vegetable soup with beans, tomatoes, onions, carrots and celery, often with "
            "small pasta or rice, and it changes with whatever vegetables are in season."},
    {"term": "prosciutto",
     "def": "Prosciutto is Italian dry-cured ham, sliced paper-thin; prosciutto di Parma is aged for at least a year "
            "and is great with melon, figs or on pizza."},
    {"term": "carpaccio",
     "def": "Carpaccio is an Italian starter of raw beef, or sometimes fish, sliced paper-thin and dressed with olive "
            "oil, lemon, capers and shavings of Parmesan; it was created in Venice around 1950."},
    {"term": "polenta",
     "def": "Polenta is a northern Italian dish of cornmeal cooked into a creamy porridge with water or stock, served "
            "soft with butter and cheese, or set, sliced and grilled."},
    {"term": "coq au vin",
     "def": "Coq au vin is a classic French dish of chicken braised slowly in red wine, usually Burgundy, with "
            "mushrooms, bacon lardons, onions and garlic."},
    {"term": "beef bourguignon", "aka": ["boeuf bourguignon", "bourguignon"],
     "def": "Beef bourguignon is a French stew from Burgundy of beef braised for hours in red wine with bacon, "
            "mushrooms, pearl onions and herbs, rich and tender."},
    {"term": "bouillabaisse",
     "def": "Bouillabaisse is a Provençal fish stew from Marseille, made with several kinds of fish and shellfish in a "
            "broth with saffron, fennel, tomato and orange zest, served with rouille on toast."},
    {"term": "cassoulet",
     "def": "Cassoulet is a slow-baked casserole from southwest France of white beans with sausages, pork and duck "
            "confit, with a golden crust on top."},
    {"term": "croque monsieur", "aka": ["croque madame"],
     "def": "A croque monsieur is a French hot ham and cheese sandwich, usually Gruyère, topped with béchamel and "
            "grilled or baked until bubbly; a croque madame adds a fried egg on top."},
    {"term": "escargot", "aka": ["escargots"], "no_plural": True,
     "def": "Escargot are cooked land snails, a French delicacy usually baked in their shells with garlic, parsley "
            "and butter, and eaten with special tongs and a small fork."},
    {"term": "foie gras",
     "def": "Foie gras is a rich, buttery French delicacy made from the fattened liver of a duck or goose, served as "
            "a pâté or seared; it's banned in some places because of how the birds are force-fed."},
    {"term": "fish and chips",
     "def": "Fish and chips is the classic British takeaway of cod or haddock in crisp batter, deep-fried and served "
            "with thick chips (fries), salt, malt vinegar and often mushy peas."},
    {"term": "shepherd's pie", "aka": ["shepherds pie", "cottage pie"],
     "def": "Shepherd's pie is a British and Irish dish of minced lamb cooked with onions, carrots and gravy, topped "
            "with mashed potatoes and baked until golden; with beef it's called cottage pie."},
    {"term": "bangers and mash",
     "def": "Bangers and mash is a British pub classic of pork sausages with mashed potatoes and onion gravy; the "
            "sausages got their nickname from bursting with a bang in the pan."},
    {"term": "yorkshire pudding", "aka": ["yorkshire puddings"],
     "def": "Yorkshire pudding is a puffy, crisp British batter pudding of eggs, flour and milk, baked in hot fat, and "
            "served with roast beef and gravy as part of a Sunday roast."},
    {"term": "haggis",
     "def": "Haggis is Scotland's national dish: sheep's heart, liver and lungs minced with oats, onion, suet and "
            "spices, traditionally cooked in the animal's stomach and served with neeps and tatties (turnips and "
            "potatoes)."},
    {"term": "scone", "aka": ["scones"],
     "def": "A scone is a lightly sweet British baked good, between a biscuit and a cake, often with raisins, split "
            "and served with clotted cream and jam at afternoon tea."},
    {"term": "crumpet", "aka": ["crumpets"],
     "def": "A crumpet is a soft, spongy British griddle cake with lots of holes on top, toasted and served with "
            "butter, which melts into the holes, or with honey or jam."},
    {"term": "full english breakfast", "aka": ["full english", "english breakfast", "fry up", "fry-up"],
     "sense": ["breakfast", "food", "eat", "eggs", "bacon", "full", "fry", "plate", "sausage", "beans", "cafe"],
     "def": "A full English breakfast is a big cooked plate of fried eggs, bacon, sausages, baked beans, grilled tomato, "
            "mushrooms and toast or fried bread, often with black pudding and a cup of tea."},
    {"term": "cornish pasty", "aka": ["cornish pasties"], "no_plural": True,
     "def": "A Cornish pasty is a D-shaped pastry from Cornwall, England, crimped along one side and filled with beef, "
            "potato, swede (rutabaga) and onion; miners carried them for lunch."},
    {"term": "feijoada",
     "def": "Feijoada is Brazil's national dish: a slow-cooked stew of black beans with pork and smoked sausage, "
            "served with rice, sautéed collard greens, toasted cassava flour (farofa) and orange slices."},
    {"term": "pao de queijo", "aka": ["pão de queijo", "brazilian cheese bread"],
     "def": "Pão de queijo is Brazilian cheese bread: small, chewy rolls made with tapioca flour and cheese, crisp "
            "outside and gooey inside, and naturally gluten-free."},
    {"term": "jerk chicken", "aka": ["jerk pork", "jamaican jerk chicken"],
     "def": "Jerk chicken is a Jamaican dish of chicken marinated in a fiery paste of scotch bonnet peppers, allspice, "
            "thyme and scallions, then slowly grilled or smoked, traditionally over pimento wood."},
    {"term": "ackee and saltfish",
     "def": "Ackee and saltfish is Jamaica's national dish: salt cod sautéed with ackee, a tropical fruit that looks "
            "and tastes a bit like scrambled eggs when cooked, plus onions, tomatoes and peppers."},

    # desserts and pastries
    {"term": "panna cotta", "aka": ["pannacotta"],
     "def": "Panna cotta is an Italian dessert of sweetened cream set with a little gelatin into a silky, wobbly "
            "pudding, often served with berry sauce or caramel; the name means \"cooked cream.\""},
    {"term": "pavlova",
     "def": "Pavlova is a meringue dessert with a crisp shell and a soft, marshmallowy center, topped with whipped "
            "cream and fresh fruit like berries, kiwi and passion fruit; Australia and New Zealand both claim it."},
    {"term": "cobbler", "aka": ["peach cobbler", "fruit cobbler", "cobbler dessert"], "sense": _SWEET,
     "def": "A cobbler is a baked fruit dessert, most famously peach cobbler, with fruit in the bottom of the dish and "
            "a topping of biscuit dough or batter that bakes up golden; it's best warm with vanilla ice cream."},
    {"term": "crumble", "aka": ["apple crumble", "fruit crumble"],
     "def": "A crumble is a British baked dessert of fruit, like apples, rhubarb or berries, under a crunchy topping "
            "of flour, butter and sugar rubbed together, often served with custard."},
    {"term": "apple crisp", "aka": ["fruit crisp"],
     "def": "Apple crisp is an American baked dessert of sliced apples with cinnamon under a crunchy topping of oats, "
            "brown sugar, flour and butter, much like a British crumble."},
    {"term": "clafoutis",
     "def": "Clafoutis is a French baked dessert from Limousin of fresh cherries in a thick, custardy batter, like a "
            "sweet flan-pancake, dusted with powdered sugar and served warm."},
    {"term": "trifle",
     "def": "Trifle is a layered British dessert of sponge cake soaked in sherry or juice, fruit or jelly, custard "
            "and whipped cream, served in a glass bowl to show off the layers."},
    {"term": "mochi",
     "def": "Mochi is a soft, chewy Japanese rice cake made from pounded glutinous rice, often filled with sweet red "
            "bean paste; mochi ice cream wraps the dough around a scoop of ice cream."},
    {"term": "churro", "aka": ["churros"],
     "def": "Churros are long, ridged sticks of fried dough from Spain, crisp outside and soft inside, rolled in "
            "cinnamon sugar and dipped in thick hot chocolate; they're popular across Latin America too."},
    {"term": "flan", "aka": ["creme caramel", "crème caramel"],
     "def": "Flan is a baked custard of eggs, milk and sugar topped with a layer of soft caramel, turned out of its "
            "mold to serve; it's a favorite dessert in Spain, Mexico and the Philippines."},
    {"term": "creme brulee", "aka": ["crème brûlée", "creme brule"],
     "def": "Crème brûlée is a French dessert of rich vanilla custard topped with a thin layer of sugar caramelized "
            "with a torch until it forms a glassy crust you crack with a spoon."},
    {"term": "eclair", "aka": ["éclair", "eclairs", "éclairs"], "no_plural": True,
     "def": "An éclair is a long French pastry of light choux dough filled with vanilla or chocolate pastry cream and "
            "topped with a shiny chocolate glaze."},
    {"term": "macaron", "aka": ["macarons", "french macaron", "french macarons"], "no_plural": True,
     "def": "A macaron is a delicate French cookie sandwich of two crisp, chewy almond meringue shells around a "
            "filling of ganache, buttercream or jam, in colors and flavors like pistachio, raspberry and salted "
            "caramel."},
    {"term": "macaroon", "aka": ["macaroons", "coconut macaroon", "coconut macaroons"], "no_plural": True,
     "def": "A macaroon is a chewy cookie mound made mostly of shredded coconut, egg whites and sugar, often dipped in "
            "chocolate; it's different from the French macaron sandwich cookie."},
    {"term": "profiterole", "aka": ["profiteroles", "cream puff", "cream puffs"], "no_plural": True,
     "def": "Profiteroles are small French choux pastry puffs filled with whipped cream, pastry cream or ice cream "
            "and drizzled with warm chocolate sauce; in the US they're often called cream puffs."},
    {"term": "cannoli", "aka": ["cannolo"],
     "def": "Cannoli are Sicilian pastries: crisp, fried tube-shaped shells filled with sweet ricotta cream, often "
            "with chocolate chips, candied fruit or pistachios at the ends."},
    {"term": "sorbet",
     "def": "Sorbet is a frozen dessert of fruit purée or juice and sugar, churned like ice cream but with no dairy, "
            "so it's light and dairy-free; lemon, mango and raspberry are classics."},
    {"term": "sherbet", "aka": ["sherbert"],
     "def": "Sherbet is a frozen fruit dessert like sorbet but with a little milk or cream, about 1 to 2% milk fat, "
            "which makes it creamier, like the classic rainbow sherbet."},
    {"term": "parfait",
     "def": "A parfait is a dessert served in layers in a tall glass; in the US that's usually yogurt or ice cream "
            "with fruit and granola, while a French parfait is a frozen custard and cream dessert."},
    {"term": "mousse", "aka": ["chocolate mousse"],
     "def": "Mousse is a light, airy dessert made by folding whipped cream or beaten egg whites into a flavored base, "
            "most famously chocolate; savory mousses are made with fish or liver."},
    {"term": "souffle", "aka": ["soufflé", "souffles"],
     "def": "A soufflé is a French baked dish of a flavored base, like chocolate or cheese, lightened with beaten egg "
            "whites, so it puffs up high in the oven and sinks soon after; it's served the moment it's done."},
    {"term": "cheesecake",
     "def": "Cheesecake is a rich dessert with a creamy filling of soft cheese, eggs and sugar on a crust of crushed "
            "graham crackers or cookies; New York cheesecake uses cream cheese and is dense, while Italian versions use "
            "ricotta."},
    {"term": "brownie", "aka": ["brownies"],
     "def": "A brownie is a square of dense, fudgy or cakey chocolate bake, first made in the US in the 1890s, often "
            "with nuts or chocolate chips; blondies are the vanilla and brown sugar version."},
    {"term": "blondie", "aka": ["blondies"], "sense": ["brownie", "brownies", "dessert", "bake", "baking", "recipe",
                                                       "sweet", "chocolate", "bar", "bars", "food"],
     "def": "A blondie is a bar like a brownie but without cocoa, made with butter, brown sugar and vanilla for a "
            "chewy, butterscotch flavor, often studded with chocolate chips."},
    {"term": "strudel", "aka": ["apple strudel", "apfelstrudel"],
     "def": "Strudel is an Austrian pastry of very thin, stretched dough rolled around a filling, most famously apples "
            "with cinnamon, raisins and breadcrumbs, baked and dusted with powdered sugar."},
    {"term": "tarte tatin",
     "def": "Tarte Tatin is a French upside-down apple tart: apples are caramelized in butter and sugar, covered with "
            "pastry and baked, then flipped over so the glossy fruit is on top."},
    {"term": "eton mess",
     "def": "Eton mess is an English summer dessert of crushed meringue, whipped cream and strawberries mixed "
            "together, traditionally served at Eton College's cricket match against Harrow."},
    {"term": "sticky toffee pudding",
     "def": "Sticky toffee pudding is a British dessert of moist sponge cake made with chopped dates, covered in a "
            "warm toffee sauce and served with custard, cream or vanilla ice cream."},
    {"term": "bread pudding", "aka": ["bread and butter pudding"],
     "def": "Bread pudding is a baked dessert of stale bread soaked in a custard of eggs, milk, sugar and spices, "
            "often with raisins; in New Orleans it comes with a bourbon or whiskey sauce."},
    {"term": "custard",
     "def": "Custard is a sweet, creamy mix of milk or cream, egg yolks and sugar, thickened by gentle heat; it's "
            "poured warm over desserts in Britain, or baked into flans, tarts and crème brûlée."},
    {"term": "meringue", "aka": ["meringues"],
     "def": "Meringue is egg whites whipped with sugar into a glossy foam, baked until crisp for cookies and pavlova, "
            "or spread on pies like lemon meringue and browned."},
    {"term": "ganache",
     "def": "Ganache is a smooth mixture of chocolate melted into hot cream, used warm as a glaze, cooled and whipped "
            "as a frosting, or rolled into truffles."},
    {"term": "fondant",
     "def": "Fondant is a sugar paste rolled out into smooth sheets to cover cakes or shaped into decorations; a "
            "chocolate fondant is also a molten-centered chocolate pudding."},
    {"term": "angel food cake",
     "def": "Angel food cake is a light, airy American sponge made with whipped egg whites, sugar and flour, with no "
            "butter or yolks, baked in a tube pan and served with fruit."},
    {"term": "red velvet cake", "aka": ["red velvet"],
     "def": "Red velvet cake is a soft, moist cake with a mild cocoa flavor and a deep red color, made with "
            "buttermilk and vinegar and usually topped with cream cheese frosting."},
    {"term": "pound cake",
     "def": "Pound cake is a dense, buttery loaf cake named for its original recipe of a pound each of flour, butter, "
            "sugar and eggs."},
    {"term": "bundt cake", "aka": ["bundt"],
     "def": "A Bundt cake is any cake baked in a Bundt pan, a ring-shaped pan with fluted sides that gives it a "
            "decorative shape with a hole in the middle, often drizzled with glaze."},
    {"term": "black forest cake", "aka": ["black forest gateau", "schwarzwälder kirschtorte"],
     "def": "Black Forest cake is a German layered chocolate sponge soaked in cherry brandy (kirsch), filled with "
            "whipped cream and sour cherries, and topped with chocolate shavings."},
    {"term": "tres leches cake", "aka": ["tres leches", "three milk cake"],
     "def": "Tres leches cake is a Latin American sponge cake soaked in three kinds of milk, evaporated, condensed and "
            "cream, then topped with whipped cream; it's moist without being soggy."},
    {"term": "mille feuille", "aka": ["mille-feuille", "napoleon pastry", "vanilla slice"],
     "def": "Mille-feuille (\"a thousand leaves\") is a French pastry of three layers of crisp puff pastry with pastry "
            "cream between them, topped with icing; it's also called a napoleon."},
    {"term": "madeleine", "aka": ["madeleines"], "sense": ["cake", "cakes", "cookie", "cookies", "french", "pastry",
                                                           "bake", "baking", "dessert", "tea", "recipe", "sweet"],
     "def": "Madeleines are small French sponge cakes baked in shell-shaped molds, buttery with a little lemon zest "
            "and a classic hump on top, best dipped in tea."},
    {"term": "beignet", "aka": ["beignets"], "no_plural": True,
     "def": "Beignets are square French-style doughnuts, deep-fried and buried in powdered sugar, the signature treat "
            "of New Orleans with café au lait."},
    {"term": "gulab jamun",
     "def": "Gulab jamun are soft Indian dumplings of milk solids, fried until golden brown and soaked in a warm syrup "
            "flavored with rose water and cardamom."},
    {"term": "kulfi",
     "def": "Kulfi is a dense, creamy Indian ice cream made by slowly boiling milk down, flavored with cardamom, "
            "pistachio, saffron or mango, and frozen in small molds or on sticks."},
    {"term": "halo halo", "aka": ["halo-halo"],
     "def": "Halo-halo is a Filipino shaved-ice dessert layered with sweet beans, jellies, fruit, evaporated milk, "
            "purple yam (ube) and leche flan; the name means \"mix-mix.\""},
    {"term": "bingsu", "aka": ["bingsoo", "patbingsu"],
     "def": "Bingsu is a Korean shaved-milk-ice dessert, fluffy like snow, topped with sweet red beans, condensed milk, "
            "fruit like mango or strawberries, or rice cakes."},
    {"term": "affogato",
     "def": "Affogato is an Italian dessert of a scoop of vanilla gelato or ice cream \"drowned\" in a shot of hot "
            "espresso, ready in a minute."},
    {"term": "panettone",
     "def": "Panettone is a tall, dome-shaped Italian sweet bread from Milan, studded with candied orange peel and "
            "raisins, eaten at Christmas and New Year."},
    {"term": "stollen",
     "def": "Stollen is a German Christmas bread full of dried fruit, candied peel and nuts, often with a marzipan "
            "center, brushed with butter and dusted with powdered sugar."},
    {"term": "yule log", "aka": ["buche de noel", "bûche de noël"],
     "def": "A Yule log (bûche de Noël) is a Christmas cake of chocolate sponge rolled around cream and covered in "
            "chocolate frosting scored to look like tree bark, a French tradition."},
    {"term": "key lime pie",
     "def": "Key lime pie is a Florida dessert of tart lime juice, egg yolks and sweetened condensed milk in a graham "
            "cracker crust, topped with whipped cream or meringue."},
    {"term": "funnel cake",
     "def": "Funnel cake is a fair and carnival treat of batter poured through a funnel into hot oil in swirls, fried "
            "until crisp and dusted with powdered sugar."},
    {"term": "s'mores", "aka": ["smores", "s mores", "smore"],
     "def": "S'mores are a campfire treat of a toasted marshmallow and a piece of chocolate squeezed between two "
            "graham crackers; the name comes from \"some more.\""},

    # drinks
    {"term": "rooibos", "aka": ["rooibos tea", "red bush tea", "redbush tea"],
     "def": "Rooibos is a caffeine-free herbal tea from the leaves of a South African shrub, naturally sweet and "
            "nutty, with a red-brown color; it's good plain or with milk and honey."},
    {"term": "yerba mate", "aka": ["mate tea"],
     "def": "Yerba mate is a caffeinated South American drink of dried holly leaves steeped in hot water, "
            "traditionally sipped from a gourd through a metal straw (bombilla) in Argentina, Uruguay and Brazil."},
    {"term": "horchata",
     "def": "Horchata is a sweet, milky drink: Mexican horchata is made from rice soaked with cinnamon, blended and "
            "strained, and served over ice; the Spanish original uses tiger nuts."},
    {"term": "lassi",
     "def": "Lassi is an Indian yogurt drink blended with water and either salt and cumin or sugar and fruit; mango "
            "lassi is the favorite, and it cools the mouth after spicy food."},
    {"term": "agua fresca", "aka": ["aguas frescas"],
     "def": "Agua fresca (\"fresh water\") is a light Mexican drink of fruit like watermelon, cantaloupe or "
            "pineapple blended with water, a little sugar and lime, or made from hibiscus (jamaica)."},
    {"term": "chai", "aka": ["masala chai", "chai tea"],
     "sense": ["tea", "drink", "drinks", "spice", "spices", "spiced", "milk", "latte", "indian", "cup", "coffee", "cafe"],
     "def": "Chai, or masala chai, is Indian spiced tea: black tea simmered with milk, sugar and spices like "
            "cardamom, ginger, cinnamon and cloves; a chai latte is the café version with steamed milk."},
    {"term": "flat white",
     "def": "A flat white is an espresso drink from Australia and New Zealand: a double shot topped with velvety "
            "steamed milk and only a thin layer of microfoam, so it tastes stronger than a latte."},
    {"term": "macchiato", "aka": ["espresso macchiato", "latte macchiato", "caramel macchiato"],
     "def": "A macchiato is a shot of espresso \"marked\" with a dollop of milk foam; coffee chains also sell a latte "
            "macchiato or caramel macchiato, which is steamed milk with espresso poured on top."},
    {"term": "mocha", "aka": ["cafe mocha", "caffe mocha", "mocha latte"],
     "sense": ["coffee", "drink", "drinks", "espresso", "chocolate", "latte", "order", "cafe", "starbucks", "cup", "milk"],
     "def": "A mocha is a latte with chocolate: espresso, chocolate syrup or cocoa and steamed milk, usually topped "
            "with whipped cream."},
    {"term": "cortado",
     "def": "A cortado is a Spanish espresso drink \"cut\" with an equal amount of warm, lightly steamed milk, smaller "
            "and stronger than a latte."},
    {"term": "sangria",
     "def": "Sangria is a Spanish punch of red wine mixed with chopped fruit like oranges, lemons and apples, a little "
            "brandy and sugar, chilled and served over ice."},
    {"term": "mimosa",
     "sense": ["drink", "drinks", "brunch", "champagne", "prosecco", "orange juice", "cocktail", "cocktails",
               "alcohol", "wedding", "party", "mimosas", "bar"],
     "def": "A mimosa is a brunch cocktail of equal parts chilled sparkling wine, like Champagne or Prosecco, and "
            "orange juice, served in a flute."},
    {"term": "mojito",
     "def": "A mojito is a Cuban cocktail of white rum, fresh lime juice, sugar, mint leaves and soda water over ice; "
            "a virgin mojito leaves out the rum."},
    {"term": "margarita",
     "sense": ["drink", "drinks", "cocktail", "cocktails", "tequila", "lime", "salt", "bar", "frozen", "alcohol",
               "mexican", "party"],
     "def": "A margarita is a tequila cocktail with lime juice and orange liqueur like triple sec or Cointreau, served "
            "over ice or blended frozen, in a glass with a salted rim."},
    {"term": "sake",
     "def": "Sake is Japanese rice wine, brewed from polished rice, water, yeast and koji mold, about 15% alcohol; it "
            "can be served chilled, at room temperature or warm."},
    {"term": "soju",
     "def": "Soju is a clear Korean spirit, usually around 16 to 20% alcohol, traditionally made from rice and now "
            "often from sweet potatoes or other starches; Jinro soju is the world's best-selling liquor brand."},
    {"term": "prosecco",
     "def": "Prosecco is an Italian sparkling white wine from the Veneto, made from the Glera grape, light, fruity and "
            "usually cheaper than Champagne because it's fermented in big tanks rather than in each bottle."},
    {"term": "port wine", "aka": ["port"], "no_plural": True,
     "sense": ["wine", "drink", "drinks", "dessert", "cheese", "portugal", "portuguese", "glass", "bottle", "red",
               "sweet", "tawny", "ruby"],
     "def": "Port is a sweet fortified wine from Portugal's Douro Valley, strengthened with grape brandy; ruby port is "
            "fruity and young, while tawny port is aged in barrels and tastes nutty. It's served with dessert or cheese."},
    {"term": "ipa", "aka": ["india pale ale", "ipas"], "no_plural": True,
     "def": "An IPA (India pale ale) is a hoppy style of beer, more bitter and aromatic than other ales, with citrus, "
            "pine or tropical fruit notes; it's the best-selling craft beer style in the US."},
    {"term": "stout", "aka": ["stouts"], "no_plural": True,
     "def": "Stout is a dark beer made with roasted barley or malt, with coffee and chocolate flavors; Guinness, an "
            "Irish dry stout, is the most famous one."},
    {"term": "oolong", "aka": ["oolong tea"],
     "def": "Oolong is a traditional Chinese tea that's partly oxidized, between green and black tea, with flavors "
            "from floral and creamy to toasty, from Fujian and Taiwan."},
    {"term": "earl grey", "aka": ["earl grey tea"],
     "def": "Earl Grey is black tea flavored with oil of bergamot, a fragrant citrus fruit, which gives it a floral, "
            "orangey aroma; a London fog is Earl Grey with steamed milk and vanilla."},
    {"term": "golden milk", "aka": ["turmeric latte", "haldi doodh"],
     "def": "Golden milk is a warm drink of milk simmered with turmeric, ginger, cinnamon and black pepper, sweetened "
            "with honey, from the Indian tradition of haldi doodh."},
]
