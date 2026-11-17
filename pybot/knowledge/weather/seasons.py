"""Seasons: winter low mood and a favorite season. Why we have seasons and when each starts are
school entries (school.seasons.*); seasonal foods and allergies have their own entries."""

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
]
