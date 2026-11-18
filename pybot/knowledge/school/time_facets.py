"""Time questions beyond clocks and calendars: relativity on the space station and GPS, why China
keeps one time zone, places that skip daylight saving, and why a week, an hour and a minute split
the way they do is in time_measure_basics.py."""

ENTRIES = [
    {"id": "school.time.dilation",
     "any": ["time dilation", "twin paradox", "age slower", "age more slowly", "aging slower", "ages slower",
             "age slowly", "age less", "younger than", "time pass differently", "time passes differently", "time passed differently", "time passing differently", "time pass slower", "time passes slower", "time passed slower", "time passing slower",
             "time go slower", "time goes slower", "time going slower", "time run slower", "time runs slower", "time running slower", "time move slower", "time moves slower", "time moving slower", "time slows", "time slow down",
             "slow down time", "clocks run slower", "clocks tick slower", "clock tick slower", "clock ticks slower", "clock ticking slower", "slower in space",
             "time different in space", "time is different"],
     "also": [["astronaut*", "space", "orbit*", "satellite*", "light speed", "speed of light", "relativity",
               "einstein", "black hole*", "gravity", "rocket*", "spaceship*", "iss", "space station", "gps"]],
     "answers": ["Yes, it's real, just tiny. Einstein's relativity says a fast-moving clock ticks slower, and the "
                 "space station's speed of about 28,000 km/h (17,500 mph) outweighs the small speed-up from the "
                 "weaker gravity up there, so an astronaut who spends six months in orbit comes back about 0.005 "
                 "seconds younger than if they'd stayed home. GPS satellites have to correct for the same effects "
                 "every day, or their positions would drift by about 10 km a day."],
     "ask": "", "weight": 0.1},
    {"id": "school.time.china_one_zone",
     "any": ["one time zone", "single time zone", "only one time zone", "1 time zone", "beijing time",
             "same time zone", "time zones"],
     "also": [["china", "chinese", "beijing", "xinjiang"]],
     "answers": ["China has run on one time zone, Beijing Time (UTC+8), since 1949, when the new government merged "
                 "five zones to unite the country. China is about as wide as the lower 48 US states, so in far "
                 "western Xinjiang the sun can rise around 10 a.m. in winter, and many people there keep an "
                 "unofficial Xinjiang Time two hours behind."],
     "ask": "", "weight": 0.1},
    {"id": "school.time.no_dst_places",
     "any": ["arizona", "hawaii", "puerto rico", "guam", "navajo"],
     "also": [["daylight saving*", "daylight savings", "dst", "change the clocks", "change their clocks",
               "clocks change", "spring forward", "fall back", "time change"]],
     "answers": ["No, most of Arizona stays on Mountain Standard Time all year (the Navajo Nation is the exception "
                 "and does change), and Hawaii, Puerto Rico and Guam skip daylight saving too. So in summer, Arizona "
                 "shows the same time as California, and in winter it matches Denver. Hot desert summers made an "
                 "extra hour of evening sun unwelcome."],
     "ask": ""},
]
