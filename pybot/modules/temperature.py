"""Temperature conversion: "What is 25 degrees Celsius in Fahrenheit?", "convert 30°C to °F",
"-5 F in C?", "98.6 Fahrenheit to Celsius", "0 kelvin in celsius", "what's minus 40 in Fahrenheit?".

The number is read from the raw message, since normalizing drops minus signs and decimal points.
A target scale is required: "Is 20 C warm?" names no conversion. With no source scale, the other
everyday scale is assumed (to Fahrenheit from Celsius, to Celsius from Fahrenheit). The reply gives
the result, the rule for that direction, and a note when it lands on a landmark (water freezing or
boiling, body temperature, -40). The formula asked without a number is weather.temp.convert.

In a forecast or trip message ("the forecast for Rome says 28 degrees, what's that in F?") the rule
gives way to what the temperature feels like and what to wear, after a "yes" when the user asked
whether the number was Celsius or Fahrenheit. In an oven message ("bake at 180 C") it gives way to
the nearest dial setting (25 F steps, 10 C steps) and the fan-oven adjustment.
"""

import re

from ..core.types import Candidate

SCORE = 0.92

_UNIT = r"(celsius|centigrade|fahrenheit|kelvins?|c|f|k)"
_NUM = r"(?P<neg>-|−|minus |negative )?(?P<num>\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+|,\d{1,2}(?!\d))?)"
_ASK = re.compile(_NUM + r"\s*(?:°|º|degrees? |degs? |deg )?\s*(?:" + _UNIT.replace("(", "(?P<src>", 1) + r")?\s*"
                  r"(?:is |are |equals |equal to |would be )?(?:in|to|into|as|=|is how many|how many)\s+"
                  r"(?:degrees\s+)?(?:°|º)?\s*" + _UNIT.replace("(", "(?P<dst>", 1) + r"\b", re.I)
# "It's 35 degrees today. What is that in Fahrenheit?": the number comes before the ask.
_THAT = re.compile(r"(?:what|how much|how hot|how cold|how warm)(?: is|'s| would be| would that be| would it be)?"
                   r"(?: that| it| this)(?: temperature)?(?: be)? in (?:degrees )?(?:°|º)?\s*"
                   + _UNIT.replace("(", "(?P<dst>", 1) + r"\b", re.I)
_TEMP = re.compile(_NUM + r"\s*(?P<deg>°|º|degrees?\b)?\s*(?:" + _UNIT.replace("(", "(?P<src>", 1) + r"\b)?", re.I)
_SCALE = {"celsius": "C", "centigrade": "C", "c": "C", "fahrenheit": "F", "f": "F", "kelvin": "K", "kelvins": "K",
          "k": "K"}
_RULE = {("C", "F"): "To go from Celsius to Fahrenheit, multiply by 1.8 and add 32.",
         ("F", "C"): "To go from Fahrenheit to Celsius, subtract 32 and multiply by 5/9.",
         ("C", "K"): "Kelvin is just Celsius plus 273.15.",
         ("K", "C"): "Celsius is just kelvin minus 273.15.",
         ("F", "K"): "Subtract 32, multiply by 5/9, then add 273.15.",
         ("K", "F"): "Subtract 273.15, multiply by 1.8, then add 32."}


def _to_c(value, scale):
    if scale == "F":
        return (value - 32) * 5.0 / 9.0
    if scale == "K":
        return value - 273.15
    return value


def _from_c(value, scale):
    if scale == "F":
        return value * 1.8 + 32
    if scale == "K":
        return value + 273.15
    return value


def _fmt(value, scale, digits):
    text = ("%." + str(digits) + "f") % value
    text = text.rstrip("0").rstrip(".") if "." in text else text
    if text in ("-0", "-0.0"):
        text = "0"
    return text + (" K" if scale == "K" else " °" + scale)


def _landmark(celsius):
    for point, note in ((0.0, "That's the point where water freezes."),
                        (100.0, "That's the point where water boils at sea level."),
                        (37.0, "That's normal human body temperature."),
                        (-40.0, "It's the one temperature where Celsius and Fahrenheit agree."),
                        (-273.15, "That's absolute zero, the coldest temperature possible.")):
        if abs(celsius - point) < 0.06:
            return " " + note
    return ""


# Context words, tested on the normalized message.
_OVEN = frozenset("oven ovens bake baking baked roast roasting preheat recipe recipes cake cakes bread cookies "
                  "pie pies brownies muffins casserole lasagna pizza".split())
_WEATHER = frozenset("forecast forecasts weather outside outdoors today tomorrow tonight weekend trip travel "
                     "traveling travelling visiting visit heading vacation holiday flight pack packing wear jacket "
                     "coat high low afternoon morning evening".split())
_NOT_WEATHER = frozenset("fever thermometer baby body fridge freezer pool water bath aquarium tank oil candy sugar "
                         "meat steak chicken turkey pork fish wine beer engine room thermostat sauna".split())
_SCALE_CHECK = re.compile(r"\b(?:is|was|are) (?:that|it|this|they|those)(?: in)? (?:degrees )?(?P<scale>celsius|"
                          r"centigrade|fahrenheit)\b|\b(?P<scale2>celsius|fahrenheit)(?:,)? (?:right|correct)\b", re.I)


def _feel(fahrenheit):
    """What a weather temperature feels like and what to wear, in the bands of modules/weather_wear.py."""
    for low, note in ((95, "That's very hot, so stick to light, loose clothes, a hat and sunscreen, and keep "
                           "drinking water."),
                      (85, "That's hot: shorts or a light dress in breathable fabrics, sunglasses and sunscreen."),
                      (75, "That's warm T-shirt and shorts weather, with sunscreen if it's sunny."),
                      (65, "That's pleasantly mild: a T-shirt or light top for the day and a light layer for the "
                           "evening."),
                      (55, "That's mild to cool, so a light jacket or sweater over a long-sleeved top should be "
                           "perfect."),
                      (45, "That's chilly: long trousers, a sweater and a medium jacket."),
                      (33, "That's cold, so bring a warm coat, layers, and maybe a hat and gloves."),
                      (10, "That's below freezing: a winter coat, hat, gloves and warm boots, and watch for ice.")):
        if fahrenheit >= low:
            return note
    return ("That's bitterly cold: a heavy winter coat, thermal layers, a hat, gloves and a scarf, with as "
            "little skin showing as possible.")


def _tail(text, src, dst, celsius):
    """The closing clause for a message with weather or oven context, else None."""
    words = frozenset(text.split())
    if (src, dst) in (("C", "F"), ("F", "C")) and not words.isdisjoint(_OVEN) and 90 <= celsius <= 260:
        if dst == "F":
            dial = int(round(_from_c(celsius, "F") / 25.0) * 25)
            return ("Set the oven to %d °F, the nearest standard setting, or about 25 °F lower in a convection "
                    "(fan) oven." % dial)
        dial = int(round(celsius / 10.0) * 10)
        return "Set the oven to about %d °C, or %d °C in a fan oven, which runs hotter." % (dial, dial - 20)
    if (src, dst) in (("C", "F"), ("F", "C")) and not words.isdisjoint(_WEATHER) and words.isdisjoint(_NOT_WEATHER) \
            and -50 <= celsius <= 50:
        return _feel(_from_c(celsius, "F"))
    return None


def _confirm(raw, src, assumed):
    """'Yes, ...' when the user asked whether the number was in the scale we assumed."""
    m = _SCALE_CHECK.search(raw)
    if not (m and assumed):
        return ""
    asked = _SCALE[(m.group("scale") or m.group("scale2")).lower()]
    if asked != src:
        return ""
    if src == "C":
        return "Yes, that's Celsius: nearly every country outside the US gives forecasts in Celsius, and "
    return "Yes, that's Fahrenheit, the scale US forecasts use, and "


def _find(raw):
    """(number match, target scale word) for a conversion ask, or None."""
    m = _ASK.search(raw)
    if m:
        return m, m.group("dst")
    that = _THAT.search(raw)
    if not that:
        return None
    marked = [t for t in _TEMP.finditer(raw, 0, that.start()) if t.group("deg") or t.group("src")]
    return (marked[-1], that.group("dst")) if marked else None


def convert(raw, text=None):
    """The reply for a conversion ask in `raw`, or None. `text` is the normalized message, read for
    weather or oven context."""
    found = _find(raw)
    if not found:
        return None
    m, dst_word = found
    dst = _SCALE[dst_word.lower()]
    src = _SCALE[m.group("src").lower()] if m.group("src") else ("C" if dst == "F" else "F")
    if src == dst:
        return None
    num = m.group("num")
    value = float(num.replace(",", "") if re.match(r"\d{1,3}(?:,\d{3})+", num) else num.replace(",", "."))
    if m.group("neg"):
        value = -value
    if src == "K" and value < 0:
        return None
    celsius = _to_c(value, src)
    result = _from_c(celsius, dst)
    digits = 2 if "K" in (src, dst) else 1
    tail = _tail(text, src, dst, celsius) if text else None
    if tail:
        lead = _confirm(raw, src, not m.group("src"))
        if lead:
            return "%s%s is %s. %s" % (lead, _fmt(value, src, digits), _fmt(result, dst, digits), tail)
        return "%s is %s. %s" % (_fmt(value, src, digits), _fmt(result, dst, digits), tail)
    return "%s is %s. %s%s" % (_fmt(value, src, digits), _fmt(result, dst, digits), _RULE[(src, dst)],
                               _landmark(celsius))


class Temperature(object):
    name = "temperature"
    keywords = frozenset("celsius centigrade fahrenheit kelvin kelvins c f k degrees".split())
    priority = 3

    def propose(self, turn, ctx):
        reply = convert(turn.raw, turn.text)
        return [Candidate(reply, SCORE, self.name, "temperature.convert")] if reply else []


MODULE = Temperature()
