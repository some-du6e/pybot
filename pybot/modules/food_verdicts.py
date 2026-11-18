"""Is this food healthy? "Are eggs good for you?", "Is pasta bad for you?", "I love cheese, but is it
bad for me?", "How healthy is sushi?", "What's the healthiest bread?", "I heard bananas are fattening.
Is that true?"

The food must be the thing the ask calls healthy or bad. "A healthy breakfast with eggs" (eggs are
not judged), "Is brown rice healthier than white rice?" (a comparison, for the compare module) and
freshness asks ("are my eggs still good?") stay quiet, and so do messages about pets, babies,
pregnancy or a medical condition, where the general verdict may not hold.

The reply opens with the verdict for a yes/no ask, worded for its polarity ("Yes, eggs are..." to
"Are eggs healthy?", "No, eggs are..." to "Are eggs bad for you?"), then gives the numbers. Food
rows live in pybot/knowledge/food/verdict_foods.py.
"""

import re

from ..core.types import Candidate
from ..knowledge.food.nutrient_amounts import AMOUNTS, UNITS
from ..knowledge.food.verdict_foods import FOODS, OPENERS, SWAPS

# A verdict on the food asked about ("Is salmon good for you?") outranks topical entries that matched
# one of its words ("good for" in a fridge-life entry); a pick or overview ("the healthiest bread") is a
# specific answer too, but leaves room for the list and glossary modules' exact matches.
SCORE = 0.8
SCORE_OPEN = 0.72

_LEAD = r"(?:eating |drinking |having )?(?:a |an |the |some |too much |lots of |a lot of )?"
_ADV = r"(?:(?:actually|really|even|very|that|too|considered|truly|generally|always|so|all that) )*"
_TARGET = (r"(?:you|me|us|your health|my health|health|your body|my body|the body|your heart|my heart|"
           r"the heart|weight loss|losing weight|a diet|dieting|people|adults)")
_POS = (r"(?:healthy|nutritious|good for " + _TARGET + r"|a (?:healthy|good|nutritious) (?:food|snack|choice|"
        r"option|breakfast|lunch|dinner|meal|drink|treat|dessert|protein|source of protein)|healthy to eat|"
        r"healthy to drink|a superfood|a health food|okay for " + _TARGET + r"|good for weight loss)")
_NEG = (r"(?:unhealthy|bad for " + _TARGET + r"|fattening|junk food|harmful|bad to eat|bad to drink|"
        r"that bad|so bad|really bad)")
_BOTH = r"(?:good or bad(?: for " + _TARGET + r")?|healthy or (?:not|unhealthy))"

# Words that put the message outside a general verdict: feeding animals or babies, pregnancy, a
# medical condition, or freshness and storage (food safety asks belong to the cooking files).
_SKIP = re.compile(
    r"\b(?:dogs?|cats?|puppy|puppies|kittens?|pets?|parrots?|birds?|hamsters?|rabbits?|guinea pigs?|horses?|"
    r"chickens? (?:coop|feed)|hens|baby|babies|infants?|toddlers?|pregnan\w*|breastfeeding|diabet\w*|kidney\w*|"
    r"gout|ibs|reflux|heartburn|celiac|coeliac|allerg\w*|intoleran\w*|cancer|chemo\w*|surgery|medication\w*|"
    r"still good|still safe|gone bad|go bad|goes bad|expired|expiration|out of date|past the date|left out|"
    r"overnight|mou?ldy|spoiled|rotten|smells?|raw|undercooked|skin|hair|face|acne|teeth)\b")
# Timing or occasion asks ("Is it bad to eat bananas at night?") want more than a general verdict.
_WHEN = re.compile(r"\b(?:at night|before bed|bedtime|late at night|empty stomach|for (?:breakfast|lunch|dinner)|"
                   r"(?:before|after) (?:a |my |the )?(?:workout|run|race|game|exercise|gym|training|bed|sleep)|"
                   r"while|during)\b")
_COMPARE = re.compile(r"\b(?:than|vs|versus|compared to|compared with|instead of|difference between)\b|"
                      r"\b(?:healthier|better|worse)\b.* or |\bor\b.*\b(?:healthier|better|worse)\b")


def _alternation():
    names = sorted({n for row in FOODS for n in row[0]}, key=lambda n: (-len(n), n))
    return "(?P<food>" + "|".join(re.escape(n) for n in names) + ")"


# A dish or a pick made from the food ("the healthiest chicken recipe", "a healthy pasta dish") is not a
# verdict on the food itself.
_DISH = (r"(?! (?:recipe|recipes|dish|dishes|meal|meals|dinner|dinners|lunch|lunches|breakfast|breakfasts|snack|snacks|"
         r"salad|salads|sandwich|sandwiches|soup|soups|restaurant|restaurants|brand|brands|option|options|order|"
         r"place|places|chain|chains|topping|toppings|sauce|sauces|dressing|dressings|bar|bars|way|ways|idea|ideas))")
_FOOD = _alternation()
_BY_NAME = {n: row for row in FOODS for n in row[0]}

# "Are eggs good for you?", "Is peanut butter actually healthy?", "Is not cheese bad for your heart?"
_DIRECT = re.compile(r"\b(?:is|are)(?: not)? " + _LEAD + _FOOD + r" " + _ADV
                     + r"(?:(?P<both>" + _BOTH + r")|(?P<neg>" + _NEG + r")|(?P<pos>" + _POS + r"))\b")
# "Is it healthy to eat eggs every day?", "Is it bad to drink soda?"
_TO_EAT = re.compile(r"\bis it " + _ADV + r"(?:(?P<neg>bad|unhealthy)|(?P<pos>healthy|good|okay|ok|fine)) "
                     r"(?:for (?:you|me) )?to (?:eat|drink|have) " + _LEAD + _FOOD + r"\b")
# "How healthy is sushi?", "What are the health benefits of oatmeal?"
_OPEN = re.compile(r"\b(?:how healthy (?:is|are)|(?:health )?benefits of|nutritional value of|"
                   r"nutrition (?:facts )?(?:in|of)|nutrients (?:in|of)|how nutritious (?:is|are)) " + _LEAD + _FOOD
                   + r"\b" + _DISH)
# "What's the healthiest bread?", "What are some healthy cereals?", "Which cheese is the healthiest?"
_BEST = re.compile(r"\b(?:healthiest|most nutritious) (?:kinds? of |types? of |sorts? of )?" + _FOOD + r"\b" + _DISH
                   + r"|\b(?:what|which) (?:is|are) (?:a |the |some )?(?:healthy|healthier|good healthy) "
                   r"(?:kinds? of |types? of |sorts? of )?" + _FOOD.replace("food>", "food2>") + r"\b" + _DISH + r"|"
                   r"\b(?:which|what) (?:kinds? of |types? of |sorts? of )?" + _FOOD.replace("food>", "food3>")
                   + r" (?:is|are) (?:the )?(?:healthiest|most nutritious|best for you)\b")
# "...but is it bad for you?", "Are they actually healthy?": the food comes from the rest of the message.
_PRONOUN = re.compile(r"\b(?:is|are) (?:it|they|these|those|that|this) " + _ADV
                      + r"(?:(?P<both>" + _BOTH + r")|(?P<neg>" + _NEG + r")|(?P<pos>" + _POS + r"))\b")
_TRUTH = re.compile(r"\b(?:is|are) (?:that|this|it) (?:really |actually )?(?:true|right|correct|a myth)\b|"
                    r"\btrue or (?:false|not)\b")
_CLAIM = re.compile(r"\b" + _FOOD + r" (?:is|are) " + _ADV + r"(?:(?P<neg>" + _NEG + r")|(?P<pos>" + _POS + r"))\b")
_ANY_FOOD = re.compile(r"\b" + _FOOD + r"\b")

# Healthier alternatives: "a healthier alternative to chips", "what can I eat instead of candy?", and with
# the food earlier in the message, "I love ice cream. Is there a healthier option?"
_BETTER = r"(?:healthy|healthier|healthiest|better|lighter|low calorie|lower calorie|guilt free|nutritious|good)"
_ALT = r"(?:alternatives?|substitutes?|swaps?|replacements?|options?|versions?|choices?)"
# A food word that names a kitchen tool ("a pastry brush", "a rice cooker", "a bread machine") is not the food.
_NOT_TOOL = (r"(?! (?:brush|brushes|bag|bags|cutter|cutters|board|boards|mat|mats|pan|pans|tin|tins|knife|knives|wheel"
             r"|scraper|blender|stone|sheet|sheets|tray|trays|rack|racks|press|maker|makers|cooker|cookers|machine"
             r"|machines|scale|scales|mold|molds|mould|moulds|thermometer)\b)")
_SWAP = re.compile(r"\b" + _BETTER + r" " + _ALT + r" (?:to|for|of|than|instead of) (?:eating |having |drinking )?"
                   r"(?:a |an |the |regular |normal |my |sugary |all the |traditional )?" + _FOOD + r"\b" + _NOT_TOOL)
_INSTEAD = re.compile(r"\b(?:instead of|in place of|rather than|substitute for|alternatives? to|replace|replacing) "
                      r"(?:eating |having |drinking )?(?:a |an |the |my |all the |sugary |regular )?" + _FOOD + r"\b"
                      + _NOT_TOOL)
_ASKS_FOR = re.compile(r"\bwhat\b|\bany\b|\bideas?\b|\bsuggest|\brecommend|\boptions?\b|\bswaps?\b")
_ALT_ONLY = re.compile(r"\b" + _BETTER + r" " + _ALT + r"\b")

# Nutrient amounts: "How many calories are in a banana?", "How much protein does an egg have?", "Do bananas
# have a lot of sugar?", "How much sugar is in a can of coke?"
_NUT = r"(?P<nut>calories|calorie|protein|sugars|sugar|carbohydrates|carbs|fibre|fiber|fat|caffeine|sodium|salt|vitamin c)"
_QTY = (r"(?:(?:a |an |one |the |1 )?(?:can|glass|cup|bottle|slice|piece|serving|bowl|bag|pack|packet|scoop|tablespoon|"
        r"teaspoon|spoonful|handful|bar|ear|stick|fillet|portion|medium|large|small|whole) (?:of )?)?")
# Up to two modifiers before the food ("a glazed donut", "a hard boiled egg"), lazily, so a longer food name
# wins over a modifier: "diet soda" is the diet soda row, not "diet" + soda.
_MOD = r"(?:[a-z]+ ){0,2}?"
_AMOUNT_NAMES = "|".join(re.escape(n) for n in sorted(set(_BY_NAME) | set(AMOUNTS), key=lambda n: (-len(n), n)))
_AMOUNT_FOOD = "(?P<food>" + _AMOUNT_NAMES + ")"
# A food name right before another one is a modifier of it: "pepperoni pizza" is the pizza row, "coffee ice
# cream" the ice cream row, so the lazy _MOD takes the first word and the head noun is the food.
_HEAD = r"\b(?! (?:" + _AMOUNT_NAMES + r")\b)"
_AMOUNTS = [
    re.compile(r"\b(?:how many|how much|amount of|number of)(?: grams of| mg of| g of)? " + _NUT
               + r"\b(?: [a-z]+){0,3}? (?:in|does|do|is|are|has|have) " + _LEAD + _QTY + _MOD + _AMOUNT_FOOD + _HEAD),
    re.compile(r"\b" + _NUT + r" (?:count |content )?(?:in|of|for) " + _LEAD + _QTY + _MOD + _AMOUNT_FOOD + _HEAD),
    re.compile(r"\b(?:do|does|is|are) " + _LEAD + _QTY + _AMOUNT_FOOD + r" (?:have|contain|got|high in|low in|rich in|"
               r"full of|loaded with)(?: a lot of| lots of| much| many| any| too much| enough| a lot)? " + _NUT + r"\b"),
    re.compile(r"\b(?:a lot of|lots of|much|so much|too much) " + _NUT + r" in " + _LEAD + _QTY + _MOD + _AMOUNT_FOOD
               + _HEAD),
]
_NUT_NAME = {"calorie": "calories", "sugars": "sugar", "carbohydrates": "carbs", "fibre": "fiber", "salt": "sodium"}


def _num(x):
    return "{:,}".format(int(x)) if float(x).is_integer() else str(x)


def amounts(name, nutrient):
    """ "A medium banana has about 105 calories, with 27 g of carbs, ..." or "" when the table lacks it."""
    row = AMOUNTS.get(name) or (AMOUNTS.get(_BY_NAME[name][0][0]) if name in _BY_NAME else None)
    nutrient = _NUT_NAME.get(nutrient, nutrient)
    if row is None or nutrient not in row[1]:
        return ""
    serving, values, note = row
    others = [UNITS[k].format(_num(v)) for k, v in values.items() if k != nutrient and v][:3]
    if values[nutrient]:
        lead = "about " + UNITS[nutrient].format(_num(values[nutrient]))
    else:
        lead = "no " + UNITS[nutrient].format("").strip().replace("g of ", "").replace("mg of ", "")
    text = _cap(serving) + " has " + lead
    if others:
        text += ", with " + (", ".join(others[:-1]) + " and " + others[-1] if len(others) > 1 else others[0])
    return text + "." + (" " + note if note else "")


def _food(m):
    d = m.groupdict()
    return d.get("food") or d.get("food2") or d.get("food3")


def _polarity(m):
    d = m.groupdict()
    if d.get("both"):
        return "open"
    return "neg" if d.get("neg") else "pos"


def _cap(s):
    return s[:1].upper() + s[1:]


def compose(name, polarity, best=False):
    """The reply for a food row: the verdict opener for the ask's polarity, then the row's text."""
    names, kind, text, best_text, _ = _BY_NAME[name]
    text = text.replace("{food}", name)
    if best and best_text:
        return best_text
    if best or polarity == "open" or kind not in OPENERS:
        return _cap(text)
    opener = OPENERS[kind][polarity]
    return opener + (text if opener.endswith(", ") else _cap(text))


def _judged(name):
    """False for foods whose yes/no ask a verdict cell already answers (the row's `yesno` flag)."""
    return _BY_NAME[name][4]


def _has_swap(name):
    return _BY_NAME[name][0][0] in SWAPS


def _swap_food(text, focus):
    """The food whose healthier alternative the ask wants, or ""."""
    for rx in (_SWAP, _INSTEAD):
        m = rx.search(focus)
        if m and (rx is _SWAP or _ASKS_FOR.search(focus)) and _has_swap(_food(m)):
            return _food(m)
    if _ALT_ONLY.search(focus) and not _ANY_FOOD.search(focus):
        foods = {_food(f) for f in _ANY_FOOD.finditer(text[:len(text) - len(focus)]) if _has_swap(_food(f))}
        if len({_BY_NAME[f][0][0] for f in foods}) == 1:
            return min(foods)  # two names of one food: the same pick every run, whatever the hash seed
    return ""


class FoodVerdicts(object):
    name = "food_verdicts"
    keywords = frozenset(("healthy", "unhealthy", "healthiest", "nutritious", "fattening", "good", "bad", "benefits",
                          "nutrition", "nutritional", "nutrients", "superfood", "junk", "harmful", "okay", "ok",
                          "fine", "alternative", "alternatives", "substitute", "substitutes", "swap", "swaps",
                          "instead", "replace", "replacement", "option", "options", "version", "healthier",
                          "calories", "calorie", "protein", "sugar", "sugars", "carbs", "carbohydrates", "fiber",
                          "fibre", "fat", "caffeine", "sodium", "salt"))
    priority = 1

    def propose(self, turn, ctx):
        text = turn.text
        if _SKIP.search(text):
            return []
        focus = turn.focus or text
        name = _swap_food(text, focus)
        if name:
            key = _BY_NAME[name][0][0]
            return [Candidate(SWAPS[key], SCORE, note="swap." + key)]
        if _COMPARE.search(focus) or _WHEN.search(focus):
            return []
        for rx in _AMOUNTS:
            m = rx.search(focus)
            if m:
                reply = amounts(m.group("food"), m.group("nut"))
                return [Candidate(reply, SCORE, note="amount." + m.group("food"))] if reply else []
        reply, score, name = self._reply(text, focus)
        return [Candidate(reply, score, note="verdict." + _BY_NAME[name][0][0])] if reply else []

    def _reply(self, text, focus):
        """(reply, score, food name), or ("", 0, "") when this table has no verdict for the ask."""
        for rx in (_DIRECT, _TO_EAT):
            m = rx.search(focus)
            if m:
                return self._verdict(_food(m), _polarity(m))
        m = _BEST.search(focus)
        if m:
            # "The healthiest chips" wants a pick within the treat: its healthier swap, if the row has one.
            row = _BY_NAME[_food(m)]
            if row[1] == "L" and not row[3]:
                swap = SWAPS.get(row[0][0])
                return (swap, SCORE_OPEN, _food(m)) if swap else ("", 0, "")
            return compose(_food(m), "open", best=True), SCORE_OPEN, _food(m)
        m = _OPEN.search(focus)
        if m:
            return compose(_food(m), "open"), SCORE_OPEN, _food(m)
        m = _PRONOUN.search(focus)
        if m:
            # The food comes from the rest of the message, and it must be just one row.
            foods = {_food(f) for f in _ANY_FOOD.finditer(text[:len(text) - len(focus)])}
            if len({id(_BY_NAME[f]) for f in foods}) == 1:
                return self._verdict(min(foods), _polarity(m))  # same pick every run, whatever the hash seed
            return "", 0, ""
        if _TRUTH.search(focus):
            m = _CLAIM.search(text)
            if m:
                return self._verdict(_food(m), _polarity(m))
        return "", 0, ""

    @staticmethod
    def _verdict(name, polarity):
        return (compose(name, polarity), SCORE, name) if _judged(name) else ("", 0, "")

MODULE = FoodVerdicts()
