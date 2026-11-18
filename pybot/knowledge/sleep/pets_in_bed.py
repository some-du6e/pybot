"""A pet in the user's bed and the user's own sleep: "My cat sleeps on my bed. Could that be why I wake up so much?",
"Is it okay to sleep with my dog in the bed?". modules/sleep_aspects.py leaves pets alone (its NOT list), and
pets.dogs.sleep_in_bed answers dog owners who ask whether to allow it."""

PETS = ["dog", "dogs", "cat", "cats", "pet", "pets", "puppy", "kitten", "pup"]
BED = ["my bed", "our bed", "the bed", "in bed", "on my bed", "sleeps with me", "sleep with me", "sleeps with us",
       "sleep with us", "sleeping with me", "sleeping with us", "co sleep*", "in my room", "in the bedroom",
       "in our bedroom", "share my bed", "shares my bed", "sharing my bed"]
WAKE = ["wake", "wakes", "waking", "woke", "keep me up", "keeps me up", "keeping me up", "sleep badly", "sleep worse",
        "sleeping worse", "sleep better", "sleep quality", "bad for my sleep", "affect my sleep", "affecting my sleep",
        "hurt my sleep", "hurting my sleep", "ruin*", "disturb*", "disrupt*", "restless", "tired", "exhausted",
        "insomnia", "can not sleep", "trouble sleeping", "messing with my sleep", "mess with my sleep"]
NOT = ["pee", "pees", "peeing", "accident*", "crate", "bark*", "whin*", "cry", "cries", "crying", "sick", "vet",
       "training", "potty", "chew*", "bite", "bites", "biting", "growl*", "new bed", "dog bed", "cat bed", "buy"]

ENTRIES = [
    {"id": "sleep.pets_in_bed.disturb",
     # narrower than pets.dogs.sleep_in_bed (whether to allow it), which ties with it on two groups
     "any": PETS, "also": [BED, WAKE], "not": NOT, "weight": 0.05,
     "answers": ["It might be: dogs and cats shift around, scratch and get up in the night, and cats are most active "
                 "around dawn, so many owners wake more often with a pet in the bed, and dander can stuff up your nose "
                 "too. Try a pet bed right beside yours for a week or two and see whether you sleep better."]},
    {"id": "sleep.pets_in_bed.okay",
     "any": PETS, "also": [BED, ["okay", "ok", "fine", "bad", "good idea", "healthy", "unhealthy", "safe", "hygienic",
                                 "should i", "is it", "let"]],
     "not": NOT + WAKE,
     "answers": ["It's fine for most people with a healthy, house-trained pet, and many find it comforting. Skip it if "
                 "you have allergies or asthma, or if you've been sleeping worse since, because their moving about and "
                 "early wake-ups break up your sleep; a pet bed right beside yours is a good middle ground."]},
]
