"""Trigger words shared by the family knowledge files (this file has no ENTRIES).

normalize() keeps a possessive attached ("my grandma's birthday"), so each group also lists the
"'s" form of its singular words.
"""


def poss(words):
    """The words plus the possessive of each one that does not end in s."""
    return list(words) + [w + "'s" for w in words if not w.endswith("s")]


KIDS = poss(["kid", "kids", "child", "children", "toddler", "toddlers", "son", "sons", "daughter", "daughters",
             "teen", "teens", "teenager", "teenagers", "tween", "tweens", "preschooler", "preschoolers",
             "little one", "little ones", "baby", "babies", "year old", "years old", "year olds"])
PARENTS = poss(["parent", "parents", "mom", "mum", "mother", "mommy", "mama", "dad", "father", "daddy", "papa",
                "folks"])
GRAND = poss(["grandparent", "grandparents", "grandma", "grandmas", "grandpa", "grandpas", "grandmother",
              "grandmothers", "grandfather", "grandfathers", "granny", "grannie", "nana", "gran", "grandad",
              "granddad", "grandaddy", "granddaddy", "gramps", "grammy", "nonna", "nonno", "abuela", "abuelo",
              "abuelos", "oma", "opa", "great grandparents", "great grandma", "great grandpa"])
GRANDKIDS = poss(["grandkid", "grandkids", "grandchild", "grandchildren", "grandson", "grandsons",
                  "granddaughter", "granddaughters", "grandbaby", "grandbabies"])
SIB = poss(["sibling", "siblings", "brother", "brothers", "sister", "sisters", "sis", "twin", "twins",
            "half brother", "half sister"])
STEP = poss(["stepdad", "stepfather", "stepmom", "stepmother", "step dad", "step father", "step mom",
             "step mother", "stepparent", "stepparents", "step parent", "step parents", "stepbrother",
             "stepsister", "step brother", "step sister", "stepkid", "stepkids", "step kids", "stepchild",
             "stepchildren", "step children", "stepson", "stepdaughter", "step son", "step daughter"])
INLAW = poss(["in law", "in laws", "mother in law", "father in law", "sister in law", "brother in law"])
RELATIVES = poss(["aunt", "aunts", "auntie", "aunty", "uncle", "uncles", "cousin", "cousins", "niece", "nieces",
                  "nephew", "nephews", "relative", "relatives", "godmother", "godfather", "godparent",
                  "godparents", "family member", "family members", "extended family"])
PARTNER = poss(["husband", "wife", "partner", "spouse", "boyfriend", "girlfriend", "fiance", "fiancee"])
# Anyone in the family except the user's own children.
FAMILY = PARENTS + GRAND + SIB + STEP + INLAW + RELATIVES + poss(["family", "families"])
