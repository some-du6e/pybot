"""Getting ready for the season's weather: exercising in the heat, layering for a day that warms up, the
winter clothes to buy before a first real winter, fall allergies, and how snow guns make snow.
Task #573 (Weather twins). What to wear for a named condition is modules/weather_wear.py."""

ENTRIES = [
    {"id": "weather.heat.exercise_in_heat",
     "any": ["hot", "heat", "heat wave", "heatwave", "hot weather", "hot day", "hot days", "humid", "scorching",
             "90 degrees", "95 degrees", "100 degrees", "90 f", "95 f", "100 f", "35 c", "38 c", "35 degrees",
             "38 degrees", "sweltering", "summer heat", "degree heat", "degree weather", "in the heat", "in this heat",
             "hot outside", "summer", "summertime"],
     "also": [["bike ride", "ride", "riding", "cycling", "cycle", "biking", "bike", "run", "running", "jog*", "hike",
               "hiking", "workout*", "work out", "exercise*", "exercising", "training", "tennis", "soccer", "practice",
               "marathon", "race", "walk", "walking", "yard work", "mowing"],
              ["overheat*", "heat exhaustion", "heatstroke", "heat stroke", "stay cool", "keep cool", "avoid", "safe",
               "safely", "tips", "how can i", "how do i", "what should i", "prepare", "hydrat*", "drink", "how much water"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "horse*", "baby", "babies", "car", "engine", "laptop",
             "phone", "battery", "tent", "camp", "camps", "business", "company", "store", "shop", "program*", "event",
             "events", "lemonade", "sale", "sales", "job", "internship*", "reading", "homework"],
     "weight": 0.05,
     "answers": ["Go early in the morning or in the evening, when it's coolest, and drink before you start and then "
                 "about half a liter to a liter (16 to 32 oz) an hour, with electrolytes on long outings. Wear light, "
                 "loose, wicking clothes and sunscreen, plan a shady route with refill stops and slow your pace; if "
                 "you feel dizzy or sick, or stop sweating, stop in the shade and cool off, since those are signs of "
                 "heat exhaustion."],
     "ask": ""},

    {"id": "weather.wear.layering_warms_up",
     "any": ["layer", "layers", "layering", "layer up"],
     "also": [["warms up", "warm up", "warmer later", "gets warmer", "heats up", "heat up", "sweat", "sweating",
               "sweaty", "overheat*", "chilly morning", "cold morning", "cool morning", "starts chilly",
               "starts cold", "by noon", "afternoon", "changing", "changes", "temperature swing*", "variable",
               "all day", "morning and afternoon"]],
     "not": ["baby", "babies", "toddler", "newborn*", "kid", "kids", "child*", "dog", "dogs", "cake", "hair", "paint*",
             "makeup", "lasagna", "soil", "garden*", "bed", "sleep*"],
     "answers": ["Start with a thin wicking base layer in synthetic or merino wool, add a light fleece or puffy for "
                 "the chilly start, and carry a wind or rain shell. Take the warm layer off before you start "
                 "sweating, usually a few minutes into moving (start a little cold), and stash it in your pack; a "
                 "vest, zip-off pants and a light hat and gloves you can pocket make it easy to fine-tune."],
     "ask": ""},

    {"id": "weather.wear.first_winter",
     "any": ["moving to", "move to", "moved to", "moving from", "relocating to", "first winter", "first real winter",
             "first cold winter", "cold climate", "colder climate", "never had winter", "never experienced winter",
             "never lived somewhere cold", "never seen snow", "real winter"],
     "also": [["winter clothes", "winter clothing", "winter gear", "winter wardrobe", "winter coat", "coat", "coats",
               "jacket", "jackets", "boots", "what to buy", "what should i buy", "what do i need", "need to buy",
               "clothes", "clothing", "wear", "dress", "pack"]],
     "not": ["summer", "beach", "tropical", "hot", "heat", "house", "apartment", "car", "job", "school"],
     "answers": ["Buy a warm, waterproof winter coat that covers your hips, rated for about -18 °C (0 °F), and "
                 "insulated waterproof boots with good grip for slush and ice. Add a hat that covers your ears, "
                 "insulated gloves, a scarf or neck gaiter, thermal base layers and wool socks; sweaters and fleece "
                 "you can pick up as you go, and shopping in October beats the December rush."],
     "ask": ""},

    {"id": "weather.allergy.fall",
     "any": ["fall", "autumn", "september", "october", "november", "late summer", "back to school season",
             "ragweed", "nothing is blooming", "nothing blooming", "not blooming", "nothing is in bloom",
             "fallen leaves", "raking leaves", "rake leaves"],
     "also": [["allerg*", "hay fever", "itchy eyes", "eyes itch*", "eyes get itchy", "sneez*", "runny nose",
               "stuffy nose", "congest*", "sinus*", "watery eyes"]],
     "not": ["fall asleep", "fall down", "fell", "falling", "dog", "dogs", "cat", "cats", "food", "peanut*", "spring"],
     "answers": ["Ragweed is the usual culprit: it blooms from mid-August until the first frost, and one plant can "
                 "release a billion pollen grains that drift for miles. Mold from damp fallen leaves and compost "
                 "peaks in fall too, and turning the heat on stirs up dust indoors. Keep windows shut on dry, windy "
                 "days, wear a mask when you rake, and start a daily antihistamine before symptoms peak."],
     "weight": 0.15,
     "ask": ""},

    {"id": "weather.snow.snowmaking",
     "any": ["snow gun*", "snow machine*", "snow cannon*", "snowmaking", "snow making", "artificial snow",
             "man made snow", "manmade snow", "machine made snow", "make their own snow", "make snow", "making snow"],
     "also": [["how", "work", "works", "turn water", "made", "what is", "explain", "cold enough", "temperature",
               "real snow", "different", "difference"]],
     "not": ["decoration*", "christmas", "craft*", "diy", "slime", "baking soda", "instant snow", "kids craft*"],
     "answers": ["Snow guns blast water through tiny nozzles into cold air, often with compressed air, so it breaks "
                 "into a fine mist, and each droplet freezes into a small ice grain before it lands. It only works "
                 "below about -2 °C (28 °F) in fairly dry air, which is why resorts run the guns at night, and "
                 "machine-made snow is denser and icier than natural flakes."],
     "ask": ""},
]
