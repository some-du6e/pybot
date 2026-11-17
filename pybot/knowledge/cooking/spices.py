"""Spices: how long they keep and how to store them, what goes into chili, and a homemade all-purpose seasoning.

Which spices go with a food is cooking.tech.spice_pairings and a starter spice rack is the fallback topic
cooking.spices; these entries answer the storage and blend asks those miss.
"""

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "parrot", "hamster",
        "rabbit"]
SPICES = ["spice", "spices", "dried herbs", "ground cumin", "paprika", "cinnamon", "chili powder", "seasonings",
          "spice rack", "spice jars"]

ENTRIES = [
    {"id": "cooking.spices.storage",
     "any": ["how long", "go bad", "goes bad", "expire", "expired", "expiration", "shelf life", "last", "store",
             "storing", "keep fresh", "stay fresh", "lose flavor", "lose their flavor", "old spices", "still good"],
     "also": [SPICES],
     "not": PETS + ["spice up", "spice things up", "relationship", "marriage", "life", "spice girls",
                    "pumpkin spice latte", "spicy", "too spicy"],
     "weight": 0.1,
     "answers": ["Ground spices keep their flavor for about 6 months to a year, whole spices like peppercorns, cumin "
                 "seeds and cinnamon sticks for 2 to 3 years, and dried herbs for 1 to 2. They don't go bad, they just "
                 "fade: if a pinch rubbed between your fingers smells faint, replace it. Store them airtight, away from "
                 "the heat and light of the stove."]},
    {"id": "cooking.spices.chili",
     "any": ["spices", "spice", "seasoning", "seasonings", "season"],
     "also": [["chili", "chilli", "chili con carne"]],
     "not": PETS + ["chili powder or", "too spicy", "less spicy", "chili pepper plant", "chili peppers grow"],
     "weight": 0.1,
     "answers": ["For a pound (450 g) of meat, use 2 to 3 tablespoons of chili powder, 1 to 2 teaspoons of ground cumin, "
                 "a teaspoon each of smoked paprika and dried oregano, plus garlic, salt and a pinch of cayenne if you "
                 "like heat. A teaspoon of cocoa powder or a pinch of cinnamon adds depth, and toasting the spices in "
                 "the oil for a minute before adding the tomatoes brings out their flavor."]},
    {"id": "cooking.spices.all_purpose",
     "any": ["all purpose seasoning", "seasoning blend", "spice blend", "spice mix", "spice rub", "dry rub",
             "homemade seasoning", "make my own seasoning", "make my own spice", "season everything"],
     "also": [["make", "homemade", "recipe", "how", "good", "own", "diy", "mix"]],
     "not": PETS + ["taco", "tacos", "chili", "pumpkin spice", "garam masala", "curry powder", "buy", "brand"],
     "weight": 0.05,
     "answers": ["A good all-purpose blend: 2 tablespoons each of salt, garlic powder and smoked paprika, 1 tablespoon "
                 "each of onion powder and black pepper, and 2 teaspoons of dried oregano or thyme, plus a teaspoon of "
                 "brown sugar for a rub. Mix it in a jar, and use about a teaspoon per pound (450 g) of chicken, pork "
                 "or roasted vegetables."]},
]
