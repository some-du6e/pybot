"""What each nutrient does in the body, for the school-lesson asks "what does X do for your body?",
"what is X used for in the body?", "why do we need X?" and "what is the role of X?". Protein is
school.health.why_protein in health_basics.py, and definitions ("what is vitamin D?") are glossary
terms. Asks about food sources, amounts, deficiency, supplements or treating an illness are other
asks, so those words are excluded. Minerals whose names have other senses (an iron, calcium in
rocks) also need a word about the body or diet.
"""

_ROLE = ["why", "important", "importance", "what does", "what do", "need", "needs", "needed", "good for", "purpose",
         "role", "used for", "use", "function", "functions", "job", "benefit", "benefits", "help", "helps",
         "do for", "do in"]
_BODY = ["body", "bodies", "blood", "bones", "health", "healthy", "diet", "diets", "nutrient", "nutrients", "mineral",
         "minerals", "eat", "eating", "we", "us", "you", "your", "humans", "human", "people", "kids", "children"]
_NOT = ["foods", "sources", "source", "rich in", "high in", "contain", "contains", "how much", "how many",
        "too much", "daily", "per day", "a day", "deficient", "deficiency", "low", "supplement", "supplements",
        "pill", "pills", "tablet", "tablets", "gummies", "test", "levels", "dog", "dogs", "cat", "cats", "pet",
        "pets", "plant", "plants", "soil", "garden", "lawn", "fertilizer", "cold", "colds", "flu", "cure", "cures",
        "treat", "treatment", "covid", "cancer", "acne", "serum", "hair loss", "hair growth"]


def _role(key, names, answer, body=False, extra_not=()):
    also = [_ROLE, _BODY] if body else [_ROLE]
    return {"id": "school.nutrients." + key, "any": names, "also": also, "not": _NOT + list(extra_not),
            "answers": [answer]}


ENTRIES = [
    _role("carbohydrates", ["carbohydrate", "carbohydrates", "carbs", "carb"],
          "Carbohydrates are your body's main source of energy: they're broken down into glucose, which fuels your "
          "muscles and is your brain's favorite fuel. Whole grains, fruit, vegetables and beans also bring fiber for "
          "good digestion, while sugary foods give quick energy that doesn't last.",
          extra_not=["low carb", "keto", "cut carbs", "cutting carbs", "lose weight", "weight loss", "carb load",
                     "carb loading", "carburetor", "carb cleaner"]),
    _role("fat", ["fat", "fats", "dietary fat", "healthy fats"],
          "Fat is a concentrated energy store, with 9 calories per gram, more than twice what protein or carbs give. "
          "It helps your body absorb vitamins A, D, E and K, builds the membrane around every cell, makes some "
          "hormones, and cushions and insulates your organs. Olive oil, nuts, avocados and fish supply healthy fats.",
          body=True, extra_not=["burn", "burning", "lose", "losing", "belly", "fat loss", "body fat percentage",
                                "fat burner", "bacon fat", "cooking", "fry", "frying", "trans", "saturated",
                                "unsaturated", "fat cat", "fat cats"]),
    _role("vitamin_a", ["vitamin a"],
          "Vitamin A keeps your eyes healthy, especially for seeing in dim light, and it supports your immune system "
          "and skin and helps cells grow. Carrots, sweet potatoes, spinach and other orange and dark green "
          "vegetables, plus eggs and milk, are good sources."),
    _role("b_vitamins", ["b vitamins", "vitamin b", "b vitamin"],
          "B vitamins help your body turn food into energy and keep your nerves, brain, skin and blood cells "
          "healthy; B12 and folate also help make red blood cells. Whole grains, meat, eggs, dairy, beans and leafy "
          "greens supply them."),
    _role("vitamin_b12", ["vitamin b12", "b12"],
          "Vitamin B12 helps make red blood cells, keeps your nerves and brain working, and helps turn food into "
          "energy; too little causes tiredness and a kind of anemia. It's found almost only in animal foods like "
          "meat, fish, eggs and dairy, so vegans need fortified foods or a supplement."),
    _role("vitamin_c", ["vitamin c"],
          "Vitamin C helps your body make collagen, which keeps skin, blood vessels, gums and bones strong and helps "
          "wounds heal. It also supports your immune system, works as an antioxidant and helps you absorb iron from "
          "plant foods. Citrus fruits, strawberries, kiwi, bell peppers and broccoli are great sources."),
    _role("vitamin_d", ["vitamin d"],
          "Vitamin D helps your body absorb calcium, so it's key for strong bones and teeth, and it supports your "
          "muscles and immune system. Your skin makes it in sunlight, and fatty fish, egg yolks and fortified milk "
          "provide some too."),
    _role("vitamin_e", ["vitamin e"],
          "Vitamin E is an antioxidant that protects your cells from damage, and it supports your immune system, "
          "skin and eyes. Nuts, seeds, sunflower and olive oil, spinach and avocados are good sources."),
    _role("vitamin_k", ["vitamin k"],
          "Vitamin K helps your blood clot, so cuts stop bleeding, and it helps build strong bones. Leafy greens like "
          "kale, spinach and broccoli are the best sources, and bacteria in your gut make some too."),
    _role("folate", ["folate", "folic acid"],
          "Folate, a B vitamin, helps your body make DNA and new cells, including red blood cells, which is why it "
          "matters so much before and during pregnancy to prevent birth defects. Leafy greens, beans, lentils, "
          "citrus and fortified bread and cereals are good sources."),
    _role("calcium", ["calcium"],
          "Calcium builds and keeps your bones and teeth strong, where 99% of it is stored. It also helps your "
          "muscles contract, your heart beat, your nerves send signals and your blood clot. Milk, yogurt, cheese, "
          "leafy greens, almonds and fortified plant milks are good sources.",
          body=True, extra_not=["calcium carbonate", "limestone", "shell", "shells", "chalk", "kettle", "deposit",
                                "deposits", "buildup"]),
    _role("iron", ["iron"],
          "Iron helps your red blood cells carry oxygen from your lungs to the rest of your body, as part of a "
          "protein called hemoglobin. Without enough you feel tired and weak, a condition called anemia. Red meat, "
          "beans, lentils, spinach and fortified cereals are good sources, and vitamin C helps you absorb it.",
          body=True, extra_not=["an iron", "the iron", "clothes", "shirt", "shirts", "ironing", "steam", "cast iron",
                                "iron man", "golf", "irons", "rust", "magnet", "magnets", "metal", "ore", "age"]),
    _role("potassium", ["potassium"],
          "Potassium helps your nerves send signals and your muscles, including your heart, contract properly, and "
          "it balances fluids and helps keep blood pressure in check by offsetting sodium. Bananas, potatoes, beans, "
          "spinach, avocados and oranges are good sources.", body=True),
    _role("magnesium", ["magnesium"],
          "Magnesium helps more than 300 enzymes do their jobs, from turning food into energy to making protein and "
          "DNA. It also keeps muscles and nerves working, supports a steady heartbeat and builds strong bones. Nuts, "
          "seeds, whole grains, beans and leafy greens are good sources.", body=True),
    _role("zinc", ["zinc"],
          "Zinc helps your immune system fight infections, helps wounds heal, and is needed for growth, for making "
          "protein and DNA, and for your senses of taste and smell. Meat, shellfish (especially oysters), beans, "
          "nuts, seeds and whole grains are good sources.", body=True, extra_not=["sunscreen", "zinc oxide", "galvaniz*"]),
    _role("sodium", ["sodium"],
          "Sodium keeps the right balance of fluids in your body and helps your nerves send signals and your muscles "
          "contract. Most people get far more than they need from salt in processed food, and too much raises blood "
          "pressure, so it's best kept under about 2,300 mg a day.", body=True),
    _role("iodine", ["iodine"],
          "Iodine is needed to make thyroid hormones, which control your metabolism and help the brain and body grow, "
          "especially in babies and children. Iodized salt, fish, dairy and eggs are the main sources.", body=True,
          extra_not=["wound", "cut", "antiseptic", "starch test", "experiment"]),
    _role("omega_3", ["omega 3", "omega 3s", "omega 3 fatty acids", "omega-3", "fish oil"],
          "Omega-3 fats help build the cells of your brain and eyes and support a healthy heart by lowering "
          "triglycerides and inflammation. Oily fish like salmon, sardines and mackerel are the best sources, and "
          "flaxseed, chia seeds and walnuts give a plant form."),
]
