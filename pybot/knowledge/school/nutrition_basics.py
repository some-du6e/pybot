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

    {"id": "school.nutrition.calcium_foods",
     "any": ["foods have a lot of calcium", "foods with calcium", "foods high in calcium", "foods rich in calcium",
             "calcium rich foods", "sources of calcium", "source of calcium", "get calcium", "get more calcium",
             "get enough calcium", "foods that have calcium", "foods contain calcium", "calcium foods",
             "foods with lots of calcium", "foods have calcium", "food has calcium", "foods are high in calcium"],
     "not": _PETS + ["supplement*", "pill*", "kidney"],
     "answers": ["Foods with a lot of calcium include milk, yogurt and cheese, canned sardines and salmon with the bones, "
                 "tofu made with calcium, fortified plant milks and orange juice, almonds, and leafy greens like kale, "
                 "bok choy and broccoli. A glass of milk has about 300 mg, nearly a third of the 1,000 mg most adults "
                 "need a day."]},
    {"id": "school.nutrition.iron_foods",
     "any": ["foods high in iron", "foods with iron", "foods rich in iron", "iron rich foods", "sources of iron",
             "source of iron", "get more iron", "get enough iron", "foods that have iron", "foods contain iron",
             "iron foods", "foods with lots of iron", "foods have iron", "foods are high in iron", "food has iron",
             "foods have a lot of iron", "foods that are high in iron"],
     "not": _PETS + ["skillet", "cast iron", "pan", "golf", "clothes", "supplement*", "pill*"],
     "answers": ["Foods high in iron include red meat, liver, chicken and fish, and from plants, beans, lentils, tofu, "
                 "spinach, pumpkin seeds and iron-fortified cereals. The body absorbs plant iron better with vitamin C, "
                 "so pair beans or spinach with tomatoes, peppers or citrus, and skip tea or coffee with iron-rich "
                 "meals."]},
    {"id": "school.nutrition.fruit_veg_why",
     "any": ["fruits and vegetables good", "fruit and vegetables good", "fruits and veggies good", "vegetables good for you",
             "fruits good for you", "fruit good for you", "eat fruits and vegetables", "eat fruit and vegetables",
             "eat more fruits and vegetables", "eat vegetables", "eat our vegetables", "eat your vegetables", "eat fruit",
             "veggies good for you", "vegetables healthy", "fruits healthy", "benefits of fruits", "benefits of vegetables",
             "importance of fruits", "importance of vegetables", "fruits and vegetables important",
             "fruit and vegetables important", "eat our veggies", "eat your veggies"],
     "also": [["why", "important", "importance", "benefit", "benefits", "good for", "healthy"]],
     "not": _PETS + ["toddler", "picky", "kid", "child", "son", "daughter", "will not", "refuses", "recipe*",
                     "smoothie*", "how to cook", "how do i cook", "roast", "store", "storing", "fresh longer",
                     "organic", "bloat*", "gas", "stomach", "upset", "allerg*", "sick", "hurt*", "pain", "frozen",
                     "canned", "juice", "before bed", "at night", "bedtime", "empty stomach", "diabet*",
                     "lose weight", "weight loss", "too much", "tired", "feel", "sugar"],
     "answers": ["Fruits and vegetables are packed with vitamins like C and A, minerals like potassium, and fiber, which "
                 "keeps digestion regular and helps you feel full. They're low in calories, and eating plenty of them, "
                 "about five portions a day, lowers the risk of heart disease, stroke and some cancers. Different "
                 "colors carry different nutrients, so mix them up."]},
    {"id": "school.nutrition.calories_per_day",
     "any": ["how many calories should i eat", "how many calories do i need", "how many calories should i have",
             "calories should i eat", "calories do i need", "calories per day", "calories a day", "calories each day",
             "daily calories", "calorie intake", "how many calories do we need", "how many calories should a person eat",
             "calories should you eat", "calories does a person need", "calories should adults eat",
             "how many calories does the body need", "calories do adults need"],
     "not": _PETS + ["burn", "burned", "burns", "lose weight", "weight loss", "to lose", "deficit", "bulk", "gain muscle",
                     "gain weight", "marathon", "pregnan*", "breastfeed*", "baby", "toddler", "cut", "cutting"],
     "answers": ["Most adults need about 2,000 to 2,500 calories a day: roughly 1,600 to 2,400 for women and 2,000 to "
                 "3,000 for men, depending on age, size and how active they are. Teens and very active people need "
                 "more. The exact count matters less than eating mostly whole foods, so let hunger and a steady weight "
                 "guide you."]},
]
