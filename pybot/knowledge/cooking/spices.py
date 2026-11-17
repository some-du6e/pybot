"""Spices: how long they keep and how to store them, what goes into chili, and a homemade all-purpose seasoning.

Which spices go with a food is cooking.tech.spice_pairings and a starter spice rack is the fallback topic
cooking.spices; these entries answer the storage and blend asks those miss.
"""

from ._shared import has, is_yesno


def _storage(turn, ctx):
    if is_yesno(turn) or has(turn, ("old", "years", "toss", "throw", "expired", "stale", "okay", "ok", "safe")):
        return ("It's safe to use: dried spices don't spoil, they just lose flavor. Ground spices fade after about "
                "a year, whole ones like cumin seeds and peppercorns last 2 to 3 years, and dried herbs 1 to 2. Rub "
                "a pinch between your fingers: if the smell is faint, use a bit extra or replace it, and toss any "
                "jar that smells musty or shows mold or bugs.")
    return ("Ground spices keep their flavor for about 6 months to a year, whole spices like peppercorns, cumin "
            "seeds and cinnamon sticks for 2 to 3 years, and dried herbs for 1 to 2. They don't go bad, they just "
            "fade: if a pinch rubbed between your fingers smells faint, replace it. Store them airtight, away from "
            "the heat and light of the stove.")


PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "parrot", "hamster",
        "rabbit"]
SPICES = ["spice", "spices", "dried herbs", "ground cumin", "paprika", "cinnamon", "chili powder", "seasonings",
          "spice rack", "spice jars", "spice jar", "cumin", "turmeric", "nutmeg", "ground cloves", "ground ginger",
          "garlic powder", "onion powder", "cayenne", "curry powder", "garam masala", "red pepper flakes",
          "chili flakes", "bay leaves", "dried oregano", "dried basil", "dried thyme", "dried rosemary",
          "dried parsley", "peppercorns", "allspice", "cardamom", "ground coriander", "smoked paprika",
          "italian seasoning"]
# A spice word in a dish name or a cooking-time ask is not about the jar.
NOT_JAR = ["cinnamon roll", "cinnamon rolls", "cinnamon buns", "cinnamon bun", "rolls", "how long to cook",
           "how long should i cook", "how long do i cook", "how long to bake", "how long to roast", "chicken",
           "beef", "pork", "fish", "lamb", "steak"]

ENTRIES = [
    {"id": "cooking.spices.storage",
     "any": ["how long", "go bad", "goes bad", "expire", "expired", "expiration", "shelf life", "last", "store",
             "storing", "keep fresh", "stay fresh", "lose flavor", "lose their flavor", "old spices", "still good",
             "still okay", "still ok", "still fine", "still safe", "safe to use", "okay to use", "ok to use",
             "still use", "toss", "throw out", "throw it out", "throw away", "years old", "year old", "for years",
             "a few years", "two years", "three years", "too old", "old", "best by", "best before", "use by",
             "past the date", "stale", "lost its flavor", "lost their flavor", "how often"],
     "also": [SPICES],
     "not": PETS + NOT_JAR + ["spice up", "spice things up", "relationship", "marriage", "life", "spice girls",
                              "pumpkin spice latte", "spicy", "too spicy", "old fashioned", "trade", "history",
                              "route", "routes", "cast iron", "skillet", "instead of", "substitute"],
     "weight": 0.1,
     "answers": [_storage]},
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
