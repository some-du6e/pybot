"""Kids and a pet: which jobs a child can take on, by age. Without this, "What responsibilities can my
kids handle?" got the catch-all pets.general row. Which pet suits a child is pet_species' kids cell,
and the benefits of a pet for children are the examples lists'."""

from .pet_food import EATERS, NOT_EATERS

_KIDS = ["kid", "kids", "child", "children", "son", "daughter", "toddler*", "teen", "teens", "teenager*",
         "year old", "year olds", "grandkid*", "little ones"]

ENTRIES = [
    {"id": "pets.kids_chores",
     "any": ["responsibilit*", "chores", "chore", "jobs", "tasks", "help take care", "help care for",
             "help look after", "take care of it", "take care of the", "look after it", "in charge of"],
     "also": [EATERS + ["hamster*", "rabbit*", "guinea pig*", "fish", "bird*", "animal*"], _KIDS],
     "not": NOT_EATERS + ["benefit*", "teach*", "learn*", "school", "household chores", "house chores"],
     "answers": ["Match the jobs to their age: preschoolers can help fill the food bowl and brush gently, kids of 6 to 9 "
                 "can feed, refill water and help clean a cage with you, and from about 10 they can walk a calm dog, "
                 "scoop the litter box or clean a cage on their own. A parent should still check every day that the "
                 "pet has been fed, and handle vet care."],
     "ask": "How old are your kids?",
     "weight": 0.1},
]
