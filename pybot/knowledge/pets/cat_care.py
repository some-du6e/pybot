"""Cat care asks that no pet_species cat cell answers well. Getting ready for a vet visit: the cat
vet_visit cell says what happens at the check-up, which answers "What can I expect?" (left to it)
but not "How do I prepare?" or "I'm nervous about taking her". A second cat ("Should I get my cat
a friend?" got the cat.good_pet cell, "Cats make great pets...") and introducing two cats (the
pets.introductions fallback row is written for dogs on a lead)."""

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
    {"id": "pets.cats.second_cat",
     "any": ["another cat", "second cat", "2nd cat", "cat a friend", "cat a companion", "friend for my cat",
             "friend for her", "friend for him", "companion for my cat", "playmate", "buddy for my cat", "lonely",
             "pair of kittens", "two kittens", "bonded pair", "get two cats", "getting two cats", "adopt two",
             "adopting two"],
     "also": [CATS],
     # "My cat seems lonely. What toys can I get her?" asks about toys.
     "focus": [["another", "second", "2nd", "friend", "companion", "playmate", "buddy", "lonely", "two", "pair",
                "kittens"]],
     # Cats who already live together and fight, or meet for the first time, are other asks.
     "not": NOT_EATERS + DOG + ["fight*", "hiss*", "attack*", "bully*", "chase*", "chasing", "jealous*", "get along",
                                "getting along", "introduc*", "died", "passed away", "litter*", "allerg*", "food",
                                "feed*", "cost*"],
     "answers": ["Many cats enjoy a companion, especially young, playful ones and cats left alone all day, but some "
                 "adult cats are happiest as the only cat. A second cat works best when it's young and easygoing, with "
                 "energy like your cat's, and two kittens adopted together settle easiest. Introduce them slowly over "
                 "a week or two, and give each cat its own litter box, bowls and hiding spots."],
     "ask": "How old is your cat, and how does she get on with other cats?",
     "weight": 0.15},
    {"id": "pets.cats.introduce_cats",
     "any": ["introduc*", "meet each other", "first meeting"],
     "also": [CATS, ["another cat", "other cat", "second cat", "new cat", "new kitten", "resident cat", "older cat",
                     "current cat", "first cat", "two cats", "each other", "cats", "kittens"]],
     "not": NOT_EATERS + DOG + ["baby", "kids", "children", "boyfriend", "girlfriend", "partner"],
     "answers": ["Introduce cats slowly, over one to three weeks. Keep the new cat in a separate room with her own "
                 "litter box, food and bed, swap their bedding so they learn each other's scent, then feed them on "
                 "either side of the closed door, moving the bowls closer each day. Next try short visits through a "
                 "baby gate, and let them share space once they eat calmly near each other; a little hissing is "
                 "normal."],
     "ask": "Is the new cat a kitten or an adult?"},
    {"id": "pets.cats.collar",
     "any": ["collar", "collars", "breakaway", "safety collar*", "id tag*", "name tag*"],
     "also": [CATS],
     "not": NOT_EATERS + DOG + ["flea collar*", "flea", "fleas", "cone", "e collar", "gps", "tracker*", "airtag*"],
     "answers": ["Pick a breakaway (safety) collar for a cat: the buckle pops open if it snags on a branch or fence, so "
                 "she can't get caught or choked. Fit it so two fingers slide underneath, add an ID tag with your phone "
                 "number, and skip bells if they make her jumpy. A microchip is the backup if the collar comes off."],
     "ask": "Does she go outdoors, or is she an indoor cat?"},
    {"id": "pets.cats.flea_prevention",
     "any": ["flea", "fleas", "flea prevent*", "flea treatment*", "flea medicine*", "flea meds", "flea product*"],
     "also": [CATS],
     "not": NOT_EATERS + DOG + ["house", "home", "carpet*", "couch", "sofa", "furniture", "yard", "everywhere",
                                "flea market*", "natural"],
     "answers": ["Use a vet-recommended monthly flea treatment made for cats all year round, even for indoor cats, "
                 "since fleas ride in on shoes and other pets: Revolution Plus, Bravecto or Frontline Plus for Cats "
                 "work well. Never use a dog flea product on a cat, since many contain permethrin, which is toxic to "
                 "cats. Treat every pet in the home, and check her with a flea comb now and then."],
     "ask": "Does she go outdoors, or live with a dog?"},
]
