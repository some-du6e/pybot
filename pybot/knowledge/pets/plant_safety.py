"""Plants and flowers for a home with a cat or a dog (task #941).

Houseplant picks for a home with a leaf-chewing cat got the easy-houseplant list, peace lily and
philodendron included, both toxic to cats, and flowers for a friend's cat household got cat
companionship. The row needs a plant word and a pet word, and its answer names
the pet first, then safe picks and the ones to skip. Toxicity follows the ASPCA plant lists.
Stopping a pet from digging or chewing, a pet that already ate a plant, and plant care asks stay
with their own entries.
"""

PETS = ["cat", "cats", "kitten", "kittens", "kitty", "dog", "dogs", "puppy", "puppies", "pup", "pet", "pets",
        "pet safe", "pet friendly", "cat safe", "dog safe", "cat friendly", "dog friendly"]

_CAT = frozenset(("cat", "cats", "kitten", "kittens", "kitty"))
_DOG = frozenset(("dog", "dogs", "puppy", "puppies", "pup"))
_BOUQUET = frozenset(("bouquet", "bouquets", "vase", "florist", "send", "sending", "gift", "gifts", "arrangement",
                      "arrangements", "valentine", "valentines", "bring", "bringing", "give", "giving"))
_GARDEN = frozenset(("garden", "gardens", "yard", "backyard", "outside", "outdoor", "outdoors", "beds", "border",
                     "borders", "patio"))

_SAFE_INDOOR = ("spider plants, Boston ferns, calatheas and prayer plants, parlor and areca palms, peperomia, "
                "African violets and haworthia")
_SKIP_INDOOR = {
    "cat": "lilies (even a little pollen can cause kidney failure), pothos, philodendron, peace lily, monstera, "
           "aloe, jade and snake plants",
    "dog": "sago palm (often fatal), aloe, jade, pothos, philodendron, dieffenbachia, monstera and snake plants",
    "pet": "lilies (deadly to cats), sago palm, pothos, philodendron, peace lily, monstera, aloe, jade and snake "
           "plants",
}


def _pet(words):
    cat, dog = not _CAT.isdisjoint(words), not _DOG.isdisjoint(words)
    if cat and not dog:
        return "cat"
    if dog and not cat:
        return "dog"
    return "pet"


def _lead(pet):
    return {"cat": "With a cat around, ", "dog": "With a dog around, ", "pet": "With pets around, "}[pet]


def _plants(turn, ctx):
    words = turn.wordset
    pet = _pet(words)
    flowers = not words.isdisjoint(("flower", "flowers", "bouquet", "bouquets", "roses", "blooms"))
    if flowers and not words.isdisjoint(_BOUQUET) and words.isdisjoint(("plant", "grow", "growing", "seed", "seeds")):
        if pet == "dog":
            return ("With a dog around, roses, sunflowers, orchids, gerbera daisies and snapdragons are safe picks "
                    "for a bouquet. Skip tulips, daffodils, chrysanthemums and lily of the valley, which can make "
                    "dogs sick if they chew the stems or drink the vase water.")
        return (_lead(pet) + "skip lilies, which are deadly to cats even from the pollen or the vase water, along "
                "with tulips, daffodils and chrysanthemums. Roses, sunflowers, orchids, gerbera daisies and "
                "snapdragons are safe picks for the bouquet.")
    if not words.isdisjoint(_GARDEN):
        skip = "true lilies and daylilies, foxglove" if pet != "dog" else "foxglove"
        tail = ", so plant them where a digging dog can't reach" if pet == "dog" else ""
        return (_lead(pet) + "plant safe flowers like sunflowers, snapdragons, zinnias, petunias, roses and "
                "calendula. Skip " + skip + ", lily of the valley, azaleas, oleander and spring bulbs like tulips "
                "and daffodils, whose bulbs are the most toxic part" + tail + ".")
    extra = ", plus a pot of cat grass to give her something safe to chew" if pet == "cat" else ""
    return (_lead(pet) + "pick pet-safe houseplants like " + _SAFE_INDOOR + extra + ". Skip " + _SKIP_INDOOR[pet]
            + ", which are toxic if chewed.")


ENTRIES = [
    {"id": "pets.plants.safe_picks",
     "any": ["houseplant", "houseplants", "house plant", "house plants", "indoor plant", "indoor plants", "plant",
             "plants", "flower", "flowers", "bouquet", "bouquets", "succulent", "succulents", "greenery",
             "flower bed", "flower beds"],
     "also": [PETS],
     "not": ["ate", "eaten", "swallow*", "ate my", "eating my", "eat my", "chewed on my", "stop", "away from",
             "out of my", "keep out", "keeps digging", "dig up", "digging up", "dug up", "knock*", "pee*", "poop*",
             "litter", "vomit*", "threw up", "throw up", "throwing up", "sick", "vet", "vets", "food", "foods",
             "plant based", "flea*", "tick*", "repel*", "allerg*", "water", "watering", "how often", "repot*",
             "fertiliz*", "prune*", "pruning", "propagat*", "artificial", "fake", "insurance", "sitter",
             "dying", "died", "dead", "wilting", "yellow*", "brown*", "lawn"],
     "weight": 0.2,
     "answers": [_plants],
     "ask": ""},
]
