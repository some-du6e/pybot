"""Why-questions about cooking: why recipes use unsalted butter, why bread needs yeast, why you salt pasta water,
why chill cookie dough, why sift flour, what marinating actually does, and why a cake cracks or domes on top.

These answer the reason first, then the practical tip. Why preheat, why rest meat and why bring ingredients to
room temperature are already in oven.py, techniques.py and baking.py.
"""

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "parrot", "hamster",
        "rabbit"]
WHY = ["why", "reason", "point of", "purpose", "do i need", "do you need", "should i", "is it necessary",
       "does it matter", "what does", "what is the point", "really", "need to", "have to", "what happens"]

ENTRIES = [
    {"id": "cooking.why.unsalted_butter",
     "any": ["unsalted butter", "salted butter", "salted or unsalted", "unsalted or salted"],
     "also": [WHY + ["difference", "instead", "use", "recipe", "recipes", "baking", "which", "better"]],
     "not": PETS + ["calories", "healthier", "healthy", "brand", "spread"],
     "weight": 0.1,
     "answers": ["Unsalted butter lets you control the salt: the amount in salted butter varies a lot between brands, "
                 "and salt also changes how doughs and batters behave. If you only have salted butter, it's fine in "
                 "most recipes; just cut the added salt by about 1/4 teaspoon for each 1/2 cup (113 g) of butter."]},
    {"id": "cooking.why.yeast",
     "any": ["yeast"],
     "also": [WHY + ["how does", "what does yeast do", "role", "work", "works", "make bread rise", "rise"],
              ["bread", "dough", "rise", "rising", "baking", "pizza", "rolls"]],
     "not": PETS + ["infection", "infections", "skin", "nutritional yeast", "which yeast", "what kind of yeast",
                    "type of yeast", "types of yeast", "instant or", "active dry or", "substitute", "instead",
                    "without yeast", "expired", "dead", "proof", "proofing", "not rising", "did not rise",
                    "won't rise", "will not rise", "didn't rise"],
     "weight": 0.1,
     "answers": ["Yeast feeds on the sugars in flour and gives off carbon dioxide and a little alcohol. The gas gets "
                 "trapped in the stretchy gluten network, which makes the dough rise and gives bread its airy crumb, "
                 "and the slow fermentation creates much of its flavor; the alcohol bakes off in the oven."]},
    {"id": "cooking.why.yeast_type",
     "any": ["yeast"],
     "also": [["which yeast", "what yeast", "kind of yeast", "kinds of yeast", "type of yeast", "types of yeast",
               "instant or active", "active dry or instant", "instant yeast", "active dry", "fresh yeast",
               "rapid rise", "quick rise", "bread machine yeast", "difference"]],
     "not": PETS + ["infection", "infections", "skin", "nutritional yeast", "dead", "expired", "not rising",
                    "did not rise", "didn't rise"],
     "weight": 0.15,
     "answers": ["Instant yeast, also sold as rapid-rise or bread machine yeast, is the easiest: mix it straight into "
                 "the flour. Active dry yeast works the same way but is best dissolved in warm water, about 105 to "
                 "110 F (40 to 43 C), for 5 to 10 minutes first. Either works for bread and pizza, and you can swap "
                 "them one for one; a standard packet is 7 g (2 1/4 teaspoons)."]},
    {"id": "cooking.why.salt_pasta_water",
     "any": ["salt the pasta water", "salt to pasta water", "salt to the pasta water", "salt in pasta water",
             "salt in the pasta water", "salt the water", "salt to the water", "salting pasta water",
             "salting the water", "salting the pasta water", "salty as the sea", "salt when boiling pasta",
             "salt when cooking pasta"],
     "also": [WHY + ["how much", "when"]],
     "not": PETS + ["too salty", "potatoes", "eggs", "drinking water", "pool", "aquarium", "fish tank", "plants",
                    "softener"],
     "weight": 0.1,
     "answers": ["Salting the water seasons the pasta itself as it absorbs water, so it tastes good before the sauce "
                 "goes on: about 1 tablespoon of salt per 4 quarts (4 liters). It doesn't meaningfully raise the "
                 "boiling point; add it once the water boils, when it dissolves fastest."]},
    {"id": "cooking.why.chill_cookie_dough",
     "any": ["chill cookie dough", "chill the cookie dough", "chilling cookie dough", "chill the dough",
             "chilling the dough", "refrigerate cookie dough", "refrigerate the dough", "refrigerating cookie dough",
             "chilled cookie dough", "cookie dough in the fridge"],
     "also": [WHY + ["how long", "long should"]],
     "not": PETS + ["pie", "pie crust", "pastry", "pizza", "bread", "freeze", "freezing", "safe", "raw"],
     "weight": 0.1,
     "answers": ["Chilling cookie dough for at least 30 minutes, or up to 2 or 3 days, firms the butter so the cookies "
                 "spread less and stay thick, and gives the flour time to hydrate, which deepens the flavor and makes "
                 "them chewier and more evenly golden. Longer chilling means more toffee-like flavor."]},
    {"id": "cooking.why.sift_flour",
     "any": ["sift", "sifting", "sifted", "sifter"],
     "also": [WHY + ["flour", "cocoa", "powdered sugar", "icing sugar", "dry ingredients"]],
     "not": PETS + ["sand", "soil", "through papers", "through emails", "through my", "through the"],
     "weight": 0.1,
     "answers": ["Sifting breaks up lumps and aerates flour, cocoa and powdered sugar so they blend evenly and give a "
                 "lighter texture, which matters most for delicate sponges, angel food cake and smooth frostings. Most "
                 "modern flour doesn't need it for everyday baking: whisking the dry ingredients together does nearly "
                 "the same job."]},
    {"id": "cooking.why.marinate",
     "any": ["marinating do", "marinade do", "does marinating", "does a marinade", "why marinate", "why do you marinate",
             "point of marinating", "purpose of marinating", "purpose of a marinade", "marinating work",
             "marinade work", "marinating tenderize", "marinade tenderize", "marinating really", "does marinade",
             "marinades work"],
     "not": PETS,
     "weight": 0.15,
     "answers": ["A marinade mostly flavors the surface, since it only soaks in a few millimeters. Its salt, from salt "
                 "or soy sauce, seasons deeper and helps the meat hold moisture, while acids like lemon or vinegar "
                 "and enzymes in pineapple or ginger soften the outside, but too long turns it mushy: 30 minutes to a "
                 "few hours suits chicken and pork, and 15 to 30 minutes is plenty for fish."]},
    {"id": "cooking.why.cake_crack",
     "any": ["crack on top", "cracks on top", "cracked on top", "crack in the middle", "cracked in the middle",
             "domed", "dome", "doming", "top cracked", "top cracks", "cracking on top", "crack down the middle",
             "split on top", "peak in the middle", "rose in the middle"],
     "also": [["cake", "cakes", "loaf", "pound cake", "banana bread", "sponge", "muffins", "cupcakes", "bread"]],
     "not": PETS + ["cheesecake", "phone", "screen", "ceiling", "wall", "eggs"],
     "weight": 0.1,
     "answers": ["A cracked or domed top usually means the outside set before the middle finished rising: the oven is "
                 "too hot, the pan is on too high a rack, or there's too much leavening or the batter was overmixed. "
                 "Check your oven with a thermometer, bake on the middle rack, and try 25 F (15 C) lower; on pound "
                 "cakes and loaves, a crack down the middle is normal."]},
]
