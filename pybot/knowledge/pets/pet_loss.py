"""Grieving a pet that died (task #148). Before this, "our old dog passed away, how do I cope?" got the
senior-dog care entry, "how do I deal with losing a pet?" got sportsmanship tips (losing a game), and a
child's hamster dying reached the small-pets fallback. Deciding when to say goodbye is
pets.dogs.end_of_life; a pet that ran away is a missing-pet ask."""

from .words import OTHER_PETS, PET

_DIED = ["died", "passed away", "passed on", "put down", "put to sleep", "put our dog down", "put my dog down",
         "put our cat down", "put my cat down", "put him down", "put her down", "put them down",
         "put our dog to sleep", "put my dog to sleep", "put our cat to sleep", "put my cat to sleep",
         "put him to sleep", "put her to sleep", "had our dog put", "had my dog put", "had our cat put",
         "had my cat put", "had him put", "had her put", "euthaniz*",
         "euthanasia", "loss of a pet", "loss of my", "loss of our", "loss of her", "loss of his", "losing a pet",
         "losing my pet", "losing our pet", "losing a dog", "losing a cat", "lost a pet", "pet loss", "rainbow bridge",
         "grieving", "grief", "mourning"]

ENTRIES = [
    {"id": "pets.loss.grief",
     "any": _DIED,
     "also": [PET + OTHER_PETS + ["fur baby", "furry friend"],
              ["cope", "coping", "deal with", "get over", "get through", "grief", "griev*", "mourn*", "sad",
               "heartbroken", "devastated", "upset", "crying", "miss", "missing", "feel better", "loss",
               "heal", "healing", "move on", "moving on", "explain"]],
     "not": ["when to put", "when should", "how do i know when", "is it time", "quality of life", "ran away",
             "run away", "missing dog", "missing cat", "lost dog", "lost cat", "cost*", "how much", "price",
             "breed", "almost died", "nearly died"],
     "answers": ["I'm so sorry; losing a pet who was part of the family really hurts, and it's normal to grieve "
                 "as deeply as for a person. Give yourself time, talk about them with people who loved them too, "
                 "and do something to remember them, like a photo album, planting a flower or keeping their "
                 "collar. If the sadness feels heavy, pet-loss support lines and groups can really help."]},
]
