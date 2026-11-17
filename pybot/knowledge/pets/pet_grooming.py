"""Grooming asks with a specific angle: getting mats out, the right brush for a shedding undercoat,
and zero-waste or refillable shampoo. How often to brush or bathe is pets.dogs.brushing_shedding and
pets.dogs.bathing (dog_health.py); popular eco grooming brands are the pets.eco_grooming list."""

from .pet_food import by_species
from .words import CAT_MORE, NOT_DOG, OTHER_PETS, PET

PETS = PET + CAT_MORE

ENTRIES = [
    {"id": "pets.grooming.mats",
     "any": ["mats", "matted", "matting", "mat", "tangle*", "knot*", "dreadlock*", "clump*"],
     "also": [PETS, ["fur", "hair", "coat", "ear", "ears", "brush*", "comb*", "groom*", "remove*", "get out",
                     "get them out", "get it out", "get rid", "untangl*", "detangl*", "cut", "shave*"]],
     # Mats a pet lies or eats on, or "go to your mat" training, are not tangles.
     "not": NOT_DOG + OTHER_PETS + ["floor mat*", "bath mat*", "food mat*", "lick mat*", "licking mat*",
                                    "snuffle mat*", "yoga mat*", "cooling mat*", "heating mat*", "door mat*",
                                    "doormat*", "car mat*", "mat training", "go to your mat", "on the mat",
                                    "on his mat", "on her mat", "litter mat*", "litter", "hairball*"],
     "answers": ["Work a little detangling spray or cornstarch into the mat, hold the fur at the base next to the "
                 "skin so you do not tug, and tease it apart from the edges with your fingers and a wide-tooth comb "
                 "before finishing with a slicker brush. Do not cut a tight mat out with scissors, since the skin "
                 "tents up into it and is easy to nick; use a mat splitter or let a groomer clip it. A quick comb "
                 "behind the ears and legs every few days stops new ones."],
     "ask": ""},
    {"id": "pets.grooming.undercoat_brush",
     "any": ["undercoat", "under coat", "deshed*", "de shed*", "furminator", "undercoat rake*", "shedding brush*",
             "shedding tool*", "best brush", "which brush", "what brush", "kind of brush", "type of brush",
             "good brush", "brush for shedding", "brush for a shedding", "brush to use", "brush should i"],
     "also": [PETS, ["shed*", "undercoat", "under coat", "loose fur", "loose hair", "double coat*", "fur",
                     "blowing coat", "blows coat", "blow his coat", "blow her coat", "hair everywhere"]],
     "not": NOT_DOG + OTHER_PETS + ["teeth", "tooth", "toothbrush*"],
     "answers": [by_species(
         "For a cat, a fine-toothed deshedding comb or a FURminator for cats once or twice a week pulls out the "
         "loose undercoat best; go gently in the direction of growth and stop before the skin gets pink. Follow "
         "with a soft rubber brush or grooming glove, which most cats enjoy, and use a wide-tooth comb for "
         "long-haired breeds that tangle.",
         "For a double coat like a retriever's, husky's or shepherd's, an undercoat rake or a deshedding tool "
         "like the FURminator pulls out the loose undercoat best; use it in the direction of growth a few times "
         "a week during the spring blowout, then smooth the topcoat with a slicker brush. A bath and a blow-dry "
         "loosen lots of fur first, and never shave a double-coated dog.",
         "An undercoat rake or a deshedding tool like the FURminator pulls out loose undercoat best; use it in "
         "the direction of growth a few times a week while your pet sheds most, then finish with a slicker brush "
         "or rubber grooming glove for the topcoat.")],
     "ask": ""},
    {"id": "pets.grooming.eco_shampoo",
     "any": ["shampoo", "shampoos", "shampoo bar*", "conditioner*", "dry shampoo*", "grooming wipes"],
     "also": [PETS, ["zero waste", "refill*", "plastic free", "plastic", "eco*", "sustainab*", "bar", "bars",
                     "biodegradable", "compostable", "environment*", "bottle", "bottles", "recycl*", "waste",
                     "packaging"]],
     "not": NOT_DOG + OTHER_PETS + ["flea*", "tick*", "itch*", "allerg*", "medicated", "oatmeal", "carpet*"],
     "answers": ["Switch to a solid shampoo bar made for pets, sold plastic-free in paper and lasting dozens of "
                 "baths, or buy a large refill pouch or bulk jug, or use a pet store refill station, and keep "
                 "topping up one bottle. Pair it with a bamboo or wooden brush and compostable wipes, and most of "
                 "the grooming plastic is gone."],
     "ask": "",
     "weight": 0.1},
]
