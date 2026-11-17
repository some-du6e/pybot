"""Wind, humidity and fog: how humidity is measured and why it makes heat feel worse, damp air
at home, wind for kites and for sailing, and driving in fog. Wind forecasts are live asks
(pybot/live/weather.py); dry indoor air is home.climate.dry_air."""

_HUMID = ["humidity", "humid", "muggy", "sticky weather", "sticky air", "moisture in the air"]

ENTRIES = [
    {"id": "weather.humidity.measured",
     "any": ["humidity", "relative humidity", "hygrometer*", "dew point"],
     "also": [["measure", "measured", "measures", "measuring", "measurement", "hygrometer*", "what instrument",
               "what tool", "what device", "percent", "percentage", "what does", "mean", "means", "work out",
               "calculate*", "relative"]],
     "not": ["house", "home", "room", "bedroom", "basement", "indoor*", "plant*", "hair", "skin", "guitar",
             "piano", "humidifier", "dehumidifier", "baby", "nursery", "reduce", "lower", "increase", "raise"],
     "answers": ["With a hygrometer. Forecasts give relative humidity: how much water vapor the air holds compared "
                 "with the most it could hold at that temperature, as a percentage, so 100% means fully "
                 "saturated. The dew point, the temperature at which dew would form, is a better guide to how "
                 "muggy it feels: above about 18 °C (65 °F) it starts to feel sticky."],
     "ask": ""},

    {"id": "weather.humidity.feels_hotter",
     "any": _HUMID,
     "also": [["feel hotter", "feels hotter", "feel so hot", "feels so hot", "feel worse", "feels worse",
               "hotter", "feel hot", "feels hot", "why does", "why is", "why do", "uncomfortable", "sweat*",
               "heat index", "feels like", "feel like", "tired", "exhausting", "make it"]],
     "not": ["house", "home", "room", "bedroom", "basement", "hair", "frizz*", "plant*", "guitar", "piano",
             "dehumidifier", "humidifier"],
     "answers": ["Your body cools down by sweating, but sweat only cools you as it evaporates. Humid air is already "
                 "full of water vapor, so sweat dries slowly and you stay hot and sticky. That's what the heat "
                 "index measures: 32 °C (90 °F) at 70% humidity feels like about 41 °C (106 °F)."],
     "ask": ""},

    {"id": "weather.humidity.home",
     "any": _HUMID + ["damp", "dampness", "condensation", "moisture"],
     "also": [["house", "home", "apartment", "flat", "room", "rooms", "bedroom", "basement", "indoors", "indoor",
               "inside"],
              ["reduce", "lower", "lowering", "get rid of", "too humid", "too high", "too much", "high humidity",
               "dry out", "control", "what humidity", "ideal", "best humidity", "how humid", "fix", "stop"]],
     "not": ["dry air", "too dry", "humidifier for", "plant*", "guitar", "piano", "baby", "nursery", "skin", "hair"],
     "answers": ["Aim for 30 to 50% humidity indoors, which a cheap hygrometer will show you. To bring it down, run "
                 "a dehumidifier or the air conditioner, use the exhaust fans when you cook and shower, and air the "
                 "rooms out when it's drier outside. Dry laundry outdoors or in a vented dryer, and fix leaks, "
                 "since lasting damp leads to mold."],
     "ask": "Is it the whole house, or one room like a basement or bathroom?"},

    {"id": "weather.wind.kites",
     "any": ["kite", "kites", "kite flying", "fly a kite", "flying a kite", "kiting"],
     "also": [["wind", "winds", "windy", "breeze", "breezy", "wind speed", "mph", "km h", "knots", "too windy",
               "enough wind", "not enough wind", "weather", "gust*"]],
     "not": ["kitesurf*", "kite surf*", "kiteboard*", "kite board*"],
     "answers": ["Most kites fly best in a steady breeze of about 8 to 25 mph (13 to 40 km/h), when leaves and small "
                 "branches are moving and flags flap. Light-wind kites like deltas can lift off in about 5 mph, but "
                 "above 25 mph many kites get hard to control or break. Fly in an open field, well away from trees "
                 "and power lines."],
     "ask": ""},

    {"id": "weather.wind.sailing_limits",
     "any": ["too windy", "too strong", "how strong", "how windy", "how much wind", "what wind", "wind speed*",
             "knots", "safe wind", "gust*", "gusty", "strong wind*", "high wind*", "windy day*", "wind limit*"],
     "also": [["sail", "sails", "sailing", "sailboat*", "dinghy", "small boat*", "boating", "kayak*",
               "paddleboard*", "paddle board*", "paddle boarding", "paddling", "canoe*"]],
     "not": ["forecast", "tomorrow", "today", "tonight", "this weekend", "right now"],
     "answers": ["For beginners, about 5 to 12 knots is ideal: enough to move the boat without overpowering it. "
                 "Above about 15 knots small boats get lively and you'll want to reef or stay close to shore, and "
                 "from around 20 knots, especially with gusts, most casual sailors and paddlers stay in, which is "
                 "where small craft advisories usually start. Check the gusts, not just the average wind."],
     "ask": "What kind of boat will you be out in?"},

    {"id": "weather.fog.driving",
     "any": ["fog", "foggy", "mist", "misty", "low visibility", "poor visibility"],
     "also": [["drive", "drives", "driving", "driver", "drivers", "car", "road", "roads", "highway", "commute"]],
     "not": ["fog up", "fogs up", "fogged up", "fogging", "foggy windows", "windshield", "windscreen", "window*",
             "glasses", "goggles", "mirror", "brain fog", "foggy brain", "fog light bulb*", "humidifier"],
     "answers": ["It's manageable if you slow right down: use low beams and fog lights, since high beams bounce off "
                 "the fog and blind you, leave a much bigger gap, and follow the right edge line of the road. "
                 "Avoid sudden stops, and if you can barely see, pull well off the road, turn on your hazard "
                 "lights and wait for it to lift."],
     "ask": ""},
]
