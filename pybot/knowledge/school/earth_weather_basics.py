"""Grade-school earth science and weather: why the sea is salty, how volcanoes, tides, wind,
clouds, rain, snow, fog and storms form, and why the equator is hot.

Weather asks about today or a trip ("is it windy today", "what to wear in the rain") belong to
the live and weather modules, so these entries need a why or how word and exclude those."""

_LIVE_NOT = ["today", "tonight", "tomorrow", "this week", "this weekend", "forecast", "right now", "outside now"]

ENTRIES = [
    # ---- earth ----
    {"id": "school.earth.ocean_salty",
     "any": ["salty", "salt", "saltwater", "salt water"],
     "also": [["ocean", "oceans", "sea", "seas", "seawater", "sea water"],
              ["why", "how", "where", "what makes", "come from", "comes from", "how come"]],
     "not": ["recipe", "cook*", "fish", "swim*", "pool", "aquarium", "tank", "gargl*", "rinse", "nose", "wound",
             "drink", "taffy", "sea salt"],
     "answers": ["The ocean is salty because rain slowly wears away rocks on land, and rivers carry the dissolved "
                 "minerals, mostly sodium and chloride, into the sea. When seawater evaporates the water leaves but "
                 "the salt stays behind, so over millions of years it built up to about 3.5% salt."]},
    {"id": "school.earth.volcanoes_form",
     "any": ["volcano", "volcanoes", "volcanic", "erupt", "erupts", "eruption", "eruptions"],
     "also": [["form", "forms", "formed", "made", "erupt", "erupts", "cause", "causes", "why", "how", "happen",
               "happens", "where"]],
     "not": ["baking soda", "vinegar", "experiment", "project", "model", "cake", "dessert", "roll", "sushi",
             "visit*", "tour*", "hike", "hiking", "trip", "travel*", "safe to"],
     "answers": ["Volcanoes form where hot melted rock called magma rises from deep inside the Earth, usually where "
                 "tectonic plates pull apart or one plate slides beneath another. Gas and pressure build up until "
                 "the magma bursts through the crust as lava, ash and gas, and layers of cooled lava and ash pile up "
                 "into a mountain."]},
    {"id": "school.earth.tides",
     "any": ["tide", "tides", "tidal", "high tide", "low tide"],
     "also": [["cause", "causes", "caused", "why", "how", "what makes", "moon", "pull", "gravity"]],
     "not": _LIVE_NOT + ["time", "times", "chart", "table", "when is", "tidal wave*", "tidal pool*", "tide pool*",
                         "detergent", "laundry", "pod", "pods", "stain*", "turn the tide", "roll tide", "alabama"],
     "answers": ["Tides are caused mainly by the Moon's gravity pulling on Earth's oceans, making the water bulge "
                 "toward the Moon and also on the far side of the planet. As Earth spins through both bulges, most "
                 "coasts get two high tides and two low tides about every 24 hours and 50 minutes, and the Sun's pull "
                 "adds extra-high spring tides at new and full moon."]},
    {"id": "school.earth.age",
     "any": ["old is the earth", "old is earth", "age of the earth", "age of earth", "earth form", "earth formed",
             "earth was formed", "earth was made", "earth created", "earth was created", "earth begin", "earth began",
             "old is our planet", "old is the planet", "earth come from", "how was earth made", "how was the earth made",
             "how did earth form", "how did the earth form", "how did earth begin", "how did the earth begin"],
     "answers": ["Earth is about 4.54 billion years old. It formed from the disk of gas and dust spinning around the "
                 "young Sun, as rock and metal clumped together into a hot, molten ball that slowly cooled; "
                 "scientists work out its age from the oldest rocks, meteorites and moon samples."]},
    {"id": "school.earth.mountains_form",
     "any": ["mountains form", "mountain form", "mountains formed", "mountains made", "mountains are made",
             "mountains created", "mountains are formed", "mountain is formed", "mountains come from", "mountains get",
             "mountains grow", "how are mountains", "how do mountains", "how were mountains"],
     "not": ["hike", "hiking", "climb*", "trip", "visit*", "ski*", "biking", "bike", "range rover"],
     "answers": ["Most mountains form when tectonic plates, the giant slabs of Earth's crust, push into each other and "
                 "crumple the rock upward over millions of years; the Himalayas are still rising as India pushes into "
                 "Asia. Others are volcanoes built from layers of lava and ash, and wind, water and ice slowly wear "
                 "them down."]},
    {"id": "school.earth.fossils_form",
     "any": ["fossils form", "fossil form", "fossils formed", "fossils made", "fossils are made", "fossil is made",
             "fossils created", "fossils are formed", "fossil is formed", "how are fossils", "how do fossils",
             "how is a fossil", "fossils get", "how fossils"],
     "answers": ["Most fossils form when a plant or animal is buried quickly in mud or sand after it dies. Over "
                 "thousands to millions of years more layers pile on and harden into rock, and minerals in "
                 "groundwater slowly replace the bones, shells or wood, leaving a stone copy; footprints and "
                 "imprints can be preserved the same way."]},

    # ---- weather ----
    {"id": "school.weather.wind",
     "any": ["wind", "winds", "windy"],
     "also": [["cause", "causes", "caused", "makes", "make", "made", "come from", "comes from", "why", "how", "form",
               "forms", "formed", "create", "created", "blow", "blows", "blowing"]],
     "not": _LIVE_NOT + ["wind turbine*", "wind energy", "wind power", "wind farm*", "wind chill", "wind down",
                         "winding", "wind up", "rewind", "second wind", "wind instrument*", "speed", "jacket",
                         "windbreaker", "breaking wind", "break wind", "fart*", "hair", "kite", "sail*", "chimes",
                         "candle", "umbrella", "running", "cycling", "bike", "golf"],
     "answers": ["Wind is air moving from areas of high pressure to areas of low pressure. The Sun heats Earth "
                 "unevenly, so warm air rises over hot land or water and cooler, heavier air rushes in to take its "
                 "place, which we feel as wind; the bigger the pressure difference, as around storms, the stronger "
                 "the wind."]},
    {"id": "school.weather.clouds_form",
     "any": ["cloud", "clouds"],
     "also": [["form", "forms", "formed", "made", "make", "how", "created", "come from", "comes from", "float",
               "floats", "stay up", "hold"]],
     "not": ["cloud storage", "icloud", "the cloud", "cloud computing", "cloud service*", "cloud backup", "cloud based",
             "cloud gaming", "in the cloud", "to the cloud", "types of cloud*", "kinds of cloud*", "different cloud*",
             "brain fog", "cloud bread", "cloud nine", "cloud 9", "white", "grey", "gray", "dark", "black"],
     "answers": ["Clouds form when warm, moist air rises and cools. Cooler air can't hold as much water vapor, so the "
                 "vapor condenses onto tiny specks of dust as billions of water droplets or ice crystals, so small "
                 "and light that rising air keeps them afloat; when they grow big and heavy enough, they fall as rain "
                 "or snow."]},
    {"id": "school.weather.cloud_colors",
     "any": ["white", "grey", "gray", "dark", "black", "turn gray", "turn grey", "turn dark"],
     "also": [["cloud", "clouds"], ["why", "how come", "what makes", "what causes"]],
     "not": ["cloud storage", "icloud", "the cloud", "cloud computing"],
     "answers": ["Clouds look white because their water droplets scatter all the colors of sunlight about equally, "
                 "and all those colors mixed together look white. Thick rain clouds look gray or dark because they're "
                 "so deep and full of big droplets that less light makes it through to the bottom."]},
    {"id": "school.weather.rain",
     "any": ["rain", "raining", "rains", "rainfall", "raindrop", "raindrops"],
     "also": [["why", "how", "what causes", "what makes", "where does", "where do"],
              ["form", "forms", "formed", "made", "happen", "happens", "fall", "falls", "come from", "comes from",
               "it rain", "does it", "cause", "causes", "start", "starts", "work", "works"]],
     "not": _LIVE_NOT + ["umbrella", "jacket", "coat", "boots", "weekend", "wedding", "outdoor*", "garden", "dog",
                         "cat", "run", "running", "drive", "driving", "roof", "rainbow*", "rainforest*", "acid rain",
                         "rain check", "brain", "train*", "drain*", "gutter*", "leak*", "plan", "plans", "camping",
                         "hike", "trip", "travel*", "vacation", "holiday", "season", "seattle", "london", "my city"],
     "answers": ["Rain comes from clouds. Warm air carries water vapor up, where it cools and condenses into tiny "
                 "droplets around specks of dust; the droplets bump together and grow, and when they're too heavy "
                 "for the rising air to hold up, they fall as rain, often starting out as snowflakes that melt on "
                 "the way down."]},
    {"id": "school.weather.snow",
     "any": ["snow", "snows", "snowing", "snowflake", "snowflakes"],
     "also": [["why", "how", "what makes", "what causes", "cause", "causes"],
              ["form", "forms", "formed", "made", "make", "happen", "happens", "fall", "falls", "white", "winter",
               "snowflake", "snowflakes", "it snow", "come from", "comes from", "created", "alike", "shape", "only"]],
     "not": _LIVE_NOT + ["shovel*", "clear*", "drive", "driving", "tire*", "tyre*", "boots", "snowboard*", "ski",
                         "skiing", "skis", "snowman", "snow day", "plow*", "plough*", "remove", "removal", "melt*",
                         "roof", "travel*", "flight*", "safe", "dog", "cat", "trip", "vacation", "holiday", "where",
                         "snow white", "snow tire*", "salt"],
     "answers": ["Snow forms when the air in a cloud is below freezing, so water vapor freezes straight into tiny ice "
                 "crystals instead of droplets. More vapor freezes onto them in six-sided patterns, making "
                 "snowflakes, and if the air all the way down stays around 0 C (32 F) or colder, they land as snow "
                 "instead of melting into rain."]},
    {"id": "school.weather.tornado",
     "any": ["tornado", "tornadoes", "tornados", "twister", "twisters"],
     "also": [["form", "forms", "formed", "cause", "causes", "caused", "make", "makes", "made", "how", "why",
               "happen", "happens", "start", "starts", "create", "created", "where"]],
     "not": _LIVE_NOT + ["safety", "safe", "shelter", "warning", "watch", "prepare", "preparing", "kit", "what to do",
                         "hide", "insurance", "siren*", "movie", "film"],
     "answers": ["Tornadoes form in powerful thunderstorms called supercells, where winds blowing at different speeds "
                 "and directions set a column of air spinning. A strong updraft tilts that spinning air upright, and "
                 "it can stretch down from the cloud as a whirling funnel that touches the ground; most strike the "
                 "central United States, in Tornado Alley, in spring."]},
    {"id": "school.weather.hurricane",
     "any": ["hurricane", "hurricanes", "typhoon", "typhoons", "cyclone", "cyclones"],
     "also": [["form", "forms", "formed", "cause", "causes", "caused", "how", "why", "made", "start", "starts",
               "happen", "happens", "get their names", "named", "names", "eye", "where"]],
     "not": _LIVE_NOT + ["safety", "safe", "shelter", "evacuat*", "prepare", "preparing", "kit", "insurance",
                         "season", "travel*", "trip", "flight*", "cruise", "category", "what to do", "miami",
                         "carolina", "cocktail", "drink"],
     "answers": ["Hurricanes form over warm tropical oceans, at least 27 C (80 F), where warm, moist air rises fast and "
                 "leaves low pressure below. More air rushes in, rises and condenses into storm clouds, releasing heat "
                 "that powers the storm even more, and Earth's spin twists it into a huge spiral around a calm center "
                 "called the eye."]},
    {"id": "school.weather.lightning_cause",
     "any": ["lightning"],
     "also": [["cause", "causes", "caused", "how", "why", "form", "forms", "make", "makes", "happen", "happens",
               "create", "created", "where does", "come from"]],
     "not": _LIVE_NOT + ["thunder", "safe", "safety", "struck", "indoors", "shower", "pool", "car", "cable",
                         "charger", "port", "iphone", "phone", "bolt", "mcqueen", "tampa"],
     "answers": ["Lightning happens when ice crystals and water droplets crash together inside a storm cloud, building "
                 "up opposite electric charges, positive near the top and negative near the bottom. When the charge "
                 "gets big enough it jumps as a giant spark to another cloud or to the ground, heating the air so "
                 "fast that it makes thunder."]},
    {"id": "school.weather.fog",
     "any": ["fog", "foggy", "mist", "misty"],
     "also": [["why", "how", "what causes", "cause", "causes", "form", "forms", "makes", "morning", "come from",
               "comes from"]],
     "not": _LIVE_NOT + ["brain fog", "fog light*", "fogged", "fog up", "fogs up", "fogging", "glasses", "mirror",
                         "windshield", "windscreen", "headlight*", "spray", "face mist", "misting", "camera", "lens",
                         "drive", "driving", "fog machine"],
     "answers": ["Fog is a cloud that forms at ground level. On clear, calm nights the ground cools quickly and chills "
                 "the air right above it, so water vapor condenses into tiny floating droplets, which is why fog is "
                 "common early in the morning and usually burns off as the Sun warms the air."]},
    {"id": "school.weather.hot_equator",
     "any": ["equator", "the tropics", "north pole", "south pole", "the poles", "poles", "antarctica", "arctic"],
     "also": [["hot", "hotter", "hottest", "warm", "warmer", "cold", "colder", "coldest", "freezing", "heat"],
              ["why", "how come", "reason", "what makes"]],
     "not": ["magnet*", "travel*", "trip", "visit*", "pack*", "cruise", "animal*", "bear*", "penguin*", "fox", "foxes",
             "survive", "live there", "people live", "clothes"],
     "answers": ["It's hot near the equator because the Sun shines almost straight down there all year, concentrating "
                 "its energy on a small area. Near the poles sunlight arrives at a low slant, spreading the same "
                 "energy over a much bigger area and through more air, so it's much colder, and the poles also get "
                 "months of darkness in winter."]},
    {"id": "school.weather.colder_in_winter",
     "any": ["colder in winter", "cold in winter", "hotter in summer", "hot in summer", "warmer in summer",
             "winter colder", "summer hotter", "summer warmer", "winter so cold", "summer so hot"],
     "also": [["why", "how come", "reason", "what makes", "what causes"]],
     "not": ["house", "home", "room", "car", "apartment", "bedroom", "dog", "cat", "feet", "hands", "body"],
     "answers": ["Winter is colder because Earth's axis is tilted about 23.5 degrees, so for part of the year your half "
                 "of the planet leans away from the Sun. Sunlight then hits at a low slant, spreading its heat over a "
                 "bigger area, and the days are shorter, giving the ground less time to warm up; in summer it's the "
                 "opposite."]},
    {"id": "school.weather.seasons_cause",
     "any": ["seasons", "season", "seasons change", "seasons happen", "four seasons"],
     "also": [["why", "what causes", "cause", "causes", "caused", "how come", "reason", "what makes", "how do",
               "explain", "happen"]],
     "not": ["sick", "ill", "allerg*", "sports", "football", "baseball", "basketball", "soccer", "hockey", "nfl", "nba", "tv", "show", "series",
             "episode*", "flu", "allergy", "allergies", "hurricane", "holiday", "christmas", "rainy season", "dry season",
             "tourist", "travel*", "visit", "trip", "fashion", "wardrobe", "clothes", "outfit*", "skin", "hair", "mood",
             "depress*", "sad", "colour", "color", "palette", "vivaldi", "song", "restaurant", "menu", "produce",
             "fruit*", "vegetable*", "pollen", "cold season", "wedding", "calendar", "plants", "animals", "trees"],
     "answers": ["We have seasons because Earth's axis is tilted about 23.5 degrees. As Earth orbits the Sun over the "
                 "year, each hemisphere takes turns leaning toward the Sun, getting more direct sunlight and longer "
                 "days (summer), and away from it, with low, slanting light and short days (winter). It isn't because "
                 "Earth gets closer to the Sun: it's actually closest in early January."]},
]
