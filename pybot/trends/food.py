"""Food, drinks, coffee, cocktails, desserts, diets and restaurants: what is popular lately. Seasonal
produce ("what's in season?") is not a trend ask, so the rows stay off it."""

_NOT_PRODUCE = ["in season", "seasonal produce", "fruits and vegetables", "produce", "harvest*",
                "farmers market*", "dog food", "cat food", "pet food", "fish food", "bird food", "food bank*",
                "food poisoning", "food allerg*", "food stamps"]

TRENDS = [
    {"id": "food.overall", "rank": 1,
     "any": ["food", "foods", "dish", "dishes", "recipe*", "cuisine", "meal*", "snack*", "eat", "eating",
             "dinner*", "lunch*", "cooking", "flavor*", "flavour*", "ingredient*", "foodie*", "tiktok recipe*"],
     "not": _NOT_PRODUCE,
     "answer": "Lately the big food trends are Korean flavors like gochujang and kimchi, 'swicy' sweet-and-"
               "spicy combos such as hot honey, high-protein everything from cottage cheese to protein "
               "snacks, smash burgers and birria tacos, and air fryer recipes at home. Hot honey on pizza "
               "or fried chicken is an easy one to try."},
    {"id": "food.drinks", "rank": 2,
     "any": ["drink*", "beverage*", "soda*", "tea", "teas", "matcha", "boba", "bubble tea", "smoothie*",
             "juice*", "energy drink*", "mocktail*", "non alcoholic", "alcohol free", "zero proof"],
     "not": _NOT_PRODUCE + ["drinking water", "drink water", "drink more", "drinking problem"],
     "answer": "Lately the big drinks are iced coffee and cold brew, matcha lattes, bubble tea, prebiotic "
               "sodas like Olipop and Poppi, and electrolyte drinks, while bars serve lots of espresso "
               "martinis, spritzes and alcohol-free mocktails. Matcha is the easiest trendy drink to find "
               "almost anywhere."},
    {"id": "food.coffee", "rank": 2,
     "any": ["coffee*", "coffee drink*", "latte*", "espresso*", "cappuccino*", "cold brew", "iced coffee", "starbucks",
             "coffee shop*", "cafe drink*", "barista*"],
     "not": ["espresso martini*", "coffee table*", "coffee maker*", "coffee machine*"],
     "answer": "Lately the big coffee drinks are iced shaken espressos, cold brew with sweet cream cold foam, "
               "oat milk lattes, brown sugar and pistachio flavors, and Spanish lattes with condensed "
               "milk, with matcha lattes as the go-to alternative. An iced brown sugar oat milk shaken "
               "espresso is a crowd favorite."},
    {"id": "food.cocktails", "rank": 2,
     "any": ["cocktail*", "mixed drink*", "espresso martini*", "spritz*", "aperol", "margarita*", "martini*",
             "bar drink*", "drinks at the bar", "drinks to order", "liquor", "spirits"],
     # "a new cocktail dress / cocktail attire" is clothes (trends/fashion_occasions.py)
     "not": ["dress", "dresses", "attire", "outfit*", "wear", "wearing", "gown*", "cocktail ring*", "jumpsuit*",
             "heels", "shoes", "clothes", "clothing"],
     "answer": "Lately the big cocktails are espresso martinis, Aperol and Hugo spritzes, spicy margaritas, "
               "the Negroni Sbagliato and dirty martinis, with low-alcohol and zero-proof mocktails on "
               "almost every menu. A spritz is the easiest to make at home: prosecco, Aperol and a splash "
               "of soda.",
     "still": [
         {"any": ["espresso martini*"],
          "answer": "Yes, the espresso martini is still one of the most ordered cocktails lately, and "
                    "bars keep putting new twists on it with flavors like salted caramel or tequila "
                    "instead of vodka."},
     ]},
    {"id": "food.wine_beer", "rank": 2,
     "any": ["wine*", "beer*", "brew*", "ipa", "ipas", "seltzer*", "hard seltzer*", "craft beer"],
     "not": ["cold brew", "kombucha", "wine glass*", "brewing coffee"],
     "answer": "Lately wine drinkers are reaching for chilled light reds, orange wine, natural and organic "
               "wines, and crisp whites like Albarino and Vinho Verde, while beer fans favor hazy IPAs, "
               "crisp lagers and non-alcoholic craft beers. A chilled light red like Gamay is a fun one to "
               "try."},
    {"id": "food.desserts", "rank": 2,
     "any": ["dessert*", "sweets", "sweet treat*", "baking", "bake*", "cake*", "pastr*", "cookie*",
             "chocolate*", "ice cream*", "pistachio"],
     "not": ["dog*", "cat", "cats", "pet", "pets", "christmas cookie*"],
     "answer": "Lately the big desserts are Basque cheesecake, tiramisu in every flavor, pistachio everything "
               "including the viral Dubai chocolate bar, mochi and mochi doughnuts, and croissant mash-ups "
               "like the crookie. Pistachio is the flavor to try if you want something on trend."},
    {"id": "food.diets", "rank": 2,
     "any": ["diet*", "nutrition*", "way of eating", "eating plan*", "healthy eating", "superfood*",
             "eat healthy", "healthy food*", "health food*", "wellness"],
     "not": ["diet coke", "diet soda", "dog*", "cat", "cats"],
     "answer": "Lately the most popular ways of eating are high-protein diets, the Mediterranean diet, "
               "intermittent fasting, gut-health foods like kefir, kimchi and fiber-rich beans, and "
               "plant-forward eating. The Mediterranean diet has the strongest research behind it if you "
               "want one to follow."},
    {"id": "food.restaurants", "rank": 2,
     "any": ["restaurant*", "cuisine*", "takeout", "take out", "eating out", "dining", "places to eat",
             "food truck*", "street food"],
     "answer": "Lately the cuisines people are most excited about are Korean (fried chicken, bibimbap and "
               "barbecue), Thai, Vietnamese, regional Mexican like birria, Japanese hand rolls and ramen, "
               "and Middle Eastern dishes like shawarma and mezze. Korean barbecue is a fun pick for a "
               "group."},
]
