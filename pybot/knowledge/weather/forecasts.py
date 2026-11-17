"""Forecasts: how they are made, how far ahead they can be trusted, and where to get a good one.
Asks for today's or this weekend's weather are live asks (pybot/live/weather.py), so every
entry here stays out of a message that names a day or a place's current weather."""

_NOW = ["today", "tonight", "tomorrow", "this weekend", "this week", "right now", "currently", "next week",
        "in my area", "near me"]

ENTRIES = [
    {"id": "weather.forecast.how_made",
     "any": ["meteorologist*", "forecaster*", "weather forecast*", "forecasts", "forecast", "weather prediction*",
             "predict the weather", "predict weather", "forecast the weather", "weatherman", "weather man",
             "weather service*"],
     "also": [["how do", "how does", "how are", "how is", "how can", "how did", "made", "make", "work", "works",
               "predict*", "figure out", "know", "tools", "data", "come up with"]],
     "not": _NOW + ["accurate", "accuracy", "reliable", "trust", "wrong", "app", "apps", "become", "career", "job",
                    "salary", "degree", "study", "school", "check", "where can i"],
     "answers": ["They start with millions of readings taken every few hours by weather stations, balloons, "
                 "satellites, radar, ships and planes. Supercomputers feed those into models that simulate how the "
                 "atmosphere will move and change, running them many times with small tweaks to see how likely "
                 "each outcome is, and meteorologists then interpret the results with local knowledge."],
     "ask": ""},

    {"id": "weather.forecast.accuracy",
     "any": ["accurate", "accuracy", "reliable", "trust", "trustworthy", "so often wrong", "always wrong",
             "get it wrong", "gets it wrong", "be wrong", "far ahead", "in advance"],
     "also": [["forecast", "forecasts", "weather report*", "weatherman", "weather man", "meteorologist*",
               "weather app*", "weather prediction*", "the weather", "weather be predicted", "predict weather",
               "predict the weather", "weather forecasting"]],
     "not": ["in my area", "near me", "most accurate app", "most reliable app", "best app", "which app", "what app",
             "thermometer", "scale", "watch", "clock"],
     "answers": ["Pretty good in the short run: a 5-day forecast is right about 90% of the time and a 7-day one about "
                 "80%, but by 10 days or more it's only about half right, because small errors grow as the "
                 "atmosphere changes. Temperatures are easier to call than the exact timing of rain or storms, so "
                 "check again a day or two before your plans."],
     "ask": ""},

    {"id": "weather.forecast.why_wrong",
     "any": ["forecast", "forecasts", "weather forecast*", "forecaster*", "weather report*", "weatherman",
             "weather man", "weathermen", "meteorologist*", "weather app*", "weather prediction*", "the weather"],
     "also": [["why", "how come", "what makes", "reason", "reasons"],
              ["wrong", "inaccurate", "not accurate", "off", "miss", "missed", "change", "changes", "changing",
               "changed", "unreliable", "not reliable", "bust", "busted", "mistake*", "different", "never right",
               "hard to predict", "so hard", "difficult to predict", "unpredictable"]],
     "not": ["apps disagree", "which app", "what app", "best app"],
     "answers": ["Mostly because the atmosphere is chaotic: tiny gaps in the starting measurements, especially over "
                 "oceans and remote areas, grow into big errors after a few days. Models also split the sky into grid "
                 "boxes a few kilometers wide, so they can miss exactly where a shower or thunderstorm pops up. And "
                 "a 30% chance of rain that stays dry wasn't really wrong; it just went the likelier way."],
     "ask": ""},

    {"id": "weather.forecast.radar_colors",
     "any": ["radar", "radars", "weather radar*", "radar map*", "doppler"],
     "also": [["color*", "colour*", "green", "yellow", "orange", "red", "purple", "pink", "blue", "read", "reading",
               "mean", "means", "shades"]],
     "not": ["speed camera*", "police", "speeding", "radar detector*", "plane", "planes", "ship", "ships", "bat",
             "bats"],
     "answers": ["Radar colors show how heavy the rain or snow is: green is light rain, yellow is moderate, orange "
                 "and red are heavy rain and thunderstorms, and purple, pink or white mark the most intense cores, "
                 "often with hail. In winter many apps show snow in blue and sleet or freezing rain in pink, and radar "
                 "only shows precipitation, not clouds."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.forecast.apps",
     "any": ["weather app*", "weather website*", "weather site*", "forecast app*", "radar app*", "weather service"],
     "also": [["best", "good", "reliable", "accurate", "recommend*", "which", "what", "favorite", "favourite",
               "trust", "use"]],
     "not": _NOW,
     "answers": ["Your national weather service's own app or site is the most dependable, like the National "
                 "Weather Service in the US or the Met Office in the UK, because most commercial apps build on its "
                 "data. For everyday use AccuWeather, The Weather Channel and your phone's built-in weather app are "
                 "solid, Windy is great for wind and storms, and MyRadar shows live rain radar."],
     "ask": ""},
]
