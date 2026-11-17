"""Everyday weather whys and what-ifs: why nights are colder, why afternoons are windier, why rain
clouds look gray, why rainy days make people sleepy, why cold wind hurts the ears, how cold it has to
be to snow, flying in a thunderstorm, getting caught in hail, the signs that a storm is coming, sea
breezes and rain shadows.
How clouds, rain, snow and wind form are school.weather.* entries. Task #198."""

ENTRIES = [
    {"id": "weather.why.colder_at_night",
     "any": ["colder at night", "cold at night", "cooler at night", "cools down at night", "cool down at night",
             "colder after dark", "colder when the sun goes down", "nights colder", "nights so cold", "night colder",
             "cold nights", "cooler nights", "temperature drop at night", "temperature drops at night",
             "drops at night", "colder in the desert at night", "desert cold at night", "deserts cold at night"],
     "also": [["why", "how come", "what makes", "reason", "cause*", "explain"]],
     "not": ["baby", "toddler", "dog", "dogs", "cat", "cats", "house", "home", "room", "bedroom", "car", "feet",
             "hands", "sleep*", "blanket*", "fever", "chills", "tent", "camping"],
     "answers": ["Because the sun stops heating the ground, and the ground keeps giving off its heat into the sky "
                 "all night, so the air near it cools until sunrise, which is usually the coldest time. Clear, dry, "
                 "calm nights cool the most, which is why deserts can drop below 10 °C (50 °F) after a 40 °C "
                 "(104 °F) day, while clouds act like a blanket and keep cloudy nights milder."],
     "ask": ""},

    {"id": "weather.why.windier_afternoon",
     "any": ["afternoon", "afternoons", "during the day", "daytime", "midday", "by noon", "in the day", "picks up",
             "pick up", "dies down", "die down", "calm in the morning", "calmer in the morning", "calmer at night",
             "calm at night", "calms down at night"],
     "also": [["wind", "winds", "windy", "windier", "breezy", "breezier", "gusty", "gusts", "breeze"],
              ["why", "how come", "what makes", "reason", "cause*", "explain", "is it true"]],
     "not": ["sea breeze", "ocean", "beach", "coast", "lake", "kite*", "sail*", "boat*", "turbine*"],
     "answers": ["Because the sun heats the ground through the day, and the warm air rises and mixes with the faster "
                 "winds a few hundred meters up, dragging them down to the surface, so gusts peak in the afternoon. "
                 "After sunset the ground cools, the air near it settles into a calm layer, and the wind usually "
                 "dies down by evening. Near the coast, the sea breeze also builds through the afternoon."],
     "ask": ""},

    {"id": "weather.why.gray_rain_clouds",
     "any": ["sky gray", "sky grey", "gray sky", "grey sky", "gray skies", "grey skies", "clouds gray", "clouds grey",
             "gray clouds", "grey clouds", "dark clouds", "clouds dark", "rain clouds", "storm clouds", "clouds black",
             "black clouds", "clouds turn gray", "clouds turn grey", "clouds turn dark", "sky so dark"],
     "also": [["why", "how come", "what makes", "reason", "cause*", "explain"]],
     "not": ["painting", "paint", "draw*", "photo*", "camera", "mood", "depress*", "sad"],
     "answers": ["Rain clouds are so thick and packed with water droplets that sunlight can't get through: the top of "
                 "the cloud reflects and scatters most of it back to space, so the base you see from below is in "
                 "shadow and looks gray or nearly black. Thin, fluffy clouds look white because light passes through "
                 "and scatters all colors evenly, and the darker a cloud's base, the deeper it is and the more rain "
                 "it usually holds."],
     "ask": ""},

    {"id": "weather.why.tired_when_raining",
     "any": ["tired", "sleepy", "drowsy", "lazy", "sluggish", "low energy", "no energy", "fatigue*", "exhausted",
             "lethargic", "want to nap", "want to sleep"],
     "also": [["rain", "rainy", "raining", "rains", "cloudy", "gloomy", "overcast", "gray days", "grey days",
               "dark days", "bad weather", "rainy weather", "storm", "stormy"],
              ["why", "how come", "what makes", "reason", "is it normal", "normal", "is that a thing", "is it just me",
               "explain", "make me", "makes me"]],
     "not": ["baby", "toddler", "dog", "dogs", "cat", "cats", "puppy", "kitten", "winter", "dark early"],
     "answers": ["Mostly it's the light: dark, cloudy days mean less daylight hitting your eyes, so your body makes "
                 "more melatonin, the sleep hormone, and less of the alerting serotonin. The steady sound of rain is "
                 "soothing, and you probably move around less indoors too. A bright lamp near you in the morning, a "
                 "short walk outside and a glass of water usually perk you up."],
     "ask": ""},

    {"id": "weather.why.ears_hurt_cold",
     "any": ["ears", "ear", "earache", "earaches"],
     "also": [["hurt", "hurts", "hurting", "ache", "aches", "aching", "sting", "stings", "stinging", "burn", "burns",
               "burning", "pain", "painful", "sore", "throb*"],
              ["cold", "wind", "windy", "winter", "freezing", "chilly", "cold air", "cold weather", "frosty"]],
     "weight": 0.1,
     "not": ["plane", "flying", "flight", "swim*", "water", "infection", "baby", "toddler", "child", "son",
             "daughter", "dog", "cat", "headphones", "earbuds", "loud", "music", "concert"],
     "answers": ["Your ears stick out and have almost no fat and little blood flow to warm them, so cold wind chills "
                 "them fast. The blood vessels clamp down to save heat and the nerves fire, which aches, and cold "
                 "air can also irritate the ear canal. A hat, earmuffs or a headband that covers your ears fixes it, "
                 "and warming up slowly afterward stops the sting."],
     "ask": ""},

    {"id": "weather.snow.how_cold",
     "any": ["how cold does it have to be", "how cold does it need to be", "how cold for snow", "cold enough to snow",
             "cold enough for snow", "temperature does it snow", "temperature for snow", "temperature does snow",
             "temperature to snow", "too cold to snow", "too warm to snow", "snow above freezing",
             "snow when it is above freezing", "snow above 0", "snow above 32", "what temperature does it snow",
             "temperature does it need to be to snow", "warm to snow", "too cold for snow"],
     "not": ["make snow", "snow machine*", "ski resort*", "snowman", "snowmen", "snowball*"],
     "answers": ["The cloud has to be below freezing, but at the ground it can snow up to about 2 to 4 °C (35 to 39 °F) "
                 "if the air is dry, because melting flakes cool the air they fall through. Most heavy snow falls "
                 "between about -10 and 0 °C (14 to 32 °F). It's never truly too cold to snow, but very cold air "
                 "holds little moisture, so the snow then is usually light and powdery."],
     "ask": ""},

    {"id": "weather.storms.flying",
     "any": ["fly", "flying", "flight", "flights", "plane", "planes", "airplane", "airplanes", "aircraft", "airliner*",
             "take off", "takeoff"],
     "also": [["thunderstorm*", "storm", "storms", "stormy", "lightning", "thunder"],
              ["safe", "safety", "dangerous", "danger", "scared", "afraid", "nervous", "worried", "hit", "hits",
               "struck", "strike", "strikes", "can a plane", "can planes", "what happens", "fly through",
               "fly in", "go through"]],
     "not": ["kite", "kites", "drone*", "bird*", "bug*", "insect*", "bee*", "flying ant*", "flies"],
     "answers": ["Yes, it's very safe: airliners are built to take lightning, and each one is struck about once a year "
                 "with the current running through the metal skin and out again without harming anyone inside. "
                 "Pilots and air traffic control route flights around thunderstorms rather than through them, so "
                 "the real effects are bumps and delays; keep your seatbelt fastened and expect a wait if storms "
                 "sit over the airport."],
     "ask": ""},

    {"id": "weather.storms.caught_in_hail",
     "any": ["hailstorm*", "hail storm*", "hail", "hailing", "hailstones"],
     "also": [["caught in", "caught out", "get caught", "what should i do", "what do i do", "what to do",
               "stay safe", "safe", "protect myself", "protect yourself", "if it starts", "while driving",
               "when driving", "while walking", "outside", "outdoors", "hiking", "on a hike", "on a walk"]],
     "not": ["dent*", "windshield", "protect my car", "cover my car", "garage", "roof", "garden", "plants",
             "crops", "insurance", "size",
             "how big", "form", "forms", "made", "why does"],
     "answers": ["Get indoors as fast as you can, and if there's no building nearby, a car is the next best shelter: "
                 "pull over somewhere safe, keep away from the windows and cover your head with a jacket or "
                 "blanket. Caught out in the open, crouch down, shield your head and neck with your arms or a bag, "
                 "and move away from trees once lightning is around. Most hailstorms pass within 10 to 15 minutes."],
     "ask": ""},

    {"id": "weather.storms.signs_coming",
     "any": ["storm coming", "storm is coming", "storm approaching", "storm is approaching", "storm on the way",
             "tornado coming", "thunderstorm coming", "rain coming", "rain is coming", "signs of a storm",
             "signs of rain", "signs of a tornado", "signs of an approaching storm", "sign of a storm",
             "a storm is near", "storm is near", "storm nearby"],
     "also": [["how do i know", "how can i tell", "how do you know", "how can you tell", "how do i tell",
               "how to tell", "how to know", "signs", "sign", "without a forecast", "without an app",
               "without checking", "look for", "can you tell", "what are the signs"]],
     "not": ["dog", "dogs", "cat", "cats", "animals", "pets", "joints", "knee*", "headache*", "migraine*"],
     "answers": ["Watch the sky and the wind: tall, dark clouds that billow upward, a sudden cool gust or shift in "
                 "the wind, a quick drop in temperature and the light turning greenish or very dark all mean a storm "
                 "is close. Thunder you can hear means lightning is within about 10 miles (16 km), so head inside, "
                 "and a weather app with alerts turned on will warn you before you can see it."],
     "ask": ""},

    {"id": "weather.why.sea_breeze",
     "any": ["sea breeze*", "ocean breeze*", "lake breeze*", "land breeze*", "onshore breeze*", "breeze off the sea",
             "breeze off the ocean", "breeze from the sea", "breeze from the ocean", "windy at the beach",
             "windier at the beach", "windy on the coast", "windier on the coast", "beach so windy"],
     "also": [["why", "how come", "what makes", "what causes", "cause*", "explain", "how do", "how does", "when",
               "what time", "what is", "work", "happen*"]],
     "not": ["hair", "skin", "sunscreen"],
     "answers": ["On sunny days the land heats up faster than the sea, so warm air over the land rises and cooler, "
                 "heavier air from over the water flows in to replace it. A sea breeze usually starts in the late "
                 "morning, peaks in mid-afternoon at about 15 to 30 km/h (10 to 20 mph) and fades by evening; at "
                 "night it reverses into a gentler land breeze, because the land cools faster than the water."],
     "ask": ""},

    {"id": "weather.why.rain_shadow",
     "any": ["windward", "leeward", "rain shadow*", "one side of the mountain*", "other side of the mountain*",
             "side of the mountain*", "side of the range", "side of the mountains", "east side of the mountain*",
             "west side of the mountain*", "behind the mountains", "mountains block", "mountain*", "mountain range*"],
     "also": [["rain", "rainier", "wetter", "more rain", "drier", "dry", "dryer", "desert", "precipitation",
               "snow", "snowier", "clouds", "cloudy"],
              ["why", "how come", "what makes", "what causes", "cause*", "explain", "reason", "how does", "how do"]],
     "not": ["wear", "pack", "hike", "hiking", "camp*", "trip", "travel*", "drive", "driving", "safe", "bike",
             "biking", "ski*", "climb*", "dog", "dogs"],
     "weight": 0.05,
     "answers": ["Moist air blowing in off the sea hits the mountains and is forced upward; it cools as it rises, so "
                 "its water vapor condenses into clouds that rain and snow on the windward side. By the time the "
                 "air crosses the top it has lost most of its moisture, and it warms as it sinks, so the leeward "
                 "side stays dry: a rain shadow, like the dry land east of the Cascades or the Sierra Nevada."],
     "ask": ""},

    {"id": "weather.storms.thunder_heard_outdoors",
     "any": ["heard thunder", "hear thunder", "hearing thunder", "thunder in the distance", "distant thunder",
             "thunder far away", "thunder far off", "rumble of thunder", "thunder rumbling", "thunder rumble*",
             "thunder starts", "thunder started"],
     "also": [["dangerous", "danger", "safe", "close", "too close", "close enough", "worry", "worried", "should i",
               "what should", "keep going", "turn back", "how far", "far away", "risk", "am i"]],
     "not": ["dog", "dogs", "cat", "cats", "baby", "kid", "kids", "sleep*", "scared of thunder", "afraid of thunder"],
     "answers": ["If you can hear thunder at all, you're close enough to be struck: lightning can reach about 10 miles "
                 "(16 km) from a storm. Don't wait for it to get closer; on a hike, get off peaks, ridges and open "
                 "ground, away from tall lone trees and water, and head for a building, a car or lower, denser "
                 "forest. Wait 30 minutes after the last thunder before heading back out."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.seasons.dark_days_mood",
     "any": ["dark early", "gets dark early", "getting dark early", "dark so early", "short days", "shorter days",
             "short dark days", "dark days", "dark winter*", "lack of sunlight", "less sunlight", "less daylight",
             "not enough sunlight", "not enough daylight", "lack of daylight", "lack of sun", "no sunlight",
             "winter darkness", "long nights", "longer nights", "gray winter*", "grey winter*"],
     "also": [["mood", "moods", "sad", "sadness", "down", "depress*", "gloomy", "blue", "low", "unhappy", "affect*",
               "feel", "feeling", "energy", "motivation", "mental health"]],
     "not": ["dog", "dogs", "cat", "cats", "plant*", "chicken*", "hens", "eggs", "garden*", "photo*"],
     "answers": ["Yes, it really can: less daylight shifts your body clock and lowers serotonin, and for some people "
                 "that adds up to seasonal affective disorder, while many more just feel the milder winter blues. "
                 "Get outside in the morning light, try a 10,000-lux light box for 20 to 30 minutes after you wake "
                 "up, keep exercising and seeing friends, and see a doctor if it drags on for weeks."],
     "weight": 0.05,
     "ask": ""},

    {"id": "weather.storms.names_retired",
     "any": ["retire", "retired", "retires", "retiring", "never use", "never be used", "never name", "never named",
             "reuse", "reused", "reuses", "used again", "use again", "name again", "named again", "taken off the list",
             "removed from the list"],
     "also": [["hurricane*", "storm*", "typhoon*", "cyclone*", "katrina", "sandy", "harvey", "maria", "ian"],
              ["name", "names", "named", "naming"]],
     "answers": ["Yes: when a storm is so deadly or costly that using its name again would be hurtful or confusing, "
                 "the World Meteorological Organization retires it and picks a replacement for that list, as it did "
                 "with Katrina, Sandy, Harvey, Maria and Ian. Close to 100 Atlantic names have been retired since "
                 "the 1950s; the rest of each list comes around again every six years."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.why.indoor_skydiving",
     "any": ["indoor skydiving", "indoor sky diving", "vertical wind tunnel*", "skydiving wind tunnel*",
             "skydiving simulator*", "ifly", "bodyflight", "body flight"],
     "also": [["how", "work", "works", "float", "floating", "keep", "fast", "speed", "safe", "what is"]],
     "answers": ["Huge fans push air straight up a tall tube at about 190 to 260 km/h (120 to 160 mph), the speed a "
                 "skydiver falls at, so when the air pushing up on your body matches your weight, you float. Spread "
                 "out flat you catch more air and rise, tuck in and you sink, and an instructor beside you and a "
                 "padded net below keep it safe even for young kids."],
     "ask": ""},

    {"id": "weather.why.cloudy_photosynthesis",
     "any": ["photosynthesi*", "plants grow", "plants still grow", "plant grow", "plants get enough light",
             "plants need sun", "plants need sunlight", "get enough sun"],
     "also": [["cloudy", "clouds", "overcast", "no sun", "no direct sun", "without sun", "without direct sun",
               "without sunlight", "gray days", "grey days", "gray skies", "grey skies", "rainy days", "cloudy days",
               "cloudy weather"]],
     "not": ["indoor plant*", "houseplant*", "grow light*", "aquarium", "fish tank", "shade", "shady", "in shade",
             "which plants", "what plants", "best plants"],
     "answers": ["Yes, just more slowly: clouds scatter sunlight rather than stopping it, so plants still get plenty of "
                 "diffuse light to photosynthesize, often 20 to 50% of a sunny day's. A gray week alone rarely makes "
                 "plants droop; soggy soil from rain or overwatering, or a cold snap, is the likelier cause, so let "
                 "the top few centimeters of soil dry before you water again."],
     "ask": ""},
]
