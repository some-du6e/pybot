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

    {"id": "pets.grooming.nail_tools",
     "any": ["grinder", "grinders", "nail grinder*", "dremel*", "clipper", "clippers", "nail clipper*", "nail trimmer*",
             "trimmers", "black nails", "dark nails", "black claws", "dark claws", "guillotine*", "scissor clipper*",
             "scissor style", "can not see the quick", "cannot see the quick", "find the quick", "see the quick"],
     "also": [PETS, ["nail", "nails", "claw", "claws", "toenail*", "quick"]],
     "not": NOT_DOG + OTHER_PETS + ["bleed*", "blood", "hair clipper*", "fur clipper*", "coat", "haircut*", "shave*"],
     "answers": ["For dark nails, where you can not see the quick, a grinder such as a Dremel pet grinder is the safest "
                 "choice, since it takes off a thin layer at a time; with clippers, take tiny slices and stop when "
                 "the cut end shows a gray or pink oval in the middle. Scissor-style clippers handle big, thick nails "
                 "best and guillotine ones suit small dogs and cats; whichever you use, keep it sharp, go slowly and "
                 "pay in treats."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.grooming.brushing_hate",
     "any": ["hates being brushed", "hate being brushed", "hates brushing", "hates the brush", "hates getting brushed",
             "will not let me brush", "does not let me brush", "does not like being brushed", "does not like the brush",
             "not like being brushed", "used to being brushed", "used to brushing", "used to the brush",
             "tolerate brushing", "tolerate being brushed", "when i brush", "when i try to brush", "fights the brush",
             "runs from the brush", "runs away when i brush"],
     "also": [PETS],
     "not": NOT_DOG + OTHER_PETS + ["teeth", "tooth", "toothbrush*"],
     "answers": [by_species(
         "Start tiny: let your cat sniff the brush, then give two or three strokes on the cheeks and chin, where "
         "most cats like it, and stop with a treat before the tail starts flicking. Do it daily at a calm time, "
         "like after a meal, and add a few strokes along the back each week; a soft rubber brush or grooming glove "
         "feels more like petting, and leave the belly and tail until trust builds.",
         "Start tiny: let your dog sniff the brush, give a few strokes on the back or chest, then a treat, and stop "
         "before he wriggles away. Do short sessions daily when he is tired, like after a walk, and slowly add "
         "time and trickier spots; a lick mat with peanut butter keeps him busy, and a soft rubber brush or "
         "grooming glove feels more like petting.",
         "Start tiny: let your pet sniff the brush, give a few strokes where it likes being petted, then a treat, "
         "and stop before it gets annoyed. Do short daily sessions at a calm time and slowly add strokes, using a "
         "soft rubber brush or grooming glove, which feels more like petting.")],
     "ask": "",
     "weight": 0.1},

    {"id": "pets.grooming.human_shampoo",
     "any": ["human shampoo", "my shampoo", "people shampoo", "regular shampoo", "baby shampoo", "dish soap",
             "dawn dish soap", "head and shoulders", "body wash", "hand soap", "our shampoo", "my own shampoo",
             "my conditioner", "human conditioner"],
     "also": [PETS],
     "not": NOT_DOG + OTHER_PETS,
     "answers": [by_species(
         "Better not: human shampoo is made for skin that is more acidic than a cat's, so it strips the coat's oils "
         "and can leave the skin dry and itchy, and cats lick off whatever is left. Most cats rarely need a bath "
         "at all; when one does, use a gentle, unscented cat shampoo and rinse very well.",
         "Better not: human shampoo is made for skin that is more acidic than a dog's, so it strips the coat's oils "
         "and can leave the skin dry, flaky and itchy, especially with regular use. In a pinch a gentle, unscented "
         "baby shampoo once is fine, but a mild oatmeal dog shampoo costs little and is the safer habit; rinse very "
         "well either way.",
         "Better not: human shampoo is made for skin that is more acidic than a pet's, so it strips the coat's oils "
         "and can leave the skin dry and itchy. Use a mild pet shampoo instead and rinse very well.")],
     "ask": "",
     "weight": 0.2},
]
