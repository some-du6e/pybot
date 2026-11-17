"""Temperature conversion: "What is 25 degrees Celsius in Fahrenheit?", "convert 30°C to °F",
"-5 F in C?", "98.6 Fahrenheit to Celsius", "0 kelvin in celsius", "what's minus 40 in Fahrenheit?".

The number is read from the raw message, since normalizing drops minus signs and decimal points.
A target scale is required: "Is 20 C warm?" names no conversion. With no source scale, the other
everyday scale is assumed (to Fahrenheit from Celsius, to Celsius from Fahrenheit). The reply gives
the result, the rule for that direction, and a note when it lands on a landmark (water freezing or
boiling, body temperature, -40). The formula asked without a number is weather.temp.convert.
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


def convert(raw):
    """The reply for a conversion ask in `raw`, or None."""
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
    return "%s is %s. %s%s" % (_fmt(value, src, digits), _fmt(result, dst, digits), _RULE[(src, dst)],
                               _landmark(celsius))


class Temperature(object):
    name = "temperature"
    keywords = frozenset("celsius centigrade fahrenheit kelvin kelvins c f k degrees".split())
    priority = 3

    def propose(self, turn, ctx):
        reply = convert(turn.raw)
        return [Candidate(reply, SCORE, self.name, "temperature.convert")] if reply else []


MODULE = Temperature()
