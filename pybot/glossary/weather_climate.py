"""Weather and climate terms people ask about in a weather chat or a science lesson: instruments,
temperature scales, winds, storms, ice and snow, optical effects in the sky, and climate words.
Everyday weather asks (what to do, how to stay safe) are knowledge entries in pybot/knowledge/weather/."""

TERMS = [
    # ---- temperature and instruments ----
    {"term": "absolute zero",
     "def": "Absolute zero is the coldest temperature possible: -273.15 °C (-459.67 °F), or 0 kelvin, where "
            "particles have the least energy they can have. Nothing can quite reach it, but labs have cooled atoms to "
            "within a billionth of a degree of it."},
    {"term": "kelvin", "aka": ["kelvin scale", "kelvins"], "no_plural": True,
     "def": "The kelvin is the temperature unit scientists use. It starts at absolute zero and its steps are the "
            "same size as Celsius degrees, so 0 °C is 273.15 K and water boils at 373.15 K. It has no minus numbers "
            "and is written without a degree sign."},
    {"term": "rain gauge", "aka": ["rain gauges", "rain meter"],
     "def": "A rain gauge is an open container marked in millimeters or inches that collects rain to measure how much "
            "fell. A reading of 10 mm means enough rain fell to cover flat ground 10 mm deep. Weather stations use "
            "automatic tipping-bucket gauges."},
    {"term": "hygrometer",
     "def": "A hygrometer measures humidity, the amount of water vapor in the air, usually as relative humidity in "
            "percent. Cheap digital ones help keep a home between about 30 and 50%, and old-style ones used a human "
            "hair that stretches when the air is damp."},
    {"term": "relative humidity",
     "def": "Relative humidity is how much water vapor the air holds compared with the most it could hold at that "
            "temperature, given as a percentage. At 100% the air is saturated, so dew, fog or rain can form; warm "
            "air can hold far more water than cold air."},
    {"term": "high pressure", "aka": ["high pressure system", "high pressure area", "anticyclone"],
     "def": "A high-pressure system is a large mass of sinking air that presses down harder than the air around it. "
            "Sinking air warms and dries out, so highs usually bring clear skies and calm, settled weather, hot in "
            "summer and frosty in winter."},
    {"term": "low pressure", "aka": ["low pressure system", "low pressure area"],
     "def": "A low-pressure system is an area where air rises and pressure at the ground drops. Rising air cools and "
            "its water vapor condenses, so lows bring clouds, rain, wind and storms, and the deepest ones grow "
            "into hurricanes."},
    {"term": "meteorology",
     "def": "Meteorology is the science of the atmosphere and weather: how air, heat and water move, and how to "
            "forecast what comes next. Meteorologists use weather stations, balloons, radar, satellites and "
            "computer models, and some present the forecast on TV."},
    {"term": "weather satellite", "aka": ["weather satellites"],
     "def": "A weather satellite watches Earth's clouds, storms and temperatures from space. Geostationary ones hover "
            "over one spot about 36,000 km up and send pictures every few minutes, while polar orbiters circle "
            "lower and scan the whole planet twice a day."},

    # ---- wind and storms ----
    {"term": "gust", "aka": ["wind gust", "gusts of wind", "gusty wind", "gusty winds"],
     "def": "A gust is a brief burst of wind, lasting a few seconds, that's much stronger than the average wind. A "
            "forecast of 20 km/h winds with gusts to 60 km/h means the wind keeps surging well above its usual speed."},
    {"term": "breeze",
     "def": "A breeze is a light, gentle wind, roughly 6 to 50 km/h (4 to 31 mph) on the Beaufort scale, enough to "
            "rustle leaves and move small branches. Sea breezes blow from the water onto land on warm afternoons."},
    {"term": "sea breeze", "aka": ["sea breezes", "lake breeze", "onshore breeze"],
     "def": "A sea breeze is a cool wind that blows from the sea onto the land on sunny afternoons. Land heats up "
            "faster than water, the warm air over it rises, and cooler sea air flows in to take its place, which is "
            "why beaches feel fresher than inland towns."},
    {"term": "trade winds", "aka": ["trade wind"],
     "def": "Trade winds are steady winds that blow toward the equator from the east across the tropics, from the "
            "northeast north of it and the southeast south of it. Sailing ships rode them across the oceans, which "
            "gave them their name."},
    {"term": "chinook", "aka": ["chinook wind", "chinook winds", "snow eater"],
     "sense": ["wind", "winds", "weather", "warm", "snow", "rockies", "mountains", "alberta", "calgary", "temperature"],
     "def": "A chinook is a warm, dry wind that sweeps down the eastern side of the Rocky Mountains in winter. It can "
            "raise the temperature by 20 °C or more in a few hours and melt snow so fast that people call it the "
            "snow eater."},
    {"term": "tropical storm", "aka": ["tropical storms"],
     "def": "A tropical storm is a rotating storm over warm ocean water with sustained winds of 63 to 118 km/h (39 to "
            "73 mph). That's when it gets a name; if its winds grow stronger, it becomes a hurricane, typhoon or "
            "cyclone, depending on the ocean."},
    {"term": "tropical depression", "aka": ["tropical depressions"],
     "def": "A tropical depression is the first stage of a hurricane: an organized area of thunderstorms spinning "
            "around a low-pressure center, with sustained winds under 63 km/h (39 mph). It's numbered rather than "
            "named until it strengthens into a tropical storm."},
    {"term": "waterspout", "aka": ["water spout"],
     "def": "A waterspout is a spinning column of air over water, like a tornado on a lake or the sea, made visible by "
            "cloud and spray. Most are weaker fair-weather spouts that last a few minutes, but some are real "
            "tornadoes that move over water."},
    {"term": "dust devil", "aka": ["dust devils"],
     "def": "A dust devil is a small whirlwind of dust that forms on hot, sunny days when air over scorching ground "
            "rises fast and starts to spin. Unlike tornadoes, they grow from the ground up, not from storm clouds, "
            "and most fade within a minute."},
    {"term": "storm chaser", "aka": ["storm chasers", "storm chasing", "tornado chaser", "tornado chasers"],
     "def": "A storm chaser follows severe thunderstorms and tornadoes to watch, film or study them, often across the "
            "US Great Plains in spring. Scientists chase to collect data with radar trucks, and many chasers also "
            "report what they see to the weather service."},
    {"term": "lightning rod", "aka": ["lightning rods", "lightning conductor"],
     "def": "A lightning rod is a metal rod on top of a building, wired to the ground, that gives lightning a safe "
            "path down so it doesn't damage the building or start a fire. Benjamin Franklin invented it in the 1750s."},
    {"term": "ball lightning",
     "def": "Ball lightning is a rare glowing ball, often the size of a grapefruit, that floats near the ground during "
            "thunderstorms for a few seconds before vanishing. It's been reported for centuries, but scientists still "
            "aren't sure what causes it."},
    {"term": "heat lightning",
     "def": "Heat lightning is the silent flashing you see on warm summer nights. It's ordinary lightning from a "
            "thunderstorm too far away, often more than 15 km (10 miles), for its thunder to reach you."},
    {"term": "thundersnow", "aka": ["thunder snow", "thundersnow storm"],
     "def": "Thundersnow is a thunderstorm that drops snow instead of rain. It's rare because winter air is usually "
            "too stable for storms, and the snow muffles the sound, so thunder only carries a few kilometers."},
    {"term": "ice storm", "aka": ["ice storms"],
     "def": "An ice storm is a storm of freezing rain: rain that falls through a cold layer near the ground and "
            "freezes the moment it lands, coating roads, trees and power lines in clear ice. Just 6 mm (a quarter "
            "inch) of ice can snap branches and bring down lines."},

    # ---- ice, snow and cold ----
    {"term": "frostbite",
     "def": "Frostbite is damage to skin and the tissue under it from freezing, most often on fingers, toes, ears, "
            "nose and cheeks. Skin turns numb, white or grayish and waxy. Warm it gently in warm, not hot, water, "
            "and get medical help for anything beyond mild redness."},
    {"term": "hoarfrost", "aka": ["hoar frost", "rime", "rime ice"],
     "def": "Hoarfrost is a fuzzy coat of feathery ice crystals that grows on grass, branches and fences on clear, "
            "freezing nights, when water vapor in the air turns straight into ice. Rime is similar but forms when "
            "freezing fog droplets stick to cold surfaces."},
    {"term": "snowflake", "aka": ["snowflakes", "snow flake", "snow flakes"],
     "def": "A snowflake is a cluster of ice crystals that grows around a speck of dust as it falls through a cold "
            "cloud. Its six-sided shape comes from the way water molecules lock together when they freeze, and no "
            "two take exactly the same path, so each looks a little different."},
    {"term": "graupel", "aka": ["snow pellets", "soft hail"],
     "def": "Graupel is soft, crumbly pellets of snow, a few millimeters across, that form when supercooled cloud "
            "droplets freeze onto falling snowflakes. It looks like tiny white foam balls and squashes when pressed, "
            "unlike hard hail."},
    {"term": "avalanche", "aka": ["avalanches", "snow slide"],
     "sense": ["snow", "ski", "skiing", "mountain", "mountains", "slope", "slopes", "winter", "backcountry", "hiking"],
     "def": "An avalanche is a mass of snow that suddenly breaks loose and slides down a mountainside, sometimes "
            "faster than 100 km/h (60 mph). Most deadly ones are set off by the skiers or climbers caught in them, "
            "on slopes of about 30 to 45 degrees."},
    {"term": "permafrost",
     "def": "Permafrost is ground that stays frozen for at least two years in a row, found across the Arctic in "
            "Siberia, Canada and Alaska. As it thaws with warming, it releases stored carbon and buckles roads and "
            "buildings built on it."},
    {"term": "iceberg", "aka": ["icebergs"],
     "def": "An iceberg is a big chunk of freshwater ice that has broken off a glacier or an ice shelf and floats in "
            "the sea. About 90% of it hides underwater, hence the saying \"tip of the iceberg\"; one sank the Titanic "
            "in 1912."},
    {"term": "sea ice",
     "def": "Sea ice is frozen seawater that floats on the ocean around the poles, growing each winter and shrinking "
            "each summer. Arctic summer sea ice has shrunk by about 40% since satellites began tracking it in 1979, "
            "and polar bears and seals depend on it."},
    {"term": "ice age", "aka": ["ice ages", "the ice age", "glacial period"],
     "def": "An ice age is a long cold stretch when ice sheets spread far beyond the poles. In the last one, which "
            "peaked about 20,000 years ago, ice covered much of North America and northern Europe and sea levels "
            "were about 120 m lower than today."},

    # ---- sky and light ----
    {"term": "double rainbow", "aka": ["double rainbows"],
     "def": "A double rainbow is a second, fainter bow outside the main one, formed when sunlight reflects twice "
            "inside the raindrops. Its colors run in reverse order, red on the inside, and the sky between the two "
            "bows looks darker."},
    {"term": "sun dog", "aka": ["sun dogs", "sundog", "sundogs", "mock sun", "parhelion"],
     "def": "A sun dog is a bright, rainbow-tinted spot that appears on one or both sides of the sun, about 22 "
            "degrees away, when sunlight shines through flat ice crystals in high, thin clouds. They're most common "
            "on cold days when the sun is low."},
    {"term": "mirage", "aka": ["mirages"],
     "def": "A mirage is an optical illusion caused by layers of hot and cooler air bending light. On a hot road it "
            "looks like a puddle of water ahead, which is really a reflection of the sky, and it vanishes as you get "
            "closer."},
    {"term": "mist",
     "def": "Mist is a thin haze of tiny water droplets hanging in the air, like a light fog. Forecasters call it mist "
            "when you can still see more than 1 km (about half a mile), and fog when visibility drops below that."},
    {"term": "haze",
     "def": "Haze is a dull, milky look in the sky caused by tiny dry particles like dust, smoke and pollution in the "
            "air. Unlike fog it isn't made of water droplets, and wildfire smoke can spread it across whole regions."},

    # ---- seasons and health ----
    {"term": "dog days of summer", "aka": ["dog days"],
     "def": "The dog days of summer are the hottest, muggiest weeks of the year, from about early July to mid-August "
            "in the Northern Hemisphere. The name comes from Sirius, the Dog Star, which the ancient Greeks and "
            "Romans saw rising with the sun then."},
    {"term": "hay fever", "aka": ["hayfever", "seasonal allergies", "seasonal allergy", "pollen allergy",
                                  "pollen allergies", "allergic rhinitis"],
     "def": "Hay fever is an allergy to pollen or mold that causes sneezing, a runny or stuffy nose and itchy, watery "
            "eyes. Tree pollen peaks in spring, grass in early summer and ragweed in late summer and fall; "
            "antihistamines and nasal sprays help most people."},
    {"term": "spring fever",
     "def": "Spring fever is the restless, energetic, often romantic mood people feel when winter ends and the days "
            "get longer and warmer. More daylight changes your body's melatonin and serotonin, which lifts energy "
            "and mood."},

    # ---- climate ----
    {"term": "methane",
     "def": "Methane is a colorless gas, the main part of natural gas, and a strong greenhouse gas: it traps over 80 "
            "times more heat than carbon dioxide over 20 years. Big sources are cattle, rice paddies, landfills and "
            "leaks from oil and gas wells."},
    {"term": "paris agreement", "aka": ["paris climate agreement", "paris accord", "paris climate accord"],
     "def": "The Paris Agreement is the 2015 climate deal in which nearly every country agreed to keep global "
            "warming well below 2 °C, and aim for 1.5 °C, above pre-industrial levels. Each country sets its own "
            "plan to cut emissions and updates it every five years."},
]
