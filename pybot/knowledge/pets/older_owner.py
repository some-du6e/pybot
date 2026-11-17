"""Choosing a pet for an older person: a grown dog or cat over a puppy or kitten. Without this,
"Is a puppy too much for my grandpa? He's in his 70s." got the grandparents' keep-in-touch tips,
"the best dog for an elderly person" got the medical-alert tips for living alone, and "Should my
retired parents adopt a dog?" got the pets.for_older_owner fallback row. The older-pet-or-puppy choice
("My dad is 78. Would an older dog be better for him than a puppy?") is
pets.senior.older_pet_for_elderly (pet_senior.py), which outranks this entry when both match, and
the pets.for_older_owner fallback row still catches the rest.

The ask must be about choosing or getting a pet (`also` group 2), so a health ask about grandma's
own old dog is left to the health entries, and a retired racing or service dog is not a retiree."""

from .pet_food import species
from .words import CAT_MORE, NOT_DOG, PET

_AGES = range(65, 100)
_OLDER = (["elderly", "senior citizen*", "seniors", "senior person", "senior people", "senior adult*", "older person",
           "older people", "older adult*", "older owner*", "elderly owner*", "retiree*", "retired", "retirement",
           "grandma", "grandpa", "grandmother*", "grandfather*", "granny", "grandparent*", "nana", "aging parent*",
           "elderly parent*", "my 70s", "my 80s", "his 70s", "her 70s", "their 70s", "his 80s", "her 80s",
           "their 80s", "his 90s", "her 90s", "their 90s", "seventies", "eighties", "nineties"]
          + ["%d year old" % n for n in _AGES] + ["%d years old" % n for n in _AGES]
          + ["is %d" % n for n in _AGES] + ["turned %d" % n for n in _AGES])

# The ask is about which pet to get, not about a pet they already have.
_CHOOSING = ["puppy or", "kitten or", "or a puppy", "or a kitten", "than a puppy", "than a kitten",
             "than getting a puppy", "than getting a kitten", "best pet", "best dog", "best cat", "best breed*",
             "best companion*", "good pet", "good dog", "good cat", "good breed*", "good companion*", "good fit",
             "good idea", "good choice", "good match", "right pet", "right dog", "right cat", "which pet", "which dog",
             "which cat", "which breed", "what pet", "what dog", "what breed", "what kind of pet", "what kind of dog",
             "what kind of cat", "what type of pet", "what type of dog", "what type of cat", "should she get",
             "should he get", "should they get", "should she adopt", "should he adopt", "should they adopt",
             "get a dog", "get a cat", "get a pet", "get a puppy", "get a kitten", "getting a dog", "getting a cat",
             "getting a pet", "getting a puppy", "getting a kitten", "adopt a", "adopt an", "adopting a",
             "adopting an", "too much for", "too old for", "too old to", "better for", "better fit", "better choice",
             "better option", "easy pet", "easiest pet", "low maintenance", "low energy", "suitable"]

_TEXTS = {
    "dog": "For an older owner, an adult dog of about five or more is usually a better choice than a puppy: it has "
           "settled down, is often house-trained already and is content with short walks, and it is less likely "
           "to jump up or pull on the leash, which lowers the risk of a fall. A small or medium breed such as a "
           "cavalier, shih tzu or poodle mix is easy to handle, and many shelters run Seniors for Seniors programs "
           "with lower fees.",
    "cat": "For an older owner, an adult cat of about five or more is usually a better choice than a kitten: it is "
           "past the climbing and biting stage, already uses the litter box and is less likely to dart underfoot. "
           "Many adult cats love a lap, and a lot of shelters run Seniors for Seniors programs with lower fees, so "
           "ask the staff about cats known to be calm and affectionate.",
    "pet": "For an older owner, a calm adult cat or a small adult dog of about five or more usually beats a puppy "
           "or kitten: it is past the chewing and training stage, needs less exercise and is less likely to trip "
           "someone. A cat is easiest if daily walks are hard, and many shelters run Seniors for Seniors programs "
           "with lower fees.",
}


def _answer(turn, ctx):
    return _TEXTS[species(turn)]


ENTRIES = [
    {"id": "pets.adopt.older_owner",
     "any": _OLDER,
     "also": [PET + CAT_MORE + ["animal", "animals", "companion", "companions"], _CHOOSING],
     "not": NOT_DOG + ["allerg*", "hypoallergenic", "racing", "racer*", "retired greyhound*", "retired service",
                       "retired police", "retired military", "retired working", "retired breeder*", "retired show",
                       "robot*", "robotic", "plush", "stuffed", "miles", "minutes", "pounds", "lbs", "kg", "dollars",
                       "percent", "degrees", "dog years", "cat years", "human years"],
     "answers": [_answer],
     "ask": "How active are they day to day?",
     "weight": 0.1},
]
