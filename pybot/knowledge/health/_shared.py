"""Word lists and helpers shared by the health knowledge files (no ENTRIES here, so the knowledge
module skips it).

STRESSED is an `also` group: the user feels stressed, anxious or on edge; STRESS_WORDS is the
strict form for entries whose own triggers are common words (a trip, plants, a headache). OTHER_SENSE is a `not`
list for stress in its other senses ("which syllable is stressed", "a stress fracture").
PETS and KIDS keep advice written for the user away from messages about a pet's or a child's
nerves, which have entries of their own (pets.dogs.anxiety, family.*).
"""

STRESSED = ["stress", "stressed", "stressful", "stressing", "stressed out", "overwhelm*", "anxious", "anxiety",
            "nervous", "worried", "worrying", "tense", "on edge", "panic*", "burned out", "burnt out", "burnout",
            "frazzled", "wound up", "uptight", "freaking out", "freak out", "upset"]

# STRESSED without worried, nervous, upset and panic: "I'm worried about the rain" or "nervous about my
# flight" is not a stressed user asking for a way to de-stress, so method and effect entries gate on this.
STRESS_WORDS = ["stress", "stressed", "stressful", "stressing", "stressed out", "overwhelm*", "anxious", "anxiety",
                "tense", "on edge", "burned out", "burnt out", "burnout", "frazzled", "wound up", "uptight"]

MEDITATE = ["meditat*", "mindfulness"]

SLEEP = ["sleep", "sleeping", "asleep", "insomnia", "bedtime", "before bed", "in bed", "at night", "fall asleep",
         "falling asleep", "nap", "naps"]

OTHER_SENSE = ["syllable*", "stress fracture*", "stress test*", "tensile", "stress and strain", "load bearing",
               "pronounc*"]

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "horse", "horses",
        "bird", "parrot", "rabbit", "hamster", "dog's", "cat's", "pet's", "puppy's", "kitten's", "kitty", "kitties",
        "bunny", "bunnies", "rabbits", "hamsters", "parrots", "guinea pig*", "gerbil*", "ferret*", "chinchilla*",
        "budgie*", "parakeet*", "cockatiel*"]

KIDS = ["my son", "my daughter", "my child", "my kid", "my kids", "my children", "my toddler", "my baby",
        "my teen", "my teenager", "toddler", "baby", "babies", "my students", "my class"]


# A child is the patient: whole words, possessives included ("my son's nose"), for answers that
# change for children (no honey under 1, children's doses, when to call the doctor).
CHILDREN = ["son", "son's", "daughter", "daughter's", "kid", "kids", "kid's", "child", "child's", "children",
            "toddler", "toddler's", "baby", "baby's", "little one", "little brother", "little sister", "nephew",
            "niece", "grandson", "granddaughter", "boy", "girl"]


def is_yesno(turn):
    """A yes/no ask ("does meditation really work?"), so the answer can open with "Yes"."""
    return turn.qtype == "yesno"


def is_verdict_ask(turn):
    """A yes/no ask, or "do you think X would help?", which parses as an opinion but wants a verdict."""
    if turn.qtype == "yesno":
        return True
    return (turn.qtype == "opinion" and " do you think " in turn.padded
            and not turn.wordset & {"what", "which", "how", "why", "where", "who"})


def has(turn, *phrases):
    """True when any phrase is in the normalized message as whole words."""
    return any((" " + p + " ") in turn.padded for p in phrases)
