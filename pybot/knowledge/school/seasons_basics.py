"""Grade-school seasons asks: what happens in each season, which months it covers and when it
starts, why summer days are longer, and whether every country has four seasons.

Why we have seasons and why winter is cold are in earth_weather_basics.py; solstices,
equinoxes and "what are the four seasons" are glossary terms. Why leaves change color and what
animals do in winter belong to task #137."""

_NAMES = {
    "spring": ["spring", "springtime"],
    "summer": ["summer", "summertime"],
    "autumn": ["autumn", "fall"],
    "winter": ["winter", "wintertime"],
}

_HAPPENS = {
    "spring": "In spring the days get longer and warmer after winter. Snow melts, seeds sprout, trees grow new "
              "leaves and flowers bloom, and many animals wake from hibernation, have babies or fly back from "
              "migration. In the Northern Hemisphere it runs from the March equinox, around March 20, to the "
              "June solstice.",
    "summer": "Summer is the warmest season, with the longest days and the Sun high in the sky, because your half "
              "of Earth is tilted toward the Sun. Plants grow fast, fruit ripens and young animals grow up. In the "
              "Northern Hemisphere it lasts from the June solstice, around June 21, to the September equinox.",
    "autumn": "In autumn, or fall, the days get shorter and cooler. Leaves on many trees turn red, orange and "
              "yellow and drop, farmers harvest their crops, and animals store food, grow thicker coats or migrate "
              "somewhere warmer. In the Northern Hemisphere it runs from around September 22 to the December "
              "solstice.",
    "winter": "Winter is the coldest season, with the shortest days and the Sun low in the sky, because your half "
              "of Earth is tilted away from the Sun. Many trees are bare, plants rest, some animals hibernate and "
              "snow can fall. In the Northern Hemisphere it lasts from the December solstice, around December 21, "
              "until the March equinox.",
}

_MONTHS = {
    "spring": "In the Northern Hemisphere, spring is usually counted as March, April and May. Astronomers start it "
              "at the March equinox, around March 20, and end it at the June solstice. In the Southern Hemisphere, "
              "in places like Australia, the seasons are flipped, so spring is September, October and November.",
    "summer": "In the Northern Hemisphere, summer is usually counted as June, July and August. Astronomers start it "
              "at the June solstice, around June 21, and end it at the September equinox. In the Southern "
              "Hemisphere, in places like Australia, the seasons are flipped, so summer is December to February.",
    "autumn": "In the Northern Hemisphere, autumn is usually counted as September, October and November. "
              "Astronomers start it at the September equinox, around September 22, and end it at the December "
              "solstice. In the Southern Hemisphere, in places like Australia, autumn is March, April and May.",
    "winter": "In the Northern Hemisphere, winter is usually counted as December, January and February. Astronomers "
              "start it at the December solstice, around December 21, and end it at the March equinox. In the "
              "Southern Hemisphere, in places like Australia, the seasons are flipped, so winter is June to August.",
}

_START = {
    "spring": "Spring starts on the March equinox, around March 20, in the Northern Hemisphere, when day and night "
              "are about equal, and lasts until the June solstice; weather services count it from March 1. In the "
              "Southern Hemisphere spring starts in September.",
    "summer": "Summer starts on the June solstice, around June 21, in the Northern Hemisphere, the longest day of "
              "the year, and lasts until the September equinox; weather services count it from June 1. In the "
              "Southern Hemisphere summer starts in December.",
    "autumn": "Autumn starts on the September equinox, around September 22 or 23, in the Northern Hemisphere, when "
              "day and night are about equal, and lasts until the December solstice; weather services count it "
              "from September 1. In the Southern Hemisphere autumn starts in March.",
    "winter": "Winter starts on the December solstice, around December 21, in the Northern Hemisphere, the shortest "
              "day of the year, and lasts until the March equinox; weather services count it from December 1. In "
              "the Southern Hemisphere winter starts in June.",
}

# Asks about a season's sales, sports, shows, chores, trips or gardens, not the season itself.
_SEASON_NOT = ["clean*", "sale", "sales", "collection", "fashion", "wear", "wardrobe", "outfit*", "recipe*", "menu",
               "show", "series", "episode*", "tv", "anime", "season pass", "football", "soccer", "basketball",
               "baseball", "hockey", "nfl", "nba", "playoff*", "league", "allergy", "allergies", "hay fever",
               "travel*", "trip", "visit*", "vacation", "holiday*", "flight*", "skin", "hair", "depression", "mood",
               "palette", "makeup", "summer camp", "summer school", "summer job", "spring break", "fall break",
               "winter break", "spring training", "olympics", "semester", "term", "tire*", "tyre*", "car", "roll*",
               "spring water", "mattress", "fall asleep", "fall down", "fall over", "falling", "fall in love",
               "fall off", "fall apart", "fall behind", "fall for", "fall out", "fell", "waterfall*"]

_GARDEN_NOT = ["garden*", "plant*", "planting", "flower*", "lawn", "vegetable*", "seed*", "prune", "pruning"]


def _entries():
    out = []
    for key in ("spring", "summer", "autumn", "winter"):
        names = _NAMES[key]
        out.append({
            "id": "school.seasons.%s_happens" % key,
            "any": [p % n for n in names for p in ("what happens in %s", "what happens during %s",
                                                    "what happens in the %s", "what happens during the %s",
                                                    "describe %s", "characteristics of %s", "signs of %s",
                                                    "what do we see in %s", "what changes in %s",
                                                    "how does nature change in %s")],
            "not": _SEASON_NOT,
            "answers": [_HAPPENS[key]]})
        out.append({
            "id": "school.seasons.%s_months" % key,
            "any": ["which months", "what months", "months are", "months is", "months of", "month does",
                    "month do", "month is", "months does", "months do", "which month", "what month"],
            "also": [names],
            "not": _SEASON_NOT + _GARDEN_NOT + ["best month*", "best time", "cheapest", "warmest", "coldest",
                                                "hottest", "rainiest", "wettest", "driest", "snow*", "birthday",
                                                "born", "baby"],
            "answers": [_MONTHS[key]]})
        out.append({
            "id": "school.seasons.%s_start" % key,
            "any": [p % n for n in names for p in ("when does %s start", "when does %s begin", "when is %s",
                                                    "first day of %s", "%s start", "%s begin", "%s starts",
                                                    "%s begins", "start of %s", "beginning of %s",
                                                    "%s officially start", "%s officially begin", "when does %s end",
                                                    "when is the first day of %s", "%s equinox", "%s solstice")],
            "not": _SEASON_NOT + _GARDEN_NOT + ["what is", "what are", "why", "how long", "foliage", "peak",
                                                "color*", "colour*", "leaves"],
            "answers": [_START[key]]})
    return out


ENTRIES = _entries() + [
    {"id": "school.seasons.longer_days_summer",
     "any": ["days longer in summer", "days are longer in summer", "longer days in summer", "days longer in the summer",
             "days are longer in the summer", "days get longer", "days getting longer", "longer days",
             "days shorter in winter", "days are shorter in winter", "shorter days in winter", "days get shorter",
             "days getting shorter", "shorter days", "stays light longer", "stay light longer", "dark earlier",
             "gets dark early", "gets dark earlier", "sun sets later", "sun sets earlier", "longer in the summer",
             "get dark so early", "gets dark so early", "dark so early", "get dark early", "dark earlier in winter",
             "shorter in the winter", "winter days shorter", "winter days so short", "summer days longer",
             "summer days so long", "days shorter", "days longer", "days so short", "days so long"],
     "also": [["why", "how come", "what makes", "cause", "causes", "reason"]],
     "not": ["depress*", "sad", "mood", "tired", "sleep", "baby", "toddler", "kid", "child", "dog", "cat", "chicken*",
             "hen*", "plant*", "lamp", "light therapy", "work", "motivat*", "hair", "nails"],
     "answers": ["Summer days are longer because Earth's axis is tilted about 23.5 degrees. When your half of the "
                 "planet leans toward the Sun, the Sun rises earlier, climbs higher and takes a longer path across "
                 "the sky before it sets; in winter your half leans away, so the path is short and low. Near the "
                 "poles, midsummer days never end at all."]},
    {"id": "school.seasons.not_everywhere",
     "any": ["four seasons", "4 seasons", "no seasons", "only two seasons", "two seasons", "wet and dry season*",
             "dry and wet season*", "rainy and dry season*", "dry and rainy season*", "same seasons",
             "seasons the same", "have seasons"],
     "also": [["all countries", "every country", "everywhere", "every place", "all places", "whole world",
               "all over the world", "some countries", "some places", "countries", "country", "places", "do all",
               "does every", "tropic*", "equator", "near the equator", "everyone"]],
     "not": ["vivaldi", "hotel", "restaurant", "movie", "film", "song", "band", "pizza", "anime", "show"],
     "answers": ["No: four clear seasons mostly happen in the middle latitudes, like Europe, North America and much "
                 "of China. Near the equator it's warm all year, so tropical countries like Singapore or Kenya have "
                 "a wet season and a dry season instead, and near the poles there's mostly a long, dark winter and "
                 "a short summer with nearly endless daylight."]},
    {"id": "school.seasons.opposite_hemispheres",
     "any": ["opposite seasons", "seasons are opposite", "seasons opposite", "seasons reversed",
             "seasons are reversed", "southern hemisphere", "summer in australia", "winter in australia",
             "christmas in summer", "summer at christmas", "winter in july", "summer in december",
             "winter in june", "other side of the world"],
     "also": [["season", "seasons", "summer", "winter", "spring", "autumn", "why", "opposite", "reversed",
               "different"]],
     "not": ["travel*", "trip", "visit*", "vacation", "holiday*", "flight*", "pack", "packing", "wear", "stars",
             "constellation*", "toilet", "drain", "flush", "time zone*", "jet lag"],
     "answers": ["The seasons are opposite in the two hemispheres because of Earth's tilt. In June the Northern "
                 "Hemisphere leans toward the Sun and has summer while the Southern Hemisphere leans away and has "
                 "winter, and in December it's the other way round. That's why Australians often spend Christmas "
                 "at the beach."]},

    {"id": "school.seasons.hottest_coldest",
     "any": ["hottest season", "warmest season", "coldest season", "season is the hottest", "season is the coldest",
             "season is hottest", "season is coldest", "longest days", "season has the longest", "season has the shortest",
             "shortest days", "season is the warmest", "season is warmest"],
     "also": [["season", "seasons", "which", "what"]],
     "not": ["city", "country", "place", "state", "month", "where", "travel*", "visit*", "in the world"],
     "answers": ["Summer is the hottest season, with the longest days, and winter is the coldest, with the shortest, "
                 "because of Earth's tilt: in summer your half of the planet leans toward the Sun and gets more direct "
                 "sunlight for more hours. In the Northern Hemisphere that makes June to August warmest and December to "
                 "February coldest."]},
]
