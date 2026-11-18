"""Which goes in the pan first, the meat or the vegetables, asked after a stir-fry or dinner answer
(task #751). Also answers the same ask as a first message."""

ENTRIES = [
    {"id": "cooking.order.meat_or_vegetables_first",
     "any": ["first"],
     "also": [["vegetable", "vegetables", "veggie", "veggies", "veg", "onion", "onions"],
              ["meat", "chicken", "beef", "pork", "shrimp", "prawns", "lamb", "turkey", "sausage*", "tofu",
               "protein"],
              ["cook", "cooking", "fry", "frying", "stir fry", "stir frying", "saute", "sauteing", "brown",
               "browning", "sear", "searing", "add", "put in", "pan", "wok", "skillet", "stew", "curry"]],
     "not": ["eat", "eating", "meal order", "blood sugar", "digest*", "baby", "babies", "toddler*", "kids", "grill",
             "grilling", "bbq", "barbecue", "skewer*", "kebab*", "cut", "cutting", "chop", "chopping", "board",
             "thaw*", "defrost*", "wash", "washing", "dog", "cat"],
     "answers": ["Usually the meat first: sear it in a hot pan in a single layer until browned, then lift it out so it "
                 "doesn't overcook (in a stew or curry, just push on). Then cook the vegetables, hardest first, like "
                 "carrots, onions and broccoli, and quick ones last, like peppers, greens and bean sprouts, and "
                 "return the meat with the sauce for the last minute or two."]},
]
