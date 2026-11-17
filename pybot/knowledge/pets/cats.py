ENTRIES = [
    {"id": "pets.cats.scratching_furniture",
     "any": ["scratch*", "claw*"],
     "also": [["cat", "cats", "kitten", "kittens"]],
     # A cat scratching herself is itching (pets.care.cat_itching in pet_wellbeing.py).
     "not": ["dog", "dogs", "herself", "himself", "itself", "itch*", "allerg*", "flea*", "skin", "scab*", "ear", "ears",
             "fur", "hair loss", "bald*", "rash"],
     "answers": ["Give your cat a sturdy scratching post right next to the furniture it targets, reward it "
                 "with a treat when it uses the post, and cover the sofa corners with double-sided tape for a "
                 "few weeks. Trimming its claws every couple of weeks helps too."]},
    {"id": "pets.cats.litter_box",
     "any": ["litter*", "peeing outside", "pooping outside"],
     "also": [["cat", "cats", "kitten", "kittens"]],
     "answers": ["Keep one litter box per cat plus one extra, scoop it every day, and put it somewhere quiet. "
                 "If your cat suddenly stops using it, a vet visit is worth it, since urinary problems are a "
                 "common cause."]},
]
