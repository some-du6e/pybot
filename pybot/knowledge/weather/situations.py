"""What to do in a weather situation: pull over or keep driving in a downpour, stay warm when the power
goes out in the cold, sleep cool in a heat wave without air conditioning, snow that will or won't pack for a snowman, rain that makes garden plants sick,
laundry that won't dry in a rainy spell, and how far sea levels may rise. Task #573 (Weather twins).
Storm prep, lightning and driving tips in rain are weather.storms.* and weather.rain.*."""

ENTRIES = [
    {"id": "weather.storms.driving_pull_over",
     "any": ["pull over", "pulling over", "keep driving", "keep going", "stop driving", "stop the car", "wait it out",
             "keep on driving", "safer to stop", "should i stop", "stop or keep", "drive through it"],
     "also": [["rain", "raining", "rains", "rainstorm*", "pouring", "downpour*", "storm", "storms", "stormy",
               "thunderstorm*", "thunder", "lightning", "hail", "hailing", "hailstorm*", "hail storm*", "can not see",
               "visibility", "flood*", "heavy rain", "white out", "whiteout", "snowing hard", "snowstorm*", "blizzard*",
               "fog", "foggy"]],
     "not": ["police", "cop", "cops", "ticket", "tired", "sleepy", "drowsy", "flat tire", "engine", "overheat*"],
     "answers": ["Keep going slowly if you can still see the road and the car ahead: lightning alone isn't a reason "
                 "to stop, since a hard-topped car protects you. If the rain or hail gets so heavy you can't see, "
                 "pull well off the road, ideally into a parking lot or rest area rather than the shoulder, turn on "
                 "your hazard lights and wait; it usually eases within 15 to 30 minutes. Never drive into water "
                 "covering the road."],
     "ask": ""},

    {"id": "weather.cold.power_outage_warmth",
     "any": ["power goes out", "power went out", "power is out", "power out", "lost power", "lose power",
             "losing power", "power outage", "power cut", "blackout", "no power", "no electricity",
             "without power", "without electricity", "furnace broke", "heating broke", "heat went out",
             "no heat", "without heat"],
     "also": [["warm", "warmer", "warmth", "heat", "cold", "freezing", "winter", "snow", "snowing", "ice storm",
               "blizzard", "chilly"]],
     "not": ["fridge", "freezer", "food", "phone", "charge*", "generator for", "work from home", "internet", "wifi",
             "summer", "hot", "heat wave", "air conditioning", "cool"],
     "answers": ["Pick one small room to live in, close its door and hang blankets over the windows and doorway to "
                 "hold the heat in. Wear layers, a hat and wool socks, share body heat under blankets or sleeping "
                 "bags, and drink something warm. Never run a generator, grill, camp stove or gas oven indoors for "
                 "heat, since carbon monoxide kills; if the house gets dangerously cold, go to a warming center or "
                 "a friend's place."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.heat.cool_night_no_ac",
     "any": ["no ac", "no a c", "without ac", "without a c", "without air conditioning", "no air conditioning",
             "does not have ac", "do not have ac", "does not have air conditioning", "do not have air conditioning",
             "without an air conditioner", "no air conditioner", "ac broke", "ac is broken", "ac died",
             "sweltering", "stifling", "too hot to sleep", "hot nights", "heat wave", "heatwave", "so hot at night"],
     "also": [["night", "at night", "nights", "sleep", "sleeping", "bedroom", "bed", "tonight", "overnight"],
              ["cool", "cooler", "cool down", "keep cool", "stay cool", "beat the heat", "survive", "cope", "tips",
               "ways", "how do i", "how can i", "what can i", "help", "trick*", "hack*"]],
     "not": ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten*", "pet", "pets", "rabbit*", "bunny",
             "bunnies", "hamster*", "guinea pig*", "bird*", "parrot*", "chicken*", "hens", "goat*", "horse*", "fish",
             "tank", "aquarium*", "reptile*", "lizard*", "snake*", "plant*", "baby", "babies", "newborn*", "car",
             "tent", "camping", "menopause", "hot flash*", "night sweats", "fever"],
     "answers": ["Shut the blinds and windows during the day so the heat stays out, and once the evening air is "
                 "cooler than inside, open up and put a box fan in a window blowing inward. Set a frozen water bottle "
                 "or a tray of ice where a fan blows over it, rinse off with lukewarm water just before you lie down, "
                 "use light linen or percale bedding, and sleep downstairs if you can, since heat rises."],
     "weight": 0.05,
     "ask": ""},

    {"id": "weather.snow.snowman_snow",
     "any": ["snowman", "snowmen", "snowball*", "snow fort*", "igloo*", "snow angel*", "snow sculpture*"],
     "also": [["stick", "sticky", "pack", "packing", "powder*", "dry", "wet", "trick", "tips", "best snow",
               "right snow", "kind of snow", "type of snow", "fall apart", "falls apart", "crumbl*", "hold together",
               "won't", "will not", "too cold", "how to", "how do i", "how do you", "build", "make", "making"]],
     "not": ["movie", "film", "song", "frozen", "olaf", "book", "debt*", "loan*", "method", "fight in the office"],
     "answers": ["Snow packs best when it's wet and the temperature is right around freezing, 0 °C (32 °F); cold, "
                 "powdery snow is too dry to stick. If that's all you have, mist it with a spray bottle or watering "
                 "can, pack a small ball hard in your gloves, then roll it slowly over fresher snow, pressing as you "
                 "go. A sunny afternoon, when the top layer softens, is the best time to build."],
     "ask": ""},

    {"id": "weather.rain.plant_disease",
     "any": ["rain", "rains", "rainy", "rainfall", "storm", "storms", "wet weather", "wet spell", "downpour*",
             "too much water", "waterlogged", "soggy"],
     "also": [["plant*", "tomato*", "garden*", "vegetable*", "leaves", "leaf", "roses", "crop*", "lawn"],
              ["disease*", "diseased", "sick", "fungus", "fungal", "fungi", "blight", "mildew", "mold", "mould", "rot",
               "rotting", "spots", "spotting", "spotted", "yellow*", "brown spots", "black spots"]],
     "not": ["dog", "dogs", "cat", "cats", "roof", "house", "basement", "car"],
     "answers": ["Yes: rain splashes fungal spores from the soil onto the lower leaves, and days of wet foliage let "
                 "diseases like early blight, leaf spot and powdery mildew spread, while soggy soil can rot the "
                 "roots. Pick off spotted leaves, mulch around the base so soil can't splash up, water at the soil "
                 "rather than the leaves, and space or stake plants so air dries them; a copper fungicide helps if "
                 "it keeps spreading."],
     "ask": ""},

    {"id": "weather.rain.laundry_drying",
     "any": ["laundry", "clothes", "washing", "towels", "sheets", "drying rack", "clothesline", "clothes line"],
     "also": [["dry", "dries", "drying", "dried", "air dry", "line dry", "musty", "mildew*", "damp", "smell*"],
              ["rain", "rainy", "rainy season", "monsoon", "humid", "humidity", "damp weather", "wet weather",
               "winter", "no dryer", "without a dryer", "rainy days"]],
     "not": ["dryer sheet*", "shrink*", "stain*", "dry clean*", "dry skin", "wear", "what to wear", "pack*",
             "umbrella", "raincoat"],
     "answers": ["Dry them indoors in the smallest room with a dehumidifier or a fan running, spaced out on a rack "
                 "so air moves between them, and give the washer an extra spin cycle so they start out less wet. "
                 "Clothes that stay damp more than a day start to smell musty, so rewash those with a cup of white "
                 "vinegar in the rinse, and keep the door of the washer open between loads."],
     "ask": ""},

    {"id": "weather.climate.sea_level_future",
     "any": ["sea level*", "sea-level*", "seas", "ocean level*", "oceans rise", "ocean rise", "sea rise"],
     "also": [["how much will", "how much could", "how much more", "how high will", "how high could", "by 2050",
               "by 2100", "next 30 years", "next few decades", "next 50 years", "next century", "coming decades",
               "over the next", "in the next", "by the end of the century", "in the future", "future", "projected",
               "projection*", "predict*", "expected to", "will rise", "going to rise", "could rise", "might rise",
               "rise by", "in my lifetime", "will sea", "will the sea", "will the seas", "will they rise"]],
     "not": ["fish", "fishing", "tide pool*", "swim*", "surf*"],
     "answers": ["Along most US coasts, NOAA expects about 25 to 30 cm (10 to 12 inches) more by 2050, a bit more on "
                 "the Gulf coast, and worldwide roughly 0.3 to 1 m (1 to 3 feet) by 2100, depending on how fast "
                 "emissions fall and the ice sheets melt. Even 30 cm means far more frequent high-tide flooding, so "
                 "for a coastal home check its flood zone, elevation and the cost of flood insurance."],
     "ask": ""},
]
