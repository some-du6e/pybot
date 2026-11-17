"""Weather numbers people read off a forecast and ask about: UV index, heat index, wind chill, air
quality index, dew point, pollen count, air pressure, and how wind and tornadoes are measured.

"What does the UV index mean?", "Is a UV index of 8 bad?", "What AQI is unhealthy?", "What dew point
is comfortable?", "How are tornadoes rated?". Today's reading ("What's the UV index today?") is a live
ask (pybot/live/weather.py); a reading the user gives is not (understanding/live.py). Task #198.
"""

import re

_MEANS = ["mean", "means", "meaning", "what is a", "what is an", "what is the", "what is", "what does", "explain",
          "definition", "define", "how is", "how does", "how do they", "calculated", "calculate", "work", "works",
          "measure", "measured", "measures", "scale", "difference", "versus", "vs", "stand for", "stands for",
          "exactly", "actually", "anyway", "how do you read", "understand"]
_GRADE = ["high", "low", "safe", "unsafe", "dangerous", "bad", "good", "ok", "okay", "fine", "harmful", "unhealthy",
          "healthy", "normal", "comfortable", "uncomfortable", "level", "levels", "number", "reading", "worry",
          "worried", "concern*", "too high", "too much", "risky", "strong"]


def _number(text, names):
    """The reading the user gives next to a name: "uv index of 8", "an aqi of 160", "a 9 uv index"."""
    m = re.search(r"(?:^| )(?:%s)(?: (?:is|was|of|at|reading|level|rating|will be|today|tomorrow|says|hit|hits"
                  r"|reached|around|about|over|above|near)){0,3} (\d{1,3})(?= |$)" % names, text)
    if not m:
        m = re.search(r"(?:^| )(\d{1,3}) (?:%s)(?= |$)" % names, text)
    return int(m.group(1)) if m else None


_WORRY = re.compile(r"(?:^| )(?:bad|dangerous|high|harmful|unhealthy|unsafe|risky|strong|too high|too much"
                    r"|worry|worried|concern\w*)(?= |$)")
_FINE = re.compile(r"(?:^| )(?:safe|ok|okay|fine|good|low|normal|healthy|alright|all right)(?= |$)")

_UV_BANDS = [
    (2, "low", "most people can be outside without burning, though sunglasses still help on bright days"),
    (5, "moderate", "wear sunscreen and a hat if you're out for more than about half an hour, and find shade "
                    "around midday"),
    (7, "high", "unprotected skin can burn in about 20 minutes, so use SPF 30 or higher, wear a hat and "
                "sunglasses, and stay in the shade from about 10 am to 4 pm"),
    (10, "very high", "fair skin can burn in about 15 minutes, so cover up, reapply SPF 30+ every two hours and "
                      "avoid the midday sun"),
    (999, "extreme", "bare skin can burn in under 10 minutes, so stay in the shade at midday and cover up fully"),
]
_UV_GENERAL = ("The UV index rates how strong the sun's burning rays are, from 0 up to 11 and beyond: 0 to 2 is low, "
               "3 to 5 moderate, 6 to 7 high, 8 to 10 very high and 11+ extreme. From 3 up, wear sunscreen, a hat "
               "and sunglasses, and at 8 or more unprotected skin can burn in about 15 minutes. It peaks around "
               "midday and can be high even on cloudy days.")

_AQI_BANDS = [
    (50, "good", "the air is clean, so enjoy being outside"),
    (100, "moderate", "it's fine for most people, though anyone unusually sensitive to pollution may want to take "
                      "it easier outdoors"),
    (150, "unhealthy for sensitive groups", "kids, older adults, pregnant women and people with asthma or heart or "
                                            "lung disease should cut back on long or hard outdoor exercise, while "
                                            "most others are fine"),
    (200, "unhealthy", "everyone should keep outdoor exercise short and light, and sensitive groups should stay "
                       "inside with the windows closed"),
    (300, "very unhealthy", "everyone should avoid hard outdoor activity, keep windows shut and run an air "
                            "purifier if you have one"),
    (999, "hazardous", "stay indoors with the windows and doors closed, run an air purifier, and wear an N95 mask "
                       "if you have to go out"),
]
_AQI_GENERAL = ("The air quality index (AQI) rates air pollution from 0 to 500: 0 to 50 is good, 51 to 100 moderate, "
                "101 to 150 unhealthy for sensitive groups like kids, older people and anyone with asthma, 151 to "
                "200 unhealthy for everyone, 201 to 300 very unhealthy and above 300 hazardous. Above 100, move hard "
                "exercise indoors, and keep windows shut on smoky days.")


# A here-and-now cue: the user wants today's reading, which only their weather app has.
_NOW = re.compile(r"(?:^| )(?:today|tonight|tomorrow|right now|now|currently|this (?:morning|afternoon|evening|week"
                  r"|weekend)|outside|out there|in my area|near me|where i live|where i am)(?= |$)")


def _reading(general, now):
    """An answer function: today's reading is in the user's app; otherwise what the number means."""
    def answer(turn, ctx=None):
        return now if _NOW.search(turn.text) else general
    return answer


def _graded(turn, names, bands, label, general, now):
    """A reading's band and what to do, with yes or no first when the user asks whether it's bad or safe."""
    value = _number(turn.text, names)
    if value is None:
        return now if _NOW.search(turn.text) else general
    for top, band, advice in bands:
        if value <= top:
            break
    rank = [b[1] for b in bands].index(band)
    lead = ""
    if turn.qtype == "yesno":
        if _WORRY.search(turn.text):
            lead = "Yes, " if rank >= 2 else ("No, " if rank == 0 else "Somewhat, ")
        elif _FINE.search(turn.text):
            lead = "Yes, " if rank == 0 else ("Mostly, " if rank == 1 else "Not without care, ")
    body = "%s of %d is %s: %s." % (label, value, band, advice)
    if lead:
        return lead + body[0].lower() + body[1:]
    return body


_UV_NOW = ("I can't see today's reading where you are, but your weather app shows the UV index hour by hour, and it "
           "peaks around midday. At 3 or more wear sunscreen, a hat and sunglasses; at 8 or more unprotected skin "
           "can burn in about 15 minutes.")
_AQI_NOW = ("I can't see live readings, but AirNow.gov in the US, or the IQAir app anywhere, shows your area's AQI "
            "hour by hour. Up to 50 is good and 51 to 100 moderate; above 100, kids, older people and anyone with "
            "asthma should take it easy outside, and above 150 everyone should.")


def uv_answer(turn, ctx=None):
    return _graded(turn, r"uv index|uv|uvi|uv level|uv rating|ultraviolet index", _UV_BANDS, "A UV index",
                   _UV_GENERAL, _UV_NOW)


def aqi_answer(turn, ctx=None):
    return _graded(turn, r"aqi|air quality index|air quality|air quality level|air quality reading", _AQI_BANDS,
                   "An AQI", _AQI_GENERAL, _AQI_NOW)


ENTRIES = [
    {"id": "weather.index.uv",
     "any": ["uv index", "uv indexes", "ultraviolet index", "uv level", "uv levels", "uv rating", "uvi"],
     "also": [_MEANS + _GRADE + ["sunscreen", "burn", "burns", "sunburn*", "tan", "tanning", "outside", "go out",
                                 "kids", "child*", "baby", "babies"]],
     "answers": [uv_answer],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.index.heat_index",
     "any": ["heat index", "heat indexes", "heat indices"],
     "also": [_MEANS + _GRADE + ["feels like", "feel like", "humidity", "temperature", "exercise", "outside"]],
     "answers": [_reading(
         "The heat index is how hot it feels once humidity is added to the air temperature, because sweat can't "
         "evaporate as well in damp air: 90 °F (32 °C) at 60% humidity feels like 100 °F (38 °C). From about 90 °F "
         "(32 °C) heat cramps and exhaustion become possible with exertion, and above 103 °F (39 °C) heatstroke is "
         "a real risk, so rest in the shade and drink water often.",
         "I can't see today's reading, but your weather app's 'feels like' temperature is the heat index on hot, "
         "humid days. Above about 90 °F (32 °C) take it easy outside, and above 103 °F (39 °C) heatstroke becomes a "
         "real risk, so rest in the shade and drink water often.")],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.index.wind_chill",
     "any": ["wind chill", "windchill", "wind chill factor", "wind chills"],
     "also": [_MEANS + _GRADE + ["frostbite", "feels like", "feel like", "actual temperature", "real temperature",
                                 "pipes", "car", "freeze", "cold"]],
     "not": ["what should i wear", "what to wear", "what do i wear", "dress", "clothes", "clothing", "outfit",
             "jacket", "coat"],
     "answers": [_reading(
         "Wind chill is how cold it feels on bare skin once the wind is counted in, because moving air strips body "
         "heat away faster: 0 °F (-18 °C) with a 15 mph wind feels like -19 °F (-28 °C), cold enough for frostbite "
         "in about 30 minutes. It only affects people and animals, so it won't freeze pipes or a car any faster "
         "than the actual temperature does.",
         "I can't see the reading where you are, but your weather app's 'feels like' temperature is the wind chill "
         "on cold, windy days. Once it drops to about -18 °F (-28 °C), bare skin can get frostbite in 30 minutes, "
         "so cover your face, ears and hands.")],
     "weight": 0.05,
     "ask": ""},

    {"id": "weather.index.aqi",
     "any": ["aqi", "air quality index", "air quality level", "air quality levels", "air quality reading*",
             "air quality number", "air quality scale"],
     "also": [_MEANS + _GRADE + ["exercise", "run", "running", "jog*", "walk", "walking", "outside", "outdoors",
                                 "kids", "child*", "asthma", "mask", "smoke", "wildfire*"]],
     "not": ["car", "car's", "cabin air", "air purifier", "purifier", "air filter*", "vacuum*"],
     "answers": [aqi_answer],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.index.dew_point",
     "any": ["dew point", "dewpoint", "dew points", "dewpoints"],
     "also": [_MEANS + _GRADE + ["tell", "tells", "matter", "matters", "important", "humidity", "muggy", "sticky",
                                 "humid", "relative humidity"]],
     "answers": [_reading(
         "The dew point is the temperature the air would have to cool to for dew to form, so it shows how much "
         "moisture is really in the air. Below about 55 °F (13 °C) feels dry and comfortable, 60 to 65 °F (16 to "
         "18 °C) starts to feel sticky, and above 70 °F (21 °C) is muggy and oppressive. Unlike relative humidity, "
         "it doesn't swing up and down as the day warms and cools.",
         "I can't see today's reading, but most weather apps list the dew point in the day's details. Under about "
         "55 °F (13 °C) feels comfortable, 60 to 65 °F (16 to 18 °C) sticky, and above 70 °F (21 °C) muggy and "
         "oppressive.")],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.index.pollen_count",
     "any": ["pollen count", "pollen counts", "pollen level", "pollen levels", "pollen index", "pollen forecast",
             "pollen forecasts"],
     "also": [_MEANS + ["high", "low", "moderate", "very high", "number", "numbers", "how do they", "come from",
                        "figure out", "counted", "count it", "worst", "highest", "peak"]],
     "not": ["today", "tonight", "tomorrow", "right now", "this week", "near me", "in my area", "where can i"],
     "answers": ["A pollen count is the number of pollen grains in a cubic meter of air over 24 hours, caught on a "
                 "sticky trap and counted under a microscope. Forecasts turn it into low, moderate, high or very "
                 "high for trees, grass and weeds; counts run highest on warm, dry, windy days and drop after rain, "
                 "so on high days keep windows shut and shower after being outside."],
     "weight": 0.05,
     "ask": ""},

    {"id": "weather.index.pressure",
     "any": ["barometer*", "barometric pressure", "air pressure", "atmospheric pressure", "high pressure",
             "low pressure", "pressure system*", "high pressure system*", "low pressure system*"],
     "also": [["weather", "rain", "rainy", "storm", "storms", "stormy", "forecast*", "sunny", "clear", "cloudy",
               "falling", "rising", "drop", "drops", "dropping", "predict*", "measure*", "mean", "means", "what is a",
               "what does", "difference", "versus", "vs", "bring", "brings", "cause", "causes", "affect*"]],
     "not": ["tire*", "tyre*", "blood pressure", "water pressure", "pressure cooker", "peer pressure", "bike",
             "ball", "ears", "ear", "headache*", "migraine*", "joint*", "knee*", "arthritis", "fish", "fishing",
             "plane", "flight", "cabin", "altitude", "boil*", "work", "job", "stress*", "shower", "faucet", "tap"],
     "answers": ["Air pressure is the weight of the air above you, measured with a barometer; normal at sea level is "
                 "about 1013 hPa (29.92 inches of mercury). High pressure means sinking air, which usually brings "
                 "clear, calm weather, while low pressure means rising air that cools into clouds, so it brings wind "
                 "and rain. A barometer falling fast is a good sign a storm is on the way."],
     "ask": ""},

    {"id": "weather.scale.tornado",
     "any": ["ef scale", "enhanced fujita*", "fujita*", "ef0", "ef1", "ef2", "ef3", "ef4", "ef5", "ef 0", "ef 1",
             "ef 2", "ef 3", "ef 4", "ef 5", "rated", "rate", "rating", "ratings", "measured", "measure", "classified",
             "classify", "category", "categories", "scale", "strength"],
     "also": [["tornado", "tornadoes", "tornados", "twister", "twisters"]],
     "not": ["hurricane*", "survive", "survival", "safe", "safety", "shelter", "what should i do", "what to do", "insurance"],
     "answers": ["Tornadoes are rated after they pass on the Enhanced Fujita (EF) scale, from the damage they leave: "
                 "EF0 (65 to 85 mph winds) peels shingles and snaps branches, EF2 (111 to 135 mph) tears roofs off "
                 "houses, and EF5 (over 200 mph) sweeps well-built homes off their foundations. Most tornadoes are "
                 "EF0 or EF1; EF4 and EF5 are rare but cause most of the deaths."],
     "weight": 0.05,
     "ask": ""},

    {"id": "weather.wind.measured",
     "any": ["wind speed", "wind speeds", "wind", "winds", "wind strength", "how windy", "wind direction",
             "anemometer*", "wind vane*", "weather vane*"],
     "also": [["measure", "measured", "measures", "measuring", "measurement", "instrument", "instruments", "tool",
               "tools", "device", "devices", "anemometer*", "gauge", "what is used", "record", "recorded"]],
     "not": ["wind turbine*", "wind power", "wind energy", "wind farm*", "body", "breath*", "lung*", "fart*",
             "woodwind*", "wind instrument*", "flute", "clarinet", "saxophone", "trumpet"],
     "answers": ["With an anemometer: its three or four cups catch the wind and spin the shaft, faster as the wind "
                 "picks up, and a magnet and sensor inside count the turns per second, which the station converts "
                 "into mph, km/h or knots. Readings are averaged over a few seconds with the strongest gust shown "
                 "too, a vane beside it points into the wind for direction, and official ones sit 10 m (33 ft) up."],
     "weight": 0.05,
     "ask": ""},
]
