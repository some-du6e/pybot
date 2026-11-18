"""Wind asks that follow a first weather answer: what a normal wind speed is and which winds are the
strongest. Each also answers the same ask as a first message (task #751)."""

ENTRIES = [
    {"id": "weather.wind.normal_speed",
     "any": ["wind speed*", "windspeed*", "wind", "winds", "breeze"],
     "also": [["normal", "average", "typical", "usual", "regular", "everyday", "calm", "considered windy",
               "count as windy", "counts as windy"],
              ["speed", "speeds", "fast", "mph", "km h", "kmh", "how strong", "windy", "strong"]],
     "not": ["bike", "cycling", "run", "running", "drone*", "kite*", "boat*", "sail*", "fly", "flight*", "plane*",
             "golf", "turbine*", "tent", "umbrella", "hair", "wind chill", "chime*", "instrument*", "wind down",
             "winding"],
     "answers": ["On a typical day, surface winds blow about 10 to 20 km/h (6 to 12 mph), a light to gentle breeze "
                 "that rustles leaves. Around 40 km/h (25 mph) is a strong breeze that sways large branches, gale "
                 "force starts near 62 km/h (39 mph), and hurricane force at 119 km/h (74 mph)."]},

    {"id": "weather.wind.strongest_types",
     "any": ["strong type of wind", "strong kind of wind", "strong types of wind", "strong kinds of wind",
             "strongest wind*", "fastest wind*", "most powerful wind*", "most dangerous wind*", "types of strong wind*",
             "kinds of strong wind*", "strongest kind of wind", "strongest type of wind"],
     "not": ["instrument*", "chime*", "turbine*", "wind down"],
     "answers": ["The strongest winds come from tornadoes, which can top 480 km/h (300 mph) in a narrow path, and "
                 "from hurricanes, called typhoons or cyclones in other oceans, with sustained winds of at least "
                 "119 km/h (74 mph). Gales, thunderstorm downbursts and the jet stream, which races 200 to 400 km/h "
                 "high above us, are other strong winds; everyday breezes come from air moving between high and "
                 "low pressure."]},
]
