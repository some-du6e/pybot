"""Whether store-brand or generic medicine is as good as the name brand.

Store-brand groceries are food.grocery.store_brands.
"""

ENTRIES = [
    {"id": "shopping.generic_meds",
     "any": ["generic", "generics", "store brand", "store brands", "name brand", "name brands", "brand name",
             "brand names", "off brand", "cheaper version", "cheaper versions", "kirkland", "equate", "up and up"],
     "also": [["medicine*", "medication*", "meds", "drug", "drugs", "pill", "pills", "ibuprofen", "advil", "motrin",
               "tylenol", "acetaminophen", "paracetamol", "aspirin", "aleve", "naproxen", "claritin", "zyrtec",
               "allergy pill*", "painkiller*", "pain reliever*", "prescription*", "antihistamine*", "cold medicine",
               "cough syrup"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "illegal", "recreational"],
     "answers": ["Yes, for nearly all of them. A generic or store-brand medicine has the same active ingredient at the "
                 "same strength as the name brand, and the FDA requires it to work the same way in the body; only the "
                 "fillers, color, packaging and price differ. Match the active ingredient on the label (ibuprofen for "
                 "Advil, acetaminophen for Tylenol, loratadine for Claritin) and buy the cheapest one."],
     "ask": ""},
]
