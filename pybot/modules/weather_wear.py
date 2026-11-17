"""Dressing for the weather the user names: "Heatwave this week, what do people wear to stay cool?",
"Snow is forecast for Saturday. How should I dress?", "Highs around 50 degrees. Do I need a coat?",
"Rain until evening. Are rain boots worth it?".

The condition comes from the message: a temperature ("90 degrees", "-5°C", "highs in the 80s") or
weather words (hot, cold, freezing, below zero, rain, snow, storm, sunny, foggy, a chilly morning and
a warm afternoon). A yes/no ask about one piece ("Can I get away with shorts?", "Do I need gloves?",
"How many layers?") gets its verdict first, then the outfit.

It stays silent when no condition is named (fashion.weather.should_i_wear and weather.what_to_wear
answer those), for wind or humidity alone (weather.wear.wind and weather.wear.humid), and for sports
and outdoor activities, occasions, babies, pets and sleep, which have their own entries.
"""

import re

from ..core.types import Candidate

SCORE = 0.76        # over the weather topic tips (0.05) and the snow and storm prep tips they lose to
SCORE_PIECE = 0.8   # a yes/no ask about a piece: over fashion.shop.comfortable_shoes on "rain all day"

_WEAR_WORDS = frozenset((
    "wear", "wearing", "dress", "dressed", "clothes", "clothing", "outfit", "outfits", "layer", "layers",
    "jacket", "coat", "raincoat", "parka", "puffer", "sweater", "hoodie", "fleece", "cardigan", "jumper",
    "shorts", "sandals", "skirt", "sundress", "boots", "wellies", "umbrella", "hat", "beanie", "gloves",
    "mittens", "scarf", "thermals", "tights", "sunglasses", "jeans", "shoes", "footwear"))

# An open ask about what to wear.
_OPEN = re.compile(
    r"\b(?:what (?:should|do|can|could|would|shall|must|will) (?:i|we|you|people|my kids|the kids) "
    r"(?:wear|put on|dress in)"
    r"|what to (?:wear|put on)"
    r"|what (?:kind|kinds|type|types|sort) of (?:clothes|clothing|outfit|outfits|layers|shoes|footwear)"
    r"|what (?:clothes|clothing|outfit|layers|shoes|footwear) (?:should|do|can|would|to|are|is)"
    r"|how (?:should|do|can|would|could|best to) (?:i|we|you) dress|how to dress|best (?:way )?to dress"
    r"|dress (?:for|in) (?:the |this |cold|hot|rain|snow|warm|freezing|wet)"
    r"|how many layers|what layers"
    r"|(?:best|good|right) (?:thing|things|clothes|clothing|outfit) to wear)\b")

# A yes/no ask about one piece: the piece must be in the ask clause.
_PIECE_ASK = re.compile(
    r"\b(?:(?:should|can|could|do|would|will|must) (?:i|we) (?:wear|bring|take|pack|need|put on|grab|go with|get away with)"
    r"|do (?:i|we|you) (?:really )?need|enough (?:to wear|for)|(?:ok|okay|fine|too hot|too cold) to wear"
    r"|is (?:a|an) \w+ (?:enough|necessary|needed|overkill)|how many layers)\b")

# (phrase, group, how the verdict names it). Longer phrases first.
_PIECES = [
    ("rain boots", "boots", "rain boots"), ("snow boots", "boots", "snow boots"), ("wellies", "boots", "wellies"),
    ("boots", "boots", "boots"),
    ("rain jacket", "outer", "a rain jacket"), ("raincoat", "outer", "a raincoat"), ("parka", "outer", "a parka"),
    ("puffer", "outer", "a puffer"), ("winter coat", "outer", "a winter coat"), ("jacket", "outer", "a jacket"),
    ("coat", "outer", "a coat"), ("sweater", "outer", "a sweater"), ("hoodie", "outer", "a hoodie"),
    ("fleece", "outer", "a fleece"), ("cardigan", "outer", "a cardigan"), ("jumper", "outer", "a jumper"),
    ("long sleeves", "outer", "long sleeves"),
    ("how many layers", "layers", "layers"),
    ("flip flops", "summer", "flip-flops"), ("sandals", "summer", "sandals"), ("shorts", "summer", "shorts"),
    ("sundress", "summer", "a sundress"), ("skirt", "summer", "a skirt"), ("tank top", "summer", "a tank top"),
    ("short sleeves", "summer", "short sleeves"),
    ("umbrella", "umbrella", "an umbrella"),
    ("sun hat", "hat", "a sun hat"), ("beanie", "hat", "a beanie"), ("hat", "hat", "a hat"),
    ("gloves", "winter", "gloves"), ("mittens", "winter", "mittens"), ("scarf", "winter", "a scarf"),
    ("thermals", "winter", "thermals"), ("long johns", "winter", "long johns"), ("tights", "winter", "tights"),
    ("sunglasses", "sunglasses", "sunglasses"),
    ("jeans", "jeans", "jeans"),
]
_PIECE_RX = [(re.compile(r"\b" + re.escape(p) + r"\b"), g, n) for p, g, n in _PIECES]
# "dress" is a piece only as a noun: "Is it warm enough for a dress?", not "How should I dress?".
_DRESS = re.compile(r"\b(?:a|the|my|this|that|summer|light|maxi|midi|short|long) dress\b")

# Activities, occasions, babies, pets and sleep have their own answers.
_SKIP = re.compile(
    r"\b(?:run|runs|running|runner|jog\w*|hik\w*|ski|skis|skiing|snowboard\w*|sledding|sled|cycl\w*|bike|"
    r"biking|bicycle|golf\w*|tennis|soccer|football|baseball|softball|game|games|match|race|marathon|"
    r"workouts?|work out|exercis\w*|gym|yoga|camp|camping|fishing|hunting|kayak\w*|sail\w*|surf\w*|swim\w*|"
    r"beach|pool|wedding\w*|funeral\w*|interview\w*|party|parties|date|concert\w*|festival\w*|graduation|"
    r"prom|church|ceremony|dinner|baby|babies|newborns?|infants?|toddlers?|dog|dogs|puppy|puppies|cat|cats|"
    r"pet|pets|horses?|riding|sleep\w*|bed|bedtime|pajamas|pyjamas|costumes?|halloween|motorcycl\w*|"
    r"pack|packing|suitcase|trip to|travel\w*)\b")

_STORM = re.compile(r"\b(?:storm|storms|stormy|thunderstorms?|thunder|lightning)\b")
_SNOW = re.compile(r"\b(?:snow|snows|snowing|snowy|snowed|snowfall|snowstorm|blizzard|sleet|sleeting)\b")
_RAIN = re.compile(r"\b(?:rain|rains|raining|rainy|rained|drizzl\w*|showers|showery|downpours?|pouring|wet weather|"
                   r"wet day|wet and)\b")
_WIND = re.compile(r"\b(?:wind|winds|windy|gusty|gusts|breezy|blustery|wind chill|windchill)\b")
_HUMID = re.compile(r"\b(?:humid|humidity|muggy)\b")
_VARIABLE = re.compile(
    r"\b(?:(?:cold|chilly|cool|freezing|brisk) (?:in the morning|this morning|early|at first)|"
    r"(?:warm|hot|warmer) (?:up )?(?:in|by) the (?:afternoon|day|lunch)|warms? up later|"
    r"(?:swings?|changing|changes|unpredictable|all over the place|up and down|keeps changing))\b")
_BITTER = re.compile(r"\b(?:bitter(?:ly)? cold|below zero|sub zero|subzero|arctic|extreme cold|dangerously cold)\b")
_FREEZING = re.compile(r"\b(?:freezing|frigid|below freezing|frosty|icy|ice cold|frozen)\b")
_COLD = re.compile(r"\b(?:cold|colder|cold snap|cold front|wintry)\b")
_CHILLY = re.compile(r"\b(?:chilly|nippy|brisk|crisp)\b")
_COOL = re.compile(r"\b(?:cool|cooler)\b(?! (?:outfit|look|style|shirt|clothes|jacket|idea))")
_MILD = re.compile(r"\b(?:mild|pleasant|nice (?:weather|day|out|outside)|spring weather|spring day)\b")
_WARM = re.compile(r"\b(?:warm|warmer)\b")
_HOT = re.compile(r"\b(?:hot|hotter|heat|heatwave|heat wave|scorching|sweltering|boiling|baking|roasting|blazing|"
                  r"stay cool|keep cool)\b")
_SUN = re.compile(r"\b(?:sunny|sunshine|sun|uv)\b")
_FOG = re.compile(r"\b(?:fog|foggy|misty|mist|damp)\b")
_WORK = re.compile(r"\b(?:work|office|job|commute)\b")

# A temperature in the raw message: "90 degrees", "-5°C", "50F", "minus 10 Celsius".
_TEMP = re.compile(r"(?P<neg>-|−|minus |negative )?\b(?P<n>\d{1,3})\s*(?:°|º|degrees?\b|degs?\b)\s*"
                   r"(?P<unit>fahrenheit|celsius|centigrade|f\b|c\b)?", re.I)
_TEMP_UNIT = re.compile(r"(?P<neg>-|−|minus |negative )?\b(?P<n>\d{1,3})\s?(?P<unit>f|c)\b(?![.']\w)", re.I)
# "highs in the 80s", "temps in the low 30s", "it'll hit the mid 90s today"
_DECADE = re.compile(r"\b(?:highs?|lows?|temps?|temperatures?|hit|reach|reaching|hitting)(?: will be| are| of| "
                     r"around| near)? (?:in )?(?:the )?(?P<part>low |mid |high |upper |lower )?(?P<d>\d)0s\b")
_PART = {"low ": 2, "lower ": 2, "mid ": 5, "high ": 8, "upper ": 8}


def _temperature(turn):
    """(degrees F, how to show it) for a temperature in the message, or (None, "")."""
    raw = turn.raw.replace(" ", " ")
    m = _TEMP.search(raw) or _TEMP_UNIT.search(raw)
    if m:
        n = int(m.group("n"))
        if m.group("neg"):
            n = -n
        unit = (m.group("unit") or "").lower()[:1]
        if not unit:
            # "30 degrees and so hot" is Celsius; otherwise read it the way US forecasts do.
            unit = "c" if n <= 45 and (_HOT.search(turn.text) or _WARM.search(turn.text)) else "f"
        if unit == "c":
            if not -50 <= n <= 50:
                return None, ""
            f = n * 9.0 / 5 + 32
            return f, "%d°C (%d°F)" % (n, round(f))
        if not -60 <= n <= 125:
            return None, ""
        return float(n), "%d°F (%d°C)" % (n, round((n - 32) * 5.0 / 9))
    m = _DECADE.search(turn.text)
    if m:
        f = int(m.group("d")) * 10 + _PART.get(m.group("part") or "", 5)
        return float(f), "in the %s%s0s°F" % ((m.group("part") or ""), m.group("d"))
    return None, ""


def _band(f):
    if f >= 85:
        return "hot"
    if f >= 75:
        return "warm"
    if f >= 65:
        return "mild"
    if f >= 55:
        return "cool"
    if f >= 45:
        return "chilly"
    if f >= 33:
        return "cold"
    if f >= 10:
        return "freezing"
    return "bitter"


_COLDISH = frozenset(("chilly", "cold", "freezing", "bitter"))
_WARMISH = frozenset(("warm", "hot"))


def _condition(turn):
    """(kind, temperature band or "", how to show the temperature) for the weather the message names."""
    t = turn.text
    f, shown = _temperature(turn)
    band = _band(f) if f is not None else ""
    if not band:
        if _BITTER.search(t):
            band = "bitter"
        elif _FREEZING.search(t):
            band = "freezing"
        elif _COLD.search(t):
            band = "cold"
        elif _CHILLY.search(t):
            band = "chilly"
        elif _HOT.search(t):
            band = "hot"
        elif _WARM.search(t):
            band = "warm"
        elif _COOL.search(t):
            band = "cool"
        elif _MILD.search(t):
            band = "mild"
    if _STORM.search(t):
        return "storm", band, shown
    if _SNOW.search(t):
        return "snow", band, shown
    if _RAIN.search(t):
        if band in _COLDISH or band == "cool":
            return "rain_cold", band, shown
        if band in _WARMISH or _HUMID.search(t):
            return "rain_warm", band, shown
        return "rain", band, shown
    if _VARIABLE.search(t) and not shown:
        return "variable", band, shown
    if band:
        if not shown and (_WIND.search(t) and band in _COLDISH | {"cool"} or _HUMID.search(t)):
            return "", "", ""   # weather.wear.wind and weather.wear.humid answer these
        return band, band, shown
    if _SUN.search(t) and not _WIND.search(t):
        return "sun", "", shown
    if _FOG.search(t):
        return "fog", "", shown
    return "", "", ""


OUTFIT = {
    "hot": "wear loose, lightweight clothes in breathable fabrics like linen or thin cotton, in light colors "
           "that reflect the sun: a tee or linen shirt with shorts, a skirt or a sundress, and sandals or "
           "breathable sneakers. Add a wide-brimmed hat and sunglasses if you'll be out in the sun, and skip "
           "denim and polyester, which trap heat.",
    "warm": "shorts, a skirt or light trousers with a tee, tank or short-sleeved shirt in cotton or linen are "
            "plenty, with sandals or canvas sneakers. Bring sunglasses, plus a light layer if you'll be out after "
            "dark or somewhere air-conditioned.",
    "mild": "a tee or light long-sleeved top with jeans, chinos or a skirt and sneakers is just right. Bring a "
            "light layer, like a denim jacket, cardigan or overshirt, for the cooler morning and evening.",
    "cool": "go for jeans or trousers with a long-sleeved top or a light sweater, and a light jacket such as a "
            "denim jacket, bomber or trench. Closed shoes or sneakers work, and you can take the jacket off if "
            "the afternoon warms up.",
    "chilly": "you'll want a real jacket: a sweater or fleece over a long-sleeved top, jeans or trousers, and a "
              "light insulated jacket or a wool coat. Closed shoes or ankle boots, and a light scarf is handy if "
              "there's a breeze.",
    "cold": "dress in layers: a thermal or long-sleeved base layer, a warm sweater or fleece, and an insulated, "
            "windproof coat, plus a hat, gloves and a scarf. Wear warm socks with boots, and choose wool or "
            "synthetic fabrics over cotton, which feels cold once it's damp.",
    "freezing": "layer up: a thermal or merino base layer, top and bottom, a fleece or wool sweater, and a down "
                "or insulated parka that covers your hips. Add a warm hat that covers your ears, insulated "
                "gloves, a scarf, wool socks and insulated, waterproof boots.",
    "bitter": "wear a thermal base layer top and bottom, a fleece or wool sweater and a long down or insulated "
              "parka with a hood, plus a warm hat over your ears, mittens, a scarf or neck gaiter over your face, "
              "wool socks and insulated boots. Cover as much skin as you can: in wind chills below about -20°F "
              "(-29°C), frostbite can set in within 30 minutes.",
    "rain": "a waterproof jacket or raincoat with a hood is the key piece, with waterproof boots or shoes with a "
            "grippy sole and a compact umbrella. Choose quick-drying fabrics over denim and cotton, which stay "
            "soggy for hours.",
    "rain_cold": "wear a warm sweater or fleece under a waterproof, hooded jacket, waterproof boots with warm "
                 "socks, and skip denim and cotton, which stay wet and cold. Gloves and a compact umbrella finish "
                 "it off.",
    "rain_warm": "go light: a thin, breathable rain jacket over a tee, quick-drying shorts, a skirt or light "
                 "trousers, and sandals or shoes you don't mind getting wet. A heavy raincoat will just make you "
                 "sweat.",
    "snow": "wear insulated, waterproof boots with good grip and wool socks, a waterproof, insulated coat or parka "
            "over a sweater or fleece, and a thermal base layer if it's very cold. Add a warm hat, waterproof "
            "gloves and a scarf, and skip jeans if you'll be outside for long, since wet denim gets cold fast.",
    "storm": "if you can, stay in until it passes. If you have to go out, wear a hooded waterproof jacket instead "
             "of relying on an umbrella, which the wind will flip, plus waterproof shoes with good grip and "
             "something bright or reflective so drivers can see you.",
    "sun": "cover up with light, loose clothes, a wide-brimmed hat and UV-blocking sunglasses, and put sunscreen "
           "on any skin that's showing. Light, breathable fabrics keep you cool, and clothes with a UPF rating "
           "block even more sun.",
    "fog": "damp, foggy air feels colder than the thermometer says, so wear a warm layer under a water-resistant "
           "jacket, and shoes that can handle wet ground. Something light-colored or reflective makes you easier "
           "to see near roads.",
    "variable": "dress in layers you can peel off: a tee or light top, a sweater or cardigan over it and a light "
                "jacket for the morning, with jeans or trousers that work all day. A tote or backpack makes it "
                "easy to carry the layers once it warms up.",
}

WORK = {
    "warm": "For the office, swap shorts for lightweight linen or cotton trousers, a midi skirt or a breathable "
            "dress, and keep a cardigan for the air conditioning.",
    "mild": "For work, chinos or tailored trousers with a knit or a blazer as the layer look polished.",
    "cold": "For work, a wool coat over a sweater and trousers looks polished, and you can carry office shoes and "
            "change out of your boots.",
    "rain": "For work, carry office shoes in a bag and change out of the wet ones when you arrive.",
}
_WORK_KEY = {"hot": "warm", "warm": "warm", "mild": "mild", "cool": "mild", "chilly": "cold", "cold": "cold",
             "freezing": "cold", "bitter": "cold", "snow": "cold", "rain": "rain", "rain_cold": "rain",
             "rain_warm": "rain", "storm": "rain", "variable": "mild"}

_NAMES = {"hot": "in that heat", "warm": "when it's that warm", "mild": "in mild weather",
          "cool": "when it's cool", "chilly": "when it's chilly", "cold": "in the cold", "freezing": "in freezing "
          "weather", "bitter": "in that kind of cold", "rain": "in the rain", "rain_cold": "in cold rain",
          "rain_warm": "in warm rain", "snow": "in the snow", "storm": "in a storm", "sun": "in strong sun",
          "fog": "in damp weather", "variable": "on a day like that"}


def _plural(name):
    return not name.startswith(("a ", "an ")) and name not in ("long sleeves",)


# Shorts at the office: the whole answer, since the warm-weather outfit would suggest them.
_OFFICE = ("Most offices still find %s too casual, even in the heat: lightweight linen or cotton trousers, a midi "
           "skirt or a breathable dress keep you cool and look professional, with a cardigan for the air "
           "conditioning.")


def _verdict(group, name, kind, band, work=False):
    """The first sentence for a yes/no ask about one piece, or "" when the outfit answers it."""
    where = _NAMES.get(kind, "")
    cold = band in ("cold", "freezing", "bitter") or kind in ("snow", "rain_cold")
    warm = band in _WARMISH or kind in ("rain_warm",)
    it = "they're" if _plural(name) else "it's"
    if group == "outer":
        if kind in ("rain", "rain_cold", "storm"):
            return "Yes, a waterproof jacket with a hood is the most useful thing you can wear %s." % where
        if kind == "rain_warm":
            return "A thin, breathable rain jacket, yes, but skip anything heavy or you'll overheat."
        if cold or kind == "snow":
            return "Yes, definitely: you'll want a warm, insulated coat %s, not just a light jacket." % where
        if band == "chilly":
            return "Yes."
        if band == "cool":
            return "Yes, a light one."
        if band == "mild" or kind == "variable":
            return "A light layer, yes: a denim jacket, cardigan or overshirt is all you need, mostly for the " \
                   "morning and evening."
        if warm:
            return "No, you won't need one %s; just bring a light layer for air conditioning or the evening." % where
        return ""
    if group == "summer":
        if work and (warm or band == "mild") and name in ("shorts", "flip-flops", "a tank top"):
            return _OFFICE % name
        if kind == "rain_warm":
            return "Yes, in warm rain %s fine, and %s dry faster than jeans." % (it, "they" if _plural(name) else "it")
        if warm and kind != "storm":
            return "Yes, %s a good call %s." % (it, where)
        if band == "mild" or kind == "variable":
            return "Probably, yes: %s comfortable in the afternoon, but bring a light layer for the morning and " \
                   "evening." % it
        if cold or band in ("cool", "chilly") or kind in ("snow", "storm", "rain", "rain_cold"):
            return "I'd skip %s: jeans or trousers and closed shoes will be much more comfortable %s." % (
                "them" if _plural(name) else "it", where)
        return ""
    if group == "boots":
        if kind in ("rain", "rain_cold", "rain_warm", "storm"):
            return "Yes, waterproof boots are the best choice %s, and a grippy sole helps on wet pavement." % where
        if kind == "snow":
            return "Yes: insulated, waterproof boots with good grip are a must in the snow."
        if cold:
            return "Yes, insulated boots with wool socks will keep your feet warm %s." % where
        if band in ("chilly", "cool"):
            return "Ankle boots are a good choice, yes, though sneakers work too if it's dry."
        if warm or band == "mild":
            return "No need: sneakers or sandals will be more comfortable %s." % where
        return ""
    if group == "umbrella":
        if kind == "storm":
            return "A hooded waterproof jacket is safer than an umbrella in a storm: strong wind flips umbrellas, " \
                   "and you shouldn't carry one with lightning around."
        if kind.startswith("rain"):
            return "Yes, bring one, and a hooded rain jacket is even better if it's windy."
        if kind == "snow":
            return "You can skip it: a hooded, waterproof coat handles snow better."
        return ""
    if group == "hat":
        if kind == "sun" or warm:
            return "Yes, a wide-brimmed hat shades your face, ears and neck, which sunscreen often misses."
        if cold or band == "chilly" or kind == "snow":
            return "Yes, a warm hat that covers your ears makes a big difference %s." % where
        if kind.startswith("rain"):
            return "A hood or a waterproof hat beats an umbrella you have to hold, yes."
        return ""
    if group == "winter":
        if cold or kind == "snow":
            return "Yes, bring %s: covering your hands, ears and neck makes a big difference %s." % (
                "them" if _plural(name) else "it", where)
        if band == "chilly":
            return "Light gloves and a scarf are nice to have, especially if there's a breeze."
        if warm or band in ("mild", "cool"):
            return "No, you won't need %s %s." % ("them" if _plural(name) else "it", where)
        return ""
    if group == "sunglasses":
        if kind in ("sun", "snow") or warm:
            return "Yes, sunglasses with UV protection are worth it%s." % (
                ": snow reflects a lot of glare" if kind == "snow" else "")
        return ""
    if group == "jeans":
        if warm:
            return "I'd skip them: denim is heavy and traps heat, so go for linen or cotton trousers or shorts."
        if kind.startswith("rain") or kind in ("snow", "storm"):
            return "Skip them if you can: wet denim stays soggy and cold for hours, so quick-drying trousers " \
                   "are better."
        if cold:
            return "Jeans are fine for a short time out, but denim doesn't insulate, so add thermal leggings " \
                   "underneath for longer."
        if band in ("mild", "cool", "chilly"):
            return "Yes, jeans are perfect for that weather."
        return ""
    if group == "layers":
        if band == "bitter" or band == "freezing":
            return "Three, with a thermal base top and bottom: a base layer, a warm fleece or wool middle layer and " \
                   "an insulated, windproof coat."
        if cold or kind == "snow":
            return "Three is the usual: a base layer, a warm middle layer and an insulated outer coat."
        if band in ("chilly", "cool"):
            return "Two is plenty: a long-sleeved top or light sweater and a jacket."
        if warm or band == "mild":
            return "Just one, plus a light layer to carry for the evening."
        return ""
    return ""


def _first(s):
    """The first sentence of an outfit, to follow a verdict without repeating it at length."""
    m = re.search(r"[.] (?=[A-Z])", s)
    return s[:m.start() + 1] if m else s


def _cap(s):
    return s[:1].upper() + s[1:]


class WeatherWear(object):
    name = "weather_wear"
    keywords = _WEAR_WORDS
    priority = 3

    def propose(self, turn, ctx):
        t = turn.text
        if _SKIP.search(t):
            return []
        focus = turn.focus or t
        open_ask = _OPEN.search(t)
        piece = None
        if _PIECE_ASK.search(focus):
            for rx, group, name in _PIECE_RX:
                if rx.search(focus):
                    piece = (group, name)
                    break
            if piece is None and _DRESS.search(focus):
                piece = ("summer", "a dress")
        if not open_ask and piece is None:
            return []
        kind, band, shown = _condition(turn)
        if not kind:
            return []
        outfit = OUTFIT[kind]
        work = bool(_WORK.search(t))
        verdict = _verdict(piece[0], piece[1], kind, band, work) if piece else ""
        if piece and not verdict and not open_ask:
            return []   # a piece this weather says nothing about: fashion.weather.should_i_wear answers it
        if verdict:
            outfit = _first(outfit)
        lead = ""
        if shown and kind not in ("storm", "fog", "sun", "variable"):
            where = "With temperatures %s" % shown if shown.startswith("in the") else "At around %s" % shown
            lead = where + (" and snow, " if kind == "snow" else " and rain, " if kind.startswith("rain") else ", ")
        body = lead + outfit if lead else _cap(outfit)
        parts = [verdict, body] if verdict else [body]
        if piece and verdict == _OFFICE % piece[1]:
            parts = [verdict]
        if work and _WORK_KEY.get(kind) in WORK and not (piece and piece[0] == "summer"):
            parts.append(WORK[_WORK_KEY[kind]])
        text = " ".join(p for p in parts if p)
        return [Candidate(text, SCORE_PIECE if verdict else SCORE, note="weather_wear." + kind)]


MODULE = WeatherWear()
