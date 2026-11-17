"""Cold and snow: shoveling, driving on snow and ice, a winter car kit, frost on plants, snow
on roofs, the coldest places and avalanche safety. How snow forms is school.weather.snow; frozen pipes and
cold-weather clothes have their own entries (home.*, fashion.*)."""

_SNOW = ["snow", "snowy", "snowing", "snowed", "snowfall", "snowstorm*", "blizzard*", "sleet"]
_ICE = ["ice", "icy", "black ice", "slippery roads", "slippery road", "frozen roads", "freezing rain"]

ENTRIES = [
    {"id": "weather.snow.shoveling",
     "any": ["shovel", "shovels", "shoveling", "shovelling", "shoveled", "snow blower*", "snowblower*",
             "clearing snow", "clear snow", "clear the snow", "clearing the snow", "remove snow", "removing snow",
             "snow removal"],
     "also": [_SNOW + ["driveway*", "sidewalk*", "path", "winter", "back", "heart"]],
     "not": ["garden", "gardening", "dig a hole", "soil", "compost", "car", "roof", "roofs"],
     "answers": ["Warm up for a few minutes first, then clear the snow early and often, while it's still light, "
                 "and push it instead of lifting where you can. When you do lift, take small scoops, bend your knees, "
                 "keep the shovel close and turn your whole body rather than twisting your back. Take a break every "
                 "15 minutes or so, and stop right away if you feel chest pain or get very short of breath."],
     "ask": "How much snow are you expecting?"},

    {"id": "weather.snow.driving",
     "any": ["drive", "drives", "driving", "driver", "drivers", "commute"],
     "also": [_SNOW + _ICE + ["winter roads", "winter driving"],
              ["safe", "safely", "safety", "dangerous", "careful", "tips", "advice", "how do i", "how should i",
               "how to", "should i", "okay", "ok", "skid*", "slide", "sliding", "control", "brake", "braking"]],
     "not": ["driveway*", "ice cream", "kit", "keep in", "pack", "rain", "raining", "fog", "foggy",
             "ski trip", "ski resort*", "dog", "dogs", "chains"],
     "answers": ["Take it slow and smooth: drive well under the limit, leave 8 to 10 seconds behind the car ahead "
                 "and brake, steer and accelerate gently. Brake before a turn rather than in it, skip cruise "
                 "control, and if you start to skid, ease off the pedals and steer where you want to go. Winter "
                 "tires make the biggest difference, and in a heavy storm the safest trip is the one you postpone."],
     "ask": "Do you have winter tires on your car?"},

    {"id": "weather.snow.car_kit",
     "any": ["car kit", "emergency kit", "keep in my car", "keep in the car", "keep in your car", "in my car",
             "in the car", "in your car", "car emergency", "pack in my car", "pack in the car", "trunk"],
     "also": [_SNOW + _ICE + ["winter", "cold weather", "freezing", "winter driving", "road trip in winter"]],
     "not": ["dog", "dogs", "kid", "kids", "baby", "leave", "left", "warm up my car", "start my car",
             "battery die*", "will not start"],
     "answers": ["Pack an ice scraper and snow brush, a small shovel, a bag of sand or cat litter for grip, jumper "
                 "cables, a flashlight, warm blankets, spare gloves and a hat, water and snacks, and a phone "
                 "charger. Keep the tank at least half full so you can run the heater if you get stuck, and top "
                 "up the washer fluid with a winter mix that won't freeze."],
     "ask": ""},

    {"id": "weather.cold.frost_plants",
     "any": ["frost", "frosts", "frosty", "frost warning*", "cold snap*", "freeze warning*", "hard freeze",
             "below freezing", "freezing temperatures", "freezing temps", "freezing nights", "freezing night",
             "freezing weather", "cold nights", "cold night", "first freeze", "late freeze"],
     "also": [["plant", "plants", "garden", "gardens", "flowers", "seedlings", "tomato*", "crops", "vegetable garden",
               "veggies", "potted", "pots", "shrubs", "bushes", "trees", "citrus", "herbs", "lawn", "roses"]],
     "not": ["frosting", "freezer", "frozen food*", "defrost*", "car", "windshield", "pipes"],
     "answers": ["Water the soil during the day, since moist soil holds heat, then cover plants in the evening "
                 "with frost cloth, old sheets or upturned buckets, letting the cover reach the ground. Take covers "
                 "off in the morning so plants don't overheat, bring potted plants inside or against a sheltered "
                 "wall, and mulch around the roots. Tender plants like tomatoes and basil are damaged at about "
                 "0 °C (32 °F)."],
     "ask": "What are you growing?"},

    {"id": "weather.snow.roof_load",
     "any": ["roof", "roofs", "rooftop*", "building", "buildings", "structure", "structures", "snow load*",
             "carport", "deck", "porch", "shed", "greenhouse", "gutters"],
     "also": [_SNOW + ["ice dam*"],
              ["weight", "weigh", "weighs", "heavy", "load", "hold", "collapse*", "cave in", "caving in", "damage*",
               "what happens", "handle", "much snow", "too much", "pile*", "strain*", "stress", "safe", "sag*"]],
     "not": ["build a snowman", "snowman", "snow fort", "igloo", "shovel my driveway", "driveway"],
     "answers": ["Snow is heavier than it looks: a foot of light, fresh snow weighs about 3 to 5 pounds per square "
                 "foot, but a foot of wet, packed snow can weigh 20 or more, so a big storm can put tons on a roof. "
                 "Buildings in snowy places are designed for that load, but flat roofs, old structures, carports "
                 "and decks can sag or collapse. Watch for creaking, sagging ceilings, new cracks and sticking "
                 "doors, and pull snow off with a roof rake from the ground."],
     "ask": ""},

    {"id": "weather.cold.coldest_place",
     "any": ["coldest place*", "coldest spot*", "coldest temperature*", "coldest continent", "coldest inhabited",
             "coldest town", "coldest village", "coldest ever", "coldest on earth", "coldest in the world",
             "coldest recorded", "coldest city in the world", "coldest country in the world"],
     "not": ["month", "months", "season", "fridge", "freezer", "house", "room", "planet", "solar system"],
     "answers": ["Antarctica is the coldest place on Earth. The lowest air temperature ever measured there was "
                 "-89.2 °C (-128.6 °F) at Russia's Vostok Station in July 1983, and satellites have spotted even "
                 "colder hollows on the ice sheet. The coldest place people live year-round is Oymyakon in Siberia, "
                 "which has dropped to about -68 °C (-90 °F)."],
     "ask": ""},

    {"id": "weather.snow.white",
     "any": ["why is snow white", "why snow is white", "why is the snow white", "what color is snow",
             "what colour is snow", "snow look white", "snow looks white", "snow so white", "is snow white",
             "snow white and not clear", "snow is not clear", "snow not clear"],
     "answers": ["Snow is made of countless tiny ice crystals, and each one bounces light off its many faces in every "
                 "direction. All the colors of sunlight get scattered about equally, so the mix reaches your eyes as "
                 "white, even though a single ice crystal is clear. Deep snow can look faintly blue, because ice "
                 "soaks up a little red light."],
     "ask": ""},

    # The ski or mountain words count as hits, so a ski trip's avalanche ask beats the skiing safety cell.
    {"id": "weather.snow.avalanche_safety",
     "any": ["avalanche*", "ski", "skiing", "ski trip", "ski resort*", "backcountry", "off piste", "out of bounds",
             "snowboard*", "mountain*", "snowshoe*", "hike", "hiking", "hikers", "climb*", "mountaineering",
             "winter camping"],
     "also": [["avalanche*"],
              ["safe", "safety", "stay safe", "keep safe", "what should i do", "what do i do", "what to do", "tips",
               "avoid", "survive", "protect", "prepare*", "precaution*", "dangerous", "danger", "risk", "risky",
               "worried", "worry", "scared", "afraid", "nervous", "gear", "equipment", "beacon*", "need to know"]],
     "not": ["movie", "film", "song", "band", "hockey", "colorado avalanche", "avalanche of"],
     "answers": ["Check the avalanche forecast for the area before you go, from the local avalanche center, and stay "
                 "on open, patrolled runs inside the resort boundary, where ski patrol controls the slopes. Most "
                 "avalanche deaths happen in the backcountry, so if you head out of bounds, go with a partner, carry "
                 "a beacon, probe and shovel, and take an avalanche safety course first."],
     "weight": 0.05,
     "ask": ""},
]
