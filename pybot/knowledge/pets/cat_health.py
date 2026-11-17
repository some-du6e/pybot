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
     "answers": ["It is one shot of radioactive iodine (I-131), usually given under the skin. The thyroid takes up "
                 "iodine, so the radiation concentrates in the overactive tissue and kills it while healthy tissue "
                 "and other organs are barely touched, and about 95% of cats are cured by that single dose. Your cat "
                 "boards at a licensed hospital for several days to a week while it wears off, then you keep "
                 "cuddles short and dispose of litter as instructed for a couple of weeks. Expect roughly $1,500 to "
                 "$3,000."],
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
     "answers": ["Most vets say yes. Fleas hitch a ride indoors on shoes, clothing and other pets, and mosquitoes "
                 "slip in through doors and screens: in one study about a quarter of cats with heartworm were "
                 "indoor-only. Since heartworm in cats can not be cured, a monthly combined preventive like "
                 "Revolution Plus or Bravecto Plus is cheap protection against both."],
     "ask": "",
     "weight": 0.1},
]
