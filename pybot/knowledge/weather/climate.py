"""Climate change asks: is it real, what it does, what one person can do, whether it's too late,
and rising seas. What climate change is and what causes it are the glossary's and school.climate.*;
whether it makes storms worse is weather.storms.climate_change."""

_CC = ["climate change", "global warming", "climate crisis", "changing climate", "warming planet"]
# Words that doubt it: the answer must say it's real, so a "Yes." lead would read backwards.
DENIAL = ["hoax", "hoaxes", "myth", "scam", "fake", "made up", "a lie", "lie", "lies", "conspiracy", "fraud",
          "not real", "is not happening", "exaggerated", "overblown", "overhyped", "bogus"]
_HOW_KNOW = ["how do we know", "how do scientists know", "how can we be sure", "how can scientists be sure"]

ENTRIES = [
    {"id": "weather.climate.real",
     "any": _CC,
     "also": [["real", "really happening", "actually happening", "happening", "true", "proof", "evidence",
               "believe"]],
     "not": ["sea level*", "what can i do", "how can i help"] + DENIAL + _HOW_KNOW,
     "answers": ["Yes. Earth has warmed about 1.2 °C (2.2 °F) since the late 1800s, and the last ten years were the "
                 "warmest on record. The evidence comes from thermometers on land and at sea, satellites, shrinking "
                 "glaciers and sea ice and rising seas, and nearly all climate scientists agree that people are "
                 "the main cause, mostly by burning coal, oil and gas."],
     "ask": ""},

    # "Is climate change a hoax?" and "How do we know it's real?" want "it's real", not the "Yes." that
    # answers "Is it real?"
    {"id": "weather.climate.evidence",
     "any": DENIAL + _HOW_KNOW,
     "also": [_CC],
     "not": ["sea level*", "what can i do", "how can i help"],
     "answers": ["It's real, and the evidence is strong: Earth has warmed about 1.2 °C (2.2 °F) since the late 1800s, "
                 "and the last ten years were the warmest on record. Thermometers on land and at sea, satellites, "
                 "shrinking glaciers and sea ice and rising seas all show it, and nearly all climate scientists "
                 "agree that people are the main cause, mostly by burning coal, oil and gas."],
     "ask": ""},

    {"id": "weather.climate.effects",
     "any": _CC,
     "also": [["effect", "effects", "impact", "impacts", "affect", "affects", "affecting", "consequence*",
               "what happens", "what will happen", "result", "results", "doing to", "mean for", "changing the weather",
               "weather", "future"]],
     "not": ["sea level*", "storm", "storms", "hurricane*", "animal*", "wildlife", "polar bear*", "species",
             "what can i do", "how can i help", "real", "hoax", "factor*", "cause", "causes", "causing", "caused",
             "reason*", "contribut*", "affect the climate", "affects the climate", "affecting the climate",
             "affect climate", "affects climate", "what affects"],
     "answers": ["It's bringing more extreme heat waves, heavier downpours and floods, longer droughts and wildfire "
                 "seasons, and stronger hurricanes, while seas rise and glaciers and Arctic ice shrink. Those changes "
                 "hit crops, water supplies and people's health, and push many plants and animals toward the poles or "
                 "up mountains to stay cool."],
     "ask": ""},

    {"id": "weather.climate.what_can_i_do",
     "any": ["what can i do", "what can we do", "how can i help", "how can we help", "help fight", "help stop",
             "help slow", "help reduce", "help prevent", "do my part", "do our part", "make a difference",
             "what should i do", "things i can do", "ways to help", "how do i help", "do something about",
             "fight climate change", "stop climate change", "slow climate change", "reduce my emissions",
             "cut my emissions", "lower my emissions"],
     "also": [_CC + ["emissions", "my carbon footprint"]],
     "not": ["home", "house", "household", "apartment", "kitchen", "too late"],
     "answers": ["The biggest personal steps are in travel, home energy and food: drive less or switch to an electric "
                 "car, take fewer flights, heat and cool your home efficiently or move to a heat pump or a green "
                 "power plan, and eat less red meat and waste less food. Talking about it and voting for climate "
                 "action count too, since most emissions come from power plants, industry and transport."],
     "ask": ""},

    {"id": "weather.climate.too_late",
     "any": ["too late", "any hope", "hopeless", "doomed", "can we stop", "can we still stop", "can it be stopped",
             "can we fix", "can it be fixed", "can we reverse", "can it be reversed"],
     "also": [_CC + ["the planet", "the climate"]],
     "answers": ["No. Every bit of warming we avoid means less damage, so cutting emissions now still matters a lot. "
                 "Solar and wind are now the cheapest new power in most of the world and electric cars are spreading "
                 "fast, and the faster emissions fall, the less extreme heat, flooding and sea level rise people "
                 "will have to live with."],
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
