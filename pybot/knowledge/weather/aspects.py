"""Second aspects of the everyday weather topics (task #700): drizzle versus rain, afternoon summer
storms, sunniest places by region and sunshine records, why the sun burns faster at the beach, what
wind tunnels are used for, which cities rising seas threaten, how windy is too windy for a bike or a
flight, autumn outings, watering a lawn around rain, pollen and the weather, warm feet in winter, the
1.5 degree goal, when ski snow is best, sun-scorched plants, umbrellas in wind, rip currents,
measuring snowfall, knots, ice dams, swimming in a thunderstorm, readying a car for snow and
clearing heavy snow off a roof or carport.

Most entries pair a topic word with an ask group so they stay off near misses (a drizzle of
honey, a knot in a rope, a lawn-care primer); see docs/weather.md."""

import re


def _has(turn, words):
    text = " %s " % turn.text
    return any((" %s " % w) in text for w in words)


_SUN_RECORD = ["record", "records", "streak", "in a row", "consecutive", "straight", "st petersburg",
               "saint petersburg", "sunshine city", "guinness"]
_SUN_EUROPE = ["europe", "european", "spain", "portugal", "italy", "greece", "mediterranean", "canaries",
               "canary islands"]
_SUN_UK = ["uk", "britain", "british", "england", "english", "scotland", "wales", "ireland"]
_SUN_US = ["usa", "u s", "united states", "america", "american", "arizona", "us city", "us cities",
           "in the us", "us state", "us states", "state", "states"]
_SUN_AU = ["australia", "australian"]
_WINTER = ["winter", "december", "january", "february", "christmas", "cold months"]


def _knots(turn, ctx):
    m = re.search(r"\b(\d+(?:\.\d+)?) knots?\b", turn.text)
    if m:
        n = float(m.group(1))
        mph, kmh = n * 1.15078, n * 1.852
        return ("%s knots is about %.0f mph or %.0f km/h, since a knot is one nautical mile per hour (1.15 mph, "
                "1.85 km/h). Sailors and pilots use knots because a nautical mile matches one minute of latitude "
                "on a chart; for a quick estimate, add about 15%% for mph or nearly double it for km/h."
                % (m.group(1), mph, kmh))
    return ("A knot is one nautical mile per hour, about 1.15 mph or 1.85 km/h, so 10 knots is roughly 11.5 "
            "mph or 18.5 km/h. Sailors and pilots use it because a nautical mile matches one minute of latitude "
            "on a chart, which keeps navigation math simple. For a quick conversion, add about 15% to get mph, "
            "or nearly double it for km/h.")


def _sunniest(turn, ctx):
    if _has(turn, _SUN_RECORD):
        return ("St. Petersburg, Florida holds the record for the longest sunny streak: 768 days in a row "
                "with measurable sunshine, from February 1967 to March 1969, so its Sunshine City nickname "
                "is earned. For total sun over a year, Yuma, Arizona leads, with sunshine in about 90% of "
                "its daylight hours.")
    if _has(turn, _SUN_EUROPE) and _has(turn, _WINTER):
        return ("For winter sun in Europe the Canary Islands are the safest bet: Tenerife, Gran Canaria and "
                "Lanzarote stay around 20 to 24 C (68 to 75 F) with six or more hours of sun a day even in "
                "January. Cyprus, Malta, Madeira, the Algarve and Spain's Costa del Sol are sunny too, but "
                "cooler, around 16 to 18 C, with the odd rainy day.")
    if _has(turn, _SUN_EUROPE):
        return ("Cyprus and Malta are the sunniest parts of Europe, with about 3,000 to 3,400 hours of sun a "
                "year, followed by southern Spain (Seville, Malaga), Portugal's Algarve, southern Greece and "
                "Sicily. In winter the Canary Islands are the best bet for warm sunshine, at around 21 C "
                "(70 F) in January.")
    if _has(turn, _SUN_UK):
        return ("The south coast of England gets the most sun in the UK: the Isle of Wight (Shanklin and "
                "Ventnor), Eastbourne, Bognor Regis and Bournemouth often top the tables with around 1,900 "
                "hours a year, while the far north of Scotland gets the least.")
    if _has(turn, _SUN_AU):
        return ("Perth is Australia's sunniest capital, averaging about 8.8 hours of sun a day, around 3,200 "
                "hours a year, and inland towns like Alice Springs get even more. Darwin is sunniest in its "
                "dry season, from May to September.")
    if _has(turn, _WINTER):
        return ("For reliable winter sun, head toward the subtropics: the Canary Islands, Egypt's Red Sea "
                "coast, Dubai, Thailand, Mexico's Caribbean coast, the Caribbean islands and southern Florida "
                "all have dry, sunny weather from December to March, at around 24 to 30 C (75 to 86 F).")
    return ("Yuma, Arizona is the sunniest city in the US and in the world, with sun in about 90% of its "
            "daylight hours, around 4,000 hours a year. Phoenix, Tucson, Las Vegas and El Paso follow, all "
            "in the dry desert Southwest, where clear skies are the norm most of the year.")


_SKI_ALPS = ["alps", "alpine", "europe", "european", "france", "french", "switzerland", "swiss", "austria",
             "austrian", "italy", "italian", "chamonix", "zermatt", "val thorens", "st anton", "verbier"]
_SKI_US = ["colorado", "utah", "rockies", "rocky mountains", "vail", "aspen", "breckenridge", "park city",
           "tahoe", "whistler", "canada", "us", "usa", "america", "american", "montana", "wyoming", "jackson hole"]
_SKI_JAPAN = ["japan", "japanese", "hokkaido", "niseko", "hakuba"]


def _ski_snow(turn, ctx):
    if _has(turn, _SKI_JAPAN):
        return ("January and February are the best months in Japan: Hokkaido's Niseko and Furano get light, "
                "dry powder almost every day then, and Hakuba on Honshu is at its best from mid January to "
                "late February. By March the snow turns heavier and wetter.")
    if _has(turn, _SKI_US):
        return ("In the Rockies the snow is most reliable from late January through March: Utah's powder "
                "peaks in January and February, and March is often Colorado's snowiest month, with longer, "
                "sunnier days. Early December can be thin, and the holiday weeks are the busiest and dearest.")
    if _has(turn, _SKI_ALPS):
        return ("The snow in the Alps is most reliable from late January to mid March. February has the best "
                "base but is busy with school holidays, so early March is a sweet spot, with deep snow, more "
                "sun and lower prices. For early or late season, pick a high resort like Val Thorens, Tignes, "
                "Obergurgl, Zermatt or Cervinia, whose slopes sit above 2,000 m.")
    return ("In the Northern Hemisphere the snow is most reliable from late January to early March, once the "
            "base has built up and before spring sun softens it. February is the surest month but the busiest; "
            "early March often gives deep snow, more sun and lower prices. Early in the season, pick a high "
            "resort, since lower slopes can still be thin in December.")


_POLLEN_RAIN = ["rain", "rains", "raining", "rained", "rainy", "drizzle", "shower", "showers", "wet weather",
                "after rain", "wash", "washes", "washed"]
_POLLEN_STORM = ["thunderstorm", "thunderstorms", "storm", "storms", "thunder"]
_POLLEN_WIND = ["wind", "windy", "breezy", "dry", "hot", "warm", "sunny", "heat"]
_POLLEN_HUMID = ["humid", "humidity", "damp", "muggy", "mold", "mould"]


def _pollen_weather(turn, ctx):
    if _has(turn, _POLLEN_STORM):
        return ("Thunderstorms can make it worse for a while: their gusts sweep up pollen, and the moisture "
                "bursts the grains into tiny bits that reach deeper into the lungs, which is what triggers "
                "thunderstorm asthma. Stay indoors with the windows shut while a storm rolls through, and keep "
                "your inhaler handy if you have asthma.")
    if _has(turn, _POLLEN_RAIN):
        return ("Steady rain usually helps: it washes pollen out of the air, so counts drop during a shower "
                "and for a while after. The relief can be short, though, since a warm, humid spell after rain "
                "makes grass grow and mold spores rise, and thunderstorms can break pollen into finer bits "
                "that make symptoms worse.")
    if _has(turn, _POLLEN_HUMID):
        return ("Humid, damp weather keeps pollen heavier and lower, so counts often fall, but it lets mold "
                "spores and dust mites thrive, so people allergic to those feel worse. A dehumidifier at home, "
                "set to about 40 to 50%, helps with both.")
    if _has(turn, ["morning", "mornings", "dawn", "time of day", "evening", "evenings", "night", "afternoon"]):
        return ("Pollen counts usually peak from early morning to around midday: many plants release pollen "
                "at dawn, and it climbs as the air warms and dries, then settles again in the evening. Keep "
                "windows shut overnight and in the morning, save outdoor exercise for late afternoon or right "
                "after rain, and shower and change when you come in.")
    return ("Warm, dry, windy days are the worst, because wind carries pollen for miles and keeps it in the "
            "air, while calm, cool or rainy days keep counts low. Check the pollen forecast, keep windows shut "
            "on breezy days, wear sunglasses outside, and shower and change clothes when you come in.")


_SNOW = ["snow", "snowfall", "snowing", "snowed", "snowstorm", "snowstorms", "blizzard", "blizzards"]
_FLY_NOT = ["kite", "kites", "drone", "drones", "paraglid*", "hang glid*", "balloon*", "bird", "birds", "bee",
            "bees", "flies", "insect*"]

ENTRIES = [
    {"id": "weather.rain.drizzle_vs_rain",
     "any": ["drizzle", "drizzles", "drizzling", "drizzly", "mizzle", "spitting"],
     "also": [["rain", "raining", "rains", "rainfall", "showers", "shower", "difference", "different", "differ*",
               "versus", "vs", "same", "what is", "what counts", "mean", "means", "count as", "why", "light rain"]],
     "not": ["sauce", "icing", "glaze", "honey", "oil", "olive", "chocolate", "caramel", "dressing", "cake",
             "syrup", "butter", "lemon", "recipe*", "bake*", "baking", "cook*", "salad", "drizzle of"],
     "answers": ["Drizzle is rain with very small drops, under about half a millimeter across, falling slowly "
                 "and close together from low, flat stratus clouds, so it feels like a fine mist that soaks "
                 "you over time. Ordinary rain has bigger drops, from about 0.5 to 5 mm, from thicker clouds, "
                 "and showers are short, heavier bursts that start and stop suddenly."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.rain.afternoon_storms",
     "any": ["afternoon", "afternoons", "same time every day", "same time each day", "late in the day",
             "every evening", "around 3", "around 4", "2pm", "3pm", "4pm", "5pm", "2 p m", "3 p m", "4 p m",
             "5 p m"],
     "also": [["rain", "rains", "raining", "storm", "storms", "thunderstorm*", "showers", "shower", "downpour*",
               "thunder", "pour", "pours"],
              ["summer", "every day", "each day", "daily", "always", "why", "every afternoon", "tropics",
               "tropical", "florida", "hot days"]],
     "not": ["tea", "nap", "napping", "tired", "sleepy", "wedding", "picnic", "plans", "event", "party"],
     "answers": ["That's convection. Through the day the sun heats the ground, which warms the moist air "
                 "above it until it rises; as it climbs it cools and its water vapor condenses into towering "
                 "cumulus clouds. By mid to late afternoon, when the ground is hottest, those clouds grow tall "
                 "enough for short, heavy showers or thunderstorms, which fade after sunset when the heating "
                 "stops. Florida and the tropics get it almost daily in summer."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.sun.sunniest_by_region",
     "any": ["sunniest", "most sunshine", "most sun", "most sunny", "sunshine record*", "sunny days in a row",
             "days of sun in a row", "sunshine city", "winter sun", "guaranteed sun", "sun all year",
             "sunny all year", "year round sun", "sunny places", "sunny place", "sunny country", "sunny city",
             "sunny destination*", "most sunny days", "most hours of sun", "guaranteed sunshine",
             "winter sunshine", "sunshine in winter", "sun in winter", "sunny in winter", "sunniest in winter",
             "sunny in january", "sunny in february", "sunny in december", "sunshine in january",
             "sunshine in february", "sunshine in december", "st petersburg", "saint petersburg"],
     "also": [_SUN_RECORD + _SUN_EUROPE + _SUN_UK + _SUN_AU + _WINTER +
              ["usa", "u s", "united states", "america", "american", "arizona", "us city", "us cities",
               "in the us", "us state", "us states", "city", "cities", "state", "country", "countries"],
              ["sun", "sunny", "sunniest", "sunshine", "sunlight", "sunshiny", "clear skies"]],
     "not": ["room", "garden", "plant*", "window*", "balcony", "yard", "spot in my", "side of the house"],
     "answers": [_sunniest],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.sun.beach_burns_faster",
     "any": ["stronger", "more intense", "burn faster", "burn more", "burn quicker", "burn easier",
             "burn so fast", "burn so quickly", "get burned", "get burnt", "get sunburned", "get sunburnt",
             "sunburn*", "burn", "burned", "burnt", "harsher", "more uv"],
     "also": [["beach", "sand", "lake", "pool", "snow", "skiing", "ski", "mountain", "mountains", "altitude",
               "boat", "boating", "ocean", "sea", "water", "seaside"],
              ["sun", "sunlight", "uv", "rays", "sunshine", "sunburn*"],
              ["why", "how come", "faster", "more", "stronger", "quicker", "easier", "so fast", "so quickly"]],
     "not": ["after sunburn", "treat*", "heal*", "soothe", "aloe", "peel*", "blister*", "relief", "remedy",
             "plant*", "lawn", "grass", "leaves"],
     "answers": ["Because you're hit twice: dry sand reflects about 15% of the UV back up at you, sea foam about "
                 "25% and fresh snow up to 80%, often with little shade around. A cool breeze off the water "
                 "also hides the heat, so you don't notice you're burning, and every 1,000 m of altitude adds "
                 "about 10% more UV. Wear SPF 30 or higher and reapply every two hours and after swimming."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.wind.tunnel_uses",
     "any": ["wind tunnel*"],
     "also": [["car", "cars", "car makers", "car companies", "carmaker*", "automaker*", "plane", "planes",
               "airplane*", "aircraft", "jet", "jets", "engineer*", "engineering", "used for", "use", "uses",
               "used", "test", "testing", "tests", "tested", "cyclist*", "bike", "bikes", "f1", "formula 1",
               "race car*", "racing", "building", "buildings", "skyscraper*", "how does", "how do", "work",
               "works", "measure", "rockets", "nasa"]],
     "not": ["skydiv*", "indoor skydiving", "fly in a", "flying in a", "float in", "floating"],
     "answers": ["Engineers put a car, a scale model of a plane or even a cyclist in the test section and blow "
                 "air past it with huge fans, then measure the drag and lift with sensitive scales while smoke "
                 "or strips of yarn show how the air flows. Carmakers use it to cut drag for better fuel economy "
                 "or range and to quiet wind noise; aircraft makers test wings and stability, and architects "
                 "check how tall buildings cope with strong gusts."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.climate.sea_level_cities",
     "any": ["most at risk", "at risk", "underwater", "under water", "sink", "sinking", "flood", "flooded",
             "flooding", "disappear*", "drown*", "threatened", "vulnerable", "most affected", "in danger",
             "wiped out", "submerged", "lost to the sea"],
     "also": [["sea level*", "sea rise", "rising seas", "rising sea", "ocean rise", "ocean levels", "seas rise",
               "rising oceans", "rising ocean", "rising water", "sea levels rise", "sea level rise"],
              ["city", "cities", "places", "countries", "country", "where", "which", "islands", "island",
               "coastal towns", "parts of the world", "regions", "nations"]],
     "answers": ["The low, flat coastal cities with millions of people face the most: Miami, New Orleans and "
                 "New York in the US, Jakarta, Bangkok, Manila, Ho Chi Minh City, Shanghai, Mumbai, Kolkata and "
                 "Dhaka in Asia, Lagos and Alexandria in Africa, and Venice and Rotterdam in Europe. Jakarta and "
                 "New Orleans are also sinking as groundwater is pumped out, and low island nations like the "
                 "Maldives, Tuvalu and Kiribati could lose land altogether."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.wind.cycling_limits",
     "any": ["too windy", "how windy", "windy to", "strong wind*", "high wind*", "gust", "gusts", "gusty",
             "headwind*", "crosswind*", "wind speed*", "in the wind", "windy day*", "windy", "the wind", "mph wind*"],
     "also": [["cycle", "cycling", "bike", "biking", "bikes", "ride my bike", "bicycle*", "e bike*", "ebike*",
               "cyclist*", "road bike*", "commute by bike", "bike commute", "ride to work"],
              ["too", "safe", "safely", "how much", "limit", "when", "what speed", "mph", "km h", "dangerous",
               "ok", "okay", "tips", "how", "should", "can", "worth", "risky"]],
     "not": ["rain", "raining", "rainy", "wet", "snow", "ice", "icy", "motorbike*", "motorcycle*", "wind chill",
             "windbreaker*", "jacket*", "clothes", "wear", "turbine*", "stationary", "exercise bike*", "spin"],
     "answers": ["Steady winds up to about 15 mph (25 km/h) are just hard work. At 20 to 25 mph (30 to 40 km/h), "
                 "gusts start shoving you sideways, especially on a light bike or with bags, and once gusts "
                 "pass about 30 mph (50 km/h) it's worth skipping the ride or taking a sheltered route. Keep a "
                 "relaxed grip, leave extra room from traffic for sudden gusts, and head out into the headwind "
                 "so it pushes you home."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.wind.flight_limits",
     "any": ["wind", "winds", "windy", "gust", "gusts", "gusty", "crosswind*", "wind speed*", "strong wind*",
             "high wind*"],
     "also": [["flight", "flights", "plane", "planes", "airplane*", "aircraft", "airliner*", "take off",
               "takeoff", "landing", "airport*", "pilot*", "jet", "jets", "fly", "flying"],
              ["cancel*", "delay*", "grounded", "too windy", "how windy", "safe", "safely", "what speed",
               "how strong", "limit*", "dangerous", "can", "will", "affect*", "still"]],
     "not": _FLY_NOT + ["turbulence", "storm", "storms", "thunderstorm*", "lightning", "hurricane*", "typhoon*",
                        "wind tunnel*", "jet lag", "jet stream", "tailwind*", "faster", "shorter", "wind chime*",
                        "wind instrument*", "instrument*", "wind down", "unwind", "wind up", "windbreaker*"],
     "answers": ["Airliners take off and land in strong winds all the time; what limits them is the crosswind "
                 "across the runway. Most can handle about 30 to 40 knots (35 to 45 mph) of crosswind, and "
                 "airports switch to runways facing into the wind, so cancellations usually start only when "
                 "gusts pass about 50 mph (80 km/h) or come with storms. More often wind means delays, a bumpy "
                 "approach or a go-around, so check your airline's app on the day."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.seasons.autumn_outings",
     "any": ["autumn", "fall activit*", "fall things", "in the fall", "this fall", "fall season", "fall weekend*",
             "fall day", "fall days", "fall bucket list", "fall fun", "autumnal"],
     "also": [["things to do", "fun", "activit*", "ideas", "idea", "what to do", "ways to enjoy", "enjoy",
               "make the most", "bucket list", "outing*", "day out", "date idea*", "plans", "weekend"]],
     "not": ["outfit*", "wear", "wardrobe", "clothes", "fashion", "decor*", "decorat*", "wedding*", "recipe*",
             "soup*", "garden*", "plant*", "lawn", "allerg*", "asleep", "sleep*", "semester", "school", "class*",
             "leaves change", "why do leaves", "color change"],
     "answers": ["Go apple picking or to a pumpkin patch, get lost in a corn maze, and hike a trail at peak leaf "
                 "color, usually early to mid October in much of the northern US and Europe. Then bake apple "
                 "crumble or pumpkin bread, have a bonfire with cider and s'mores, carve jack-o'-lanterns, or "
                 "catch a harvest festival or a local football game."],
     "ask": ""},

    {"id": "weather.rain.lawn_watering",
     "any": ["water my lawn", "water the lawn", "water my grass", "water the grass", "watering the lawn",
             "watering my lawn", "watering the grass", "water the yard", "water my yard", "sprinkler*",
             "irrigat*", "water the garden", "water my garden", "watering the garden", "water my plants",
             "water the plants", "watering my plants", "watering plants", "watering the plants"],
     "also": [["rain", "rained", "raining", "rains", "rainfall", "rainy", "storm", "shower", "showers",
               "forecast", "wet weather", "drizzle", "downpour*"]],
     "not": ["rain barrel*", "rainwater", "rain water", "collect*", "harvest*", "houseplant*", "indoor"],
     "weight": 0.1,
     "answers": ["Skip it when rain is on the way: a lawn needs about 2.5 cm (1 inch) of water a week, rain "
                 "included, so let the shower do the work and only top up afterwards if less than about half "
                 "an inch fell. A cheap rain gauge, or an empty tuna can on the grass, tells you how much came "
                 "down. When you do water, soak it deeply once or twice a week in the early morning rather than "
                 "a little every day."],
     "ask": ""},

    {"id": "weather.allergy.pollen_weather",
     "any": ["pollen", "hay fever", "hayfever", "allergies", "allergy", "allergic", "sneezing", "sneezy",
             "seasonal allerg*"],
     "also": [["morning", "mornings", "dawn", "time of day", "rain", "rains", "rainy", "raining", "rained",
               "after rain", "drizzle", "wind", "windy", "breezy", "humid", "humidity", "damp", "muggy",
               "thunderstorm*", "storm", "storms", "thunder", "hot days", "dry days", "dry weather",
               "warm days", "sunny days", "evening", "evenings", "at night", "weather"],
              ["worse", "worst", "better", "help", "helps", "bad", "flare*", "high", "higher", "highest",
               "peak*", "wash*", "why", "does", "do", "affect*", "make", "makes", "trigger*"]],
     "not": ["food", "peanut*", "nut", "nuts", "dog", "dogs", "cat", "cats", "pet", "pets", "medication*",
             "medicine", "pill*", "shot", "shots", "season is", "which season", "what season", "month*",
             "fall allerg*", "autumn"],
     "answers": [_pollen_weather],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.cold.warm_feet",
     "any": ["feet", "foot", "toes", "toe"],
     "also": [["warm", "warmer", "cold", "freezing", "frozen", "chilly", "numb", "frostbite"],
              ["winter", "snow", "cold weather", "outside", "outdoors", "skiing", "hiking", "walk", "walks",
               "walking", "boots", "keep", "stay", "how do i", "how can i", "tips", "ways", "commute",
               "standing", "football game", "game"]],
     "not": ["bed", "sleep", "sleeping", "night", "blanket*", "circulation", "raynaud*", "diabet*", "pregnan*",
             "baby", "babies", "dog's", "dogs'", "puppy's", "cat's", "horse's", "paw", "paws", "massage", "sweaty feet", "smell*",
             "athlete", "doctor", "always cold", "foot of snow", "feet of snow", "inches", "deep", "pain",
             "swollen", "blister*"],
     "weight": 0.1,
     "answers": ["Wear wool or synthetic socks, never cotton, and one good pair rather than two tight ones, "
                 "since squeezed feet lose circulation and chill faster. Pick insulated, waterproof boots with "
                 "room to wiggle your toes, carry a dry pair of socks if your feet sweat, and add toe warmers on "
                 "bitter days. Keep your core and head warm too, because the body cuts blood flow to the feet "
                 "first when it's cold."],
     "ask": ""},

    {"id": "weather.climate.one_point_five",
     "any": ["1 5 degree*", "1 5 c", "1 5 celsius", "1 5 target", "1 5 goal", "1 5 limit", "2 degree target",
             "2 degree goal", "2 degree limit", "two degree*", "paris agreement", "paris accord",
             "paris climate", "1 5 degrees of warming", "1 5 of warming"],
     "also": [["climate", "warming", "target*", "goal*", "limit*", "agreement", "accord", "temperature*",
               "global", "degrees", "degree"],
              ["mean*", "what is", "what does", "why", "matter*", "important", "explain", "reach", "stay",
               "keep", "hit", "pass", "passed", "exceed*", "cross*", "how close", "already", "still",
               "possible", "about", "is it", "are we", "will we"]],
     "not": ["fever", "oven", "fridge", "thermostat", "pool", "baby", "body temperature"],
     "answers": ["It's the Paris Agreement's goal of holding global warming to 1.5 C above the late-1800s "
                 "average, with 2 C as the outer limit. Each extra tenth of a degree brings fiercer heat waves, "
                 "floods and droughts, and at 2 C nearly all coral reefs could be lost, against 70 to 90% at "
                 "1.5 C. We're at about 1.2 to 1.3 C now, so staying under it would mean roughly halving "
                 "emissions by 2030 and reaching net zero around 2050."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.snow.ski_snow_timing",
     "any": ["best month*", "best time", "when is the best", "what month", "which month", "when should",
             "most snow", "best snow", "snow conditions", "good snow", "snow guaranteed", "snow sure",
             "reliable snow", "snowiest", "enough snow", "powder"],
     "also": [["ski", "skiing", "snowboard*", "ski trip*", "ski holiday*", "ski resort*", "slopes", "ski season"]],
     "not": ["learn", "lessons", "beginner", "wear", "pack", "boots", "make their own", "snowmaking",
             "artificial", "fake snow", "man made", "gear", "jacket", "cheap", "budget", "time of day",
             "morning", "afternoon", "buy", "buying"],
     "answers": [_ski_snow],
     "ask": ""},

    {"id": "weather.sun.plant_scorch",
     "any": ["sunburn*", "sun burn*", "sun scorch*", "scorch*", "sunscald", "sun damage*", "burnt leaves",
             "burned leaves", "leaves burn*", "leaves turning white", "bleached", "too much sun", "sun stress*",
             "get burned", "get burnt", "burned", "burnt"],
     "also": [["plant", "plants", "leaves", "leaf", "seedling*", "tomato*", "pepper*", "succulent*", "cactus",
               "cacti", "houseplant*", "tree", "trees", "shrub*", "flowers", "garden", "hostas", "fern*"]],
     "not": ["skin", "face", "baby", "babies", "kid", "kids", "lips", "dog", "dogs", "fertilizer", "salt",
             "frost*", "freez*", "fire", "cook*", "oven"],
     "answers": ["Yes. Leaves that suddenly get more sun or heat than they're used to get sun scorch: pale, "
                 "bleached or white patches that turn brown and crispy, often on the side facing the sun. It "
                 "happens most when seedlings or houseplants move outdoors or in a heat wave, so harden plants "
                 "off over a week or two with a little more sun each day, water deeply in the morning, and use "
                 "shade cloth on the hottest afternoons."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.rain.umbrella_wind",
     "any": ["umbrella", "umbrellas", "brolly"],
     "also": [["wind", "windy", "gust", "gusts", "gusty", "flip", "flips", "flipping", "flipped", "inside out",
               "breaks", "broke", "break", "blow", "blows", "blowing", "blown", "storm", "storms", "windproof"]],
     "not": ["stroller", "pram", "beach umbrella", "patio umbrella", "cocktail", "drink*", "insurance",
             "policy"],
     "answers": ["Hold it low and tilted into the wind, so gusts press the canopy onto the frame instead of "
                 "catching underneath, and close it partway in a strong blast. For a windy place, buy a vented, "
                 "double-canopy umbrella with fiberglass ribs, which lets gusts through and springs back if it "
                 "flips. Once gusts pass about 25 to 30 mph (40 to 50 km/h), a hooded rain jacket beats any "
                 "umbrella."],
     "ask": ""},

    {"id": "weather.wind.rip_currents",
     "any": ["rip current*", "rip tide*", "riptide*", "undertow", "caught in a rip"],
     "also": [["spot", "spotting", "see", "identify", "recogni*", "look like", "looks like", "signs", "sign",
               "caught", "escape", "get out", "survive", "what to do", "what do i do", "dangerous", "safe", "how",
               "why", "what", "tell", "avoid"],
              ["current", "currents", "riptide", "riptides", "tide", "tides", "undertow", "beach", "ocean", "sea",
               "waves", "swim", "swimming", "surf*", "water", "lifeguard*"]],
     "answers": ["Look for a gap in the line of breaking waves: a narrow strip of darker, calmer-looking water, "
                 "often with foam, seaweed or sandy water moving straight out to sea. If one pulls you out, "
                 "don't swim against it; float to save energy, swim parallel to the beach until it lets go, "
                 "then angle back in, and wave and shout for help. Swim near a lifeguard and between the flags "
                 "whenever you can."],
     "weight": 0.2,
     "ask": ""},

    {"id": "weather.snow.measuring",
     "any": ["measure*", "measuring", "measurement*", "how much snow fell", "snow totals", "snowfall total*",
             "inches of snow", "how is snow", "how do they know how much snow", "snow depth"],
     "also": [["snow", "snowfall", "snowfalls", "snowstorm*", "snowpack", "snow depth", "blizzard*"]],
     "not": ["rain", "rainfall", "roof", "load", "weight", "weigh*", "ski", "skiing", "boots", "skis",
             "snowboard*", "shovel*", "car"],
     "answers": ["Observers lay a white snowboard, a flat board on open ground away from trees and buildings, "
                 "and measure the new snow on it with a ruler, usually every six hours, then wipe it clean. "
                 "They average several readings, since wind drifts snow unevenly, and melt a core sample for "
                 "its water: about 10 inches of snow makes 1 inch of water on average, though fluffy powder "
                 "can be 20 to 1. At home, a board and a ruler work the same way."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.wind.knots",
     "any": ["knot", "knots"],
     "also": [["wind", "winds", "mph", "km h", "kilometers", "miles", "speed", "fast", "what is", "what are",
               "mean", "means", "convert*", "how fast", "why do", "why are", "sailors", "sailing", "pilots",
               "boat", "boats", "nautical", "forecast"]],
     "not": ["tie", "tying", "tied", "rope", "ropes", "hair", "shoelace*", "laces", "muscle*", "stomach", "back",
             "neck", "shoulder*", "necklace", "tangle*", "knotted", "yarn", "knit*", "macrame", "bowline",
             "tie the knot", "married", "wedding"],
     "answers": [_knots],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.snow.ice_dams",
     "any": ["ice dam*", "icicles", "icicle"],
     "also": [["roof", "roofs", "gutter*", "eaves", "house", "attic", "dangerous", "prevent", "stop", "remove",
               "get rid", "why", "what", "cause*", "how", "leak*", "ceiling", "shingles", "melt"]],
     "not": ["christmas lights", "decorat*", "lights", "eat", "eating", "lick*", "beaver*", "river"],
     "answers": ["An ice dam is a ridge of ice along the edge of a roof. Heat leaking from the attic melts snow "
                 "on the upper roof, the water runs down and refreezes over the cold eaves, and meltwater backs "
                 "up behind it and seeps under the shingles into ceilings. The lasting fix is attic insulation "
                 "and ventilation so the roof stays cold; for now, pull snow off the lower few feet with a roof "
                 "rake and lay a sock filled with calcium chloride across the dam. Never chip at it with a "
                 "hammer."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.storms.swim_in_thunder",
     "any": ["swim", "swimming", "swimmer*", "pool", "in the water", "in the lake", "in the ocean", "in the sea",
             "surf", "surfing", "hot tub", "jacuzzi"],
     "also": [["thunder", "thunderstorm*", "lightning", "electrical storm*"],
              ["safe", "safely", "ok", "okay", "should", "dangerous", "danger", "can", "get out", "risky",
               "allowed", "why", "out of the water", "wait", "how long"]],
     "not": ["dog", "dogs", "pool cover", "pool party", "after the storm", "storm drain*", "flood*", "hurricane*",
             "brainstorm*", "shower", "bath"],
     "answers": ["No, get out of the water at the first rumble of thunder. Water conducts electricity and a "
                 "swimmer's head is often the highest point around, so a strike nearby can be deadly, and that "
                 "goes for outdoor pools and lakes too. Head indoors or into a hard-topped car, not under a tree "
                 "or a beach shelter, and wait 30 minutes after the last thunder before going back in."],
     "weight": 0.2,
     "ask": ""},

    {"id": "weather.snow.car_prep",
     "any": ["car ready", "get my car ready", "get the car ready", "prepare my car", "prepare the car",
             "prep my car", "prep the car", "winterize my car", "winterize the car", "winterizing",
             "winterise", "winter ready", "ready my car", "car prepared", "car for winter", "car for snow",
             "car for the winter", "car for a snowstorm", "car for the snow"],
     "also": [_SNOW + ["winter", "cold weather", "freezing", "ice", "icy", "storm", "storms", "cold"]],
     "not": ["sell*", "trade in", "road trip", "summer", "heat"],
     "answers": ["Fill the gas tank so the fuel line can't freeze and you can idle for heat, check that the tires "
                 "have good tread and the right pressure, and top up the windshield fluid with a winter mix. Have "
                 "the battery tested, since cold saps it, and keep an ice scraper, a small shovel, a blanket, a "
                 "flashlight, a phone charger, snacks and a bag of sand or cat litter for traction in the trunk. "
                 "Then park off the street if you can, so the plows can get through."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.snow.roof_clearing",
     "any": ["clear", "clearing", "remove", "removing", "get the snow off", "get snow off", "rake", "raking",
             "shovel off", "shovel the", "push off", "knock off", "brush off", "take the snow off",
             "should i clear", "get it off"],
     "also": [["roof", "roofs", "carport*", "deck", "decks", "porch roof", "shed", "garage roof", "pergola",
               "awning*", "gazebo", "greenhouse", "flat roof"],
              _SNOW + ["ice", "heavy snow", "wet snow"]],
     "not": ["driveway", "sidewalk", "path", "car windshield", "windshield", "gutter*", "leaves", "moss",
             "ice dam*"],
     "answers": ["Yes, once heavy, wet snow piles past about a foot or the structure starts to creak or sag. Stay "
                 "on the ground and use a long-handled roof rake, pulling the snow off in thin layers from the "
                 "edge, and never stand under a carport or deck roof while you work, since the load can drop "
                 "all at once. Leave an inch or so on shingles so you don't scrape them, mind any power lines, "
                 "and call a pro for a steep or high roof."],
     "weight": 0.1,
     "ask": ""},
]
