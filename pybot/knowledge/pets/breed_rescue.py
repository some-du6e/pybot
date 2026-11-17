"""Adopting a particular breed: breed-specific rescues and purebreds at shelters. Without this,
"Is there a rescue group just for corgis?" and "Can you find purebred dogs at shelters?" got the
pets.choosing fallback row, and "a breed-specific rescue near me" got the live module's general
shelter answer. Asks that name no breed ("Where can I adopt a dog?") stay with pet_species'
adopt_where cell, and which breeds are common at shelters with pets.adoption_breeds."""

from .pet_food import species
from .words import CAT_MORE, DOG, NOT_DOG, PUPPY

# Breed names only: the generic dog and cat words in DOG and CAT_MORE do not name a breed.
_GENERIC = set(PUPPY) | {"dog", "dogs", "dog's", "doggy", "doggie", "doggo", "pooch", "mutt", "canine", "tabby",
                         "tabbies", "tomcat*", "feline", "felines", "moggy", "moggie*"}
_BREEDS = [w for w in DOG + CAT_MORE if w not in _GENERIC]

_TEXTS = {
    "dog": "Start with the AKC Rescue Network or the breed's national club, which keep state-by-state lists of breed "
           "rescue groups, and filter Petfinder by breed. Purebreds land in shelters too, roughly one dog in four, "
           "so ask yours to call you if one comes in. A reputable rescue fosters and vets its dogs, uses a written "
           "adoption contract and will take the dog back if it doesn't work out.",
    "cat": "Filter Petfinder or Adopt-a-Pet by breed and search the breed name plus \"rescue\", since popular cats "
           "like Maine Coons, Siamese, Persians and Ragdolls have their own volunteer rescue groups. Purebreds land "
           "in shelters too, so ask yours to call you if one comes in. A reputable rescue vets and spays its cats, "
           "uses a written adoption contract and will take the cat back if it doesn't work out.",
    "pet": "Filter Petfinder or Adopt-a-Pet by breed, and for dogs check the AKC Rescue Network or the breed's "
           "national club, which list breed rescue groups by state. Purebreds land in shelters too, so ask yours "
           "to call you if one comes in. A reputable rescue vets its animals, uses a written adoption contract and "
           "will take the pet back if it doesn't work out.",
}


def _answer(turn, ctx):
    return _TEXTS[species(turn)]


ENTRIES = [
    {"id": "pets.adopt.breed_rescue",
     "any": ["breed specific", "breed specific rescue*", "breed rescue*", "specific breed", "particular breed",
             "certain breed", "purebred*", "pure bred*", "pure breed*", "specializ*", "specialis*", "rescue group for",
             "rescue groups for", "rescues for", "rescue for", "just for", "only for", "find a rescue", "find rescues",
             "rescue near me", "rescues near me", "rescue one", "adopt one", "where do i look", "where should i look",
             "where to look", "where can i find", "where do i find", "where to find", "where can i adopt",
             "where do i adopt", "where to adopt", "instead of a breeder", "instead of buying", "not from a breeder",
             "than a breeder", "rather rescue", "rather adopt", "do not want to buy"],
     "also": [["adopt*", "shelter*", "rescue*", "humane society", "spca", "the pound"],
              _BREEDS + ["purebred*", "pure bred*", "pure breed*", "breed specific", "specific breed",
                         "particular breed", "certain breed"]],
     "not": NOT_DOG + ["adopt a child", "adopting a child", "adoption agency", "foster care", "vs", "versus",
                       "better to adopt", "pros and cons", "or adopt", "or buy", "or a breeder", "or rescue",
                       "mixed breed*", "mix", "mixes", "mutt*", "popular", "common", "most adopted", "name", "names",
                       "vet", "vets", "trainer*", "training", "groomer*"],
     "answers": [_answer],
     "ask": "Have you contacted any rescues yet?",
     "weight": 0.1},
]
