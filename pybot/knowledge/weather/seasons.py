"""Seasons: winter low mood, a favorite season and which season it is now. Why we have seasons and when each starts are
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

    # The date is not ours to know (replies never read the clock), so give the months for both hemispheres.
    {"id": "weather.seasons.which_now",
     "any": ["what season", "which season", "season is it", "season are we in", "season is this", "current season",
             "is it spring", "is it summer", "is it fall", "is it autumn", "is it winter", "officially spring",
             "officially summer", "officially fall", "officially autumn", "officially winter", "spring yet",
             "summer yet", "fall yet", "autumn yet", "winter yet"],
     "also": [["now", "right now", "currently", "at the moment", "today", "this month", "is it", "are we in",
               "we are in", "yet", "officially", "already"]],
     "not": ["rainy season", "dry season", "wet season", "hurricane season", "flu season", "allergy season",
             "tornado season", "monsoon", "football", "nfl", "nba", "baseball", "hockey", "soccer", "season pass",
             "tv", "show", "episode*", "anime", "series", "game", "games", "skin", "color*", "colour*", "best season",
             "favorite", "favourite", "worst", "visit", "travel", "trip", "plant*", "fishing", "hunting", "warm enough",
             "cold enough", "hot enough", "allerg*", "pollen", "cleaning", "sale", "sales"],
     "answers": ["I can't see the date where you are, but in the Northern Hemisphere spring runs March to May, summer "
                 "June to August, fall September to November and winter December to February. South of the equator, "
                 "in places like Australia, Argentina and South Africa, it's the other way around, so December is "
                 "summer there."],
     "ask": ""},
]
