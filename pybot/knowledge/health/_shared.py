"""Word lists and helpers shared by the health knowledge files (no ENTRIES here, so the knowledge
module skips it).

STRESSED is an `also` group: the user feels stressed, anxious or on edge. OTHER_SENSE is a `not`
list for stress in its other senses ("which syllable is stressed", "a stress fracture").
PETS and KIDS keep advice written for the user away from messages about a pet's or a child's
nerves, which have entries of their own (pets.dogs.anxiety, family.*).
"""

STRESSED = ["stress", "stressed", "stressful", "stressing", "stressed out", "overwhelm*", "anxious", "anxiety",
            "nervous", "worried", "worrying", "tense", "on edge", "panic*", "burned out", "burnt out", "burnout",
            "frazzled", "wound up", "uptight", "freaking out", "freak out", "upset"]

MEDITATE = ["meditat*", "mindfulness"]

SLEEP = ["sleep", "sleeping", "asleep", "insomnia", "bedtime", "before bed", "in bed", "at night", "fall asleep",
         "falling asleep", "nap", "naps"]

OTHER_SENSE = ["syllable*", "stress fracture*", "stress test*", "tensile", "stress and strain", "load bearing",
               "pronounc*"]

PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "horse", "horses",
        "bird", "parrot", "rabbit", "hamster"]

KIDS = ["my son", "my daughter", "my child", "my kid", "my kids", "my children", "my toddler", "my baby",
        "my teen", "my teenager", "toddler", "baby", "babies", "my students", "my class"]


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
