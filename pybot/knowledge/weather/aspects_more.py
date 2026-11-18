"""More second aspects of the everyday weather topics (task #700, after aspects.py): gale speeds and
wind records, why it is so windy, UK storm names, when avalanches release, lake-effect snow, what
counts as a heat wave and why they are getting worse, dressing a baby for the cold, whether a
coastal city will be underwater, when the sun burns most, how cold is too cold to be outside,
powder snow, slope grooming, microbursts, what counts as heavy rain, how long thunderstorms last,
the eye of a hurricane, driving in high winds and the smell before a storm."""


def _has(turn, words):
    text = " %s " % turn.text
    return any((" %s " % w) in text for w in words)


_CITY_ANSWERS = (
    (["miami", "florida", "miami beach", "fort lauderdale", "tampa"],
     "Not by 2050, but it will flood far more often. Seas off South Florida are expected to rise about 25 to "
     "30 cm (10 to 12 inches) by then, enough to make high-tide flooding on sunny days routine in low areas "
     "like Miami Beach, and the porous limestone underneath lets water seep up from below, so sea walls alone "
     "can't stop it. The city is raising roads and adding pumps; a rise of a meter by 2100 would be much "
     "harder to hold back."),
    (["new orleans", "louisiana"],
     "Not by 2050, but about half of New Orleans already sits below sea level and the ground sinks a few "
     "millimeters a year as the delta soil compacts, while the Gulf rises faster than average. Levees, "
     "floodwalls and big pumps keep it dry, and the bigger risk is the vanishing coastal wetlands, which used "
     "to blunt hurricane storm surges."),
    (["venice", "venetian"],
     "Venice sinks about 1 to 2 mm a year while the Adriatic rises, so its high-tide floods, the acqua alta, "
     "have grown more frequent. Since 2020 the MOSE barrier, 78 gates across the lagoon inlets, rises against "
     "tides above about 110 cm, which has kept St. Mark's Square mostly dry, but it may need closing so often "
     "later this century that the lagoon itself suffers."),
    (["jakarta", "indonesia"],
     "Parts of North Jakarta are sinking up to 25 cm (10 inches) a year, mainly because groundwater is pumped "
     "out, which is far faster than the sea is rising, so some neighborhoods could be underwater by 2050. "
     "That's a big reason Indonesia is moving its capital to Nusantara on Borneo while Jakarta builds a giant "
     "sea wall."),
    (["amsterdam", "netherlands", "holland", "dutch", "rotterdam"],
     "Very unlikely: about a quarter of the Netherlands already lies below sea level behind dikes, dunes, "
     "storm surge barriers and pumps, built to stand floods expected once in thousands of years. The Dutch are "
     "raising dikes and giving rivers more room as seas rise, and planners expect to keep up this century, "
     "though a rise of several meters later on would be far harder."),
    (["maldives"],
     "The Maldives is the world's lowest country, with most land under about 1 m (3 feet) above the sea, so a "
     "rise of half a meter to a meter by 2100 could make many islands unlivable, mostly through floods and salt "
     "water spoiling fresh water. It won't vanish by 2050, and it's building raised islands like Hulhumale as "
     "a refuge."),
    (["new york", "nyc", "manhattan", "brooklyn"],
     "No, but seas around New York could rise about 30 to 50 cm (1 to 1.5 feet) by the 2050s, and Hurricane "
     "Sandy in 2012 showed how a storm surge on top of that floods the subway and low parts of Manhattan, "
     "Brooklyn and Queens. The city is building sea walls, raised parks and flood gates to cope."),
)


def _city_underwater(turn, ctx):
    for words, answer in _CITY_ANSWERS:
        if _has(turn, words):
            return answer
    return ("Not in the next few decades: seas are expected to rise about 15 to 30 cm (6 to 12 inches) "
            "worldwide by 2050, enough to make coastal floods much more frequent but not to drown whole cities. "
            "By 2100 a rise of 0.3 to 1 m, more if the ice sheets melt fast, would threaten low-lying places "
            "that don't build defenses.")


ENTRIES = [
    {"id": "weather.wind.gale_speeds",
     "any": ["gale", "gales", "gale force", "galeforce", "hurricane force", "storm force", "force 8", "force 9",
             "force 10"],
     "also": [["what", "how", "mph", "km h", "knots", "speed", "fast", "strong", "count*", "mean", "means",
               "considered", "is a", "classed", "wind", "winds"]],
     "not": ["warning", "warnings", "flight*", "ferry", "ferries", "sail*", "boat*"],
     "answers": ["On the Beaufort scale a gale is force 8: winds of 39 to 46 mph (62 to 74 km/h, 34 to 40 knots), "
                 "strong enough to snap twigs off trees and make walking hard. Force 9, a strong gale, runs 47 to "
                 "54 mph and starts lifting roof tiles, force 10 is a storm at 55 to 63 mph, and hurricane force, "
                 "force 12, starts at about 73 mph (118 km/h)."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.wind.record_speeds",
     "any": ["fastest wind*", "strongest wind*", "highest wind*", "wind record*", "record wind*", "windiest day",
             "fastest gust*", "strongest gust*", "highest gust*", "record gust*", "fastest winds"],
     "also": [["ever", "recorded", "record", "world", "earth", "history", "measured", "planet"],
              ["wind", "winds", "gust", "gusts", "speed", "windiest"]],
     "not": ["today", "tonight", "tomorrow", "this week", "forecast", "jupiter", "neptune", "planet in"],
     "answers": ["The fastest gust ever measured was 408 km/h (253 mph), on Barrow Island off Western Australia "
                 "during Cyclone Olivia in 1996. Before that, Mount Washington in New Hampshire held the record for "
                 "decades with 372 km/h (231 mph) in 1934, and the strongest tornadoes have had radar-measured "
                 "winds around 480 km/h (300 mph)."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.wind.why_so_windy",
     "any": ["so windy", "this windy", "why is it windy", "why so windy", "windy today", "windy lately",
             "windy all day", "windy this week", "so much wind", "wind so strong", "wind is so strong",
             "windy recently", "so gusty", "windy right now"],
     "also": [["why", "how come", "what causes", "what makes", "reason"]],
     "not": ["wear", "clothes", "jacket", "kite", "kites", "fly", "drive", "driving", "bike", "cycling", "run",
             "running", "walk", "hair", "dog", "dogs", "golf", "sail*", "fish*", "beach", "umbrella", "chicago",
             "wellington", "city"],
     "answers": ["Wind blows from high pressure toward low pressure, and it gets strong when the two sit close "
                 "together, usually when a deep low-pressure system or a cold front is passing near you. "
                 "Afternoons are often the gustiest, because the sun-warmed ground stirs the air and mixes faster "
                 "winds from higher up down to the surface. It usually eases once the front has gone through or "
                 "after sunset."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.storms.uk_storm_names",
     "any": ["name storms", "names storms", "name its storms", "names its storms", "name their storms",
             "its storms", "their storms", "storms names", "named storms", "storm names", "storm name",
             "naming storms", "storm naming", "name the storms", "storms get names", "storms named",
             "storms have names", "storms get named", "naming of storms", "named storm", "gets a name",
             "get a name"],
     "also": [["uk", "britain", "british", "england", "ireland", "irish", "met office", "europe", "european",
               "netherlands", "dutch", "scotland", "wales"]],
     "answers": ["The Met Office and Ireland's Met Eireann began naming storms in 2015, and the Dutch weather "
                 "service joined later, because a named storm is easier to remember and talk about, so people take "
                 "the warnings seriously. A storm gets a name when it's likely to bring amber or red warnings for "
                 "wind, rain or snow; each list starts in September, alternates male and female names, and "
                 "includes names suggested by the public."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.snow.avalanche_timing",
     "any": ["avalanche", "avalanches"],
     "also": [["when", "most likely", "likely", "what time", "time of year", "season", "risk", "risky",
               "how do i know", "how can i tell", "how do you know", "signs", "conditions", "dangerous", "danger",
               "forecast", "after a storm", "after snow", "fresh snow"]],
     "not": ["gear", "beacon", "kit", "transceiver", "probe", "shovel", "airbag", "what to do", "caught in",
             "survive", "buried", "dog", "dogs", "song", "game", "hockey", "colorado avalanche"],
     "answers": ["Most avalanches release during a big snowfall or within a day or two after it, especially one "
                 "of 30 cm (a foot) or more, or when strong wind piles snow onto the downwind side of ridges. Rain "
                 "on snow and a sudden warm spell raise the danger too, as does afternoon sun on spring slopes. "
                 "Slopes of 30 to 45 degrees are where most slides start, and most victims set them off "
                 "themselves, so read the local avalanche forecast before you go."],
     "ask": ""},

    {"id": "weather.snow.lake_effect",
     "any": ["lake effect", "lake effect snow", "lake enhanced", "snow belt", "snowbelt", "snow belts"],
     "also": [["what", "why", "how", "cause*", "mean", "means", "buffalo", "snow", "work", "works", "great lakes"]],
     "answers": ["Lake-effect snow forms when frigid air blows across a large lake that hasn't frozen yet: the "
                 "warmer water heats and moistens the bottom of the air, which rises into clouds and dumps narrow "
                 "bands of heavy snow on the downwind shore. Under a band it can snow 5 to 8 cm (2 to 3 inches) an "
                 "hour while a town a few miles away stays clear, which is why Buffalo, Syracuse and western "
                 "Michigan get so much. It peaks from November to January, before the lakes ice over."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.heat.heat_wave_definition",
     "any": ["heat wave", "heatwave", "heat waves", "heatwaves"],
     "also": [["what temperature", "how hot", "counts as", "count as", "considered", "defin*", "officially",
               "qualif*", "what makes", "what is a", "how many days", "technically", "threshold"]],
     "not": ["safe", "safety", "cool", "keep", "pet", "pets", "dog", "dogs", "plant*", "sleep*", "worse",
             "more often", "climate", "song", "band"],
     "answers": ["There's no single number: a heat wave is a stretch of at least two or three days that are "
                 "unusually hot for that place. In much of the US that means highs of about 32 C (90 F) or more, "
                 "while the UK Met Office counts three days in a row at or above 25 to 28 C, depending on the "
                 "region. Warm nights matter too, since the body can't recover when it stays hot after dark."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.heat.heat_waves_worse",
     "any": ["heat wave", "heatwave", "heat waves", "heatwaves", "extreme heat", "hotter summers",
             "summers getting hotter", "summers are getting hotter", "summers hotter", "hot summers"],
     "also": [["worse", "more often", "more common", "more frequent", "getting hotter", "hotter", "increasing",
               "longer", "more intense", "climate change", "global warming", "every year", "each year",
               "stronger", "more and more"]],
     "not": ["safe", "safety", "keep cool", "stay cool", "pet", "pets", "dog", "dogs", "plant*", "garden*",
             "sleep*", "electric bill", "ac", "air conditioning"],
     "answers": ["Mostly climate change: the world is about 1.2 C warmer than in the late 1800s, which shifts the "
                 "whole range of temperatures upward, so a heat wave that used to come once in 50 years is now "
                 "about five times as likely and over a degree hotter. Drier soils add to it, since there's less "
                 "water left to evaporate and cool the ground, and cities trap extra heat in concrete and asphalt, "
                 "staying several degrees warmer at night."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.wear.baby_cold",
     "any": ["baby", "babies", "infant", "infants", "newborn", "newborns", "toddler", "toddlers"],
     "also": [["dress", "dressing", "wear", "clothes", "clothing", "layers", "layer", "bundle", "snowsuit",
               "coat", "outfit"],
              ["cold", "winter", "snow", "freezing", "chilly", "cold weather", "below zero"]],
     "not": ["sleep", "sleeping", "night", "nighttime", "crib", "bed", "bedtime", "nursery", "swaddle",
             "sleep sack", "room temperature", "fever", "sick", "summer", "hot", "heat", "a cold", "has a cold"],
     "answers": ["Dress your baby in one more layer than you're wearing: a snug base layer, a warm middle layer "
                 "like fleece, and a snowsuit or bunting, plus a hat that covers the ears, mittens and booties. "
                 "In the car seat, skip the bulky snowsuit, which stops the straps fitting snugly, and tuck a "
                 "blanket over the buckled harness instead. Feel the back of the neck or the tummy: warm is right, "
                 "sweaty means one layer too many."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.climate.city_underwater",
     "any": ["underwater", "under water", "submerged", "sink", "sinking", "drown", "drowned", "disappear",
             "be gone", "go under", "flooded for good", "swallowed by the sea", "lost to the sea"],
     "also": [["miami", "florida", "miami beach", "fort lauderdale", "tampa", "new orleans", "louisiana", "venice",
               "jakarta", "indonesia", "new york", "nyc", "manhattan", "brooklyn", "amsterdam", "netherlands",
               "holland", "rotterdam", "maldives", "coastal cities", "coastal city", "the coast"],
              ["will", "going to", "by 2050", "by 2100", "2050", "2100", "when", "how long", "how soon",
               "future", "ever", "really", "is it true", "is", "be"]],
     "not": ["car", "basement", "phone", "boat", "titanic", "atlantis", "ship", "sink full", "kitchen sink",
             "bathroom sink", "sink drain"],
     "answers": [_city_underwater],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.sun.strongest_hours",
     "any": ["time of day", "what time", "best time", "strongest", "peak hours", "peak", "most intense",
             "worst time", "safest time", "what hours", "which hours"],
     "also": [["sun", "sunburn*", "burn", "burned", "burnt", "uv", "rays", "sunshine", "sunlight"],
              ["avoid", "strongest", "worst", "most", "safest", "safe", "least", "peak", "beach", "outside",
               "outdoors", "pool", "intense", "strong", "dangerous"]],
     "not": ["tan", "tanning", "sunrise", "sunset", "photo*", "picture*", "plant*", "garden*", "water my",
             "solar panel*", "vitamin d", "flower*", "lawn"],
     "answers": ["UV is strongest from about 10 a.m. to 4 p.m., peaking around midday, or about 1 p.m. when "
                 "clocks are on summer time, so the beach is gentlest before 10 or after 4. A quick check: if your "
                 "shadow is shorter than you are, the sun is strong enough to burn, so that's the time for shade, "
                 "a hat and SPF 30 or higher, reapplied every two hours."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.cold.too_cold_outside",
     "any": ["too cold", "how cold is too cold", "dangerously cold", "cold is too cold", "too cold to go out",
             "too cold to be outside", "too cold to play outside"],
     "also": [["outside", "outdoors", "go out", "be out", "walk", "walking", "play", "recess", "run", "running",
               "kids", "children", "frostbite", "hike", "hiking", "jog", "jogging", "work outside"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "puppy", "horse*", "chicken*", "plant*", "car",
             "battery", "engine", "paint", "concrete", "pipes", "house", "room", "sleep", "snow", "ski", "swim",
             "pool", "beach", "water", "tent", "camping", "baby", "babies"],
     "answers": ["There's no single cutoff, but wind chill is the number to watch: once it falls to about -28 C "
                 "(-18 F), exposed skin can get frostbite in about 30 minutes, and at about -37 C (-35 F) in 10 "
                 "minutes. Many schools keep kids in at recess below about -18 C (0 F). If you do go out, cover "
                 "your face, ears and fingers, stay dry, and head in at the first numb or pale patches of skin."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.snow.powder",
     "any": ["powder", "powder snow", "powder day", "fresh powder", "champagne powder", "japow"],
     "also": [["what", "mean", "means", "is it", "why", "what makes", "light", "fluffy", "ski", "skiing", "skis",
               "snowboard*", "snow"]],
     "not": ["protein", "baking", "cocoa", "chili", "garlic", "curry", "talc*", "baby powder", "face powder",
             "makeup", "detergent", "milk powder", "gun powder", "gunpowder", "powdered", "room", "bathroom",
             "powder coat*"],
     "answers": ["Powder is fresh, dry, fluffy snow that hasn't been packed down. It falls in cold, dry air, so "
                 "it's mostly air with only about 5 to 10% water, and skis and boards float through it instead of "
                 "scraping. Skiers chase it the morning after a big snowfall, and places with cold, dry storms, "
                 "like Utah and Hokkaido, are famous for it; wider skis help you stay on top."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.snow.slope_grooming",
     "any": ["groom", "grooms", "groomed", "grooming", "groomer", "groomers", "corduroy", "snowcat*",
             "snow cat", "snow cats", "piste basher*", "piste machine*"],
     "also": [["slope", "slopes", "piste", "pistes", "runs", "trail", "trails", "ski", "skiing", "resort",
               "resorts", "snow", "mountain"]],
     "not": ["dog", "dogs", "cat grooming", "pet", "pets", "hair", "beard", "horse*", "wedding", "pants",
             "jacket"],
     "answers": ["Overnight, snowcats, big tracked machines, push snow around with a front blade and break it up "
                 "with a spinning tiller at the back, which leaves the smooth, ribbed corduroy you see at first "
                 "lift. On the steepest runs they work on a winch cable anchored at the top. Fresh grooming is at "
                 "its best in the first hour or two of the morning, before skiers scrape it off."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.storms.microburst",
     "any": ["microburst*", "downburst*", "straight line wind*", "derecho*"],
     "also": [["what", "how", "why", "is a", "mean", "means", "cause*", "dangerous", "damage", "difference",
               "tornado", "happen*"]],
     "answers": ["A microburst is a sudden, violent downdraft from a thunderstorm: a column of rain-cooled air "
                 "plunges to the ground and spreads out, with winds that can top 160 km/h (100 mph), over an area "
                 "under 4 km (2.5 miles) across, usually for less than 15 minutes. It flattens trees all in one "
                 "direction, unlike a tornado's twisted debris, and is dangerous for planes taking off or landing. "
                 "A derecho is a long line of such winds that can travel hundreds of miles."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.rain.heavy_rain_rates",
     "any": ["heavy rain", "heavy rainfall", "light rain", "moderate rain", "lot of rain", "how much rain",
             "inches of rain", "inch of rain", "mm of rain", "millimeters of rain", "rain per hour",
             "an inch of rain"],
     "also": [["considered", "counts as", "count as", "is a lot", "a lot", "mean", "means", "how much is",
               "defin*", "what is", "what counts", "classed", "classified", "is that"]],
     "not": ["lawn", "garden", "plants", "grass", "water my", "barrel", "roof", "gutter*", "crops", "drive",
             "driving", "flight", "wear", "rainiest", "year", "annual", "per year", "a year"],
     "answers": ["Forecasters call rain heavy when it falls faster than about 7.6 mm (0.3 inches) an hour; "
                 "moderate is roughly 2.5 to 7.6 mm (0.1 to 0.3 inches) an hour, and light is anything less. Over "
                 "a whole day, 25 mm (an inch) is a soaking rain, and 50 mm (2 inches) or more can flood streets "
                 "and streams, especially if it falls in a few hours."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.storms.how_long_storms_last",
     "any": ["how long", "usually last", "last long", "lasts", "take to pass", "pass over", "blow over",
             "how long until", "how much longer"],
     "also": [["thunderstorm*", "storm", "storms", "thunder", "lightning"]],
     "not": ["hurricane*", "power", "outage", "snowstorm*", "blizzard*", "dust storm*", "tornado*", "cyclone*",
             "typhoon*", "after", "wait", "flight", "flights", "brainstorm*", "season", "phone", "battery",
             "dog", "dogs", "baby", "food", "fridge"],
     "answers": ["A single thunderstorm cell usually lasts about 30 minutes to an hour, and at any one spot the "
                 "heavy rain and lightning often pass in 15 to 30 minutes. Clusters and squall lines can keep "
                 "storms coming for several hours as new cells form. Wait 30 minutes after the last thunder "
                 "before heading back outside, since lightning can strike miles from the storm."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.storms.hurricane_eye",
     "any": ["eye of a hurricane", "eye of the hurricane", "eye of the storm", "eye of a storm", "hurricane eye",
             "eye wall", "eyewall", "the eye", "the eye of"],
     "also": [["hurricane", "hurricanes", "storm", "storms", "cyclone*", "typhoon*", "eye wall", "eyewall"]],
     "not": ["song", "movie", "film", "book", "idiom", "saying"],
     "answers": ["The eye is the calm center of a hurricane, usually 30 to 65 km (20 to 40 miles) across, where "
                 "air sinks and the sky can even clear. Around it is the eyewall, a ring of towering storms with "
                 "the strongest winds and heaviest rain. If the eye passes over you, the calm is only a break: the "
                 "far side of the eyewall arrives within an hour or so, with winds from the opposite direction, "
                 "so stay inside."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.wind.driving_high_winds",
     "any": ["high wind*", "strong wind*", "windy", "gust", "gusts", "gusty", "crosswind*", "wind warning",
             "wind advisory", "in the wind", "heavy wind*", "windstorm*"],
     "also": [["drive", "driving", "car", "truck", "trucks", "van", "rv", "trailer", "towing", "highway",
               "motorway", "bridge", "bridges", "road", "roads", "on the road"],
              ["safe", "safely", "tips", "dangerous", "should", "how", "ok", "okay", "can"]],
     "not": ["rain", "raining", "snow", "ice", "icy", "fog", "hail", "storm", "thunder*", "lightning",
             "tornado*", "bike", "cycling", "bicycle*", "motorcycle*", "motorbike*", "car wash", "kite", "wind chill",
             "flight", "plane", "fly", "dog", "dogs", "car seat", "rental"],
     "answers": ["Usually, if you slow down and keep both hands on the wheel. Gusts hit hardest on bridges, "
                 "overpasses, open highways and gaps between buildings, so expect a sudden shove there, and leave "
                 "extra room around trucks, buses, RVs and trailers, which get pushed sideways. Watch for fallen "
                 "branches and power lines, and never drive over a downed line; with a high-sided vehicle or a "
                 "trailer, wait it out once gusts pass about 40 to 50 mph (65 to 80 km/h)."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.storms.smell_before",
     "any": ["smell", "smells", "smelling", "scent"],
     "also": [["before", "coming", "approaching", "on the way", "just before"],
              ["storm", "storms", "thunderstorm*", "rain", "lightning"]],
     "not": ["dog", "dogs", "cat", "cats", "laundry", "clothes", "basement", "house", "musty", "mold", "mould",
             "after"],
     "answers": ["That sharp, clean smell before a storm is mostly ozone: lightning splits oxygen and nitrogen "
                 "molecules, some recombine as ozone, and the storm's downdrafts carry it down to you ahead of the "
                 "rain. Once the rain hits dry ground you get petrichor instead, the earthy scent of plant oils and "
                 "geosmin, a chemical made by soil bacteria."],
     "weight": 0.1,
     "ask": ""},
]
