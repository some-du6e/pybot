"""Picks among animals, dog and cat breeds, small pets and houseplants."""

_ANIMAL = ["animal", "animals", "bird", "birds", "mammal", "mammals", "creature", "creatures", "land"]
_DOG = ["breed", "breeds", "dog", "dogs", "puppy", "puppies"]
_CAT = ["breed", "breeds", "cat", "cats", "kitten", "kittens"]
_PET = ["pet", "pets"]
_PLANT = ["plant", "plants", "houseplant", "houseplants"]

PICKS = [
    {"id": "animals.fast.peregrine",
     "domain": ["fast animal", "fast animals", "fastest animal", "fastest animals"],
     "items": ["peregrine", "peregrine falcon"], "with": _ANIMAL,
     "traits": ["fastest"],
     "answers": ["The peregrine falcon is the fastest animal on Earth, diving at more than 320 km/h (200 mph); on "
                 "land the cheetah wins, at up to about 110 km/h (70 mph) in short sprints."]},
    {"id": "animals.fast.cheetah",
     "domain": ["fast animal", "fast animals", "fastest animal", "fastest animals"],
     "items": ["cheetah", "cheetahs"], "with": _ANIMAL,
     "traits": ["fastest"],
     "answers": ["The cheetah is the fastest land animal, reaching up to about 110 km/h (70 mph) in sprints of a "
                 "few hundred meters, and it can go from 0 to 100 km/h in about three seconds."]},
    {"id": "animals.big.blue_whale",
     "domain": ["biggest animal", "biggest animals", "largest animal", "largest animals", "big animals"],
     "items": ["blue whale", "blue whales"], "with": _ANIMAL + ["whale", "whales"],
     "traits": ["biggest", "heaviest", "loudest"],
     "answers": ["The blue whale is the biggest animal that has ever lived, up to about 30 m (100 ft) long and 150 "
                 "to 200 tonnes; on land the African elephant is the largest."]},
    {"id": "animals.big.elephant",
     "domain": ["land animal", "land animals"],
     "items": ["elephant", "elephants"], "with": _ANIMAL,
     "traits": ["biggest", "heaviest"],
     "answers": ["The African elephant is the biggest land animal, with big males weighing 6 tonnes (13,000 lb) or "
                 "more, while the giraffe is the tallest, at up to about 5.5 m (18 ft)."]},
    {"id": "animals.tall.giraffe", "items": ["giraffe", "giraffes"], "with": _ANIMAL,
     "traits": ["tallest"],
     "answers": ["The giraffe is the tallest animal, up to about 5.5 m (18 ft), and its neck alone can be 1.8 m "
                 "(6 ft) long."]},

    {"id": "pets.dog.french_bulldog",
     "domain": ["dog breed", "dog breeds", "breeds of dog", "breeds of dogs", "breed of dog"],
     "items": ["french bulldog", "french bulldogs", "frenchie", "frenchies"],
     "with": _DOG,
     "traits": ["popular"],
     "answers": ["The French Bulldog is the most popular breed in the US right now, topping the AKC list since "
                 "2022 and ending the Labrador Retriever's 31-year run at number one. Labs are still the favorite "
                 "family dog in many countries."]},
    {"id": "pets.dog.labrador",
     "domain": ["dog breed", "dog breeds", "breeds of dog", "breeds of dogs", "breed of dog"],
     "items": ["labrador", "labradors", "lab", "labs"], "with": _DOG,
     "traits": ["family", "kid", "child", "popular", "friendliest", "easiest"],
     "answers": ["The Labrador Retriever is the classic family dog: friendly, patient with kids, eager to please "
                 "and easy to train, though it needs daily exercise. Golden Retrievers are just as good with "
                 "children."]},
    {"id": "pets.dog.greyhound",
     "domain": ["dog breed", "dog breeds", "breeds of dog", "breeds of dogs", "breed of dog"],
     "items": ["greyhound", "greyhounds"], "with": _DOG,
     "traits": ["fastest"],
     "answers": ["The Greyhound is the fastest dog breed, reaching about 72 km/h (45 mph), yet it's a gentle couch "
                 "potato at home."]},
    {"id": "pets.dog.border_collie",
     "domain": ["dog breed", "dog breeds", "breeds of dog", "breeds of dogs", "breed of dog"],
     "items": ["border collie", "border collies"], "with": _DOG,
     "traits": ["smartest", "intelligent", "clever", "trainable"],
     "answers": ["The Border Collie is usually ranked the smartest breed: it learns new commands in a handful of "
                 "tries, but it needs lots of exercise and mental work to stay happy."]},
    {"id": "pets.dog.chihuahua",
     "domain": ["dog breed", "dog breeds", "breeds of dog", "breeds of dogs", "breed of dog"],
     "items": ["chihuahua", "chihuahuas"], "with": _DOG,
     "traits": ["smallest"],
     "answers": ["The Chihuahua is the smallest breed, usually 1.5 to 3 kg (3 to 6 lb), with a big personality and "
                 "a long life of 14 to 16 years."]},
    {"id": "pets.dog.mastiff",
     "domain": ["dog breed", "dog breeds", "breeds of dog", "breeds of dogs", "breed of dog"],
     "items": ["mastiff", "mastiffs", "english mastiff"], "with": _DOG,
     "traits": ["biggest", "heaviest"],
     "answers": ["The English Mastiff is the heaviest breed, with males often 70 to 100 kg (150 to 230 lb), while "
                 "the Irish Wolfhound and Great Dane are the tallest."]},
    {"id": "pets.cat.maine_coon",
     "domain": ["cat breed", "cat breeds", "breeds of cat", "breeds of cats"],
     "items": ["maine coon", "maine coons"], "with": _CAT,
     "traits": ["biggest", "heaviest"],
     "answers": ["The Maine Coon is the biggest domestic breed, with males often 6 to 8 kg (13 to 18 lb) and up to "
                 "1 m (40 in) from nose to tail, yet famously gentle."]},
    {"id": "pets.cat.ragdoll",
     "domain": ["cat breed", "cat breeds", "breeds of cat", "breeds of cats"],
     "items": ["ragdoll", "ragdolls"], "with": _CAT,
     "traits": ["popular", "calm", "calmest", "family", "kid", "friendliest"],
     "answers": ["The Ragdoll has topped the CFA's popularity rankings in recent years: big, blue-eyed and so "
                 "relaxed it goes limp when you pick it up, which makes it great with families."]},
    {"id": "pets.small.guinea_pig",
     "domain": ["small pet", "small pets", "first pet", "pets for kids", "pet for kids"],
     "items": ["guinea pig", "guinea pigs"], "with": _PET,
     "traits": ["kid", "child", "easiest", "friendliest", "gentlest"],
     "answers": ["Guinea pigs are one of the best first pets for kids: gentle, rarely bite and happy to be "
                 "handled, though they need a roomy cage, daily hay and a friend, since they're social."]},

    {"id": "plants.easy.pothos",
     "domain": ["houseplant", "houseplants", "house plant", "house plants", "indoor plant", "indoor plants"],
     "items": ["pothos", "snake plant", "snake plants", "zz plant"], "with": _PLANT,
     "traits": ["easiest", "light", "dark", "shade", "office", "low"],
     "answers": ["Pothos and snake plants are the easiest: both cope with low light and the odd missed watering, "
                 "and pothos droops to tell you when it's thirsty. A ZZ plant is just as tough."]},
    {"id": "plants.hard.fiddle_leaf",
     "domain": ["houseplant", "houseplants", "house plant", "house plants", "indoor plant", "indoor plants"],
     "items": ["fiddle leaf", "fiddle-leaf", "fiddle leaf fig"], "with": _PLANT,
     "traits": ["hardest"],
     "answers": ["The fiddle-leaf fig is the fussiest: it wants bright, steady light, hates drafts and being moved, "
                 "and drops leaves when it's unhappy."]},
    {"id": "plants.pets.spider",
     "domain": ["houseplant", "houseplants", "house plant", "house plants", "indoor plant", "indoor plants"],
     "items": ["spider plant", "spider plants"], "with": _PLANT,
     "traits": ["cat", "dog", "pet", "safest", "toxic"],
     "answers": ["The spider plant is the safest pick with pets: it's non-toxic to cats and dogs, easy to grow, "
                 "and its baby plantlets root in a glass of water."]},
]
