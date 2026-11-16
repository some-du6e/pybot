"""Helpers shared by the cooking knowledge files (no ENTRIES here, so the knowledge module skips it).

NOT_FOOD_FOR is a `not` list for messages about feeding pets, babies or pregnancy: "can dogs eat
boiled eggs?" is a Pets question, not a cooking one.
"""

NOT_FOOD_FOR = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets",
                "parrot", "hamster", "rabbit", "my baby", "a baby", "babies", "baby food", "toddler",
                "infant", "infants", "pregnant", "pregnancy"]


# Asks for dish ideas, kinds or side dishes: a technique answer ("simmer it for 2 hours") does not fit them.
IDEA_ASKS = ["suggestions", "suggest", "ideas", "kinds", "types", "what kind", "popular", "side", "sides",
             "side dish", "side dishes", "serve with", "goes with"]


def is_yesno(turn):
    """True when the ask is a yes/no question ("can I...?", "is it ok to...?"), so the answer
    can open with "Yes," before it explains."""
    return turn.qtype == "yesno"


def has(turn, words):
    """True when any of the single words appears in the message."""
    return bool(turn.wordset & frozenset(words))
