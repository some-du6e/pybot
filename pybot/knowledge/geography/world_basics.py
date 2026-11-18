"""School geography and earth asks people relay from a kid or a quiz (task #850): how many countries
there are, why evergreens stay green in winter, why winter days are short, why mountain tops are cold.
Continents, oceans and records live in pybot/knowledge/records/earth.py; capitals in
pybot/modules/capitals.py and capital_checks.py."""

ENTRIES = [
    {"id": "geo.world.country_count",
     "any": ["how many countries", "number of countries", "how many nations", "number of nations",
             "how many countries are there", "how many different countries"],
     "not": ["africa", "african", "europe", "european", "asia", "asian", "america", "americas", "american",
             "oceania", "antarctica", "australia", "eu", "nato", "visited", "visit", "been to", "border*",
             "speak*", "spoken", "drive", "driving", "time zone*", "olympic*", "cup", "flag*", "euro", "euros",
             "currency", "dollar", "monarch*", "king", "queen", "island*", "landlocked", "commonwealth",
             "hemisphere", "equator", "river", "nile", "amazon", "danube", "desert", "rainforest", "won", "win",
             "play*", "team*", "export*", "nuclear", "arab", "latin", "caribbean", "middle east", "union",
             "travel*", "trip", "ship*", "shipping", "sell*", "available", "app", "netflix", "stream*"],
     "answers": ["There are 195 countries: the 193 members of the United Nations plus two observer states, "
                 "Vatican City and Palestine. The total can shift by a few depending on how you count places "
                 "with partial recognition, such as Taiwan and Kosovo."]},

    {"id": "school.plants.evergreen_winter",
     "any": ["evergreen*", "pine tree*", "pines", "conifer*", "fir tree*", "spruce*", "stay green",
             "stays green", "keep their leaves", "keeps its leaves", "keep their needles"],
     "also": [["winter", "cold", "snow", "year round", "all year", "keep", "keeps", "stay", "stays", "lose",
               "drop", "shed"]],
     "not": ["pool", "yard", "lawn", "rake", "allerg*", "sap", "prune", "pruning", "brown*", "yellow*",
             "dying", "dead", "disease", "pest*", "beetle*", "nut", "nuts", "oil", "scent", "smell", "candle*",
             "artificial", "fake", "buy", "cost", "price", "dog", "dogs", "cat", "cats", "water it",
             "watering", "fertiliz*", "hedge*", "privacy"],
     "answers": ["Evergreens like pines, spruces and firs keep their leaves because their narrow, waxy needles "
                 "lose very little water and can survive freezing, so the tree can keep making food on mild "
                 "days. They do shed needles, just a few at a time over several years. Broad, thin leaves would "
                 "dry out and freeze in winter, so trees like maples and oaks drop theirs in the fall."]},

    {"id": "school.earth.short_winter_days",
     "any": ["shorter days", "days shorter", "days are shorter", "short days", "days get shorter",
             "shorter in winter", "longer days", "days longer", "days are longer", "days get longer",
             "dark so early", "dark earlier", "gets dark early", "less daylight", "more daylight",
             "daylight hours", "hours of daylight"],
     "also": [["winter", "summer", "december", "june", "season", "seasons", "fall", "autumn"]],
     "not": ["tired", "sad", "depress*", "mood", "sleep*", "energy", "feel*", "plant*", "chicken*", "hen",
             "hens", "egg*", "dog", "dogs", "cat", "cats", "commute", "lamp*", "light therapy", "vitamin*",
             "motivat*", "bedtime", "workout*", "run", "running", "drive", "driving", "save", "saving",
             "clocks", "daylight saving*"],
     "answers": ["Winter days are short because Earth spins on a tilted axis, leaning 23.5 degrees. For the "
                 "winter months your hemisphere points away from the Sun, so sunrise comes later, sunset comes "
                 "earlier and the Sun crosses the sky on a low, short arc. The effect grows with distance from "
                 "the equator: London has about 8 hours of daylight in late December against more than 16 in "
                 "late June."]},

    {"id": "school.weather.altitude_cold",
     "any": ["top of a mountain", "top of mountains", "top of the mountain", "mountain top*",
             "mountaintop*", "mountains", "mountain", "higher altitude*", "high altitude*", "altitude",
             "elevation", "higher up", "peaks", "summit"],
     "also": [["cold", "colder", "cooler", "chilly", "freezing", "snowy", "temperature", "temperatures"],
              ["why", "how come", "reason", "explain"]],
     "not": ["sick*", "sickness", "breath*", "headache", "nausea", "bake", "baking", "cook*", "boil*",
             "run", "running", "training", "dog", "dogs", "cat", "cats", "pack*", "wear", "clothes",
             "jacket", "sleeping bag", "tent", "car", "tire*", "battery", "phone", "ski*", "snowboard*",
             "avalanche*", "volcano*", "rain", "rainy", "windward", "leeward", "side", "plants", "grow*",
             "garden*", "house", "home", "heating", "move", "moving", "live", "living"],
     "answers": ["Mountain tops are colder because air cools as it rises: higher up the pressure is lower, so "
                 "the air expands, and expanding air loses heat, about 6.5 °C for every 1,000 m (roughly "
                 "3.5 °F per 1,000 feet). The Sun mostly heats the ground, which then warms the air, and the "
                 "thin air up high holds less of that heat. Being a few kilometers closer to the Sun makes no "
                 "difference when it is 150 million km away."]},
]
