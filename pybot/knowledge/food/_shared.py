"""Word lists and helpers shared by the food knowledge files (no ENTRIES here, so the knowledge
module skips this file).

PICKS turns a food word into an ask for names, picks or ideas ("popular cakes", "a good breakfast",
"any juice options", "what do you recommend"). HOWTO marks how-to and problem asks, which belong to
the cooking files (times, temperatures, fixes), so list entries put it in their `not`.
"""

from ..cooking._shared import NOT_FOOD_FOR as _NOT_FOOD_FOR, has  # noqa: F401  (re-exported for the food files)

# Feeding pets, babies or pregnancy is not a food-ideas ask; "a baby shower" still is.
NOT_FOOD_FOR = [w for w in _NOT_FOOD_FOR if w != "a baby"] + ["feed a baby", "give a baby", "for my baby",
                                                               "baby led", "weaning"]

PICKS = ["popular", "common", "famous", "well known", "classic", "classics", "traditional", "typical", "authentic",
         "favorite", "favorites", "favourite", "favourites", "fav", "fave", "best", "good", "great", "nice", "tasty",
         "delicious", "yummy", "top", "type", "types", "kind", "kinds", "sort", "sorts", "variety", "varieties",
         "option", "options", "idea", "ideas", "inspiration", "suggest*", "recommend*", "example", "examples",
         "choice", "choices", "go to", "must try", "should i try", "worth trying", "new", "different",
         "what are some", "what are the", "do you know any", "are there any", "know any", "have any", "any good",
         "list", "name some", "which", "what should i", "what can i", "what could i", "what would you",
         "what do you", "what is a", "what is the most", "what is your"]

HOWTO = ["how do i", "how to", "how can i", "how should i", "how do you", "how long", "how much", "how many", "why",
         "temperature", "substitute", "substitutes", "instead of", "store", "storing", "keep fresh", "freeze",
         "freezing", "reheat", "go bad", "expire", "expired", "allergy", "allergic", "calories"]

# Words for what a message is about, used by entries that pick a variant of their answer.
HEALTHY = ("healthy", "healthier", "healthiest", "nutritious", "low calorie", "low sugar", "less sugar", "guilt free",
           "light", "lighter", "diet", "weight", "lose weight", "clean eating", "good for me", "good for you")
QUICK = ("quick", "quickly", "easy", "easiest", "simple", "fast", "last minute", "lazy", "in a hurry", "busy",
         "no time", "minutes", "effortless", "beginner", "beginners")
KIDS = ("kid", "kids", "child", "children", "toddler", "toddlers", "son", "daughter", "picky eater", "picky eaters",
        "lunchbox", "lunch box")


def first(turn, table, default):
    """Text of the first (phrases, text) row with a phrase in the message, else `default`.
    Phrases are normalized ("do not", lowercase) and matched as whole words."""
    for phrases, text in table:
        if any(turn.has(p) for p in phrases):
            return text
    return default
