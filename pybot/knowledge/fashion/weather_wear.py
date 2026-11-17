"""Yes/no asks about wearing or bringing one piece for the weather: "Should I wear boots tomorrow?", "Is it
warm enough to wear a dress?", "I'm going for a walk. Should I bring a jacket?", "Should I wear sunglasses on a
cloudy day?". The answer gives the rule of thumb for that piece. Today and tonight asks with no weather named
go to the live module first (it scores higher); occasions keep their own dress-code entries.
"""

from ._shared import has

RULES = [
    (["sunglasses", "shades"],
     "If you'll be outside in daylight, yes, even when it's cloudy: up to 80% of UV rays get through light clouds, "
     "and glare off snow, water or wet roads is strong. Look for pairs labeled UV400 or 100% UV protection."),
    (["gloves", "mittens", "hat", "beanie", "scarf"],
     "Bring gloves, a hat and a scarf when it's near or below freezing, around 32 to 40°F (0 to 5°C), or when a "
     "strong wind makes it feel colder, since your head, hands and ears lose heat fastest."),
    (["boots"],
     "Wear boots if the forecast shows rain, snow or slush, or if it's below freezing, ideally waterproof ones with "
     "a grippy sole; on a dry, mild day, sneakers or your everyday shoes are more comfortable."),
    (["shorts", "dress", "skirt", "sandals", "tank top", "t shirt", "flip flops"],
     "Shorts, dresses and sandals are comfortable once it's about 70°F (21°C) or warmer. Below that, bring a light "
     "layer, and skip sandals if rain is likely; check the hourly forecast for when you'll be out."),
    (["jacket", "coat", "sweater", "hoodie", "cardigan", "fleece", "layer", "layers", "jumper"],
     "It depends on the temperature where you'll be: a light jacket or sweater helps below about 65°F (18°C), a warm "
     "coat below about 50°F (10°C), and a hat and gloves near freezing. Check the hourly forecast for when you'll be "
     "out, since evenings are often 10 to 15 degrees cooler."),
]
_PIECES = [w for words, _ in RULES for w in words]


def _rule(turn, ctx):
    for words, text in RULES:
        if has(turn, [w for w in words if " " not in w]) or any((" " + w + " ") in turn.padded for w in words):
            return text
    return ""


ENTRIES = [
    {"id": "fashion.weather.should_i_wear",
     "any": ["should i wear", "should i bring", "should i take", "should i pack", "do i need", "will i need",
             "do i need to wear", "need to bring", "warm enough", "cold enough", "is it okay to wear", "too cold for",
             "too hot for", "too warm for", "is it shorts weather", "good day for"],
     "also": [_PIECES,
              ["tomorrow", "later", "tonight", "this evening", "this afternoon", "this morning", "this weekend",
               "for a walk", "outside", "weather", "cloudy", "overcast", "cool", "chilly", "warm", "cold", "sunny",
               "breezy", "windy", "degrees", "forecast", "temperature", "evening", "night", "spring", "autumn", "fall"]],
     "not": ["wedding", "funeral", "interview", "work", "office", "school", "church", "party", "date", "dinner",
             "restaurant", "concert", "gym", "workout", "run", "running", "hike", "hiking", "ski*", "snowboard*",
             "golf", "beach", "pool", "plane", "flight", "cruise", "dog", "dogs", "cat", "cats", "baby", "newborn",
             "sleep", "bed", "drive", "driving", "car", "motorcycle", "bike", "biking", "cycling"],
     "ask": "Do you know the forecast for when you'll be out?",
     "answers": [_rule]},
]
