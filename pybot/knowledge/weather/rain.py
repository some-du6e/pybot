"""Rain: driving in it, the smell of rain, what a chance of rain means, aching joints before
rain, rain and farming, and the rainiest places. How rain forms is school.weather.rain."""

_RAIN = ["rain", "rains", "raining", "rained", "rainy", "rainfall", "downpour*", "heavy rain*", "wet weather",
         "wet roads", "wet road", "thunderstorm*", "monsoon*"]

ENTRIES = [
    {"id": "weather.rain.driving",
     "any": ["drive", "drives", "driving", "driver", "drivers", "commute", "road trip"],
     "also": [_RAIN,
              ["safe", "safely", "safety", "dangerous", "careful", "tips", "advice", "how do i", "how should i",
               "how to", "what should i", "should i", "okay", "ok", "hydroplan*", "aquaplan*", "skid*",
               "visibility"]],
     "not": ["snow*", "icy", "ice", "fog", "foggy", "driveway*", "flood*", "wipers", "wiper blade*", "rust*",
             "wash my car", "car wash*", "dog", "dogs", "kid", "kids", "activities", "things to do"],
     "answers": ["It's fine if you slow down and give yourself room: turn on your headlights, leave at least twice "
                 "your usual gap and avoid sudden braking or sharp turns. If the car starts to hydroplane, ease off "
                 "the gas and steer straight without slamming on the brakes. When you can't see the road or the car "
                 "ahead, pull over somewhere safe, and never drive into a flooded road."],
     "ask": "Are you driving far, or just around town?"},

    {"id": "weather.rain.smell",
     "any": ["smell", "smells", "smelling", "scent", "aroma", "petrichor", "smell after it rains", "smell after rain",
             "smell of rain", "rain smell", "smells like rain", "smell before it rains", "smell when it rains"],
     "also": [_RAIN + ["after it rains", "before it rains", "storm", "storms"]],
     "not": ["dog", "dogs", "cat", "cats", "laundry", "clothes", "jacket", "boots", "shoes", "car", "basement",
             "house", "musty", "mold", "mould", "mildew"],
     "answers": ["That earthy smell has a name, petrichor. Most of it is geosmin, a compound made by bacteria in the "
                 "soil, mixed with oils that plants give off in dry spells; raindrops hitting dry ground flick tiny "
                 "bits of both into the air. Our noses can pick up geosmin at a few parts per trillion, and before a "
                 "storm you may also catch the sharp, clean smell of ozone."],
     "ask": ""},

    {"id": "weather.rain.chance_meaning",
     "any": ["chance of rain", "chance of showers", "chance of precipitation", "chance of snow", "rain chance",
             "probability of rain", "probability of precipitation", "percent chance", "percentage chance"],
     "also": [["mean", "means", "meaning", "percent", "percentage", "calculate*", "work out", "figure out",
               "how do they", "how does", "actually"]],
     "answers": ["It's the chance that any one spot in the forecast area gets at least a little measurable rain "
                 "during that time. So a 40% chance means 4 in 10 odds of rain where you are, not rain for 40% of "
                 "the day or over 40% of the area. Around 40% or more, take an umbrella; under about 20%, you can "
                 "usually leave it at home."],
     "ask": ""},

    {"id": "weather.rain.aching_joints",
     "any": ["knee", "knees", "joint", "joints", "arthritis", "bones", "old injury", "back pain", "hip", "hips",
             "achy", "aches", "ache", "aching"],
     "also": [_RAIN + ["weather", "cold weather", "damp", "humid*", "air pressure", "barometric", "storm", "storms"],
              ["hurt*", "ache*", "aching", "achy", "pain*", "sore", "stiff*", "worse", "predict*", "feel it",
               "can feel", "sense", "tell when"]],
     "not": ["run", "running", "jog*", "hike", "hiking", "exercise*", "workout*", "gym", "dog", "dogs"],
     "answers": ["Lots of people feel it, and there's a likely reason: air pressure often drops before rain, which "
                 "may let the tissues around a joint swell a little and press on nerves, while cold, damp air "
                 "stiffens muscles and joints. Studies disagree on how big the effect is. Staying warm, moving "
                 "gently through the day and a warm bath or heating pad usually ease it."],
     "ask": ""},

    {"id": "weather.rain.farming",
     "any": ["agricultur*", "crop", "crops", "farm", "farms", "farming", "farmer", "farmers", "harvest*",
             "farmland", "fields", "food production"],
     "also": [_RAIN + ["drought*", "too much rain", "dry spell*", "wet year", "wet season", "dry season"]],
     "not": ["market", "markets", "festival", "fair", "wedding", "party", "picnic", "visit", "visiting", "tour",
             "game", "match"],
     "answers": ["A lot: rain is the main water source for most of the world's farmland, so a good soaking at the "
                 "right time means healthy crops. Too little brings drought and poor harvests, while too much floods "
                 "fields, washes away topsoil, rots roots and delays planting and harvesting. Timing matters as much "
                 "as the amount, which is why farmers watch forecasts closely and many irrigate."],
     "ask": ""},

    {"id": "weather.rain.rainiest_place",
     "any": ["rainiest place*", "wettest place*", "rainiest spot*", "wettest spot*", "rains the most",
             "rain the most", "most rain", "most rainfall", "rainiest", "wettest"],
     "also": [["world", "earth", "planet", "globe", "on record"]],
     "not": ["month", "months", "season", "city in", "state", "states", "country", "uk", "usa", "america",
             "europe"],
     "answers": ["Mawsynram, a village in the hills of Meghalaya in northeast India, usually tops the list, with "
                 "about 11,800 mm (467 inches) of rain a year, most of it in the summer monsoon. Nearby Cherrapunji "
                 "holds the record for a single year: about 26,470 mm (1,042 inches) fell between August 1860 and "
                 "July 1861."],
     "ask": ""},

    {"id": "weather.rain.measured",
     "any": ["rain gauge*", "measure rain*", "measure the rain", "measure how much rain", "rainfall measured",
             "rain measured", "rain is measured", "rainfall is measured", "measuring rain*", "measure precipitation",
             "precipitation measured", "inches of rain", "inch of rain", "millimeters of rain", "millimeter of rain",
             "mm of rain", "centimeters of rain"],
     "also": [["how", "what", "why", "mean", "means", "measure*", "gauge*"]],
     "answers": ["With a rain gauge: an open container marked in millimeters or inches that collects what falls, so "
                 "10 mm of rain means enough fell to cover flat ground 10 mm deep. Weather stations use automatic "
                 "tipping-bucket gauges that count every small spill, and radar estimates rainfall over wide areas "
                 "between the gauges."],
     "ask": ""},

    {"id": "weather.rain.outdoor_plans",
     "any": ["picnic*", "barbecue*", "bbq*", "cookout*", "outdoor party", "garden party", "backyard party",
             "outdoor wedding", "outdoor event*", "outdoor birthday", "birthday party", "pool party", "outdoor plans",
             "plans outside", "outdoor gathering", "block party", "yard sale", "garage sale"],
     "also": [["rain", "raining", "rainy", "might rain", "chance of rain", "showers", "storm", "storms",
               "bad weather", "wet weather", "thunderstorm*"]],
     "not": ["dog", "dogs", "recipe*", "food ideas", "what to cook", "what should i cook", "menu"],
     "answers": ["Have a plan B ready: pick a spot with a covered shelter or pavilion, or put up a pop-up canopy, "
                 "and pack a tarp, towels and a few umbrellas. Check the hourly forecast that morning, since showers "
                 "often pass quickly, and agree on a backup such as moving indoors or onto a covered porch. Keep "
                 "food in sealed containers so nothing gets soggy."],
     "ask": "How many people are you expecting?"},

    {"id": "weather.rain.event_gear",
     "any": ["festival*", "concert*", "fair", "parade", "theme park", "amusement park", "zoo", "outdoor market",
             "farmers market", "football game", "baseball game", "soccer game", "game", "match", "sightseeing",
             "walking tour", "city tour"],
     "also": [["rain", "raining", "rainy", "might rain", "chance of rain", "showers", "wet weather", "muddy", "mud"],
              ["bring", "pack", "wear", "take", "what should i", "what do i need", "need", "prepare"]],
     "answers": ["Bring a light poncho or a packable rain jacket, since many venues don't allow big umbrellas, plus "
                 "waterproof shoes or boots you don't mind getting muddy and a spare pair of socks. A zip-top bag "
                 "keeps your phone and tickets dry, and a plastic bag or small towel gives you something dry to sit "
                 "on."],
     "ask": ""},
]
