"""Seasons, round 2 (task #789): the all-four-seasons asks the per-season primers miss (how long each
season lasts, the months of each, what each is like, the shortest one, the rainiest), why summer is
hot, and what animals and plants do in spring, summer and fall."""

_ALL = ["each season", "every season", "the seasons", "four seasons", "4 seasons", "all seasons",
        "all four seasons", "all 4 seasons", "each of the seasons", "a season", "one season", "seasons last",
        "season last", "seasons of the year"]
# Sports, weather hazards and holidays that also have a "season".
_OTHER_SEASONS = ["hurricane*", "flu", "allergy", "allergies", "pollen", "tax", "football", "baseball",
                  "basketball", "hockey", "soccer", "nfl", "nba", "tv", "show", "series", "episode*", "netflix",
                  "anime", "rainy season", "dry season", "monsoon", "tourist", "holiday season", "wedding season",
                  "shopping", "fishing", "hunting", "growing season", "breeding season", "mating season",
                  "the four seasons hotel", "vivaldi"]
_SPRING = ["in the spring", "in spring", "during spring", "during the spring", "springtime", "spring time",
           "in the springtime", "when spring comes", "come spring", "every spring"]
_SUMMER = ["in the summer", "in summer", "during summer", "during the summer", "summertime", "summer time",
           "in the summertime", "every summer"]
_FALL = ["in the fall", "in fall", "in autumn", "in the autumn", "during fall", "during the fall",
         "during autumn", "during the autumn", "every fall", "every autumn", "fall season", "autumn season"]
_ANIMALS = ["animal", "animals", "wildlife", "creatures", "bird", "birds", "bear", "bears", "squirrel*",
            "frog*", "insect*", "mammal*"]
_PLANTS = ["plant", "plants", "tree", "trees", "flower", "flowers", "garden plants", "leaves", "grass"]

ENTRIES = [
    {"id": "school.seasons.each_length",
     "any": ["how long", "how many days", "how many months", "how many weeks", "length of", "last for"],
     "also": [_ALL],
     "not": _OTHER_SEASONS,
     "answers": ["Each season lasts about three months. Weather services count them in whole months, so in the "
                 "Northern Hemisphere spring is March to May, summer June to August, autumn September to November "
                 "and winter December to February. Measured from solstice to equinox they run 89 to 93 days, "
                 "because Earth moves faster in its orbit when it's closer to the Sun."],
     "ask": ""},
    {"id": "school.seasons.all_months",
     "any": ["month", "months", "which months", "what months"],
     "also": [_ALL + ["seasons"]],
     "not": _OTHER_SEASONS + ["how many months"],
     "answers": ["In the Northern Hemisphere, spring is March, April and May; summer is June, July and August; "
                 "autumn (fall) is September, October and November; and winter is December, January and February. "
                 "South of the equator, in places like Australia, Argentina and South Africa, it's the other way "
                 "round, so summer runs from December to February."],
     "ask": ""},
    {"id": "school.seasons.each_described",
     "any": ["characteristic*", "feature*", "like in each", "weather like", "weather in each", "weather during",
             "describe", "different about", "differences", "difference between", "what is each", "what are the",
             "tell me about"],
     "also": [_ALL],
     "not": _OTHER_SEASONS + ["how long", "month", "months", "why do we have", "what causes", "cause*"],
     "answers": ["Spring is mild and often rainy, with longer days, new leaves and flowers. Summer is the hottest "
                 "season, with the longest days and the most sunshine. Autumn (fall) cools down, the days shorten "
                 "and leaves turn red and gold and drop. Winter is the coldest, with the shortest days, bare trees "
                 "and, in many places, frost and snow."],
     "ask": ""},
    {"id": "school.seasons.shortest_longest",
     "any": ["shortest season", "longest season", "season is the shortest", "season is the longest",
             "season is shortest", "season is longest", "season lasts the longest", "season lasts the shortest"],
     "not": _OTHER_SEASONS,
     "answers": ["By the astronomical calendar, northern winter is the shortest season, about 89 days, and summer "
                 "the longest, about 93.6 days. Earth moves fastest in its orbit in early January, when it's "
                 "closest to the Sun, so it gets through winter quicker. Weather services simply count every "
                 "season as three whole months."],
     "ask": ""},
    {"id": "school.seasons.rainiest",
     "any": ["most rain", "rainiest", "wettest", "most rainfall", "rains the most", "rain the most",
             "most precipitation", "rainiest season", "wettest season"],
     "also": [["season", "seasons", "time of year", "month", "months"]],
     "answers": ["It depends on where you live. In much of central North America, late spring and early summer "
                 "bring the most rain; in Britain and western Europe it's autumn and winter; around the "
                 "Mediterranean and in California almost all the rain falls in winter; and in India and Southeast "
                 "Asia the summer monsoon brings most of the year's rain."],
     "ask": ""},
    {"id": "school.seasons.why_summer_hot",
     "any": ["summer", "summers", "summertime"],
     "also": [["hot", "hotter", "warm", "warmer", "warmest", "hottest", "heat"], ["why", "what makes", "cause*",
                                                                                    "how come", "reason"]],
     "not": ["this year", "this summer", "every year", "lately", "getting hotter", "heat wave", "heatwave",
             "car", "house", "apartment", "room", "dog", "cat", "pet*", "baby", "sleep*", "closer to the sun",
             "closest to the sun", "nearer to the sun", "distance from the sun"],
     "answers": ["Summer is hot because your half of Earth is tilted toward the Sun. The Sun climbs higher in the "
                 "sky, so its rays hit the ground more directly and pack more energy onto each patch, and the days "
                 "are long, so the ground has many hours to heat up and only short nights to cool down. Distance "
                 "isn't the reason, since our planet passes nearest the Sun around January 3."],
     "ask": ""},
    {"id": "school.seasons.animals_fall",
     "any": _FALL,
     "also": [_ANIMALS],
     "not": ["pet", "pets", "my dog", "my cat", "allerg*"],
     "answers": ["In autumn many animals get ready for winter. Squirrels and chipmunks gather and bury nuts and "
                 "seeds, bears eat huge amounts to build up fat before they hibernate, geese and swallows migrate "
                 "south, and many mammals grow thicker winter coats. Insects like monarch butterflies fly south or "
                 "lay eggs that wait out the cold."],
     "ask": ""},
    {"id": "school.seasons.animals_spring",
     "any": _SPRING,
     "also": [_ANIMALS],
     "not": ["pet", "pets", "my dog", "my cat", "allerg*", "spring break"],
     "answers": ["Spring is when many animals wake up and start families. Bears, bats and groundhogs come out of "
                 "hibernation, migrating birds fly back north and build nests, frogs lay eggs in ponds, and many "
                 "mammals give birth so their young grow up while food is plentiful. Animals also shed their thick "
                 "winter coats as it warms up."],
     "ask": ""},
    {"id": "school.seasons.animals_summer",
     "any": _SUMMER,
     "also": [_ANIMALS],
     "not": ["pet", "pets", "my dog", "my cat", "allerg*", "hot car", "heat stroke", "heatstroke"],
     "answers": ["Summer is the busy season for animals: with long days and plenty of food, they feed and raise "
                 "their young, who grow fast and learn to find food before autumn. Many animals rest in shade or "
                 "burrows in the hottest part of the day and come out at dawn and dusk, and some in hot, dry places "
                 "sleep through the heat, a kind of summer hibernation called estivation."],
     "ask": ""},
    {"id": "school.seasons.plants_spring",
     "any": _SPRING + ["know when to grow", "know when it is spring", "know when spring", "know it is spring",
                       "know when to bloom", "know when to flower", "grow leaves again", "grow new leaves"],
     "also": [_PLANTS],
     "not": ["plant in spring", "plant in the spring", "to plant", "planting", "should i plant", "can i plant",
             "allerg*", "pollen", "hay fever", "lawn care", "fertiliz*", "prune", "pruning"],
     "answers": ["In spring, warmer days and longer daylight wake plants from their winter rest. Buds swell and "
                 "open into new leaves, sap rises in trees, bulbs like tulips and daffodils push up, and many trees "
                 "and flowers bloom so bees can pollinate them. Trees wait for a long enough cold spell followed by "
                 "warm, lengthening days, so a single warm week in winter doesn't fool them."],
     "ask": ""},
    {"id": "school.seasons.plants_summer",
     "any": _SUMMER,
     "also": [_PLANTS],
     "not": ["plant in summer", "plant in the summer", "to plant", "planting", "should i plant", "can i plant",
             "allerg*", "pollen", "lawn care", "fertiliz*", "water my", "watering", "how often"],
     "answers": ["Summer is when plants grow fastest: long, sunny days give their leaves the most light for "
                 "photosynthesis, flowers turn into fruits and seeds, and crops like tomatoes, corn and berries "
                 "ripen. In hot, dry spells many plants close the tiny pores in their leaves to save water, which "
                 "is why they can droop in the afternoon and perk up by evening."],
     "ask": ""},
    {"id": "school.seasons.plants_fall",
     "any": _FALL,
     "also": [_PLANTS],
     "not": ["plant in fall", "plant in the fall", "plant in autumn", "to plant", "planting", "should i plant",
             "can i plant", "allerg*", "lawn care", "fertiliz*", "rake", "raking", "fall off", "fall out"],
     "answers": ["In autumn plants get ready for winter. Shorter days and cooler nights make trees stop making "
                 "green chlorophyll, so their leaves turn yellow, orange and red and then drop, and the tree seals "
                 "off each leaf stem to save water. Many plants scatter their seeds and fruits, and perennials "
                 "store food in their roots and die back above ground until spring."],
     "ask": ""},
]
