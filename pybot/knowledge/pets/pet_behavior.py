"""Dog behavior asks with a specific trigger: barking at people passing the window or the door, and
whether shelter dogs are harder to train. Barking with no named trigger stays pets.dogs.barking
(dog_behavior.py); a rescue dog's first weeks are pets.dogs.rescue_first_weeks (dog_life.py)."""

from .words import DOG, NOT_DOG, OTHER_PETS

ENTRIES = [
    {"id": "pets.dogs.window_barking",
     "any": ["window", "windows", "walks past", "walks by", "walk past", "walk by", "walking past", "walking by",
             "passes by", "goes by", "passersby", "passers by", "people walking", "mailman", "mail carrier",
             "postman", "delivery", "doorbell", "door bell", "knock", "knocks", "knocking", "the door", "front door",
             "through the fence", "the fence"],
     "also": [DOG, ["bark", "barks", "barking", "barked", "yap*", "howl*", "goes crazy", "goes nuts", "loses it",
                    "loses his mind", "loses her mind"]],
     "not": NOT_DOG + OTHER_PETS + ["bark collar*", "tree bark", "car window*", "car windows", "in the car",
                                    "when i leave", "when i am gone", "alone", "separation", "at night", "crate"],
     "answers": ["That is alert barking, and every passer-by who then walks away rewards it, so start by blocking the "
                 "view: frosted window film on the lower panes, closed blinds, or moving the couch your dog watches "
                 "from. Then teach a calm 'quiet': after a bark or two, say it once, toss a treat away from the "
                 "window the moment the barking stops, and pay for glances at you when people pass. Daily walks and a "
                 "long chew cut the boredom behind it."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.dogs.shelter_training",
     "any": ["harder to train", "hard to train", "harder to house train", "easy to train", "easier to train",
             "trainable", "difficult to train", "train a rescue", "train a shelter", "training a rescue",
             "training a shelter", "baggage", "behavior problems", "behaviour problems", "behavioral issues",
             "behavioural issues"],
     "also": [["shelter", "shelters", "rescue", "rescues", "rescued", "adopted", "adopt", "adopting", "pound",
               "secondhand", "second hand", "rehomed"]],
     "not": NOT_DOG + OTHER_PETS + ["cat", "cats", "kitten*", "volunteer*"],
     "answers": ["Not usually: shelter dogs learn as well as any other dog, and many adults arrive already "
                 "house-trained and past the chewing phase. Some need a few weeks to settle and may bring habits or "
                 "fears from their past, so start with short, reward-based sessions and a steady routine, ask the "
                 "shelter what they know about the dog, and bring in a positive trainer for anything like "
                 "reactivity or guarding."],
     "ask": "",
     "weight": 0.1},
]
