"""Grade-school nutrition asks: why we need vitamins, which foods have protein, how much water
to drink a day, and why too much sugar is bad.

The glossary defines food groups, a balanced diet, carbohydrates, fiber and calories;
health_basics.py says why we need protein and fiber and why we drink water."""

_PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "horse", "bird",
         "rabbit", "hamster", "chicken feed"]

ENTRIES = [
    {"id": "school.nutrition.why_vitamins",
     "any": ["need vitamins", "need vitamin", "vitamins important", "vitamins are important", "vitamins good for",
             "vitamins do", "vitamins help", "vitamins matter", "importance of vitamins", "why vitamins",
             "purpose of vitamins", "what are vitamins", "what do vitamins", "vitamins are good for",
             "vitamins needed", "vitamins necessary", "role of vitamins", "vitamins do we need",
             "vitamins does the body need", "vitamins does our body need"],
     "also": [["why", "what", "how", "importance", "important", "role", "purpose"]],
     "not": _PETS + ["supplement*", "pill*", "gummy", "gummies", "multivitamin*", "buy", "brand", "best vitamin*",
                     "which vitamin*", "pregnan*", "prenatal", "hair", "skin", "nails", "deficien*", "vegan",
                     "vegetarian", "should i take", "do i need to take", "take vitamin*", "taking vitamin*",
                     "energy", "baby", "toddler", "old", "elderly", "over 50", "immune"],
     "answers": ["We need vitamins because they help the body do its everyday jobs: vitamin A keeps eyes healthy, the "
                 "B vitamins help turn food into energy, vitamin C helps heal cuts and fight germs, vitamin D builds "
                 "strong bones, and vitamin K helps blood clot. The body can't make most of them, so we get them from "
                 "fruit, vegetables, whole grains, dairy and other foods."]},
    {"id": "school.nutrition.protein_foods",
     "any": ["foods have protein", "foods with protein", "foods high in protein", "foods are high in protein",
             "foods have a lot of protein", "foods rich in protein", "food has protein", "foods contain protein",
             "sources of protein", "protein sources", "source of protein", "high protein foods", "protein rich foods",
             "good protein", "get protein", "get more protein", "get enough protein", "best protein foods",
             "where does protein come from", "foods that have protein", "foods that are high in protein",
             "foods with lots of protein", "foods with the most protein", "food with protein", "foods with a lot of protein",
             "foods that contain protein", "protein foods", "has the most protein", "have the most protein",
             "lots of protein"],
     "not": _PETS + ["powder", "shake*", "bar", "bars", "supplement*", "allerg*", "kidney", "too much protein",
                     "how much protein"],
     "answers": ["Foods with a lot of protein include meat, chicken and fish, eggs, milk, Greek yogurt and cheese, and "
                 "from plants, beans, lentils, chickpeas, tofu, nuts, seeds and peanut butter. A chicken breast has "
                 "about 30 grams and an egg about 6, and mixing plant proteins, like beans with rice, gives your "
                 "body all the building blocks it needs."]},
    {"id": "school.nutrition.water_per_day",
     "any": ["how much water", "how many glasses of water", "how many cups of water", "how many liters of water",
             "how many litres of water", "how many bottles of water", "how many ounces of water", "8 glasses",
             "eight glasses", "water a day", "water per day", "water each day", "water every day", "water daily"],
     "also": [["drink", "drinking", "should i", "do i need", "should we", "should you", "do we need", "do you need",
               "should kids", "should a child", "recommended", "enough"]],
     "not": _PETS + ["plant*", "garden*", "lawn", "grass", "tree*", "succulent*", "cactus", "fish", "tank",
                     "aquarium", "boil", "cook*", "rice", "pasta", "bath", "shower", "tea", "coffee", "baby",
                     "infant", "newborn", "formula", "pregnan*", "breastfeed*", "kidney*", "heart failure",
                     "running", "marathon", "hike", "hiking", "workout", "exercise", "gym", "fasting", "lose weight",
                     "weight loss", "too much water", "flush", "toilet", "save water", "use", "uses", "bring",
                     "pack", "camping", "trip", "drinking enough water", "remember to drink"],
     "answers": ["A good rule of thumb is about 8 cups (2 liters) of fluids a day, a bit more for men and active "
                 "people, and more in hot weather or when you exercise. US health guidelines put total water, "
                 "including what's in food, at about 2.7 liters a day for women and 3.7 for men. Pale yellow urine "
                 "is a simple sign you're drinking enough."]},
    {"id": "school.nutrition.sugar",
     "any": ["sugar bad", "sugar is bad", "too much sugar", "sugar unhealthy", "sugar is unhealthy", "sugar do to",
             "sugar does to", "sugar affect", "sugar affects", "effects of sugar", "sugar harmful", "eating sugar",
             "sugary foods", "sugary drinks", "sugary snacks", "sugar is not good", "sugar not good",
             "lot of sugar", "lots of sugar", "eat sugar"],
     "also": [["why", "how", "what", "bad", "harm", "harmful", "effect", "effects", "health", "healthy",
               "unhealthy", "teeth", "body"]],
     "not": _PETS + ["diabet*", "blood sugar", "low sugar", "recipe*", "substitute*", "replace", "instead",
                     "baking", "bake", "cake", "cookies", "hummingbird", "ants", "plant*", "coffee", "tea",
                     "craving*", "crave", "quit", "cut down", "cut back", "reduce", "stop eating", "detox", "fruit",
                     "toddler", "baby", "how much sugar", "grams of sugar", "before bed", "at night", "bedtime",
                     "before sleep", "before a workout", "before exercise"],
     "answers": ["Too much sugar is bad for you because it feeds the mouth bacteria that cause tooth decay and adds "
                 "lots of calories without vitamins, minerals or fiber, which can lead to weight gain. Over time, a "
                 "high-sugar diet raises the risk of type 2 diabetes and heart disease. Health experts suggest "
                 "keeping added sugar under about 25 to 50 grams, 6 to 12 teaspoons, a day."]},
]
