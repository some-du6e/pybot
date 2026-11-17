"""Climate asks a definition can't answer (task #12): what shapes a place's climate (latitude, altitude,
the ocean, rain shadows), which climate is hottest, coldest, wettest or driest, why carbon dioxide
warms the planet, how much Earth has warmed, and worry about climate change.

The kinds of climate are glossary terms and climate_basics.py entries; causes, effects, evidence and
what to do about climate change are in weather/climate.py and everyday_life.py; "weather vs
climate" is a compare pair."""

_CHANGE = ["climate change", "global warming", "warming planet", "greenhouse", "emissions", "fossil fuel*",
           "carbon footprint", "worried", "worry", "concerned", "humans", "people", "pollution"]
_LIVE = ["today", "tomorrow", "tonight", "this week", "this weekend", "next week", "right now", "forecast"]
_KIND = ["climate", "climates", "climate zone", "climate zones", "biome", "biomes", "kind of climate",
         "type of climate"]
_EXTREME_NOT = _LIVE + ["city", "cities", "country", "countries", "state", "states", "place on earth",
                        "place in the world", "month", "months", "day", "days", "year", "ever", "record*",
                        "planet", "my"]

ENTRIES = [
    {"id": "school.climate.factors",
     "any": ["affect the climate", "affects the climate", "affect climate", "affects climate", "affecting the climate",
             "determine the climate", "determines the climate", "determine climate", "determines climate",
             "influence the climate", "influences the climate", "influence climate", "influences climate",
             "control the climate", "controls the climate", "shape the climate", "shapes the climate",
             "different climates", "climate is different", "climates are different", "climate different",
             "factors", "what decides the climate", "gives a place its climate"],
     "also": [["climate", "climates"]],
     # A named factor has its own entry (the ocean, altitude, the equator).
     "not": _CHANGE + ["political", "economic", "business", "work", "office", "school climate", "ocean", "oceans",
                       "sea", "seas", "altitude", "elevation", "mountain", "mountains", "latitude", "equator",
                       "currents", "trees", "forests", "clouds", "volcano*", "sun", "city", "cities"],
     "answers": ["A place's climate depends mostly on its latitude, since places nearer the equator get stronger "
                 "sunlight; its altitude, since the air cools about 6.5 °C for every 1,000 m up; how near it is to "
                 "the ocean, which keeps coasts milder; ocean currents, like the Gulf Stream warming western "
                 "Europe; mountains that block rain; and the winds that usually blow there."],
     "ask": "", "weight": 0.1},
    {"id": "school.climate.altitude",
     "any": ["altitude", "elevation", "height above sea level", "high altitude", "higher altitude*"],
     "also": [["climate", "climates", "temperature", "temperatures", "colder", "cooler", "weather", "snow"]],
     "not": _CHANGE + ["sickness", "sick", "hiking", "training", "baking", "cooking", "boil*", "flight", "plane",
                       "running", "breathing", "body", "sleep", "exercise", "workout"],
     "answers": ["Higher places are colder: the air cools by about 6.5 °C for every 1,000 m you climb (about 3.5 °F "
                 "per 1,000 ft), so mountains have cooler and often wetter climates than the lowlands around them. "
                 "That's why Mount Kilimanjaro has snow near the equator, and cities like Quito and Bogotá are mild "
                 "all year."],
     "ask": "", "weight": 0.08},
    {"id": "school.climate.coast_milder",
     "any": ["near the ocean", "near the sea", "by the sea", "by the ocean", "on the coast", "coastal", "near water",
             "near the coast", "next to the ocean", "next to the sea", "inland"],
     "also": [["milder", "mild", "warmer in winter", "cooler in summer", "climate", "climates", "less extreme",
               "more extreme", "hotter summers", "colder winters"]],
     "not": _CHANGE + _LIVE + ["house", "home", "live by", "move", "moving", "vacation", "trip", "rent", "buy"],
     "answers": ["Water heats up and cools down much more slowly than land, so the ocean acts like a giant heat "
                 "store: it keeps coastal places cooler in summer and warmer in winter. Inland areas, far from that "
                 "effect, get hotter summers and colder winters, which is called a continental climate."],
     "ask": "", "weight": 0.08},
    {"id": "school.climate.rain_differences",
     "any": ["more rain", "rain more", "so much rain", "less rain", "rainier", "wetter", "drier", "so dry", "so wet",
             "get more rain", "rain so much", "get less rain", "hardly any rain", "rain shadow"],
     "also": [["places", "some places", "areas", "regions", "countries", "parts of the world", "others",
               "some parts", "side of", "deserts", "the world", "rain shadow"]],
     "not": _CHANGE + _LIVE + ["my garden", "my lawn", "my area", "my town", "my city", "here", "this year",
                               "this summer", "this spring", "most", "wettest", "driest", "which places",
                               "where is"],
     "answers": ["Rain depends on rising air. Near the equator, hot, moist air rises and cools into heavy daily "
                 "storms, while around 30° north and south the air sinks and dries out, which is where most big "
                 "deserts are. Mountains matter too: wind that hits them rises and drops rain on one side, leaving "
                 "a dry 'rain shadow' on the other."],
     "ask": "", "weight": 0.08},
    # Which kind of climate is hottest, coldest, wettest or driest; the hottest and coldest places are records.
    {"id": "school.climate.hottest",
     "any": ["hottest", "warmest"],
     "also": [_KIND],
     "not": _EXTREME_NOT,
     "answers": ["The hottest climates are the hot deserts, like the Sahara, the Arabian Desert and Death Valley, "
                 "where summer days often top 45 °C (113 °F). The tropics near the equator are hot all year too but "
                 "rarely as scorching, because clouds and daily rain cool them."],
     "ask": ""},
    {"id": "school.climate.coldest",
     "any": ["coldest", "chilliest"],
     "also": [_KIND],
     "not": _EXTREME_NOT,
     "answers": ["The polar climate is the coldest: in Antarctica and the high Arctic the average temperature stays "
                 "below freezing all year, and inland Antarctica regularly drops below -60 °C (-76 °F). The coldest "
                 "places people live, like Yakutsk and Oymyakon in Siberia, have a subarctic climate with winters "
                 "around -40 °C."],
     "ask": ""},
    {"id": "school.climate.wettest",
     "any": ["wettest", "rainiest", "most rain", "most rainfall", "rains the most"],
     "also": [_KIND + ["places", "parts of the world", "regions", "areas"]],
     "not": _EXTREME_NOT,
     "answers": ["The tropical rainforest climate gets the most rain, often 2,000 to 4,000 mm (80 to 160 inches) a "
                 "year, with heavy afternoon storms most days, as in the Amazon, the Congo and Southeast Asia. The "
                 "wettest spots of all are monsoon areas like Mawsynram in India, with over 11,000 mm a year."],
     "ask": ""},
    {"id": "school.climate.driest",
     "any": ["driest", "least rain", "least rainfall"],
     "also": [_KIND],
     "not": _EXTREME_NOT,
     "answers": ["The desert, or arid, climate is the driest, with less than 250 mm (10 inches) of rain a year. "
                 "Chile's Atacama Desert is the driest place outside the poles, with spots that go years without "
                 "rain, and Antarctica's interior is a cold desert too."],
     "ask": ""},
    # Climate zones after "I'm learning about climate zones": how many, which one has four seasons, the poles,
    # the equator, where most people live, and why there are zones at all. The list of zones is the fallback
    # primer and the glossary's "climate zone".
    {"id": "school.climate.zones_how_many",
     "any": ["how many climate zones", "how many climate types", "how many types of climate", "how many kinds of climate",
             "number of climate zones", "how many zones", "how many different climate*", "how many main climate*"],
     "also": [["climate", "climates", "zone", "zones"]],
     "answers": ["It depends on the system. Simple school maps show five zones by latitude: the tropical zone around "
                 "the equator, a temperate zone in each hemisphere and a polar zone at each pole. Geographers' "
                 "Köppen system uses five main climate groups, tropical, dry, temperate, continental and polar, often "
                 "with highland added as a sixth."],
     "ask": "", "weight": 0.1},
    {"id": "school.climate.zones_poles",
     "any": ["near the poles", "at the poles", "around the poles", "near the north pole", "near the south pole",
             "polar regions", "the poles"],
     "also": [["climate zone", "zone", "called", "name of", "which climate", "what climate"]],
     "not": _LIVE + _CHANGE,
     "answers": ["The zone around each pole is the polar zone, also called the frigid zone. It lies inside the Arctic "
                 "and Antarctic Circles, about 66.5° north and south, and it's cold all year, with long, dark winters, "
                 "short, cool summers, and ice or tundra covering most of the land."],
     "ask": "", "weight": 0.1},
    {"id": "school.climate.zones_equator",
     "any": ["near the equator", "at the equator", "around the equator", "on the equator", "by the equator"],
     "also": [["climate zone", "zone", "called", "name of", "which climate", "what climate", "kind of climate",
               "type of climate"]],
     "not": _LIVE + _CHANGE + ["why is it hot", "why is it so hot"],
     "answers": ["The zone around the equator is the tropical zone, between the Tropic of Cancer and the Tropic of "
                 "Capricorn, about 23.5° north and south. It's hot all year because the Sun stays high overhead, and "
                 "most of it is either rainy all year, like the Amazon, or has one wet and one dry season."],
     "ask": "", "weight": 0.1},
    {"id": "school.climate.zones_four_seasons",
     "any": ["four seasons", "4 seasons", "four distinct seasons"],
     "also": [["climate zone", "climate zones", "zone", "zones", "which climate", "what climate", "kind of climate",
               "type of climate"]],
     "not": ["vivaldi", "hotel", "restaurant", "pizza", "movie", "song", "band"],
     "answers": ["The temperate zone has four distinct seasons: warm summers, cold winters, and spring and autumn in "
                 "between. It lies between the tropics and the polar circles, roughly 23.5° to 66.5° north and south, "
                 "and covers most of Europe, the US, China and Japan."],
     "ask": "", "weight": 0.1},
    {"id": "school.climate.zones_most_people",
     "any": ["most people live", "most of the world s population", "most people in the world", "most populated",
             "where do most people live", "most of the population"],
     "also": [["climate", "climates", "zone", "zones"]],
     "answers": ["Most people live in the warm temperate and subtropical belt of the Northern Hemisphere, across "
                 "China, India, Europe and the eastern US, where farming has long been easiest. The tropics are "
                 "catching up: about 40% of the world's people now live there."],
     "ask": "", "weight": 0.1},
    {"id": "school.climate.zones_why",
     "any": ["why are there different climate zones", "why do we have climate zones", "why do we have different climate",
             "what determines a climate zone", "what determines climate zones", "what determines the climate zone",
             "what causes climate zones", "what causes different climate zones", "what creates climate zones",
             "why are there climate zones", "how are climate zones determined", "how are climate zones decided",
             "why do climate zones exist", "what decides climate zones", "why are climate zones different",
             "why do different places have different climate*", "why do places have different climate*"],
     "not": _CHANGE,
     "answers": ["Climate zones come mostly from latitude: near the equator the Sun shines almost straight down all "
                 "year, so it's hot, while toward the poles sunlight arrives at a low slant and spreads over more "
                 "ground, so it's colder. Belts of rising and sinking air then split each band into wet and dry "
                 "climates, and oceans and mountains shift the lines."],
     "ask": "", "weight": 0.12},
    {"id": "school.climate.top_emitters",
     "any": ["pollute the most", "pollutes the most", "biggest polluter", "biggest polluters", "worst polluter",
             "worst polluters", "most polluting", "biggest emitter", "biggest emitters", "largest emitter",
             "largest emitters", "emit the most", "emits the most", "most emissions", "highest emissions",
             "most carbon dioxide", "most co2", "most greenhouse gas*", "produce the most carbon",
             "produces the most carbon", "most pollution"],
     "also": [["country", "countries", "nation", "nations", "world"]],
     "not": ["city", "cities", "air quality", "dirtiest air", "worst air"],
     "answers": ["China emits by far the most carbon dioxide, about 30% of the world's total, followed by the United "
                 "States at about 13%, India at about 8%, then Russia and Japan. Per person it's different: the "
                 "average American, Canadian or Australian emits about twice as much as the average person in China "
                 "and seven or eight times as much as in India."],
     "ask": "", "weight": 0.1},
    {"id": "school.climate.two_degrees",
     "any": ["2 degrees", "two degrees", "1 5 degrees", "1 5 c", "2 c", "one and a half degrees"],
     "also": [["warmer", "warming", "hotter", "warms", "rise", "rises", "climate", "earth", "planet", "world",
               "global", "paris"]],
     "not": _LIVE + ["oven", "fever", "room", "body", "thermostat", "outside", "fridge", "freezer"],
     "answers": ["Every extra bit of warming matters. Compared with 1.5 °C, a world 2 °C warmer sees far more "
                 "extreme heat waves, loses almost all its coral reefs instead of 70 to 90% of them, gets about 10 cm "
                 "more sea level rise by 2100, and twice as many plant and animal species, and three times as many "
                 "insects, lose most of their range."],
     "ask": "", "weight": 0.12},
    {"id": "school.climate.co2_why_bad",
     "any": ["carbon dioxide", "co2"],
     "also": [["bad", "harmful", "a problem", "dangerous", "why is", "how does", "warm", "warms", "warming", "heat",
               "trap", "traps", "affect", "affects", "cause", "causes", "role"]],
     "not": ["carbon monoxide", "detector", "alarm", "plants", "photosynthesis", "breathe", "breathing", "lungs",
             "fire extinguisher", "dry ice", "soda", "fizzy", "carbonat*", "aquarium", "fish tank", "footprint",
             "headache*", "indoor*", "room", "bedroom", "office", "classroom", "monitor", "meter", "sensor"],
     "answers": ["Carbon dioxide isn't poisonous at normal levels, but it traps heat: it lets sunlight through but "
                 "absorbs the heat Earth gives off, like a blanket. Burning coal, oil and gas has raised the CO2 in "
                 "the air by about 50% since the 1800s, to over 420 parts per million, the most in at least 800,000 "
                 "years, and that thicker blanket is warming the planet."],
     "ask": "", "weight": 0.06},
    {"id": "school.climate.how_much_warmed",
     "any": ["how much has the earth warmed", "how much has the planet warmed", "how much has the world warmed",
             "how much has it warmed", "how much warmer", "how much hotter", "how many degrees",
             "how much is the earth warming", "how much is the planet warming", "how much have temperatures",
             "how much has the temperature", "how much has global temperature*", "how much has the climate",
             "how fast is the earth warming", "how fast is the planet warming", "how quickly is the earth warming",
             "how much has the earth heated", "how much has the earth heated up"],
     "also": [["earth", "planet", "world", "global", "climate", "warmed", "warming", "heated"]],
     "not": _LIVE + ["sea level*", "oceans risen", "my", "room", "house", "oven", "body"],
     "answers": ["Earth is about 1.2 to 1.3 °C (2.2 to 2.3 °F) warmer than in the late 1800s, and 2024 was the hottest "
                 "year on record, about 1.5 °C above that baseline. Most of the warming has come since 1980, at roughly "
                 "0.2 °C a decade, and the Arctic is warming about four times faster than the world as a whole."],
     "ask": "", "weight": 0.08},
    {"id": "school.climate.anxiety",
     "any": ["anxious", "anxiety", "scared", "afraid", "frightened", "stressed", "stresses me", "depressed",
             "hopeless", "overwhelmed", "freaking out", "keeps me up", "can not stop thinking", "doom",
             "eco anxiety", "climate anxiety", "worried sick", "panic", "panicking", "terrified", "makes me sad",
             "so sad", "upset", "losing sleep", "despair", "cope", "coping", "deal with it", "deal with this",
             "deal with the anxiety", "deal with my anxiety", "handle it", "handle this", "manage it",
             "stop worrying", "feel better", "calm down"],
     "also": [["climate", "climate change", "global warming", "the planet", "our planet", "the earth",
               "environmental", "eco anxiety", "climate anxiety"]],
     "not": ["test", "exam", "job", "work", "money", "flying", "flight", "dog", "cat", "baby", "health anxiety",
             "farmers", "farm*", "crops", "animals", "cities", "countries", "plants", "species", "wildlife", "coral*",
             "polar bears", "businesses", "governments"],
     "answers": ["That worry is really common, and it shows you care. It helps to turn it into action: pick one or "
                 "two changes you can keep up, or join a local climate or nature group, since doing something with "
                 "others eases the dread. Limit doomscrolling, remember that clean energy is growing fast and every "
                 "bit of warming avoided matters, and talk to someone if it's weighing on you."],
     "ask": "", "weight": 0.1},
]
