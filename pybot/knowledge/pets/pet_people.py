"""Asks about people and animals rather than caring for one's own pet: a child (or adult) who is
scared of dogs, volunteering at an animal shelter, therapy animals and emotional support animals.
Before these, "My kid is scared of dogs" got the pets.fear row (calming a frightened pet), shelter
volunteering got pets.choosing (which pet to get) and "What animals make good therapy pets?" got
health.therapy (seeing a therapist)."""

from .words import NOT_DOG

_KIDS = ("my son", "my daughter", "my child", "my kid", "my kids", "my children", "my toddler", "our son",
         "our daughter", "our kids", "our children", "kid", "kids", "child", "children", "toddler", "grandson",
         "granddaughter", "nephew", "niece")


def _scared(turn, ctx):
    words = " %s " % turn.text
    if any(" %s " % k in words for k in _KIDS):
        return ("Let your child set the pace: start with books and videos about friendly dogs, then watch calm dogs "
                "from a distance, and later meet one gentle, trusted dog that's on a leash or lying down. Teach them to "
                "ask the owner first, let the dog sniff a closed hand and stroke its shoulder rather than its head. "
                "Never force a meeting, and praise every brave step.")
    return ("Take it slowly: learn the signs of a relaxed dog (loose body, soft eyes, a wag at hip height) so dogs feel "
            "more predictable, then spend short, calm time near a friend's gentle dog, at a distance you choose. If an "
            "unknown dog comes close, stand still with your arms in and look away. For a strong fear, a therapist can "
            "help with gradual exposure, which works well for animal phobias.")


ENTRIES = [
    {"id": "pets.people.scared_of_dogs",
     "any": ["scared of dogs", "afraid of dogs", "fear of dogs", "frightened of dogs", "terrified of dogs",
             "scared of the dog", "afraid of the dog", "scared of our dog", "afraid of our dog", "scared of big dogs",
             "afraid of big dogs", "nervous around dogs", "anxious around dogs", "phobia of dogs", "dog phobia",
             "cynophobia"],
     "not": NOT_DOG + ["my dog is scared", "my dog is afraid", "our dog is scared", "our dog is afraid",
                       "my dog gets scared", "puppy is scared", "puppy is afraid"],
     "answers": [_scared],
     "ask": "How old are they, and has something happened with a dog before?"},
    {"id": "pets.people.shelter_volunteer",
     "any": ["volunteer*"],
     "also": [["animal shelter*", "shelter", "shelters", "rescue", "rescues", "humane society", "spca", "aspca",
               "animal*", "dog", "dogs", "cat", "cats", "pets", "kennel*", "sanctuary", "sanctuaries"]],
     "not": NOT_DOG + ["homeless shelter*", "food bank*", "soup kitchen*", "women's shelter*", "fire*", "hospital*"],
     "weight": 0.1,
     "answers": ["Most shelters ask volunteers to fill out an application, attend an orientation and commit to a "
                 "regular shift, often weekly, and many need you to be 16 or 18, or younger with a parent. Typical jobs "
                 "are walking dogs, socializing cats, cleaning kennels, laundry, helping at adoption events and "
                 "fostering animals at home. Expect some messy work and a few sad days, but it's very rewarding."],
     "ask": "Are you more drawn to dogs, cats, or helping wherever you're needed?"},
    {"id": "pets.people.therapy_animals",
     "any": ["therapy pet*", "therapy animal*", "therapy dog*", "therapy cat*", "pet therapy", "animal therapy",
             "animal assisted therapy"],
     "not": NOT_DOG + ["emotional support"],
     "answers": ["Dogs are the most common therapy animals, especially calm, people-loving breeds like Labradors, "
                 "golden retrievers and Cavalier King Charles spaniels, but cats, rabbits, guinea pigs and miniature "
                 "horses work too. Temperament matters more than breed: a therapy pet must stay relaxed with "
                 "strangers, noise and handling, and groups like Pet Partners test and register therapy teams."],
     "ask": ""},
    {"id": "pets.people.emotional_support",
     "any": ["emotional support animal*", "emotional support dog*", "emotional support cat*", "emotional support pet*",
             "esa letter*"],
     "not": NOT_DOG,
     "answers": ["To have an emotional support animal, you need a letter from a licensed mental health professional "
                 "who is treating you, like a therapist or doctor, saying the animal helps with a mental health "
                 "condition. In the US it lets you keep the animal in housing with no-pet rules, but airlines now only "
                 "have to accept trained service dogs. Skip sites selling instant ESA certificates or registrations, "
                 "which carry no legal weight."],
     "ask": ""},
]
