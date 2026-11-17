"""Cuisine pairs people ask to contrast (Chinese and Japanese food, Thai and Vietnamese...) and
small kitchen measures (a pinch and a dash). Nationality words have many senses, so every cuisine
pair needs a food word in the message; the language pairs in languages.py skip those messages."""

_FOOD = [["food", "foods", "cuisine", "cuisines", "cooking", "dish", "dishes", "meal", "meals", "restaurant",
          "restaurants", "flavor", "flavors", "flavour", "flavours", "curry", "curries", "eat", "eating", "menu"]]

PAIRS = [
    {"id": "cuisine.chinese_japanese",
     "sides": [["chinese"], ["japanese"]],
     "also": _FOOD,
     "answer": "Chinese food is bold and saucy: stir-fries, braises, noodles and dumplings built on garlic, ginger, "
               "soy, chili and oil, with big regional styles like spicy Sichuan and Cantonese dim sum. Japanese food "
               "is lighter and more delicate, centered on rice, seafood, dashi broth and gentle seasoning, as in "
               "sushi, sashimi, tempura and ramen, with great care for fresh, seasonal ingredients and presentation."},
    {"id": "cuisine.japanese_korean",
     "sides": [["japanese"], ["korean"]],
     "also": _FOOD,
     "answer": "Korean food is bolder and spicier, built on fermented flavors like kimchi, gochujang chili paste and "
               "doenjang soybean paste, with grilled meats like bulgogi and lots of small shared side dishes "
               "(banchan). Japanese food is milder and more delicate, relying on dashi, soy, miso and very fresh "
               "seafood, as in sushi, tempura and ramen, served in neat individual portions."},
    {"id": "cuisine.thai_vietnamese",
     "sides": [["thai"], ["vietnamese"]],
     "also": _FOOD,
     "answer": "Thai food is rich and intense, balancing sweet, sour, salty and spicy, often with coconut milk, as in "
               "green curry, pad thai and tom yum. Vietnamese food is lighter and fresher, with clear broths, rice "
               "noodles and heaps of raw herbs, lime and fish sauce, as in pho, banh mi and fresh spring rolls, and "
               "you add chili at the table to taste."},
    {"id": "cuisine.chinese_thai",
     "sides": [["chinese"], ["thai"]],
     "also": _FOOD,
     "answer": "Thai food leans on fresh herbs and a sweet, sour, salty and spicy balance from lime, fish sauce, palm "
               "sugar, chilies, lemongrass and coconut milk, as in green curry and pad thai. Chinese food relies more "
               "on soy sauce, ginger, garlic and rice wine with stir-frying and braising, from mild Cantonese to fiery "
               "Sichuan, and uses coconut and fresh herbs far less."},
    {"id": "cuisine.indian_thai",
     "sides": [["indian"], ["thai"]],
     "also": _FOOD,
     "answer": "Indian curries are built on dried spices like cumin, coriander, turmeric and garam masala, cooked with "
               "onion, garlic and ginger into thick sauces with yogurt, cream or tomato, and eaten with rice or naan. "
               "Thai curries start from a paste of fresh chilies, lemongrass, galangal and shrimp paste simmered in "
               "coconut milk, so they're lighter, more herbal and often sweeter and hotter."},
    {"id": "cuisine.italian_french",
     "sides": [["italian"], ["french"]],
     "also": _FOOD,
     "answer": "Italian cooking is simple and ingredient-led: a few great things like tomatoes, olive oil, garlic, basil "
               "and Parmesan, in pasta, pizza and risotto, rooted in regional home cooking. French cooking is more "
               "technique-driven, with butter, cream, wine and classic sauces, slow braises like coq au vin and "
               "refined pastry, and it shaped how restaurant kitchens work around the world."},
    {"id": "cuisine.mexican_spanish",
     "sides": [["mexican"], ["spanish"]],
     "also": _FOOD,
     "answer": "They share a language but not much else at the table. Mexican food is built on corn, beans and chilies, "
               "with tortillas, tacos, mole, salsas, lime and real heat. Spanish food is Mediterranean: olive oil, "
               "garlic, saffron, paprika, seafood and cured ham, in paella, tortilla espanola and tapas, and it's "
               "rarely spicy."},
    {"id": "measure.pinch_dash",
     "sides": [["pinch"], ["dash"]],
     "answer": "Both are tiny, unmeasured amounts, and a dash is a little more than a pinch. A pinch is what you can "
               "hold between your thumb and forefinger, about 1/16 teaspoon, used for dry ingredients like salt or "
               "spices. A dash is about 1/8 teaspoon, often a quick shake of a liquid like hot sauce, vanilla or "
               "bitters. In most recipes, just add a little, taste and adjust."},
]
