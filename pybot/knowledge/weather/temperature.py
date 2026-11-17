"""Temperature: converting Celsius and Fahrenheit, why the US uses Fahrenheit, "feels like"
temperatures, staying safe in a heat wave, and why cities run hotter. A given number ("30 C in F")
is converted by pybot/modules/temperature.py; the scales are glossary terms, and when to turn the
heat on is home.climate.heating_on (senses.py blanks that "heat" for weather.* ids)."""

ENTRIES = [
    {"id": "weather.temp.convert",
     "any": ["convert", "converting", "conversion", "formula", "change", "changing", "turn", "go from", "translate",
             "calculate", "work out", "equation", "c to f", "f to c"],
     "also": [["celsius", "centigrade", "c to f", "f to c"], ["fahrenheit", "c to f", "f to c"]],
     "answers": ["Multiply the Celsius temperature by 1.8 (or 9/5) and add 32: 20 °C times 1.8 is 36, plus 32 makes "
                 "68 °F. To go the other way, subtract 32 and multiply by 5/9: 68 °F minus 32 is 36, times 5/9 is 20 "
                 "°C. For a quick estimate, double the Celsius number and add 30."],
     "ask": ""},

    {"id": "weather.temp.why_fahrenheit",
     "any": ["fahrenheit"],
     "also": [["why", "still use", "who uses", "which countries", "what countries", "where is", "where do",
               "only country", "only countries"]],
     "not": ["convert*", "conversion", "formula", "calculate", "change", "turn", "c to f", "f to c"],
     "answers": ["Mostly habit. Fahrenheit was the standard in Britain and its colonies through the 1800s, and when "
                 "most of the world, Britain included, switched to Celsius in the mid-1900s, the US never fully "
                 "followed. A few places like the Bahamas, Belize and the Cayman Islands still use it too, and fans "
                 "like that 0 to 100 covers most of the weather people live in."],
     "ask": ""},

    {"id": "weather.temp.feels_like",
     "any": ["feels like", "feels like temperature", "feel like temperature", "real feel", "realfeel",
             "apparent temperature"],
     "also": [["temperature", "temp", "degrees", "forecast", "weather app", "weather", "mean", "means", "what does",
               "difference", "why"]],
     "not": ["i feel like", "it feels like i", "feels like i am", "feels like home", "feels like spring",
             "feels like summer", "feels like winter", "feels like fall"],
     "answers": ["It's how hot or cold the air feels on your skin once wind and humidity are counted in. Wind "
                 "carries heat away, so cold air feels colder: 0 °C with a 30 km/h wind feels like about -6 °C, the "
                 "wind chill. Humid air keeps sweat from cooling you, so hot air feels hotter, the heat index."],
     "ask": ""},

    {"id": "weather.heat.heat_wave_safety",
     "any": ["heat wave*", "heatwave*", "extreme heat", "heat advisory", "excessive heat", "heat warning*",
             "hot spell", "heat dome"],
     "also": [["safe", "safety", "stay safe", "keep safe", "protect", "survive", "cope", "deal with", "get through",
               "worried", "worry", "dangerous", "what should i do", "what do i do", "tips", "prepare", "ready",
               "elderly", "older", "health", "healthy"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "plant*", "garden*", "lawn", "car", "without ac",
             "without air conditioning", "keep my house", "keep my home", "keep the house", "keep my apartment",
             "house cool", "home cool", "room cool", "what is a heat dome", "what is a heat wave"],
     "answers": ["Drink water steadily through the day, before you feel thirsty, and stay out of the sun from late "
                 "morning to late afternoon, when it's hottest. If home gets too hot, spend the afternoon somewhere "
                 "air-conditioned like a library or mall, take cool showers and keep curtains shut on sunny windows. "
                 "Check on older neighbors, and never leave a child or pet in a parked car."],
     "ask": ""},

    {"id": "weather.heat.city_hotter",
     "any": ["urban heat island*", "heat island*", "hotter in the city", "hotter in cities", "cities hotter",
             "city hotter", "cities are hotter", "city is hotter", "warmer in the city", "warmer in cities",
             "cities warmer", "city warmer", "hotter downtown", "hotter than the countryside",
             "warmer than the countryside"],
     "answers": ["It's called the urban heat island effect. Asphalt, concrete and brick soak up sunlight all day and "
                 "give the heat back at night, there are fewer trees and plants to cool the air with shade and "
                 "evaporation, and cars, air conditioners and buildings add heat of their own. A city can be several "
                 "degrees warmer than the countryside around it, especially at night."],
     "ask": ""},
]
