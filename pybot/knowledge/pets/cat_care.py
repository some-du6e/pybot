"""Cat care asks that no pet_species cat cell answers well. Getting ready for a vet visit: the cat
vet_visit cell says what happens at the check-up, which answers "What can I expect?" (left to it)
but not "How do I prepare?" or "I'm nervous about taking her"."""

from .pet_food import NOT_EATERS
from .words import CAT, CAT_MORE, DOG

CATS = CAT + CAT_MORE

ENTRIES = [
    {"id": "pets.cats.vet_prep",
     "any": ["prepare*", "prep", "get ready", "nervous", "anxious", "stress*", "calm*", "scared", "hate*", "fear*",
             "easier", "less stressful", "dread*", "worried"],
     "also": [CATS, ["vet", "vets", "vet's", "veterinarian*", "check up", "checkup", "vet visit*", "vet appointment*",
                     "appointment"]],
     "not": NOT_EATERS + DOG + ["expect", "what happens", "what will happen", "what do they do", "what will they do",
                                "how often", "choose", "choosing", "find a", "finding a", "new vet", "cost*",
                                "how much", "sick", "vomit*", "not eating", "stopped eating"],
     "answers": ["Leave the carrier out for a few days with a blanket and treats inside, and spray it with Feliway 15 "
                 "minutes before you go. On the day, lower her in from above, cover the carrier with a towel, and "
                 "bring her vaccine records, any medications, a list of changes or questions, and a fresh stool "
                 "sample if the clinic asks. Ask whether she should skip breakfast for blood work."],
     "ask": "Is it a routine check-up, or is something bothering her?",
     "weight": 0.05},
]
