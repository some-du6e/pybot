"""Weather alerts: what a watch, a warning and an advisory mean, for the hazard the user names.

"What's the difference between a tornado watch and a warning?", "What does a winter storm advisory
mean?", "What is a red flag warning?", "What does an amber weather warning mean?". Asks for today's
alerts ("Is there a tornado warning?", "Any storm warnings tonight?") are live asks
(pybot/live/weather.py), and what to do in a tornado or a flood is weather.storms.*. Task #198.
"""

import re

# (words that name the hazard, its name in the reply, {level: (product name or None, meaning)}).
# The first hazard whose words appear wins, so narrow names come before broad ones.
_HAZARDS = [
    (r"tornado\w*|twisters?", "tornado", {
        "watch": (None, "conditions are right for tornadoes to form in and near your area over the next several "
                        "hours, so stay alert and know where you'd shelter"),
        "warning": (None, "a tornado has been spotted or picked up on radar nearby, so get to a basement or a "
                          "windowless inner room on the lowest floor right away")}),
    (r"severe (?:thunder)?storms?|thunderstorms?|severe weather", "severe thunderstorm", {
        "watch": (None, "conditions are right for storms with large hail and damaging winds over the next several "
                        "hours, so keep an eye on the sky and your alerts"),
        "warning": (None, "a storm with hail at least an inch (2.5 cm) across or winds of 58 mph (93 km/h) or more "
                          "is happening or about to hit, so get indoors and away from windows")}),
    (r"flash floods?|floods?|flooding", "flood", {
        "watch": (None, "heavy rain could cause flooding, so be ready to move to higher ground"),
        "warning": (None, "flooding is happening or about to, so get to higher ground now and never drive through "
                          "floodwater: a foot (30 cm) of moving water can float a car"),
        "advisory": (None, "minor flooding of streets, creeks and low spots is expected, more a nuisance than a "
                           "danger, but still keep off flooded roads")}),
    (r"tropical storms?", "tropical storm", {
        "watch": (None, "winds of 39 to 73 mph (63 to 118 km/h) are possible within about 48 hours, so start "
                        "getting ready"),
        "warning": (None, "those winds are expected within about 36 hours, so finish preparing and stay off the "
                          "roads once it arrives")}),
    (r"hurricanes?|typhoons?|cyclones?", "hurricane", {
        "watch": (None, "hurricane conditions, with winds of 74 mph (119 km/h) or more, are possible within about "
                        "48 hours, so start your preparations"),
        "warning": (None, "hurricane conditions are expected within about 36 hours, so finish preparing and leave "
                          "if officials order an evacuation")}),
    (r"blizzards?", "blizzard", {
        "warning": (None, "winds of 35 mph (56 km/h) or more and blowing snow will cut visibility to under a "
                          "quarter mile (400 m) for at least three hours, so don't travel")}),
    (r"ice storms?|freezing rain", "ice storm", {
        "warning": (None, "a quarter inch (6 mm) or more of ice is expected, enough to bring down trees and power "
                          "lines, so stay off the roads and be ready for an outage")}),
    (r"winter storms?|winter weather|snow ?storms?|heavy snow|snow|snowfall|sleet", "winter storm", {
        "watch": (None, "heavy snow, sleet or ice is possible in the next day or two, so stock up and plan to "
                        "stay put"),
        "warning": (None, "heavy snow or ice is expected and travel will be dangerous, so avoid driving and keep "
                          "supplies at home"),
        "advisory": ("winter weather advisory", "snow, sleet or ice will make roads slippery and travel slow, "
                                                "but it shouldn't be dangerous if you take it slowly")}),
    (r"red flag|fire weather|wildfires?|fire danger", "fire", {
        "watch": ("fire weather watch", "hot, dry, windy weather that lets wildfires spread fast is possible in "
                                        "the next day or two"),
        "warning": ("red flag warning", "warm temperatures, very low humidity and strong winds make it easy for "
                                        "wildfires to start and spread fast, so don't burn anything outdoors, be "
                                        "careful with grills and never toss a cigarette")}),
    (r"(?:excessive |extreme )?heat(?: ?waves?)?|hot weather", "heat", {
        "watch": (None, "dangerous heat is possible in the next day or two, so plan how you'll stay cool"),
        "warning": ("extreme heat warning", "dangerous heat is expected, often with a heat index of 105 °F "
                                            "(41 °C) or more, so stay in air conditioning in the afternoon, drink "
                                            "water often and check on older neighbors"),
        "advisory": (None, "it'll be hot enough to make people ill, usually with a heat index of 100 °F (38 °C) "
                           "or more, so drink plenty of water, rest in the shade and skip hard exercise at "
                           "midday")}),
    (r"wind chill|extreme cold|cold weather|cold", "extreme cold", {
        "watch": (None, "dangerously cold wind chills are possible in the next day or two"),
        "warning": (None, "wind chills cold enough to give bare skin frostbite in 30 minutes or less are "
                          "expected, so keep trips outside short and cover every bit of skin"),
        "advisory": (None, "it'll be cold enough to be risky outdoors, so wear layers and cover your hands, ears "
                           "and face")}),
    (r"high winds?|winds?|gales?", "wind", {
        "watch": ("high wind watch", "damaging winds are possible in the next day or two"),
        "warning": ("high wind warning", "sustained winds of 40 mph (64 km/h) or more, or gusts of 58 mph "
                                         "(93 km/h) or more, are expected, enough to bring down trees and power "
                                         "lines"),
        "advisory": ("wind advisory", "sustained winds of 31 to 39 mph (50 to 63 km/h) or gusts of 46 mph "
                                      "(74 km/h) or more are expected, enough to blow loose things around and make "
                                      "tall vehicles hard to handle, so tie down anything outside")}),
    (r"frost|freeze|freezing", "freeze", {
        "watch": (None, "temperatures at or below freezing are possible in the next day or two"),
        "warning": (None, "temperatures at or below 32 °F (0 °C) are expected, cold enough to kill tender plants, "
                          "so cover or bring them in and protect outdoor pipes"),
        "advisory": ("frost advisory", "frost is likely as temperatures drop into the mid-30s °F (1 to 2 °C), "
                                       "so cover tender plants overnight")}),
    (r"(?:dense )?fog", "dense fog", {
        "advisory": (None, "fog will cut visibility to a quarter mile (400 m) or less, so slow down, use low "
                           "beams and leave plenty of space")}),
    (r"small craft|boats?|boating|marine", "small craft", {
        "advisory": (None, "winds or waves are rough enough to be dangerous for small boats, so stay in port if "
                           "yours is small or you're not experienced")}),
    (r"tsunamis?", "tsunami", {
        "watch": (None, "an earthquake could have set off a tsunami, so stay tuned and be ready to move"),
        "warning": (None, "a dangerous tsunami is expected or already on its way, so move inland or to high "
                          "ground right away"),
        "advisory": (None, "strong currents and waves are expected near the water, so stay out of the sea and "
                           "away from beaches and harbors")}),
    (r"air quality|smoke|pollution|smog", "air quality", {
        "alert": (None, "pollution or smoke is expected to reach unhealthy levels, an air quality index above "
                        "100, so limit time outdoors, especially for kids, older people and anyone with asthma")}),
]
_HAZARD_RX = [(re.compile(r"(?:^| )(?:" + words + r")(?= |$)"), name, levels) for words, name, levels in _HAZARDS]

# Any hazard: the three levels in plain terms.
_GENERIC = {
    "watch": "conditions are right for dangerous weather to develop, so stay alert and have a plan",
    "warning": "dangerous weather is happening or about to hit, so act on it now",
    "advisory": "the weather will be a nuisance and could be risky if you're careless, so take extra care",
}
_SHORT = {
    "watch": "conditions are right for it to develop, so stay alert",
    "warning": "it's happening or about to, so act now",
    "advisory": "it's a nuisance that calls for care rather than action",
}
_LEVEL_RX = [("watch", re.compile(r"(?:^| )watch(?:es)?(?= |$)")),
             ("warning", re.compile(r"(?:^| )warnings?(?= |$)")),
             ("advisory", re.compile(r"(?:^| )advisor(?:y|ies)(?= |$)"))]
# The UK Met Office and most of Europe grade warnings by color instead.
_COLOR = re.compile(r"(?:^| )(?:yellow|amber|orange|red) (?:\w+ ){0,2}warnings?(?= |$)")
_COLOR_ANSWER = ("Weather warnings in the UK and much of Europe come in three colors: yellow means be aware, since "
                 "the weather could cause some disruption; amber (orange in Europe) means be prepared, with a real "
                 "risk of travel delays, power cuts and danger to life; and red means take action, because "
                 "dangerous weather is expected, so follow what the emergency services advise.")


def _article(word):
    return "an" if word[:1] in "aeiou" else "a"


def _product(hazard, levels, level):
    """The name of one alert: "tornado watch", "red flag warning", "winter weather advisory"."""
    own = levels.get(level, (None, None))[0]
    return own or "%s %s" % (hazard, level)


def _meaning(levels, level):
    entry = levels.get(level) or levels.get("alert")
    return entry[1] if entry else _GENERIC[level]


def alert_answer(turn, ctx=None):
    text = turn.text
    if _COLOR.search(text) and "red flag" not in text:
        return _COLOR_ANSWER
    hazard, levels = None, {}
    for rx, name, table in _HAZARD_RX:
        if rx.search(text):
            hazard, levels = name, table
            break
    asked = [level for level, rx in _LEVEL_RX if rx.search(text)]
    if hazard == "air quality" or (hazard and not asked and "alert" in levels):
        return "An air quality alert means %s." % levels["alert"][1]
    if not asked:
        asked = [level for level in ("watch", "warning", "advisory") if level in levels] or ["watch", "warning",
                                                                                              "advisory"]
    if hazard is None:
        hazard = "weather"
    elif hazard == "flood" and "flash flood" in text:
        hazard = "flash flood"
    if len(asked) == 1:
        level = asked[0]
        name = _product(hazard, levels, level)
        first = "%s %s means %s." % (_article(name).capitalize(), name, _meaning(levels, level))
        if level == "watch":
            other = _product(hazard, levels, "warning")
            return first + " %s %s is the step up: %s." % (
                _article(other).capitalize(), other, _SHORT["warning"])
        if level == "warning":
            return first + " That's a step up from a watch, which only means conditions are right for it."
        other = _product(hazard, levels, "warning")
        return first + " %s %s is more serious: %s." % (_article(other).capitalize(), other, _SHORT["warning"])
    parts = []
    for i, level in enumerate(asked):
        name = _product(hazard, levels, level) if i == 0 else level
        if i > 0 and levels.get(level, (None, None))[0]:
            name = levels[level][0]
        parts.append("%s %s means %s" % (_article(name), name, _meaning(levels, level)))
    sentence = "; ".join(parts) + "."
    return sentence[0].upper() + sentence[1:]


_LEVELS = ["watch", "watches", "warning", "warnings", "advisory", "advisories", "alert", "alerts"]
_HAZARD_WORDS = ["tornado*", "twister*", "thunderstorm*", "severe storm*", "severe weather", "storm", "storms",
                 "flood*", "flash flood*", "hurricane*", "tropical storm*", "typhoon*", "cyclone*", "winter storm*",
                 "winter weather", "snowstorm*", "snow storm*", "snow", "blizzard*", "ice storm*", "freezing rain",
                 "heat", "excessive heat", "extreme heat", "heat wave*", "heatwave*", "red flag", "fire weather",
                 "wildfire*", "wind", "winds", "high wind*", "gale*", "frost", "freeze", "dense fog", "fog",
                 "small craft", "marine", "tsunami*", "air quality", "smoke", "wind chill", "extreme cold",
                 "weather", "yellow", "amber", "orange", "red", "met office", "national weather service", "nws"]
_MEANING = ["mean", "means", "meaning", "meant", "difference", "differences", "different", "differ", "versus", "vs",
            "compared", "compare", "what is a", "what is an", "what are", "what is the difference", "definition",
            "define", "explain", "stand for", "stands for", "levels", "types", "kinds", "how serious", "how bad",
            "how dangerous", "more serious", "more dangerous", "worse", "issued", "issue", "when do they"]

ENTRIES = [
    {"id": "weather.alerts.meaning",
     "any": _LEVELS,
     "also": [_HAZARD_WORDS, _MEANING],
     "not": ["warning sign", "warning signs", "warning light*", "warning label*", "check engine", "dashboard",
             "smoke alarm*", "smoke detector*", "fire alarm*", "carbon monoxide", "relationship*", "red flags",
             "amber alert*", "virus", "scam*", "what should i do", "what should we do", "what do i do",
             "what to do", "how do i prepare", "how to prepare", "how should i prepare", "stay safe", "best way",
             "watch out", "watch the", "watch it", "watch a", "watch tv", "watch movies", "game", "show"],
     "answers": [alert_answer],
     "weight": 0.12,
     "ask": ""},
]
