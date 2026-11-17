"""Seasons and climate: winter low mood, a favorite season, and rising seas. Why we have seasons
and what climate change is are school entries (school.seasons.*, school.climate.*)."""

ENTRIES = [
    {"id": "weather.seasons.winter_mood",
     "any": ["seasonal depression", "seasonal affective", "winter depression", "winter blues", "sad in the winter",
             "sad in winter", "sad every winter", "sad when it gets dark", "depressed in winter",
             "depressed in the winter", "depressed every winter", "down in the winter", "down in winter",
             "down every winter", "low in winter", "low in the winter", "gloomy in winter", "sad in the fall",
             "sad when the days get shorter", "darker months", "dark months", "winter sadness"],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "what is seasonal affective disorder"],
     "answers": ["That winter low is real: seasonal affective disorder is a recognized form of depression that "
                 "usually starts in autumn and lifts in spring, and a milder version, the winter blues, is very "
                 "common. Morning light helps most, so get outside early or sit by a 10,000-lux light box for 20 "
                 "to 30 minutes after waking, and see a doctor if it's wearing you down."],
     "ask": ""},

    {"id": "weather.seasons.favorite",
     "any": ["favorite season", "favourite season", "favorite time of year", "favourite time of year",
             "favorite time of the year", "favourite time of the year", "season do you like", "season do you prefer",
             "season do you love", "season do you enjoy", "season is your favorite", "season is your favourite",
             "best season of the year", "season is the best"],
     "not": ["visit", "visiting", "travel*", "trip", "go to", "plant*", "fish*", "hunt*", "buy", "sell", "show",
             "series", "episode*", "anime", "tv", "team", "football", "basketball", "baseball", "soccer"],
     "answers": ["Autumn gets my vote: crisp air, trees turning red and gold, apple picking and cozy sweaters, "
                 "without summer's heat or winter's ice. Summer comes a close second for its long, light evenings "
                 "and beach days. Which season do you love most?"],
     "ask": ""},

    {"id": "weather.climate.sea_level",
     "any": ["sea level", "sea levels", "sea level rise", "rising sea*", "rising ocean*", "ocean levels",
             "oceans rising", "oceans are rising", "seas are rising", "sea is rising", "ocean is rising"],
     "not": ["above sea level", "below sea level", "altitude", "elevation", "meters above", "feet above"],
     "answers": ["Sea levels really are rising: about 21 to 24 cm (8 to 9 inches) worldwide since 1880, and now about "
                 "4 mm a year, more than twice as fast as in the early 1990s. Two things drive it: melting "
                 "glaciers and ice sheets pour in water, and seawater expands as it warms. Low-lying coasts and "
                 "islands already see more flooding at high tide."],
     "ask": ""},
]
