"""Meat, fish, eggs and tofu by aspect, for modules/cook_items.py (layout in that module's docstring).
Narrow rows come before broad ones: chicken thighs before chicken."""

GRILL = r"grill\w*|bbq|barbecu\w*"
AIR = r"air ?fr\w*"
PAN = r"pan|skillet|stove ?top|on the stove|sear\w*|saut\w*|pan ?fr\w*|fry|fried|frying"
OVEN = r"bak(e|ed|ing)|oven|roast\w*"
SLOW = r"slow cook\w*|crock ?pot"
PRESSURE = r"instant pot|pressure cook\w*"
NOT_CHICKEN = [r"chicken ?pox", r"coops?", r"rooster", r"flock", r"raising chickens", r"my chickens", r"egg laying",
               r"chicken (nuggets?|tenders?|strips?|salad|soup|noodle)"]

CHICKEN_BAD = ("Raw chicken that has gone bad smells sour or like rotten eggs, feels slimy or sticky, and turns gray or "
               "dull instead of pink. If it's more than 2 days in the fridge or past its use-by date and you're not "
               "sure, throw it out.")
CHICKEN_FREEZE = ("Yes, raw and cooked chicken both freeze well. Wrap pieces tightly or lay them flat in freezer bags "
                  "with the air pressed out; raw chicken keeps its quality about 9 months and cooked chicken 2 to 4 "
                  "months. Thaw it overnight in the fridge, not on the counter.")
CHICKEN_KEEPS = ("Raw chicken keeps 1 to 2 days in the fridge and cooked chicken 3 to 4 days, in a sealed container at "
                 "40 F (4 C) or below. Frozen, raw chicken stays good for about 9 months and cooked chicken 2 to 4 "
                 "months.")
CHICKEN_SEASON = ("Chicken takes almost any seasoning: salt, pepper, garlic powder and paprika is the classic mix, or "
                  "try lemon, garlic and oregano, Italian herbs, cumin and chili powder for tacos, or soy sauce, honey "
                  "and ginger. Season it generously and let it sit 15 minutes, or a few hours in the fridge, before "
                  "cooking.")

ITEMS = [
    {"id": "chicken_thighs", "keys": "chicken thigh thighs", "dish": True,
     "names": [r"chicken thighs?", r"(boneless|bone in|skin on|skinless) (chicken )?thighs?"],
     "not": NOT_CHICKEN,
     "time": [(GRILL, "Grill boneless chicken thighs over medium-high heat for 5 to 7 minutes per side, and bone-in "
                      "ones over medium indirect heat for 30 to 40 minutes, until they reach at least 165 F (74 C). "
                      "Thighs are even more tender at 175 to 185 F (80 to 85 C), so they're hard to overcook."),
              (AIR, "Air-fry boneless chicken thighs at 380 F (190 C) for 15 to 18 minutes and bone-in, skin-on "
                    "thighs for 22 to 25, flipping halfway, until they reach 165 F (74 C) or higher. Finish bone-in "
                    "thighs skin side up so the skin crisps."),
              (SLOW, "Cook chicken thighs in a slow cooker on low for 5 to 6 hours or on high for 3 to 4. Thighs "
                     "handle long cooking much better than breasts and stay juicy, which makes them ideal for "
                     "shredding."),
              (PRESSURE, "Pressure cook boneless chicken thighs on high for 8 to 10 minutes and bone-in thighs for 12 "
                         "to 15, with 1 cup (240 ml) of liquid, then let the pressure release naturally for 5 "
                         "minutes."),
              (PAN, "Cook boneless thighs in a hot oiled skillet over medium-high heat for 5 to 6 minutes per side. "
                    "For bone-in, skin-on thighs, start them skin side down for 10 to 12 minutes until the skin is "
                    "crisp, flip, and finish in a 400 F (200 C) oven for 15 to 20 minutes."),
              (OVEN, "Bake chicken thighs at 400 to 425 F (200 to 220 C): bone-in, skin-on thighs take 35 to 45 minutes and "
                     "boneless ones 20 to 25, until they reach at least 165 F (74 C). Thighs stay juicy and are even "
                     "more tender at 175 to 185 F (80 to 85 C), so they're hard to overcook."),
              ("", "Bake chicken thighs at 400 to 425 F (200 to 220 C): bone-in, skin-on thighs take 35 to 45 minutes and "
                   "boneless ones 20 to 25, until they reach at least 165 F (74 C). Thighs stay juicy and are even "
                   "more tender at 175 to 185 F (80 to 85 C), so they're hard to overcook.")],
     "done": "Chicken thighs are safe at 165 F (74 C), but they're juiciest and most tender at 175 to 185 F (80 to 85 "
             "C), once the connective tissue has softened. Check with a thermometer in the thickest part without "
             "touching the bone; the juices should run clear and the meat should pull away from the bone easily.",
     "texture": "For crispy skin on chicken thighs, pat them very dry and salt them, ideally a few hours ahead, "
                "uncovered in the fridge. Cook them skin side down in a skillet over medium heat for 10 to 15 minutes "
                "without moving them, or roast them on a rack at 425 F (220 C); a light dusting of baking powder on "
                "the skin makes it extra crisp.",
     "season": CHICKEN_SEASON, "keeps": CHICKEN_KEEPS, "freeze": CHICKEN_FREEZE, "bad": CHICKEN_BAD},

    {"id": "chicken_breast", "keys": "chicken breast breasts boneless", "dish": True,
     "names": [r"chicken breasts?", r"breasts? of chicken", r"boneless (skinless )?chicken"],
     "not": NOT_CHICKEN,
     "time": [(GRILL, "Grill boneless chicken breasts over medium-high heat, about 400 to 450 F (200 to 230 C), for 6 "
                      "to 8 minutes per side, until the thickest part reaches 165 F (74 C). Pound them to an even "
                      "3/4 inch (2 cm) first so the thin end doesn't dry out before the thick end is done."),
              (AIR, "Air-fry boneless chicken breasts at 375 to 380 F (190 C) for 18 to 22 minutes, flipping halfway, "
                    "until they reach 165 F (74 C) in the thickest part. Brush them with a little oil first so the "
                    "outside browns."),
              (SLOW, "Cook chicken breasts in a slow cooker on low for 3 to 4 hours or on high for about 2, with at "
                     "least 1/2 cup (120 ml) of broth or sauce. They dry out if left all day, so check them early "
                     "for 165 F (74 C)."),
              (PRESSURE, "Pressure cook fresh boneless chicken breasts on high for 8 to 10 minutes with 1 cup (240 ml) "
                         "of liquid, then let the pressure release naturally for 5 minutes; from frozen, allow 12 to "
                         "15. Check that they reach 165 F (74 C)."),
              (r"boil\w*|poach\w*|simmer\w*", "Poach boneless chicken breasts in gently simmering salted water or "
                                             "broth for 12 to 15 minutes, or 20 to 30 bone-in, until they reach 165 F "
                                             "(74 C). Keep the water just below a boil so the meat stays tender."),
              (PAN, "Pan-fry boneless chicken breasts in a little oil over medium-high heat for 5 to 7 minutes per "
                    "side, until they reach 165 F (74 C) inside. Pound or slice them into even cutlets about 3/4 "
                    "inch (2 cm) thick so they cook through before the outside dries out."),
              (OVEN, "Bake boneless chicken breasts at 400 to 425 F (200 to 220 C) for 20 to 25 minutes, until the "
                     "thickest part reads 165 F (74 C), and bone-in, skin-on breasts for 35 to 45 minutes. Pound "
                     "them to an even thickness and rest them 5 minutes before slicing so they stay juicy."),
              ("", "Bake boneless chicken breasts at 400 to 425 F (200 to 220 C) for 20 to 25 minutes, until the "
                   "thickest part reads 165 F (74 C), and bone-in, skin-on breasts for 35 to 45 minutes. Pound them "
                   "to an even thickness and rest them 5 minutes before slicing so they stay juicy.")],
     "done": "Chicken breast is done at 165 F (74 C) in the thickest part, and an instant-read thermometer is the "
             "only sure test. Without one, cut into the thickest part: the meat should be white all the way through "
             "with clear juices, not pink or glossy. Rest it 5 minutes before slicing.",
     "texture": [(r"juic\w*|moist|tender|dry|tough|rubbery",
                  "Chicken breast dries out when it's overcooked, so pull it as soon as it reaches 165 F (74 C). "
                  "Pound it to an even thickness, brine it for 30 minutes in 4 cups (1 liter) of water with 1/4 cup "
                  "of salt, or salt it an hour ahead, cook it over medium-high heat and rest it 5 minutes before "
                  "slicing.")],
     "season": CHICKEN_SEASON, "keeps": CHICKEN_KEEPS, "freeze": CHICKEN_FREEZE, "bad": CHICKEN_BAD},

    {"id": "chicken_wings", "keys": "wings wing chicken buffalo", "dish": True,
     "names": [r"chicken wings?", r"(buffalo|hot|bbq|barbecue|honey garlic|lemon pepper|crispy|baked|fried) wings"],
     "not": [r"bird", r"airplane", r"plane", r"wing ?span", r"(left|right) wing", r"hospital", r"angel"],
     "time": [(AIR, "Air-fry chicken wings at 380 F (195 C) for 22 to 25 minutes, shaking the basket every 8 "
                    "minutes, then raise it to 400 F (205 C) for the last 3 to 5 minutes to crisp the skin. Don't "
                    "crowd the basket, and toss them in sauce right after cooking."),
              (GRILL, "Grill wings over medium indirect heat, about 350 to 400 F (175 to 200 C), for 20 to 25 "
                      "minutes, turning every 5, then move them over direct heat for a minute or two per side to "
                      "char and crisp."),
              (r"deep fr\w*|fry|fried|frying", "Deep-fry wings at 350 to 375 F (175 to 190 C) for 8 to 12 minutes, "
                                              "until golden and 165 F (74 C) inside; frying them twice, first at "
                                              "325 F (165 C) and then at 375 F (190 C), makes them extra crisp."),
              (OVEN, "Bake chicken wings at 425 F (220 C) for 40 to 50 minutes, flipping halfway, on a rack set over a "
                     "sheet pan. Pat them dry and toss them with 1 teaspoon of baking powder and some salt per pound "
                     "(450 g) first; that's the trick to crispy skin without frying."),
              ("", "Bake chicken wings at 425 F (220 C) for 40 to 50 minutes, flipping halfway, on a rack set over a "
                   "sheet pan, or air-fry them at 380 F (195 C) for about 25 minutes. Pat them dry and toss them with "
                   "a little baking powder and salt first for crispy skin.")],
     "done": "Wings are safe at 165 F (74 C) but get more tender at 175 to 190 F (80 to 88 C), so they're hard to "
             "overcook. They're ready when the skin is golden and crisp and the meat pulls easily from the bone.",
     "texture": "For crispy wings, pat them very dry, toss them with 1 teaspoon of baking powder (not soda) and some "
                "salt per pound (450 g), and bake them on a rack at 425 F (220 C) for about 45 minutes, flipping "
                "halfway. Toss them in sauce only right before serving so they don't go soggy.",
     "season": "Classic wing flavors are buffalo (hot sauce melted with butter), honey garlic, lemon pepper, garlic "
               "Parmesan, BBQ, teriyaki and Korean gochujang. Salt them before cooking and toss them in the sauce "
               "while they're hot."},

    {"id": "whole_chicken", "keys": "whole chicken roast roasted roasting", "dish": True,
     "names": [r"whole chickens?", r"roast(ed|ing)? (a )?(whole )?chickens?", r"chicken roast"],
     "not": NOT_CHICKEN + [r"chicken (breasts?|thighs?|wings?|legs?|drumsticks?)"],
     "time": [(GRILL, "Grill a whole chicken over medium indirect heat, about 350 to 400 F (175 to 200 C), with the lid "
                      "closed for 1 1/4 to 1 1/2 hours, or spatchcock it to cut that to 45 to 60 minutes, until the "
                      "thickest part of the thigh reads 165 F (74 C)."),
              (OVEN, "Roast a whole chicken at 425 F (220 C) for about 20 minutes per pound (45 minutes per kg), so "
                     "a 4 lb (1.8 kg) bird takes about 1 1/4 hours, until the thickest part of the thigh reads 165 F "
                     "(74 C). Rest it 10 to 15 minutes before carving."),
              ("", "Roast a whole chicken at 425 F (220 C) for about 20 minutes per pound (45 minutes per kg), so a 4 "
                   "lb (1.8 kg) bird takes about 1 1/4 hours, until the thickest part of the thigh reads 165 F (74 "
                   "C). Rest it 10 to 15 minutes before carving.")],
     "done": "A whole chicken is done when the thickest part of the thigh, not touching bone, reads 165 F (74 C). "
             "Without a thermometer, pierce the thigh: the juices should run clear, not pink, and the leg should "
             "wiggle loosely in its joint.",
     "season": "Rub the chicken all over with soft butter or olive oil, salt and pepper, then stuff the cavity with "
               "half a lemon, a few garlic cloves and a bunch of thyme or rosemary. Salting it a day ahead, uncovered "
               "in the fridge, gives the crispiest skin and best-seasoned meat.",
     "texture": "For crispy skin, pat the chicken completely dry, salt it and leave it uncovered in the fridge "
                "overnight, rub it with a little oil or butter, and roast it at 425 F (220 C) on a rack or a bed of "
                "vegetables. Don't baste it late in the roasting, and let it rest uncovered."},

    {"id": "chicken", "keys": "chicken", "dish": True,
     "names": [r"chicken"],
     "not": NOT_CHICKEN + [r"fried chicken", r"chicken (and|with) (rice|pasta|noodles|potatoes|vegetables|veggies)"],
     "time": [(OVEN, "At 400 to 425 F (200 to 220 C), boneless chicken breasts take 20 to 25 minutes, bone-in thighs "
                     "and drumsticks 35 to 45, wings 40 to 50, and a whole 4 lb (1.8 kg) chicken about 1 1/4 hours. "
                     "Whatever the cut, it's done at 165 F (74 C) in the thickest part."),
              ("", "At 400 to 425 F (200 to 220 C) in the oven, boneless chicken breasts take 20 to 25 minutes, "
                   "bone-in thighs and drumsticks 35 to 45, wings 40 to 50, and a whole 4 lb (1.8 kg) chicken about "
                   "1 1/4 hours. Whatever the cut, it's done at 165 F (74 C) in the thickest part.")],
     "done": "Chicken is done when the thickest part reads 165 F (74 C) on an instant-read thermometer. Without one, "
             "cut into the thickest piece: the meat should be white or opaque all the way through, not pink or "
             "glossy, and the juices should run clear. Thighs and drumsticks are even better at 175 F (80 C).",
     "texture": [(r"juic\w*|moist|tender|dry|tough|rubbery",
                  "Chicken dries out when it's overcooked, so pull it as soon as it reaches 165 F (74 C) and rest it "
                  "5 minutes. Thighs stay juicier than breasts; for breasts, pound them to an even thickness and "
                  "brine them for 30 minutes in 4 cups (1 liter) of water with 1/4 cup of salt, or salt them an hour "
                  "ahead.")],
     "store": "Keep raw chicken in its package on the bottom shelf of the fridge, on a plate so it can't drip onto "
              "anything, and cook or freeze it within 1 to 2 days. Refrigerate cooked chicken within 2 hours in a "
              "sealed container and eat it within 3 to 4 days.",
     "wash": "Don't wash raw chicken: rinsing it splashes bacteria around your sink and counters without making it "
             "any safer. Pat it dry with paper towels instead; cooking it to 165 F (74 C) kills the bacteria.",
     "reheat": "Reheat chicken gently so it doesn't dry out: covered in a 350 F (175 C) oven with a splash of broth for "
               "10 to 20 minutes, or in the microwave on medium in short bursts, until it's steaming hot, 165 F (74 "
               "C). Sliced or shredded chicken also reheats well in a covered pan with a little sauce.",
     "season": CHICKEN_SEASON, "keeps": CHICKEN_KEEPS, "freeze": CHICKEN_FREEZE, "bad": CHICKEN_BAD},

    {"id": "fried_chicken", "keys": "fried fry frying chicken", "dish": True,
     "names": [r"fried chicken", r"fry(ing)? (some |the |my )?chicken", r"chicken (to |for )?fry(ing)?"],
     "not": NOT_CHICKEN + [r"air ?fr\w*", r"stir ?fr\w*", r"pan ?fr\w*"],
     "use": [(r"\boil", "For fried chicken, use peanut, canola or vegetable oil: they're neutral in flavor and have a "
                       "high smoke point, so they handle frying heat without burning. Heat it to 350 F (175 C) and "
                       "fry in small batches so the temperature doesn't drop."),
             (r"flour|breading|coating|batter|dredg\w*", "Dredge the chicken in all-purpose flour seasoned with salt, "
                                                         "pepper, paprika and garlic powder, with a few tablespoons "
                                                         "of cornstarch for extra crunch, after a soak in "
                                                         "buttermilk."),
             (r"pan|pot|fryer|skillet", "A heavy Dutch oven or a deep cast-iron skillet is best for fried chicken: it "
                                        "holds the oil temperature steady. Fill it no more than halfway with oil.")],
     "temp": "Heat the oil to 350 F (175 C) for fried chicken; it drops to about 300 to 325 F (150 to 165 C) when the "
             "chicken goes in, which cooks it through while the crust browns. Use a thermometer and fry in small "
             "batches.",
     "time": "Fry bone-in chicken pieces at 325 to 350 F (165 to 175 C) for 12 to 15 minutes for drumsticks and "
             "thighs and 15 to 18 for breasts, and boneless tenders at 350 F (175 C) for 4 to 6 minutes, turning "
             "once, until they reach 165 F (74 C) inside.",
     "texture": "For crispy fried chicken, soak it in buttermilk, dredge it in flour with some cornstarch, let it rest "
                "10 minutes so the coating sticks, and fry it at 325 to 350 F (165 to 175 C) in small batches. Drain "
                "it on a wire rack, not paper towels, so the bottom stays crisp.",
     "season": "Season both the buttermilk and the flour: salt, black pepper, paprika, garlic powder, onion powder and "
               "a little cayenne are the classic mix. Salting the chicken a few hours ahead seasons it all the way "
               "through."},

    {"id": "ground_beef", "keys": "ground beef mince minced hamburger meat", "dish": True,
     "names": [r"ground (beef|chuck)", r"minced? beef", r"beef mince", r"hamburger meat"],
     "done": "Ground beef is safe at 160 F (71 C), which is why it's cooked through rather than pink like steak. When "
             "browning it in a pan, it's done when no pink remains and the juices run clear, usually after 7 to 10 "
             "minutes over medium-high heat.",
     "time": "Brown ground beef in a hot skillet over medium-high heat for 7 to 10 minutes, breaking it up as it "
             "cooks, until no pink remains. Let it sit undisturbed for a couple of minutes at first so it browns "
             "instead of steaming, then drain the fat if it isn't lean.",
     "use": "For burgers and meatballs, 80/20 or 85/15 ground beef has the most flavor and stays juicy. For tacos, "
            "chili, sauces and casseroles, where you drain the fat anyway, 90/10 or leaner works fine and is less "
            "greasy.",
     "keeps": "Raw ground beef keeps only 1 to 2 days in the fridge, so cook or freeze it soon after buying; frozen, "
              "it keeps 3 to 4 months. Cooked ground beef lasts 3 to 4 days in the fridge or 2 to 3 months in the "
              "freezer.",
     "bad": "Fresh ground beef is red outside and may be grayish-brown inside, which is normal. It has gone bad if it "
            "smells sour or rancid, feels slimy or sticky, or has turned brown or gray all over; throw it out if it's "
            "past its date or more than 2 days in the fridge.",
     "freeze": "Yes, ground beef freezes very well. Flatten it in a freezer bag about 1/2 inch (1 cm) thick and press "
               "the air out so it freezes and thaws fast; it keeps its quality 3 to 4 months. Thaw it in the fridge "
               "overnight.",
     "season": "For ground beef, salt, pepper, garlic and onion are the base. For tacos add chili powder, cumin, "
               "paprika and oregano; for Italian sauces, basil, oregano and red pepper flakes; for burgers, just salt "
               "and pepper on the outside right before cooking."},

    {"id": "burgers", "keys": "burger burgers hamburger hamburgers cheeseburger cheeseburgers patties patty",
     "dish": True,
     "names": [r"burgers?", r"hamburgers?", r"cheeseburgers?", r"(beef |burger )?patt(y|ies)"],
     "not": [r"burger (king|joint|joints|place|places|restaurant|restaurants|chain|chains)", r"(veggie|turkey|chicken|"
             r"salmon|bean|black bean|plant based|impossible|beyond) (burgers?|patt(y|ies))"],
     "done": "Burgers made from ground beef are safe at 160 F (71 C) in the center, which means no pink inside. Check "
             "with an instant-read thermometer pushed in from the side; for juicier burgers, use 80/20 beef and "
             "don't press the patties while they cook.",
     "time": [(GRILL, "Grill 3/4 inch (2 cm) beef patties over medium-high heat, about 400 to 450 F (200 to 230 C), "
                      "for 4 to 5 minutes per side, flipping once, until they reach 160 F (71 C). Press a small dent "
                      "into the center of each patty so it doesn't puff up."),
              (AIR, "Air-fry burger patties at 370 to 375 F (190 C) for 8 to 12 minutes, flipping halfway, until "
                    "they reach 160 F (71 C) inside."),
              (OVEN, "Bake burger patties on a rack over a sheet pan at 400 to 425 F (200 to 220 C) for 15 to 20 "
                     "minutes, flipping halfway, until they reach 160 F (71 C) inside."),
              (PAN, "Cook 3/4 inch (2 cm) patties in a hot skillet over medium-high heat for 4 to 5 minutes per side, "
                    "until they reach 160 F (71 C) in the center. Flip them once and don't press them down, or the "
                    "juices run out."),
              ("", "Grill or pan-fry 3/4 inch (2 cm) beef patties over medium-high heat for 4 to 5 minutes per side, "
                   "flipping once, until they reach 160 F (71 C) in the center. Press a small dent into each patty "
                   "so it doesn't puff up, and don't press them while they cook.")],
     "use": [(r"meat|beef|blend|fat|lean|ground", "Use 80/20 ground chuck: the 20% fat keeps burgers juicy and "
                                                 "flavorful, while leaner beef cooks up dry. Handle it as little as "
                                                 "possible and salt only the outside just before cooking."),
             (r"chees\w*", "American cheese melts the smoothest on a burger; sharp cheddar, pepper jack, Swiss, "
                           "provolone and blue cheese add more flavor. Lay it on in the last minute of cooking and "
                           "cover the pan or grill so it melts."),
             (r"buns?|bread", "Brioche and potato buns are the favorites: soft but sturdy enough for juicy burgers. "
                              "Toast the cut sides for 30 to 60 seconds so they don't go soggy.")],
     "season": "Burgers need little more than salt and pepper on the outside right before cooking, since salt mixed "
               "into the meat makes them dense. For extra flavor, add a little garlic powder, onion powder or "
               "Worcestershire sauce, and toast the buns.",
     "texture": [(r"juic\w*|moist|dry|tough|dense|fall apart|falls apart|falling apart",
                  "For juicy burgers, use 80/20 ground chuck, handle the meat gently, shape patties about 3/4 inch (2 "
                  "cm) thick with a dimple in the middle, salt only the outside, cook them over medium-high heat and "
                  "never press them with the spatula.")],
     "toppings": "Classic burger toppings are lettuce, tomato, onion (raw, grilled or caramelized), pickles, cheese, "
                 "bacon and a sauce like ketchup, mustard, mayo or burger sauce; avocado, a fried egg, sauteed "
                 "mushrooms or jalapenos make it special."},

    {"id": "steak", "keys": "steak steaks ribeye rib eye sirloin filet mignon strip porterhouse bone flank skirt",
     "dish": True,
     "names": [r"steaks?", r"rib ?eyes?", r"sirloins?", r"filet mignon", r"(new york )?strip steaks?", r"t bone",
               r"porterhouse", r"flank steak", r"skirt steak"],
     "not": [r"(salmon|tuna|cauliflower|swordfish|ham|pork|cabbage|mushroom|turkey) steaks?", r"steak (knife|knives|"
             r"house|houses|restaurant|restaurants)", r"steakhouse"],
     "words": "rare medium well",
     "done": "Use an instant-read thermometer in the thickest part: 120 to 125 F (49 to 52 C) for rare, 130 to 135 F "
             "(54 to 57 C) for medium-rare, 140 to 145 F (60 to 63 C) for medium and 155 F (68 C) or more for well "
             "done. Pull it about 5 degrees early, since it keeps rising as it rests for 5 minutes.",
     "time": [(GRILL, "Grill a 1 inch (2.5 cm) steak over high heat, about 450 to 500 F (230 to 260 C), for 4 to 5 "
                      "minutes per side for medium-rare or 5 to 6 for medium. Thicker steaks need a few minutes over "
                      "indirect heat after searing. Rest it 5 minutes before cutting."),
              (AIR, "Air-fry a 1 inch (2.5 cm) steak at 400 F (200 C) for 8 to 12 minutes, flipping halfway: about 8 "
                    "for medium-rare and 12 for medium-well. Rest it 5 minutes before cutting."),
              (r"oven|bak(e|ed|ing)|broil\w*|roast\w*", "For a thick steak, sear it in a hot oven-safe skillet for 2 to "
                                                      "3 minutes per side, then finish it in a 400 F (200 C) oven for "
                                                      "4 to 8 minutes, until it reaches 130 to 135 F (54 to 57 C) for "
                                                      "medium-rare. Rest it 5 minutes before slicing."),
              (PAN, "Pan-sear a 1 inch (2.5 cm) steak in a very hot cast-iron skillet with a little oil for 3 to 4 "
                    "minutes per side for medium-rare, or 4 to 5 for medium, until it reads 130 to 135 F (54 to 57 C). "
                    "Pat it dry and salt it first, and rest it 5 minutes before cutting."),
              ("", "Sear a 1 inch (2.5 cm) steak in a very hot pan or over a hot grill for 3 to 4 minutes per side for "
                   "medium-rare, or 4 to 5 for medium, until it reads 130 to 135 F (54 to 57 C) inside. Pat it dry and "
                   "salt it first, and rest it 5 minutes before cutting.")],
     "use": [(r"\bcuts?\b|kind|type|sort", "Ribeye is the juiciest and most flavorful, thanks to its marbling; New "
                                         "York strip is beefy with a little more chew; filet mignon is the most "
                                         "tender but milder; sirloin is the budget pick. For grilling and searing, "
                                         "choose steaks at least 1 inch (2.5 cm) thick."),
             (r"\boil|butter|fat", "Sear steak in an oil with a high smoke point, like avocado, canola, vegetable or "
                                   "grapeseed oil, not extra-virgin olive oil or butter, which burn. Add a knob of "
                                   "butter with garlic and thyme in the last minute and spoon it over."),
             (r"pans?|skillet", "A heavy cast-iron or carbon-steel skillet is best for steak: it holds heat, so the "
                                "steak sears instead of steaming. Stainless steel works too; skip non-stick, which "
                                "shouldn't get hot enough.")],
     "season": "A good steak needs only coarse salt and black pepper: salt it generously at least 40 minutes before "
               "cooking or right before it hits the pan. Baste it in the last minute with butter, crushed garlic and "
               "thyme or rosemary, or serve it with chimichurri or garlic butter.",
     "texture": [(r"tender|tough|chewy|juic\w*|dry",
                  "For a tender steak, start with a well-marbled cut like ribeye or strip, let it sit out 30 minutes, "
                  "salt it ahead, sear it hot and don't cook it past medium. Rest it 5 to 10 minutes, and slice "
                  "tougher cuts like flank or skirt thinly against the grain.")],
     "keeps": "Raw steak keeps 3 to 5 days in the fridge and 6 to 12 months well wrapped in the freezer. Cooked steak "
              "keeps 3 to 4 days in the fridge; slice it cold for salads and sandwiches or reheat it gently."},

    {"id": "pork_tenderloin", "keys": "pork tenderloin tenderloins", "dish": True,
     "names": [r"pork tenderloins?"],
     "time": "Roast pork tenderloin at 425 F (220 C) for 20 to 25 minutes, or sear it on all sides first and finish "
             "it in the oven for 15 to 20, until it reaches 145 F (63 C). Rest it 5 minutes before slicing; a blush "
             "of pink in the middle is perfect.",
     "done": "Pork tenderloin is done at 145 F (63 C) in the thickest part, followed by a 3 to 5 minute rest. It "
             "should still be slightly pink in the middle and juicy; past 150 F (66 C) it turns dry because it's so "
             "lean."},

    {"id": "pork_chops", "keys": "pork chop chops", "dish": True,
     "names": [r"pork chops?", r"(boneless|bone in|thick|thin) chops"],
     "time": [(GRILL, "Grill 1 inch (2.5 cm) pork chops over medium-high heat for 4 to 5 minutes per side, until they "
                      "reach 145 F (63 C), then rest them 3 to 5 minutes. Thicker bone-in chops may need a few extra "
                      "minutes over indirect heat."),
              (AIR, "Air-fry 1 inch (2.5 cm) boneless pork chops at 400 F (200 C) for 10 to 14 minutes, flipping "
                    "halfway, until they reach 145 F (63 C)."),
              (PAN, "Sear 1 inch (2.5 cm) pork chops in a hot oiled skillet over medium-high heat for 4 to 5 minutes "
                    "per side, until they reach 145 F (63 C), then rest them 5 minutes."),
              (OVEN, "Bake 1 inch (2.5 cm) boneless pork chops at 400 F (200 C) for 15 to 20 minutes and bone-in ones "
                     "for 20 to 25, until they reach 145 F (63 C). Searing them in a hot skillet for 2 minutes per "
                     "side first gives them a golden crust."),
              ("", "Sear 1 inch (2.5 cm) pork chops in a hot oiled skillet for 4 to 5 minutes per side, or bake them "
                   "at 400 F (200 C) for 15 to 20 minutes, until they reach 145 F (63 C). Rest them 5 minutes before "
                   "serving.")],
     "done": "Pork chops are done at 145 F (63 C) in the thickest part, followed by a 3 minute rest; a little pink in "
             "the middle is safe and keeps them juicy. Without a thermometer, the juices should run clear and the "
             "meat should feel firm with a slight give.",
     "texture": [(r"juic\w*|moist|tender|dry|tough|chewy",
                  "Pork chops dry out when overcooked, so pull them at 145 F (63 C). Choose chops at least 1 inch "
                  "(2.5 cm) thick, bone-in if you can, brine them for 30 minutes to a few hours in 4 cups (1 liter) of "
                  "water with 1/4 cup of salt, pat them dry and sear them hot.")],
     "season": "Pork chops love garlic, rosemary, thyme, sage, paprika and a touch of brown sugar, or a mustard and "
               "honey glaze. Salt them at least 30 minutes ahead, and finish them with a pan sauce of apple cider or "
               "butter."},

    {"id": "bacon", "keys": "bacon", "dish": True,
     "names": [r"bacon"],
     "not": [r"kevin bacon", r"francis bacon", r"turkey bacon"],
     "time": [(AIR, "Air-fry bacon at 350 to 375 F (175 to 190 C) for 8 to 10 minutes, flipping halfway, in a single "
                    "layer."),
              (r"microwav\w*", "Microwave bacon between paper towels on a plate for about 1 minute per slice on high, "
                               "so 4 to 6 minutes for 4 to 6 slices."),
              (OVEN, "Bake bacon on a foil- or parchment-lined sheet pan at 400 F (200 C) for 15 to 20 minutes, "
                     "depending on thickness, with no flipping needed. Drain it on paper towels."),
              (PAN, "Cook bacon in a cold skillet over medium heat for 8 to 12 minutes, turning occasionally, until "
                    "crisp; starting cold renders the fat slowly so it crisps evenly without burning."),
              ("", "Bake bacon on a lined sheet pan at 400 F (200 C) for 15 to 20 minutes with no flipping, or cook it "
                   "in a cold skillet over medium heat for 8 to 12 minutes, turning occasionally, until crisp. Drain "
                   "it on paper towels.")],
     "texture": "For crispy bacon, bake it on a rack over a sheet pan at 400 F (200 C) for 15 to 20 minutes, or start "
                "it in a cold pan over medium heat so the fat renders slowly. Thinner slices crisp faster; drain it "
                "on paper towels.",
     "keeps": "Unopened bacon keeps in the fridge until its use-by date; once opened, use it within a week. Cooked "
              "bacon keeps 4 to 5 days in the fridge, and raw bacon freezes well for about a month."},

    {"id": "salmon", "keys": "salmon", "dish": True,
     "names": [r"salmon"],
     "not": [r"salmon (pink|colou?r|colou?red|shirt|dress|paint)", r"smoked salmon", r"canned salmon",
             r"salmon (fishing|run|runs|river|ladder|farm|farming)"],
     "time": [(GRILL, "Grill salmon fillets skin side down over medium-high heat, about 400 to 450 F (200 to 230 C), "
                      "for 6 to 8 minutes with the lid closed, flipping for a minute or two at the end if you like. "
                      "Oil the grates and the fish well so it doesn't stick."),
              (AIR, "Air-fry salmon fillets at 390 to 400 F (200 C) for 7 to 10 minutes, with no flipping needed, "
                    "until they flake easily with a fork."),
              (PAN, "Pan-sear salmon skin side down in a hot oiled skillet over medium-high heat for 4 to 5 minutes "
                    "until the skin is crisp, then flip it and cook 2 to 3 minutes more. Press it flat for the first "
                    "30 seconds so the skin stays in contact with the pan."),
              (OVEN, "Bake salmon fillets at 400 F (200 C) for 12 to 15 minutes, about 4 to 6 minutes per 1/2 inch (1 "
                     "cm) of thickness, until they flake easily with a fork. A whole side of salmon takes 15 to 20 "
                     "minutes."),
              ("", "Bake salmon fillets at 400 F (200 C) for 12 to 15 minutes, or pan-sear them skin side down for 4 "
                   "to 5 minutes and 2 to 3 more after flipping, until they flake easily with a fork.")],
     "done": "Salmon is done when it turns from translucent to opaque and flakes easily with a fork at the thickest "
             "part. The USDA says 145 F (63 C), but many cooks pull it at 125 to 130 F (52 to 54 C) for a moist, "
             "slightly pink center, since it keeps cooking a little as it rests.",
     "season": "Salmon goes well with lemon, dill, garlic and butter, or try a glaze of soy sauce, honey and ginger, a "
               "maple-mustard glaze, or a rub of paprika, brown sugar and garlic powder. Salt it 15 minutes before "
               "cooking so it seasons through.",
     "texture": [(r"crisp\w*|crunch\w*|skin|stick\w*|stuck",
                  "For crispy salmon skin, pat the fillet completely dry, salt the skin and lay it skin side down in a "
                  "hot oiled skillet, pressing it flat for 30 seconds. Leave it alone for 4 to 5 minutes until the "
                  "skin releases easily, then flip it for just a minute or two."),
                 (r"dry|moist|juic\w*|tender",
                  "Salmon dries out when it's overcooked, so take it off the heat as soon as the center turns opaque "
                  "and flakes, around 125 to 130 F (52 to 54 C); it finishes cooking as it rests. Lower heat, like "
                  "275 F (135 C) for 20 minutes, gives the silkiest texture.")],
     "keeps": "Raw salmon keeps only 1 to 2 days in the fridge, so cook or freeze it soon after buying; frozen, it's "
              "best within 3 months. Cooked salmon keeps 3 to 4 days in the fridge in a sealed container.",
     "bad": "Fresh salmon smells mild, like the sea. If it smells sour, very fishy or like ammonia, feels slimy or "
            "mushy, or the flesh looks dull and gray instead of bright pink or orange, it has gone bad, so throw it "
            "out."},

    {"id": "fish", "keys": "fish cod tilapia halibut haddock bass mahi snapper flounder whitefish catfish trout "
                           "pollock fillet fillets",
     "dish": True,
     "names": [r"(cod|tilapia|halibut|haddock|sea bass|mahi mahi|mahi|snapper|flounder|white fish|whitefish|catfish|"
               r"trout|pollock)( fillets?)?", r"fish( fillets?)?"],
     "not": [r"fish ?(tank|tanks|bowl|food|flakes)", r"aquariums?", r"goldfish", r"betta", r"fishing", r"fish oil",
             r"fish sauce", r"fish (and|n) chips", r"fish tacos?", r"fish sticks?"],
     "time": [(GRILL, "Grill firm fish fillets like halibut, salmon or swordfish over medium-high heat for 3 to 5 "
                      "minutes per side, about 8 to 10 minutes per inch (2.5 cm) of thickness; oil the grates and the "
                      "fish well, and use a grill basket or foil for delicate fish like tilapia."),
              (AIR, "Air-fry fish fillets at 390 to 400 F (200 C) for 8 to 12 minutes, depending on thickness, until "
                    "the flesh is opaque and flakes easily."),
              (PAN, "Pan-fry fish fillets in a hot skillet with a little oil and butter over medium-high heat for 2 to "
                    "4 minutes per side, depending on thickness, until opaque and flaky; flip them only once."),
              (OVEN, "Bake white fish fillets like cod or tilapia at 400 F (200 C) for 10 to 15 minutes, about 10 "
                     "minutes per inch (2.5 cm) of thickness, until the flesh is opaque and flakes easily with a "
                     "fork."),
              ("", "Bake fish fillets at 400 F (200 C) for 10 to 15 minutes, about 10 minutes per inch (2.5 cm) of "
                   "thickness, or pan-fry them for 2 to 4 minutes per side, until the flesh is opaque and flakes "
                   "easily with a fork.")],
     "done": "Fish is done when the flesh turns opaque all the way through and flakes easily with a fork at the "
             "thickest part, or reads 145 F (63 C) on a thermometer. A good rule of thumb is about 10 minutes of "
             "cooking per inch (2.5 cm) of thickness.",
     "bad": "Fresh fish should smell mild and like the ocean, with firm, moist flesh that springs back when pressed. A "
            "strong fishy, sour or ammonia smell, a slimy film, or dull, mushy flesh means it has gone bad.",
     "keeps": "Raw fish keeps only 1 to 2 days in the fridge, so cook or freeze it soon after buying. Cooked fish keeps "
              "3 to 4 days in a sealed container, and frozen fish is best within 3 to 6 months.",
     "season": "Mild white fish goes well with lemon, garlic, butter, parsley and dill, or paprika and a little cayenne "
               "for a blackened style. Cajun seasoning, lemon pepper or a Parmesan and panko crust are also easy "
               "wins."},

    {"id": "shrimp", "keys": "shrimp shrimps prawn prawns", "dish": True,
     "names": [r"shrimps?", r"prawns?"],
     "not": [r"shrimp cocktail", r"brine shrimp", r"pet shrimp", r"shrimp tank"],
     "time": [(GRILL, "Grill skewered shrimp over medium-high heat for 2 to 3 minutes per side, until they turn pink "
                      "and opaque."),
              (AIR, "Air-fry shrimp at 400 F (200 C) for 6 to 8 minutes, shaking the basket halfway, until pink and "
                    "opaque."),
              (OVEN, "Roast shrimp at 400 F (200 C) for 6 to 10 minutes, depending on size, in a single layer, until "
                     "they're pink and opaque."),
              (r"boil\w*|poach\w*", "Boil shrimp in salted water for 2 to 3 minutes, until they turn pink and float, "
                                    "then drain them, and cool them in ice water if you're serving them cold."),
              (PAN, "Saute shrimp in a hot pan with a little oil or butter over medium-high heat for 1 to 2 minutes "
                    "per side, until pink and opaque; take them off as soon as they curl into a loose C shape."),
              ("", "Shrimp cook fast: saute them over medium-high heat for 1 to 2 minutes per side, or roast them at "
                   "400 F (200 C) for 6 to 8 minutes, until they're pink and opaque. Take them off as soon as they "
                   "curl into a loose C shape.")],
     "done": "Shrimp are done when they turn pink and opaque, with no gray or translucent spots, and curl into a loose "
             "C shape. A tight O shape means they're overcooked and will be rubbery, so pull them as soon as the "
             "color changes.",
     "texture": [(r"rubbery|tough|chewy|dry",
                  "Rubbery shrimp are overcooked: they need only 2 to 3 minutes in all over medium-high heat. Take "
                  "them off as soon as they turn pink and curl into a loose C; a tight O means they've gone too far.")],
     "keeps": "Raw shrimp keep 1 to 2 days in the fridge and cooked shrimp 3 to 4 days. Frozen shrimp keep well for 6 "
              "months or more; thaw them overnight in the fridge or in a bowl of cold water.",
     "season": "Shrimp go well with garlic, butter and lemon, Cajun or Old Bay seasoning, chili and lime, or soy sauce, "
               "ginger and garlic. They take on flavor fast, so marinate them no more than 30 minutes, especially with "
               "citrus."},

    {"id": "turkey", "keys": "turkey", "dish": True,
     "names": [r"turkey"],
     "not": [r"cold turkey", r"turkey (trot|hunting|vulture|burgers?|bacon|sausages?|meatballs|chili|sandwich|"
             r"sandwiches|breast|mince|deli)", r"ground turkey", r"wild turkey", r"(in|to|from|visit\w*|trip|travel\w*|"
             r"vacation|holiday) turkey", r"istanbul", r"ankara", r"turkish"],
     "time": "Roast a whole turkey at 325 F (165 C) for about 13 to 15 minutes per pound (30 minutes per kg) if it's "
             "unstuffed, so a 12 to 14 lb (5.5 to 6.5 kg) bird takes 3 to 3 3/4 hours; add about 30 minutes if it's "
             "stuffed. It's done at 165 F (74 C) in the thickest part of the thigh and breast.",
     "done": "A turkey is done when the thickest part of the breast and the innermost part of the thigh, not touching "
             "bone, both read 165 F (74 C) on an instant-read thermometer. Pop-up timers often trigger late, so "
             "check it yourself, and let it rest 20 to 30 minutes before carving.",
     "keeps": "Leftover turkey keeps 3 to 4 days in the fridge; refrigerate it within 2 hours of cooking, carved off the "
              "bone in shallow containers. Frozen, cooked turkey keeps 2 to 6 months.",
     "season": "Rub soft butter mixed with salt, pepper, garlic, sage, thyme and rosemary under and over the skin, and "
               "stuff the cavity with onion, lemon and herbs. A dry brine of salt, about 1 tablespoon per 5 lb (2.3 "
               "kg), 1 to 3 days ahead makes it juicier and better seasoned.",
     "texture": [(r"juic\w*|moist|dry|tender|crisp\w*",
                  "For a juicy turkey, salt it 1 to 3 days ahead, roast it at 325 F (165 C), take it out as soon as "
                  "the breast reaches 165 F (74 C), and rest it 30 minutes before carving. Spatchcocking it cooks it "
                  "faster and more evenly.")]},

    {"id": "sausages", "keys": "sausage sausages bratwurst bratwursts brats hot dog dogs", "dish": True,
     "names": [r"sausages?", r"bratwursts?", r"brats", r"hot dogs?"],
     "not": [r"sausage (dog|dogs)", r"(my|our|the) dogs? (is|are|gets?|feels?) hot"],
     "time": [(GRILL, "Grill sausages over medium heat for 15 to 20 minutes, turning often, until they reach 160 F (71 "
                      "C), or 165 F (74 C) for chicken or turkey sausages. Too high a heat splits the casings before "
                      "the middle is cooked."),
              (AIR, "Air-fry sausages at 370 to 380 F (190 C) for 10 to 14 minutes, turning halfway, until they reach "
                    "160 F (71 C) inside."),
              (OVEN, "Bake sausages at 400 F (200 C) for 20 to 25 minutes, turning halfway, until browned and 160 F (71 "
                     "C) inside."),
              (PAN, "Pan-fry sausages over medium heat in a little oil for 12 to 15 minutes, turning often, until "
                    "browned all over and 160 F (71 C) inside. A splash of water and a lid for the first 5 minutes "
                    "cooks them through without burning the outside."),
              ("", "Pan-fry or grill sausages over medium heat for 12 to 20 minutes, turning often, or bake them at "
                   "400 F (200 C) for 20 to 25 minutes, until they reach 160 F (71 C) inside, or 165 F (74 C) for "
                   "chicken or turkey sausages.")],
     "done": "Pork and beef sausages are done at 160 F (71 C) inside, and chicken or turkey ones at 165 F (74 C). "
             "Without a thermometer, cut one open: the inside should be firm with no pink, and the juices should run "
             "clear."},

    {"id": "eggs", "keys": "egg eggs", "dish": True,
     "names": [r"eggs?"],
     "not": [r"easter eggs?", r"egg hunts?", r"nest egg", r"eggplants?", r"egg (whites?|yolks?|wash|donors?|"
             r"donation|freezing|retrieval|rolls?|noodles?|nog|salad|shells?|cartons?)", r"(freez\w*|retriev\w*|"
             r"donat\w*) (my |her )?eggs", r"fertility", r"ivf", r"ovulat\w*", r"(lay|laying|laid) eggs", r"hens?",
             r"(bird|birds|turtle|frog|fish|insect|bug|snail) eggs?", r"scotch eggs?", r"deviled eggs?"],
     "words": "hard soft boiled runny jammy yolk yolks poached scrambled fried sunny side over easy",
     "time": [(r"hard ?boil\w*|hard cook\w*|hard boiled|hard",
               "For hard-boiled eggs, lower the eggs into boiling water, simmer them 10 to 12 minutes, then move them "
               "straight into ice water for 5 minutes; that stops the cooking and makes them easier to peel."),
              (r"soft ?boil\w*|soft|runny|jammy|dippy",
               "For soft-boiled eggs, lower cold eggs into boiling water and cook them 6 minutes for a runny yolk or 7 "
               "for jammy, then cool them in ice water for a minute before peeling."),
              (PRESSURE, "Use the 5-5-5 method: pressure cook eggs on a rack with 1 cup (240 ml) of water on high for "
                         "5 minutes, let the pressure release naturally for 5, then cool them in ice water for 5."),
              (AIR, "Air-fry whole eggs at 270 F (130 C) for 15 to 17 minutes for hard-cooked or 11 to 12 for soft, "
                    "then cool them in ice water."),
              (r"boil\w*", "Lower the eggs into boiling water and simmer them 6 minutes for a runny yolk, 7 to 8 for "
                           "jammy and 10 to 12 for fully hard-boiled. Move them to ice water right away to stop the "
                           "cooking and make them easier to peel."),
              (r"poach\w*", "Poach eggs in barely simmering water with a splash of vinegar for 3 to 4 minutes, until "
                            "the whites are set and the yolk is still runny. Crack each egg into a small cup first and "
                            "slide it in gently."),
              (r"scrambl\w*", "Scrambled eggs take 2 to 4 minutes: whisk them with a pinch of salt, cook them in "
                              "butter over low to medium-low heat, stirring gently, and take them off the heat while "
                              "they still look slightly wet, since they keep cooking."),
              (r"fry|fried|frying|sunny|over easy|over medium", "Fry an egg in a little butter or oil over medium heat "
                                                              "for 2 to 3 minutes for sunny side up with a runny "
                                                              "yolk, or flip it and cook it 30 seconds more for over "
                                                              "easy, a minute for over medium or 2 for over hard."),
              (r"bak(e|ed|ing)|oven", "Bake eggs at 350 F (175 C): in a muffin tin, 12 to 15 minutes for set yolks, "
                                      "or cracked into a dish with a little cream, 10 to 12 minutes for runny ones.")],
     "keeps": [(r"hard ?boiled|hard cooked|boiled|deviled",
                "Hard-boiled eggs keep up to a week in the fridge, best unpeeled in a covered container; peeled ones "
                "are best eaten within a few days. Refrigerate them within 2 hours of cooking."),
               ("", "Fresh eggs keep 3 to 5 weeks in the fridge from the day you buy them, often well past the date on "
                    "the carton. Keep them in their carton on a shelf rather than in the door, where the temperature "
                    "swings.")],
     "bad": "Do the float test: put the egg in a bowl of water. A fresh egg sinks and lies flat, an older one stands on "
            "end but is still fine to eat, and one that floats has gone bad. When you crack it, a sulfur smell is the "
            "sure sign.",
     "store": "Store eggs in their carton on a fridge shelf, not in the door, where the temperature swings. In the US "
              "they must be refrigerated because they're washed; unwashed farm eggs can sit on the counter for a "
              "couple of weeks.",
     "freeze": "You can freeze eggs, but not in the shell: crack them, whisk them gently with a pinch of salt or sugar, "
               "and freeze them in a muffin tin or ice cube tray, then move them to a freezer bag for up to a year. "
               "Hard-boiled whites turn rubbery, so freeze only the yolks.",
     "peel": "Eggs a week or two old peel more easily than very fresh ones. Lower them into already boiling water "
             "rather than starting them cold, cool them in ice water for at least 5 minutes, then crack them all "
             "over and peel them under running water, starting at the wide end where the air pocket is.",
     "texture": [(r"fluff\w*|creamy|rubbery|dry|scrambl\w*",
                  "For fluffy scrambled eggs, whisk them well, cook them in butter over medium-low heat and stir "
                  "slowly, pushing the curds in from the edges, then take them off the heat while they're still "
                  "slightly wet. Salt them just before cooking; a splash of milk is optional."),
                 (r"stick\w*|stuck", "To keep eggs from sticking, use a non-stick or well-seasoned pan, heat it over "
                                     "medium before adding the butter or oil, and let the fat shimmer before the eggs "
                                     "go in.")]},

    {"id": "tofu", "keys": "tofu", "dish": True,
     "names": [r"tofu"],
     "texture": "For crispy tofu, use extra-firm tofu, press it for 15 to 30 minutes, cut it into cubes and toss it "
                "with a little oil, soy sauce and a tablespoon of cornstarch. Bake it at 400 F (200 C) for 25 to 30 "
                "minutes, air-fry it at 400 F for 12 to 15, or pan-fry it, turning until golden on all sides.",
     "use": "Use extra-firm or firm tofu for stir-fries, baking, grilling and frying, since it holds its shape; medium "
            "for scrambles; and silken tofu for smoothies, sauces, desserts and miso soup.",
     "season": "Tofu is bland on its own, so it soaks up whatever you give it: marinate pressed tofu in soy sauce, "
               "garlic, ginger and a little sesame oil or maple syrup for 30 minutes, or toss it in a rub of paprika, "
               "garlic powder and cumin. Press it first so it absorbs more flavor.",
     "keeps": "Unopened tofu keeps until its date in the fridge. Once opened, keep it covered in fresh water in a "
              "sealed container, change the water daily and use it within 3 to 5 days.",
     "freeze": "Yes, tofu freezes well, and freezing improves it for many dishes: it turns chewier and more porous, so "
               "it soaks up marinades. Drain it, freeze it in the package or cubed, thaw it in the fridge and squeeze "
               "out the water."},
]
