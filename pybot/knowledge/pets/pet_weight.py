"""Weight asks with a specific angle: how to tell if a dog or cat is overweight, and weight gained
after a spay or neuter. How to slim a pet down is pets.dogs.weight_loss (dog_life.py) and the
pet_species weight cells; unexplained weight loss in a cat is pets.cats.weight_loss (cat_health.py)."""

from .pet_food import by_species
from .words import CAT_MORE, NOT_DOG, OTHER_PETS, PET

PETS = PET + CAT_MORE

ENTRIES = [
    {"id": "pets.weight.check",
     "any": ["overweight", "too fat", "fat", "chubby", "chunky", "too heavy", "obese", "ideal weight",
             "healthy weight", "right weight", "too thin", "underweight", "body condition"],
     "also": [PETS, ["how can i tell", "how do i tell", "how do i know", "how can i know", "how to tell",
                     "how would i know", "is my dog", "is my cat", "is my puppy", "is my kitten", "is my pet",
                     "signs", "check", "should i worry", "what does a healthy", "how fat is too fat"]],
     "not": NOT_DOG + OTHER_PETS + ["food", "diet", "feed*", "lose weight", "losing weight", "neuter*", "spay*",
                                    "breed*", "lazy", "exercise*"],
     "answers": [by_species(
         "Run your hands along your cat's sides: you should feel the ribs easily under a thin layer of fat without "
         "pressing, and from above see a slight waist behind them. A loose belly flap that swings when she walks "
         "is normal, but a round, solid belly and ribs you can not find mean extra weight; ask your vet for a body "
         "condition score and a target weight.",
         "Run your hands along your dog's sides: you should feel the ribs easily under a thin layer of fat without "
         "pressing, see a waist behind the ribs from above, and see the belly tuck up from the side. If you can not "
         "find the ribs or the waist has vanished, your dog is probably overweight; ask your vet for a body "
         "condition score and a target weight.",
         "Run your hands along your pet's sides: you should feel the ribs easily under a thin layer of fat "
         "without pressing, and see a waist behind them from above. If you can not find the ribs or the waist has "
         "vanished, your pet is probably overweight; ask your vet for a body condition score and target weight.")],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.weight.after_neuter",
     # The ask is often about the food ("How much should I cut back?"), so its words are triggers too, while
     # the spay or neuter stays required.
     "any": ["neutered", "neutering", "neuter", "spayed", "spaying", "spay", "fixed", "cut back", "cut down",
             "how much food", "how much should i feed", "how much to feed", "feed less", "less food", "portion*",
             "calories"],
     "also": [PETS, ["weight", "gained", "gaining", "fat", "fatter", "heavier", "chubby", "chunky", "put on",
                     "porked", "plump", "overweight"],
              ["neutered", "neutering", "neuter", "spayed", "spaying", "spay", "fixed"]],
     "not": NOT_DOG + OTHER_PETS,
     "answers": ["That is very common: after a spay or neuter, a pet burns roughly a quarter fewer calories while the "
                 "appetite often goes up. Cut the daily food by about a fifth, measure every meal with a cup or "
                 "scale, count treats, and weigh again in three or four weeks, trimming another 10% if the weight "
                 "has not moved; a bit more play or walking helps too."],
     "ask": "",
     "weight": 0.1},
]
