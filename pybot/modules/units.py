"""Unit facts: "how many seconds are in an hour?", "how many ounces in a pound?", "how many
centimeters is a meter?", "how many minutes are in 3 hours?", "how much is a kilogram in pounds?".

One table of units (time, length, mass, volume); the reply states the number, how it is made up
for time, and the next step up or the reverse for the others. Months and leap years make some
time asks inexact, so days or weeks in a month or year, and days in a named month, get their own
wording. Asks that mix dimensions ("how many grams in a cup") get no answer here."""

import re

from ..core.types import Candidate

SCORE = 0.9

# canonical unit -> (dimension, size in base units, system). Base units: second, meter, gram, milliliter.
_UNITS = {
    "second": ("time", 1, "time"), "minute": ("time", 60, "time"), "hour": ("time", 3600, "time"),
    "day": ("time", 86400, "time"), "week": ("time", 604800, "time"),
    "year": ("time", 31536000, "time"), "decade": ("time", 315360000, "time"),
    "century": ("time", 3153600000, "time"), "millennium": ("time", 31536000000, "time"),
    "month": ("time", 2628000, "time"),
    "millimeter": ("length", 0.001, "metric"), "centimeter": ("length", 0.01, "metric"),
    "meter": ("length", 1.0, "metric"), "kilometer": ("length", 1000.0, "metric"),
    "inch": ("length", 0.0254, "us"), "foot": ("length", 0.3048, "us"), "yard": ("length", 0.9144, "us"),
    "mile": ("length", 1609.344, "us"),
    "milligram": ("mass", 0.001, "metric"), "gram": ("mass", 1.0, "metric"), "kilogram": ("mass", 1000.0, "metric"),
    "metric ton": ("mass", 1000000.0, "metric"),
    "ounce": ("mass", 28.349523125, "us"), "pound": ("mass", 453.59237, "us"), "ton": ("mass", 907184.74, "us"),
    "stone": ("mass", 6350.29318, "us"),
    "milliliter": ("volume", 1.0, "metric"), "liter": ("volume", 1000.0, "metric"),
    "teaspoon": ("volume", 4.92892159375, "us"), "tablespoon": ("volume", 14.78676478125, "us"),
    "fluid ounce": ("volume", 29.5735295625, "us"), "cup": ("volume", 236.5882365, "us"),
    "pint": ("volume", 473.176473, "us"), "quart": ("volume", 946.352946, "us"), "gallon": ("volume", 3785.411784, "us"),
}
_PLURAL = {"century": "centuries", "millennium": "millennia", "inch": "inches", "foot": "feet", "fluid ounce": "fluid ounces",
           "metric ton": "metric tons"}
_SPELLINGS = {
    "sec": "second", "secs": "second", "min": "minute", "mins": "minute", "hr": "hour", "hrs": "hour",
    "millennia": "millennium", "centuries": "century", "feet": "foot", "inches": "inch",
    "millimetre": "millimeter", "millimetres": "millimeter", "mm": "millimeter",
    "centimetre": "centimeter", "centimetres": "centimeter", "cm": "centimeter",
    "metre": "meter", "metres": "meter", "kilometre": "kilometer", "kilometres": "kilometer", "km": "kilometer",
    "ft": "foot", "yd": "yard", "yds": "yard", "mi": "mile",
    "mg": "milligram", "g": "gram", "grammes": "gram", "kilo": "kilogram", "kilos": "kilogram", "kg": "kilogram",
    "kgs": "kilogram", "tonne": "metric ton", "tonnes": "metric ton", "oz": "ounce", "lb": "pound", "lbs": "pound",
    "tons": "ton", "stones": "stone",
    "millilitre": "milliliter", "millilitres": "milliliter", "ml": "milliliter", "litre": "liter", "litres": "liter",
    "tsp": "teaspoon", "tbsp": "tablespoon", "fl oz": "fluid ounce", "qt": "quart", "pt": "pint", "gal": "gallon",
}
_STEPS = {"time": ["second", "minute", "hour", "day", "week"],
          "length": {"metric": ["millimeter", "centimeter", "meter", "kilometer"], "us": ["inch", "foot", "yard", "mile"]},
          "mass": {"metric": ["milligram", "gram", "kilogram", "metric ton"], "us": ["ounce", "pound", "ton"]},
          "volume": {"metric": ["milliliter", "liter"],
                     "us": ["teaspoon", "tablespoon", "fluid ounce", "cup", "pint", "quart", "gallon"]}}
_MONTH_DAYS = {"january": 31, "march": 31, "april": 30, "may": 31, "june": 30, "july": 31, "august": 31,
               "september": 30, "october": 31, "november": 30, "december": 31}
_NUMBER_WORDS = {"a": 1, "an": 1, "one": 1, "the": 1, "each": 1, "every": 1, "two": 2, "three": 3, "four": 4,
                 "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "twelve": 12, "twenty": 20,
                 "fifty": 50, "hundred": 100, "a hundred": 100, "half a": 0.5, "half an": 0.5}


def _plural(unit):
    return _PLURAL.get(unit, unit + "s")


def _surface_forms():
    forms = {}
    for u in _UNITS:
        forms[u] = u
        forms[_plural(u)] = u
    forms.update(_SPELLINGS)
    forms["fluid ounces"] = "fluid ounce"
    return forms


_FORMS = _surface_forms()
_UNIT_RX = "|".join(re.escape(f) for f in sorted(_FORMS, key=lambda f: (-len(f), f)))
_QTY_RX = r"(?:(?P<n>\d+(?:\.\d+)?|half an|half a|a hundred|two|three|four|five|six|seven|eight|nine|ten|twelve|" \
          r"twenty|fifty|hundred|a|an|one|the|each|every) )?"
_ASKS = (
    # how many seconds (are there) in an hour / per hour / make up a day / is a meter / equal a pound
    re.compile(r"(?:^| )how many (?P<a>" + _UNIT_RX + r") (?:are |is |are there |is there |would there be |do you get |"
               r"go |fit )?(?:in|into|make up|makes up|make|makes|equal|equals|is|are|to make|to) " + _QTY_RX + r"(?P<b>" + _UNIT_RX + r")(?= |$|\?)"),
    # how many days does a year have
    re.compile(r"(?:^| )how many (?P<a>" + _UNIT_RX + r") (?:does|do) " + _QTY_RX + r"(?P<b>" + _UNIT_RX +
               r") (?:have|has|contain|last)(?= |$|\?)"),
    # how much is a kilogram in pounds
    re.compile(r"(?:^| )how (?:much|many) (?:is|are) " + _QTY_RX + r"(?P<b>" + _UNIT_RX + r") in (?P<a>" + _UNIT_RX +
               r")(?= |$|\?)"),
)
_LEAP_ASK = re.compile(r"(?:^| )how many days (?:are |is )?(?:there )?(?:in|does) (?:a |each |every )?leap year")
# Words that may follow the unit in a plain conversion ask; anything else ("how many hours a week should I study")
# means the message asks something else.
_TAIL_OK = frozenset(("and", "or", "exactly", "again", "altogether", "total", "in", "please", "approximately", "roughly",
                      "about", "of", "precisely", "is", "are", "there"))
_MONTH_ASK = re.compile(r"(?:^| )how many days (?:are |is )?(?:there )?(?:in|does) (?P<m>february|feb|" +
                        "|".join(_MONTH_DAYS) + r")(?: have| has)?(?= |$|\?)")


# "How do I convert ounces to grams?", "How about converting between ounces and grams?", "What's the
# conversion from cups to milliliters?": no amount, so the reply gives the factor both ways and one example.
_HOW_LEAD = (r"(?:^| )(?:how (?:do|can|would|should|could) (?:i|you|we|one|people) |how to |how about |what about |"
             r"is there an? (?:\w+ )?(?:way|trick|formula|rule) to |what is the (?:\w+ )?(?:way|formula|trick) to |"
             r"(?:can|could) you (?:show me how to |tell me how to |explain how to |help me )?|i need to |"
             r"i want to |i am trying to |help me )")
_HOW_ASK = re.compile(_HOW_LEAD + r"(?:convert|converting|change|changing|go|going|turn|switch) (?:between |from )?"
                      r"(?:an? )?(?P<a>" + _UNIT_RX + r") (?:to|into|and|in) (?:an? )?(?P<b>" + _UNIT_RX + r")(?= |$|\?)")
_RATE_ASK = re.compile(r"(?:^| )(?:what is |what are |do you know |tell me )?the (?:\w+ )?conversion(?: rate| factor| ratio)? "
                       r"(?:between|from|for) (?:an? )?(?P<a>" + _UNIT_RX + r") (?:and|to|into) (?:an? )?(?P<b>" +
                       _UNIT_RX + r")(?= |$|\?)")
# "Is there a simple way to convert between the two?": the units come from the earlier user turns.
_BACK_ASK = re.compile(r"(?:^| )(?:convert|converting|conversion|change|go|switch)(?: \w+)? (?:between |from )?"
                       r"(?:the two|them|those|these|both|one to the other|one into the other)(?= |$|\?)")
_HOW_TAIL_OK = frozenset("""please quickly easily fast and back again exactly roughly approximately or vice
    versa the other way around too as well""".split())
_UNIT_WORD = re.compile(r"(?:^| )(?P<u>" + _UNIT_RX + r")(?= |$|[?.,!])")

def _num(x):
    """1, 2.54, 3,600, about 1,609 / 0.454 / 33.8 (to 3 significant figures)."""
    if abs(x - round(x)) < 1e-9 * max(1.0, abs(x)):
        return "{:,}".format(int(round(x))), True
    if x >= 1000:
        return "{:,}".format(int(round(x))), False
    shown = float("%.3g" % x)
    exact = abs(shown - x) < 1e-9 * max(1.0, abs(x))
    text = ("%.3g" % x)
    return text, exact


def _article(unit):
    return "an" if unit[0] in "aeiou" or unit.startswith("hour") else "a"


def _qty(n):
    if not n:
        return 1.0
    if n in _NUMBER_WORDS:
        return float(_NUMBER_WORDS[n])
    try:
        return float(n)
    except ValueError:
        return 1.0


def _in(unit, qty):
    if qty == 1:
        return _article(unit) + " " + unit
    if qty == 0.5:
        return "half " + _article(unit) + " " + unit
    q, _ = _num(qty)
    return q + " " + _plural(unit)


def _time_chain(a, b):
    """'60 seconds x 60 minutes' for seconds in an hour; None when a or b is not on the step ladder."""
    steps = _STEPS["time"]
    if a not in steps or b not in steps:
        return None
    i, j = steps.index(a), steps.index(b)
    if j - i < 2:
        return None
    parts = []
    for k in range(i, j):
        n = _UNITS[steps[k + 1]][1] / _UNITS[steps[k]][1]
        parts.append("%d %s" % (n, _plural(steps[k])))
    return " x ".join(parts)


def _special_time(a, b, qty):
    if qty != 1:
        if b in ("month", "year", "decade", "century", "millennium") and a not in ("year", "decade", "century", "month"):
            return ""
        return None
    if a == "day" and b == "month":
        return ("Months have 28 to 31 days: April, June, September and November have 30, February has 28 (29 in a leap "
                "year), and the other seven have 31. On average a month is about 30.4 days.")
    if a == "week" and b == "month":
        return ("A month has about 4.3 weeks: four full weeks plus two or three extra days, except February in a "
                "common year, which is exactly 4 weeks.")
    if a == "month" and b == "year":
        return "There are 12 months in a year, from January to December."
    if a == "day" and b == "year":
        return ("There are 365 days in a year, or 366 in a leap year, when February gets a 29th day. That's 52 weeks "
                "and 1 day.")
    if a == "week" and b == "year":
        return "There are 52 weeks in a year, plus 1 extra day (2 in a leap year), since 52 x 7 = 364."
    if a == "month" and b in ("decade", "century"):
        return "There are %s months in %s." % ("120" if b == "decade" else "1,200", _in(b, 1))
    if b in ("year", "decade", "century", "millennium") and a in ("second", "minute", "hour"):
        n, _ = _num(_UNITS[b][1] / _UNITS[a][1])
        if b == "year":
            leap, _ = _num(366 * 86400 / _UNITS[a][1])
            return "There are %s %s in a year of 365 days, or %s in a leap year." % (n, _plural(a), leap)
        return ""
    if b in ("decade", "century", "millennium") and a in ("day", "week"):
        return ""
    if a == "month" or b == "month":
        return ""
    return None



def _factor(a, b):
    """How to convert a to b: multiply or divide by the factor, the reverse, and one worked example."""
    if a == "ounce" and _UNITS[b][0] == "volume":
        a = "fluid ounce"
    if b == "ounce" and _UNITS[a][0] == "volume":
        b = "fluid ounce"
    if a == b or _UNITS[a][0] != _UNITS[b][0] or _UNITS[a][0] == "time" and "month" in (a, b):
        return ""
    big, small = (a, b) if _UNITS[a][1] >= _UNITS[b][1] else (b, a)
    k = _UNITS[big][1] / _UNITS[small][1]
    kt, exact = _num(k)
    about = "" if exact else "about "
    one = "one %s is %s%s %s" % (big, about, kt, _plural(small) if kt != "1" else small)
    if a == big:
        n = 5 if k < 100 else 2
        ex, ex_exact = _num(n * k)
        return ("To convert %s to %s, multiply by %s%s, since %s. To go the other way, divide by %s. For example, "
                "%d %s is %s%s %s." % (_plural(a), _plural(b), about, kt, one, kt, n, _plural(a),
                                       "" if ex_exact else "about ", ex, _plural(b)))
    n = 10 ** len(str(int(k)))
    ex, ex_exact = _num(n / k)
    return ("To convert %s to %s, divide by %s%s, since %s. To go the other way, multiply by %s. For example, "
            "%s %s is %s%s %s." % (_plural(a), _plural(b), about, kt, one, kt, "{:,}".format(n), _plural(a),
                                   "" if ex_exact else "about ", ex, _plural(b) if ex != "1" else b))

class Units(object):
    name = "units"
    keywords = frozenset(("many", "much", "convert", "converting", "conversion", "change", "changing",
                          "turn", "go", "going", "switch"))
    priority = 4

    def propose(self, turn, ctx):
        text = turn.text
        how = self._how_to(text, ctx)
        if how:
            return [Candidate(how, SCORE, self.name, "units.how_to")]
        if "how many" not in text and "how much" not in text:
            return []
        m = _MONTH_ASK.search(text)
        if m:
            month = m.group("m")
            if month in ("february", "feb"):
                reply = "February has 28 days, or 29 in a leap year, which comes every four years, as in 2024 and 2028."
            else:
                reply = "%s has %d days." % (month.capitalize(), _MONTH_DAYS[month])
                reply += (" The months with 30 days are April, June, September and November; all the others have 31 "
                          "except February.")
            return [Candidate(reply, SCORE, self.name, "units.month_days")]
        if _LEAP_ASK.search(text):
            return [Candidate("A leap year has 366 days instead of 365, because February gets an extra day, the 29th. "
                              "Leap years come every four years, like 2024 and 2028, which keeps the calendar in step "
                              "with Earth's 365.25-day orbit.", SCORE, self.name, "units.leap_year")]
        for rx in _ASKS:
            m = rx.search(text)
            if not m:
                continue
            tail = text[m.end():].replace("?", " ").split()
            if tail and tail[0] not in _TAIL_OK:
                return []
            reply = self._answer(_FORMS[m.group("a")], _FORMS[m.group("b")], _qty(m.group("n")))
            if reply:
                return [Candidate(reply, SCORE, self.name, "units.convert")]
            return []
        return []

    def _how_to(self, text, ctx):
        for rx in (_HOW_ASK, _RATE_ASK):
            m = rx.search(text)
            if m:
                tail = text[m.end():].replace("?", " ").split()
                if not all(w in _HOW_TAIL_OK for w in tail):
                    return ""
                return _factor(_FORMS[m.group("a")], _FORMS[m.group("b")])
        if not ctx.history or not _BACK_ASK.search(text):
            return ""
        for said, _ in reversed(ctx.history[-3:]):
            found = []
            for m in _UNIT_WORD.finditer(" " + " ".join(said.lower().replace("?", " ? ").split()) + " "):
                u = _FORMS[m.group("u")]
                if u not in found:
                    found.append(u)
            if len(found) == 2:
                return _factor(found[0], found[1])
            if found:
                return ""
        return ""

    def _answer(self, a, b, qty):
        if a == "ounce" and _UNITS[b][0] == "volume":
            a = "fluid ounce"
        if b == "ounce" and _UNITS[a][0] == "volume":
            b = "fluid ounce"
        if a == b or _UNITS[a][0] != _UNITS[b][0]:
            return ""
        dim = _UNITS[a][0]
        if dim == "time":
            special = _special_time(a, b, qty)
            if special is not None:
                return special
        ratio = _UNITS[b][1] * qty / _UNITS[a][1]
        if ratio < 1:
            return ""
        n, exact = _num(ratio)
        lead = "There are %s%s %s in %s" % ("" if exact else "about ", n, _plural(a) if n != "1" else a, _in(b, qty))
        if dim == "time":
            chain = _time_chain(a, b) if qty == 1 else None
            return lead + (" (%s)." % chain if chain else ".")
        sa, sb = _UNITS[a][2], _UNITS[b][2]
        if sa != sb:
            back = _UNITS[a][1] / _UNITS[b][1]
            if back < 0.01:
                return lead + "."
            r, r_exact = _num(back)
            return lead + ", so one %s is %s%s %s." % (a, "" if r_exact else "about ", r, b if r == "1" else _plural(b))
        ladder = _STEPS[dim][sa]
        j = ladder.index(b) if b in ladder else -1
        if qty == 1 and 0 <= j < len(ladder) - 1:
            up = ladder[j + 1]
            k, _ = _num(_UNITS[up][1] / _UNITS[b][1])
            return lead + ", and %s %s in %s." % (k, _plural(b), _in(up, 1))
        return lead + "."


MODULE = Units()
