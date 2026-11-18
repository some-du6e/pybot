"""Cousins beyond the definition: the kinds of cousin (first, second, once removed) and whether
cousins are close in age. "What is a cousin?" stays in the glossary (pybot/glossary/home_life.py);
cousin activities and staying close are in family/lists.py and family/relatives.py."""

_COUSIN = ["cousin", "cousins", "cousin's"]
_COUSIN_NOT = ["activit*", "games", "gift*", "marry*", "marri*", "wedding*", "date", "dating", "fight*", "argu*",
               "visit*", "sleepover*", "party", "parties", "babysit*", "jealous*", "bully*", "mean to"]

ENTRIES = [
    {"id": "family.cousins.kinds",
     "any": _COUSIN,
     "also": [["types of", "kinds of", "how many kinds", "how many types", "what kinds", "what types",
               "different kinds", "different types", "kinds are there", "types are there", "second cousin*",
               "third cousin*", "once removed", "twice removed", "first cousin*", "degrees of", "levels of"]],
     "not": _COUSIN_NOT,
     "answers": ["Your first cousins are your aunts' and uncles' children, since you share grandparents. Second "
                 "cousins share great-grandparents (they're your parents' cousins' kids), third cousins share "
                 "great-great-grandparents, and so on. 'Removed' means a generation apart: your parent's first "
                 "cousin, or your first cousin's child, is your first cousin once removed."]},
    {"id": "family.cousins.ages",
     "any": ["same age", "older than me", "younger than me", "much older", "much younger", "age gap",
             "age difference", "years older", "years younger", "be older", "be younger"],
     "also": [_COUSIN],
     "not": _COUSIN_NOT + ["how do i", "how can i", "get along", "connect", "bond*"],
     "answers": ["No, cousins can be any age. They're your aunts' and uncles' children, so their ages depend on "
                 "when those relatives had kids: a cousin might be born the same year as you, be 20 years older, or "
                 "still be a baby. In big families it's common for an older cousin to be closer in age to your "
                 "parents than to you."]},
]
