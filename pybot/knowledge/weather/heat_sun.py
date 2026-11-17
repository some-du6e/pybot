"""Heat and sunshine: heat illness signs, the hottest places, sunburn under clouds, vitamin D
from sunlight, sunshine and health, sunshine and mood, sunshine and plants, and solar panels in dull weather.
Keeping a house or a pet cool and what to wear in the heat have their own entries."""

_SUN = ["sun", "sunshine", "sunlight", "sunny", "the sun", "daylight", "sun exposure"]

ENTRIES = [
    {"id": "weather.heat.heat_illness",
     "any": ["heat stroke", "heatstroke", "heat exhaustion", "sunstroke", "sun stroke", "heat illness",
             "heat related illness", "heat cramps"],
     "not": ["dog", "dogs", "puppy", "cat", "cats", "pet", "pets", "horse*"],
     "answers": ["Heat exhaustion comes first: heavy sweating, cool clammy skin, dizziness, headache, nausea and "
                 "cramps, so move to shade, sip water and cool down. Heat stroke is an emergency: a body temperature "
                 "of 40 °C (104 °F) or higher, confusion, hot red skin, a racing pulse or fainting. Call emergency "
                 "services and cool the person fast with cold water or ice packs on the neck, armpits and groin."],
     "ask": ""},

    {"id": "weather.heat.hottest_place",
     "any": ["hottest temperature*", "hottest place*", "hottest spot*", "hottest day ever", "hottest ever",
             "highest temperature ever", "highest temperature recorded", "hottest recorded", "hottest on earth",
             "hottest in the world", "hottest city in the world", "hottest country in the world",
             "hottest desert", "heat record*", "temperature record*"],
     "not": ["planet", "planets", "venus", "solar system", "sun", "pepper*", "chili*", "chilli*", "sauce*", "wing*",
             "curry", "month", "months", "season", "summer", "this year", "trend*", "toy*", "game*"],
     "answers": ["The record is 56.7 °C (134 °F), measured at Furnace Creek in Death Valley, California, on July 10, "
                 "1913. Death Valley still has the hottest summers, averaging about 47 °C (117 °F) in July. The "
                 "hottest ground ever measured, about 70 °C (158 °F), was picked up by satellite in Iran's Lut "
                 "Desert."],
     "ask": ""},

    {"id": "weather.sun.cloudy_sunburn",
     "any": ["cloudy", "overcast", "clouds", "cloud cover", "no sun", "not sunny", "gray day", "grey day",
             "dull day", "in winter", "in the winter", "winter"],
     "also": [["sunburn*", "sun burn*", "burn", "burned", "burnt", "sunscreen*", "spf", "uv", "sun cream",
               "sunblock"]],
     "not": ["fire", "fireplace", "calories", "fat", "wood", "candle*", "burnout", "burned out", "burnt out",
             "kitchen", "cook*", "toast", "rice", "car"],
     "answers": ["Yes. Up to about 80% of the sun's UV rays get through light cloud, so you can burn on an "
                 "overcast day, especially around midday, near water or snow, or up in the mountains. If the UV "
                 "index is 3 or higher, wear a broad-spectrum SPF 30 sunscreen and reapply it every two hours "
                 "outdoors."],
     "ask": ""},

    {"id": "weather.sun.vitamin_d",
     "any": ["vitamin d"],
     "also": [_SUN + ["outside", "outdoors", "dark", "winter", "uv"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "plant", "plants"],
     "answers": ["Sunlight is how most people get their vitamin D: when UVB rays hit your skin, it makes its own. "
                 "For fair skin, about 10 to 30 minutes of midday sun on your arms and legs a few times a week in "
                 "summer is usually enough, and darker skin needs longer. In winter, far from the equator, the sun "
                 "is too low for your skin to make much, so oily fish, eggs, fortified milk or a supplement fill "
                 "the gap."],
     "ask": ""},

    {"id": "weather.sun.health",
     "any": _SUN + ["sunny days", "sunny weather", "being in the sun", "time in the sun", "getting sun"],
     "also": [["good for", "good for you", "good for me", "good for my health", "good for your health", "healthy",
               "health benefits", "benefits", "benefit", "healthy for", "help my health", "helps my health",
               "boost my health"]],
     "not": ["bad for", "harmful", "dangerous", "skin cancer", "wrinkle*", "plant*", "houseplant*", "flower*",
             "garden*", "lawn*", "grass", "tree*", "crop*", "vegetable*", "seedling*", "succulent*", "dog", "dogs",
             "cat", "cats", "pet", "pets", "baby", "babies", "newborn*", "solar", "panel*", "sunscreen brand",
             "sun salutation*", "sun sign*", "vitamin d"],
     "answers": ["Yes, in moderation: sunlight helps your skin make vitamin D for strong bones and a healthy immune "
                 "system, lifts your mood, and morning light sets your body clock so you sleep better at night. "
                 "About 10 to 30 minutes a few times a week is plenty for most people; after that, sunscreen keeps "
                 "your skin safe."],
     "ask": ""},

    {"id": "weather.sun.mood",
     "any": ["mood", "moods", "happy", "happier", "happiness", "feel good", "feel better", "cheerful", "cheer",
             "serotonin", "depress*", "mental health", "wellbeing", "well being"],
     "also": [_SUN],
     "not": ["what should i do", "what can i do", "activities", "things to do", "ideas", "plant", "plants",
             "dog", "dogs", "cat", "cats", "skin", "sunscreen", "spf", "solar", "panel*", "song*", "music",
             "playlist", "sundays", "sunday"],
     "answers": ["It really does lift you: sunlight boosts serotonin, a brain chemical tied to mood and calm focus, "
                 "and morning light sets your body clock so you sleep better at night. That's a big part of why "
                 "long gray winters drag people down. Even 15 to 30 minutes outside helps, best in the morning."],
     "ask": ""},

    {"id": "weather.sun.plants",
     "any": ["sunshine", "sunlight", "sun", "the sun", "sunny day*"],
     "also": [["plant", "plants", "trees", "flowers", "leaves", "grass", "crops", "garden"],
              ["do for", "does for", "good for", "need", "needs", "why do", "how does", "how do", "help*",
               "important", "what does", "use", "uses"]],
     "not": ["water", "watering", "how much sun", "how much sunlight", "how much light", "hours", "full sun", "shade",
             "indoor", "indoors", "houseplant*", "window", "grow light*", "too much", "artificial", "solar",
             "panel*", "dog", "dogs", "cat", "cats", "what plants", "which plants", "best plants"],
     "answers": ["Sunshine is what plants live on: in photosynthesis their leaves use the energy in sunlight to turn "
                 "water and carbon dioxide into sugar for food, giving off oxygen as they go. Light also tells "
                 "plants when to grow, flower and drop their leaves as the days change. Without enough of it they "
                 "grow pale, leggy and weak."],
     "ask": ""},

    {"id": "weather.sun.solar_dull_weather",
     "any": ["solar panel*", "solar power", "solar energy", "solar"],
     "also": [["cloudy", "clouds", "overcast", "rain", "rainy", "raining", "winter", "snow", "night", "dark",
               "gray", "grey", "dull"]],
     "not": ["solar system", "solar eclipse", "eclipse", "solar flare*", "planet*", "charger", "lights", "garden"],
     "answers": ["Yes, just less. On a heavily overcast day panels usually make about 10 to 25% of their normal "
                 "output, because some light still gets through the clouds, and rain even helps by washing off "
                 "dust. Over a year it adds up, which is why cloudy Germany and the UK use lots of solar power. At "
                 "night they make nothing, so homes draw on the grid or a battery."],
     "ask": ""},

    {"id": "weather.sun.energy_amount",
     "any": ["how much energy", "how much power", "how much heat", "energy from the sun", "power from the sun",
             "sun give us", "sun gives us", "sun gives off", "sun give off", "sun provide*", "sun's energy",
             "energy of the sun", "solar energy reaches", "sunlight energy", "energy in sunlight"],
     "also": [["sun", "sunlight", "sunshine", "solar"]],
     "not": ["bill", "bills", "save", "saving", "my house", "my home", "panel cost*", "how much do solar panels"],
     "answers": ["A huge amount: at midday on a clear day sunlight delivers about 1,000 watts on every square meter "
                 "of ground, and the sunlight reaching Earth in about an hour and a half holds as much energy as the "
                 "whole world uses in a year. Today's solar panels turn about 20% of the light that hits them into "
                 "electricity."],
     "ask": ""},
]
