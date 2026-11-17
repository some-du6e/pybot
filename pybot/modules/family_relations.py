"""Family relations worked out from the user's own words.

Birth order: "I've got a big sister and two little brothers, where do I fall?", "I have three older
sisters. Am I the youngest?" Relatives: "What do you call your mother's sister's son?", "What is my
cousin's son to me?", "How am I related to the daughter of my great-uncle?" Each relative is a path of
steps up to a common ancestor and down again, so any chain of parents, siblings, children and spouses
gets its name, cousins with their degree and removal included.
"""

import re

from ..core.types import Candidate

# ---- birth order
_COUNT = {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "1": 1, "2": 2, "3": 3,
          "4": 4, "5": 5, "6": 6}
_SIB_RX = re.compile(r"\b(a|an|one|two|three|four|five|six|[1-6]) (older|elder|big|younger|little|baby) "
                     r"(brothers?|sisters?|siblings?)\b")
_BARE_RX = re.compile(r"\b(older|elder|big|younger|little|baby) (brothers?|sisters?|siblings?)\b")
_ORDER_ASK = re.compile(r"\b(?:birth order|middle child|am i (?:the |a )?(?:oldest|youngest|middle|eldest|firstborn|"
                        r"first born|baby of the family|middle one)|where (?:do|am) i (?:fall|fit|rank|stand|come)|"
                        r"what (?:position|number|place) am i|which child am i|order of birth)\b")
_TRAITS = {
    "middle": "Middle children are often described as easygoing peacemakers, though research finds birth order "
              "has only small effects on personality.",
    "oldest": "Firstborns are often described as responsible and driven, though research finds birth order has "
              "only small effects on personality.",
    "youngest": "Youngest children are often described as outgoing and fun-loving, though research finds birth "
                "order has only small effects on personality.",
}
_NUM = {1: "", 2: "two ", 3: "three ", 4: "four ", 5: "five ", 6: "six "}


def _group(items, side):
    """[("brother", 1), ("sister", 2)] -> "your older brother and two older sisters"."""
    parts = []
    for noun, n in items:
        parts.append("%s%s %s%s" % (_NUM.get(n, "%d " % n), side, noun, "s" if n > 1 else ""))
    return "your " + " and ".join(parts)


def _siblings(text):
    older, younger = [], []
    taken = []
    for m in _SIB_RX.finditer(text):
        n, side, noun = _COUNT[m.group(1)], m.group(2), m.group(3).rstrip("s")
        (older if side in ("older", "elder", "big") else younger).append((noun, n))
        taken.append(m.span())
    for m in _BARE_RX.finditer(text):
        if any(a <= m.start() < b for a, b in taken):
            continue
        side, noun = m.group(1), m.group(2)
        n = 2 if noun.endswith("s") else 1
        (older if side in ("older", "elder", "big") else younger).append((noun.rstrip("s"), n))
    return older, younger


def birth_order(text):
    if not _ORDER_ASK.search(text):
        return None
    older, younger = _siblings(text)
    if not older and not younger:
        return None
    if older and younger:
        pos, order = "middle", "%s first, then you, then %s" % (_group(older, "older"), _group(younger, "younger"))
        verdict = "you're a middle child"
    elif older:
        pos, order = "youngest", "%s first, then you" % _group(older, "older")
        verdict = "you're the youngest, the baby of the family"
    else:
        pos, order = "oldest", "you first, then %s" % _group(younger, "younger")
        verdict = "you're the oldest, the firstborn"
    lead = ""
    m = re.search(r"\bam i (?:the |a )?(oldest|youngest|middle|eldest|firstborn|first born)\b", text)
    if m:
        asked = {"eldest": "oldest", "firstborn": "oldest", "first born": "oldest"}.get(m.group(1), m.group(1))
        lead = "Yes. " if asked == pos else "No. "
    return "%sFrom what you've said, the birth order is %s, so %s. %s" % (lead, order, verdict, _TRAITS[pos])


# ---- relatives as paths: up to a common ancestor, then down
_STEPS = {
    "mother": [("up", "f")], "mom": [("up", "f")], "mum": [("up", "f")], "mommy": [("up", "f")],
    "father": [("up", "m")], "dad": [("up", "m")], "daddy": [("up", "m")], "parent": [("up", "n")],
    "brother": [("sib", "m")], "sister": [("sib", "f")], "sibling": [("sib", "n")],
    "son": [("down", "m")], "daughter": [("down", "f")], "child": [("down", "n")], "kid": [("down", "n")],
    "grandmother": [("up", "n"), ("up", "f")], "grandma": [("up", "n"), ("up", "f")],
    "grandfather": [("up", "n"), ("up", "m")], "grandpa": [("up", "n"), ("up", "m")],
    "grandparent": [("up", "n"), ("up", "n")],
    "grandson": [("down", "n"), ("down", "m")], "granddaughter": [("down", "n"), ("down", "f")],
    "grandchild": [("down", "n"), ("down", "n")],
    "aunt": [("up", "n"), ("sib", "f")], "uncle": [("up", "n"), ("sib", "m")],
    "niece": [("sib", "n"), ("down", "f")], "nephew": [("sib", "n"), ("down", "m")],
    "cousin": [("up", "n"), ("sib", "n"), ("down", "n")],
    "husband": [("spouse", "m")], "wife": [("spouse", "f")], "spouse": [("spouse", "n")],
}
_WORD = "|".join(sorted(_STEPS, key=len, reverse=True))
_CHAIN = re.compile(r"\b(?:my|your) ((?:great )*(?:" + _WORD + r")(?:'s (?:great )*(?:" + _WORD + r"))+)"
                    r"(?= to me| called| in relation| is to me| ?\?|$)")
_OF_CHAIN = re.compile(r"\bthe ((?:great )*(?:" + _WORD + r")) of my ((?:great )*(?:" + _WORD + r"))\b")
_REL_ASK = re.compile(r"\b(?:what do you call|what would you call|what is|who is|how am i related|how are we related|"
                      r"what relation|what am i to|related to me|what kind of relative|to me)\b")
_ORD = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth"}
_TIMES = {1: "once", 2: "twice", 3: "three times"}


_ANCESTOR_SIDE = ("grandmother", "grandma", "grandfather", "grandpa", "grandparent", "aunt", "uncle")
_DESCENDANT_SIDE = ("grandson", "granddaughter", "grandchild", "niece", "nephew")


def _steps(word):
    """The steps one word stands for; each "great" adds a generation on the far side."""
    greats = word.count("great ")
    base = word.replace("great ", "")
    steps = list(_STEPS[base])
    if not greats:
        return steps
    if base in _ANCESTOR_SIDE:
        return [("up", "n")] * greats + steps
    if base in _DESCENDANT_SIDE:
        return steps[:-1] + [("down", "n")] * greats + steps[-1:]
    return None


def _walk(words):
    """Apply the steps; return (up, down, gender, spouse_first, spouse_last, direct) or None. `direct` is set
    when the last step goes down right after an up: a grandfather's son may be your own father."""
    up = down = 0
    gender = "n"
    spouse_first = spouse_last = False
    all_steps = []
    for w in words:
        s = _steps(w)
        if s is None:
            return None
        all_steps.extend(s)
    for i, (kind, g) in enumerate(all_steps):
        gender = g
        if kind == "up":
            if down:
                down -= 1
            else:
                up += 1
        elif kind == "sib":
            if not down:
                up += 1
                down = 1
        elif kind == "down":
            down += 1
        elif kind == "spouse":
            if i == 0:
                spouse_first = True
            elif i == len(all_steps) - 1:
                spouse_last = True
            else:
                return None
    direct = len(all_steps) >= 2 and all_steps[-1][0] == "down" and all_steps[-2][0] == "up"
    return up, down, gender, spouse_first, spouse_last, direct


def _pick(gender, male, female, neutral):
    return male if gender == "m" else female if gender == "f" else neutral


def _blood_name(up, down, g):
    if up == 0 and down == 0:
        return None
    if down == 0:
        base = _pick(g, "father", "mother", "parent")
        if up == 1:
            return base
        return "great-" * (up - 2) + "grand" + base
    if up == 0:
        base = _pick(g, "son", "daughter", "child")
        if down == 1:
            return base
        return "great-" * (down - 2) + "grand" + base
    if up == 1 and down == 1:
        return _pick(g, "brother", "sister", "sibling")
    if up == 1:
        base = _pick(g, "nephew", "niece", "niece or nephew")
        return "great-" * (down - 2) + base
    if down == 1:
        base = _pick(g, "uncle", "aunt", "aunt or uncle")
        return "great-" * (up - 2) + base
    degree, removed = min(up, down) - 1, abs(up - down)
    name = "%s cousin" % _ORD.get(degree, "%dth" % degree)
    if removed:
        name += " %s removed" % _TIMES.get(removed, "%d times" % removed)
    return name


_WHY = {
    "first cousin": "the child of your aunt or uncle",
    "second cousin": "you share a set of great-grandparents",
    "first cousin once removed": ("you're one generation apart, which is what 'removed' counts, and in everyday "
                                  "life most families just say cousin"),
}


def relation(text):
    if not _REL_ASK.search(text):
        return None
    m = _CHAIN.search(text)
    if m:
        chain = m.group(1)
        words = chain.split("'s ")
        said = "Your " + chain.replace("great ", "great-")
    else:
        m = _OF_CHAIN.search(text)
        if not m:
            return None
        words = [m.group(2), m.group(1)]
        said = ("The %s of your %s" % (m.group(1), m.group(2))).replace("great ", "great-")
    if any("step" in w for w in words):
        return None
    walked = _walk(words)
    if walked is None:
        return None
    up, down, g, spouse_first, spouse_last, direct = walked
    if spouse_first or spouse_last:
        name = _in_law(up, down, g, spouse_first)
        if not name:
            return None
        return "%s is your %s." % (said, name)
    name = _blood_name(up, down, g)
    if not name:
        return None
    why = _WHY.get(name, "")
    if name in ("niece", "nephew", "niece or nephew"):
        why = "your sibling's child, which makes you their aunt or uncle"
    elif name in ("aunt", "uncle", "aunt or uncle"):
        why = "your parent's sibling, which makes you their niece or nephew"
    elif name.endswith("removed") and not why:
        why = "'removed' counts the generations between you"
    if direct and up >= 1 and down == 1:
        own = "you" if up == 1 else "your own " + _blood_name(up - 1, 0, g)
        return "%s is your %s, or %s." % (said, name, own)
    return "%s is your %s%s." % (said, name, (": " + why) if why else "")


def _in_law(up, down, g, spouse_first):
    if spouse_first:
        if (up, down) == (1, 0):
            return _pick(g, "father-in-law", "mother-in-law", "parent-in-law")
        if (up, down) == (1, 1):
            return _pick(g, "brother-in-law", "sister-in-law", "sibling-in-law")
        if (up, down) == (1, 2):
            return _pick(g, "nephew", "niece", "niece or nephew") + " by marriage"
        if (up, down) == (2, 1):
            return _pick(g, "uncle", "aunt", "aunt or uncle") + " by marriage"
        return None
    if (up, down) == (1, 1):
        return _pick(g, "brother-in-law", "sister-in-law", "sibling-in-law")
    if (up, down) == (0, 1):
        return _pick(g, "son-in-law", "daughter-in-law", "child-in-law")
    if (up, down) == (2, 1):
        return _pick(g, "uncle", "aunt", "aunt or uncle") + " by marriage"
    return None


class FamilyRelations(object):
    name = "family_relations"
    keywords = frozenset("""birth order middle oldest youngest eldest firstborn mother's father's mom's dad's
        brother's sister's son's daughter's aunt's uncle's cousin's grandmother's grandfather's grandma's grandpa's
        niece's nephew's husband's wife's parent's sibling's child's grandparent's mum's related relation
        call""".split())
    priority = 3

    def propose(self, turn, ctx):
        text = turn.text
        reply = birth_order(text)
        note = "family_relations.birth_order"
        if reply is None:
            reply = relation(text)
            note = "family_relations.relative"
        if not reply:
            return []
        return [Candidate(reply, 0.9, self.name, note)]


MODULE = FamilyRelations()
