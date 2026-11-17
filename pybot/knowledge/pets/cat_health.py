"""Cat health asks with a specific angle: hyperthyroidism and its radioactive iodine treatment, and
whether an indoor cat needs heartworm and flea prevention. Thyroid diets are pet_feeding.py; flea
products alone are pets.cats.flea_prevention (cat_care.py)."""

from .words import CAT, CAT_MORE, NOT_DOG, OTHER_PETS

CATS = CAT + CAT_MORE

ENTRIES = [
    {"id": "pets.cats.radioiodine",
     "any": ["radioactive iodine", "radioiodine", "radio iodine", "i 131", "iodine therapy", "iodine treatment",
             "radioactive", "radiation treatment", "radiation therapy"],
     "also": [CATS, ["thyroid", "hyperthyroid*", "iodine", "i 131", "radioactive*"]],
     "not": NOT_DOG + OTHER_PETS + ["cancer", "tumor*", "tumour*"],
     "answers": ["Radioactive iodine (I-131) is a single injection under the skin. The overactive thyroid tissue "
                 "soaks up the iodine and its radiation destroys that tissue while sparing the healthy thyroid, "
                 "curing about 95% of cats with one treatment. Your cat stays at a licensed clinic for a few days "
                 "to a week until the radiation drops, then you limit cuddles and handle the litter carefully for "
                 "about two weeks. It costs about $1,500 to $3,000 but ends daily pills."],
     "ask": ""},
    {"id": "pets.cats.hyperthyroid",
     "any": ["hyperthyroid*", "overactive thyroid", "thyroid"],
     "also": [CATS],
     "not": NOT_DOG + OTHER_PETS + ["food", "foods", "diet", "diets", "feed*", "y d", "kibble", "treats",
                                    "radioactive*", "radioiodine", "i 131", "hypothyroid*", "underactive"],
     "answers": ["Hyperthyroidism is common in cats over 10 and shows as weight loss despite a big appetite, thirst, "
                 "vomiting and restlessness. It is very treatable: daily methimazole pills or a gel rubbed on the "
                 "ear, a prescription iodine-restricted diet like Hill's y/d, or a one-time radioactive iodine "
                 "treatment, which cures most cats. Your vet will also check the kidneys and blood pressure, since "
                 "an overactive thyroid can hide kidney disease."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.indoor_heartworm",
     "any": ["heartworm*", "heart worm*"],
     "also": [CATS, ["indoor*", "inside", "indoors", "house cat*", "never goes out*", "never go out*", "stays in*",
                     "never leaves", "outside", "outdoors", "apartment", "flat"]],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy"],
     "answers": ["Yes, most vets recommend it. Mosquitoes that carry heartworm get indoors, and about a quarter of "
                 "infected cats in one study lived indoors only, while fleas ride in on shoes, clothes and other "
                 "pets. There is no cure for heartworm in cats, so a monthly combined product like Revolution Plus "
                 "or Bravecto Plus, which covers both, is cheap insurance."],
     "ask": "",
     "weight": 0.1},
]
