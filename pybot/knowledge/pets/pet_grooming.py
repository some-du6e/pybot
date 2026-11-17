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
     "answers": ["Loosen it first by rubbing in a pet detangler or a pinch of cornstarch, then pinch the hair "
                 "between the knot and the skin so the comb pulls against your fingers rather than the skin. Pick "
                 "the knot apart from its outer edge with your fingertips and the end of a metal comb, a little at a "
                 "time. A mat lying tight against the skin is safer to remove with clippers or a mat splitter than "
                 "scissors, and a quick comb-out of the ears, armpits and back legs a few times a week stops new "
                 "ones."],
     "ask": ""},
    {"id": "pets.grooming.undercoat_brush",
     "any": ["undercoat", "under coat", "deshed*", "de shed*", "furminator", "undercoat rake*", "shedding brush*",
             "shedding tool*", "best brush", "which brush", "what brush", "kind of brush", "type of brush",
             "good brush", "brush for shedding", "brush for a shedding", "brush to use", "brush should i"],
     "also": [PETS, ["shed*", "undercoat", "under coat", "loose fur", "loose hair", "double coat*", "fur",
                     "blowing coat", "blows coat", "blow his coat", "blow her coat", "hair everywhere"]],
     "not": NOT_DOG + OTHER_PETS + ["teeth", "tooth", "toothbrush*"],
     "answers": [by_species(
         "A fine-toothed metal comb or a cat-sized deshedding tool, such as the FURminator for cats, lifts out "
         "loose undercoat best when used gently with the grain once or twice a week, stopping before the skin "
         "looks pink. Finish with a rubber curry brush or grooming glove, which most cats enjoy, and keep a "
         "wide-tooth comb for long-haired breeds that tangle.",
         "Reach for an undercoat rake first: its long teeth get down into the dense, fluffy layer a double coat "
         "drops in spring. A FURminator-style deshedding blade works well too if you use it lightly, with the "
         "grain, a few times a week while the coat is blowing, then smooth the top with a slicker. A warm bath "
         "and a blow-dryer loosen a lot of fur first, and never shave a double coat.",
         "An undercoat rake, or a deshedding blade such as the FURminator used lightly with the grain, lifts out "
         "loose undercoat best a few times a week during heavy shedding; finish with a slicker brush or rubber "
         "grooming glove for the top coat.")],
     "ask": ""},
    {"id": "pets.grooming.eco_shampoo",
     "any": ["shampoo", "shampoos", "shampoo bar*", "conditioner*", "dry shampoo*", "grooming wipes"],
     "also": [PETS, ["zero waste", "refill*", "plastic free", "plastic", "eco*", "sustainab*", "bar", "bars",
                     "biodegradable", "compostable", "environment*", "bottle", "bottles", "recycl*", "waste",
                     "packaging"]],
     "not": NOT_DOG + OTHER_PETS + ["flea*", "tick*", "itch*", "allerg*", "medicated", "oatmeal", "carpet*"],
     "answers": ["The easiest swap is a solid pet shampoo bar: it comes wrapped in paper or card, lathers well on "
                 "a wet coat and lasts for months of baths. If you prefer liquid, buy a big refill pouch or bulk "
                 "jug, or fill your own bottle at a pet store refill station, and switch to a bamboo brush and "
                 "compostable wipes to cut the rest of the grooming plastic."],
     "ask": "",
     "weight": 0.1},
]
