"""Earth and space pairs: rocks, weathering, weather and storms, climate, the water cycle,
astronomy, geography and the environment."""

PAIRS = [
    {"id": "earth.weathering_erosion",
     "sides": [["weathering"], ["erosion", "eroding", "erode", "erodes"]],
     "answer": "Weathering breaks rock into smaller pieces right where it sits, through rain, frost, "
               "plant roots or chemical reactions. Erosion is the next step: wind, water, ice or "
               "gravity carrying those pieces somewhere else. A boulder split by frost is "
               "weathering; a river hauling sand downstream is erosion."},
    {"id": "earth.erosion_deposition",
     "sides": [["erosion", "eroding", "erode"], ["deposition", "depositing", "deposit", "deposits"]],
     "not": ["bank", "money", "check", "security"],
     "answer": "Erosion is wind, water or ice picking up bits of rock and soil and carrying them "
               "away, while deposition is where that material gets dropped once the water or wind "
               "slows down. A river erodes its banks upstream and deposits sand and silt at its "
               "mouth, building deltas, sandbars and beaches."},
    {"id": "earth.physical_chemical_weathering",
     "sides": [["physical", "mechanical"], ["chemical"]],
     "also": [["weathering"]],
     "answer": "Physical (mechanical) weathering breaks rock into smaller pieces without changing "
               "what it's made of, like water freezing and expanding in cracks or tree roots prying "
               "them apart. Chemical weathering changes the minerals themselves, like acid rain "
               "dissolving limestone or iron in rock rusting, which weakens it."},
    {"id": "earth.rock_types",
     "sides": [["igneous"], ["sedimentary"], ["metamorphic"]],
     "answer": "The difference is how they form. Igneous rocks form when melted rock (magma or lava) "
               "cools and hardens, like granite and basalt. Sedimentary rocks build up from layers "
               "of sand, mud or shells squeezed together over time, like sandstone and limestone, "
               "and often hold fossils. Metamorphic rocks are older rocks reshaped by heat and "
               "pressure, like marble from limestone."},
    {"id": "earth.rock_mineral",
     "sides": [["rock", "rocks"], ["mineral", "minerals"]],
     "not": ["vitamin", "vitamins", "supplement", "supplements", "water", "diet", "nutrient", "nutrients"],
     "answer": "A mineral is a naturally formed solid with one specific chemical makeup and crystal "
               "structure, like quartz, feldspar or calcite. A rock is a mix of one or more "
               "minerals clumped together: granite, for instance, is quartz, feldspar and mica. "
               "Think of minerals as the ingredients and rocks as the cookies."},
    {"id": "earth.magma_lava",
     "sides": [["magma"], ["lava"]],
     "answer": "They're the same molten rock in different places: it's magma while it's underground "
               "and lava once it erupts onto the surface. Lava cools quickly in air or water, "
               "forming fine-grained rocks like basalt, while magma that cools slowly underground "
               "forms coarse-grained rocks like granite."},
    {"id": "earth.earthquake_volcano",
     "sides": [["earthquake", "earthquakes"], ["volcano", "volcanoes", "volcanic eruption", "eruption"]],
     "answer": "Both happen mostly where Earth's tectonic plates meet. An earthquake is the ground "
               "shaking when rock along a fault suddenly slips, releasing built-up stress in "
               "seconds. A volcano is an opening where molten rock, ash and gas escape from below, "
               "building a mountain over many eruptions. Eruptions often come with small quakes."},
    {"id": "weather.weather_climate",
     "sides": [["weather"], ["climate"]],
     "not": ["change"],
     "answer": "Weather is what the atmosphere is doing now or this week: today's rain, wind or "
               "heat. Climate is the average pattern of weather in a place over many years, "
               "usually 30 or more. 'It's snowing today' is weather; 'Arizona has hot, dry summers' "
               "is climate. As the saying goes, climate is what you expect, weather is what you get."},
    {"id": "weather.hurricane_tornado",
     "sides": [["hurricane", "hurricanes", "typhoon", "typhoons", "cyclone", "cyclones"],
               ["tornado", "tornadoes", "tornados", "twister", "twisters"]],
     "answer": "A hurricane is a huge storm hundreds of kilometers wide that forms over warm oceans "
               "and lasts for days, bringing strong winds, heavy rain and flooding along coasts. A "
               "tornado is a narrow, violently spinning column of air, usually under a kilometer "
               "wide, that drops from a thunderstorm over land and lasts minutes, but its winds can "
               "be even faster."},
    {"id": "weather.hurricane_typhoon_cyclone",
     "sides": [["hurricane", "hurricanes"], ["typhoon", "typhoons"], ["cyclone", "cyclones",
               "tropical cyclone"]],
     "answer": "They're the same kind of storm, a tropical cyclone, named by where it forms. Over "
               "the Atlantic and northeast Pacific it's a hurricane, over the northwest Pacific near "
               "Asia it's a typhoon, and over the South Pacific and Indian Ocean it's called a "
               "cyclone. All need warm ocean water and winds of at least 119 km/h (74 mph)."},
    {"id": "weather.tropical_storm_hurricane",
     "sides": [["tropical storm", "tropical storms"], ["hurricane", "hurricanes"]],
     "answer": "A tropical storm becomes a hurricane once its sustained winds reach 119 km/h "
               "(74 mph). Between 63 and 118 km/h (39 to 73 mph) it's a tropical storm: it gets a "
               "name and can still cause dangerous flooding. Hurricanes are then rated from "
               "Category 1 to 5 by wind speed."},
    {"id": "weather.watch_warning",
     "sides": [["watch", "watches"], ["warning", "warnings"]],
     "also": [["storm", "storms", "tornado", "tornadoes", "hurricane", "weather", "flood", "winter",
               "thunderstorm", "thunderstorms", "heat", "blizzard", "tsunami", "flash flood"]],
     "answer": "A watch means conditions are right for the hazard to develop, so stay alert and "
               "have a plan ready. A warning means it's happening or about to happen in your area, "
               "so act now, such as heading to a basement or interior room for a tornado. Watch: "
               "be prepared. Warning: take shelter."},
    {"id": "weather.snow_sleet_hail",
     "sides": [["sleet"], ["hail", "hailstones", "hailstone"], ["freezing rain"], ["snow"]],
     "answer": "Snow falls as ice crystals that never melt on the way down. Sleet starts as snow, "
               "melts in a warm layer of air, then refreezes into small ice pellets before landing. "
               "Freezing rain stays liquid until it hits cold ground, then glazes everything in ice. "
               "Hail is different: it forms inside strong thunderstorms, often in summer, as "
               "layered balls of ice."},
    {"id": "weather.fog_mist_haze_smog",
     "sides": [["fog"], ["mist"], ["haze"], ["smog"]],
     "answer": "Fog and mist are both tiny water droplets hanging in the air; the difference is "
               "thickness. Fog is denser and cuts visibility to under 1 km, while in mist you can "
               "see farther and the air just feels damp. Haze is dry particles like dust or smoke, "
               "and smog is haze from pollution, sometimes mixed with fog."},
    {"id": "weather.dew_frost",
     "sides": [["dew"], ["frost"]],
     "answer": "Dew is water vapor condensing into droplets on cool surfaces like grass overnight. "
               "Frost is the same moisture forming ice crystals instead, which happens when "
               "surfaces drop below freezing (0°C or 32°F), so you see it on cold, clear, still "
               "mornings."},
    {"id": "weather.thunder_lightning",
     "sides": [["thunder"], ["lightning"]],
     "answer": "Lightning is a giant electric spark between a cloud and the ground or within clouds, "
               "and it heats the air to around 30,000°C in an instant. Thunder is the sound of that "
               "air expanding explosively. Light travels far faster than sound, so you see the "
               "flash first: count the seconds until the rumble and divide by 3 for the distance "
               "in kilometers (by 5 for miles)."},
    {"id": "weather.el_nino_la_nina",
     "sides": [["el nino", "el niño"], ["la nina", "la niña"]],
     "answer": "El Niño is when surface water in the central and eastern Pacific gets unusually "
               "warm; La Niña is when it gets unusually cool. Both reshape weather worldwide: El "
               "Niño tends to bring wetter winters to the southern US and drought to Australia and "
               "Indonesia, while La Niña roughly flips those patterns and boosts Atlantic "
               "hurricanes."},
    {"id": "weather.high_low_pressure",
     "sides": [["high pressure", "high"], ["low pressure", "low"]],
     "also": [["pressure"]],
     "not": ["blood", "tire", "tires", "tyre", "tyres", "shower", "water pressure", "cooker", "cooking"],
     "answer": "High pressure means sinking air, which stops clouds forming, so it usually brings "
               "clear, calm, dry weather: hot in summer, cold and frosty in winter. Low pressure "
               "means rising air that cools and forms clouds, so it brings cloudy, windy, rainy or "
               "stormy weather. A falling barometer is a sign rain is on the way."},
    {"id": "weather.warm_cold_front",
     "sides": [["warm front", "warm"], ["cold front", "cold"]],
     "also": [["front", "fronts"]],
     "answer": "A cold front is cold air shoving under warm air and lifting it fast, so it brings a "
               "short burst of heavy rain or thunderstorms, then cooler, clearer weather. A warm "
               "front is warm air sliding gently up over cold air, so it brings long spells of "
               "steady light rain or drizzle, followed by warmer, muggier air."},
    {"id": "weather.cloud_types",
     "sides": [["cumulus"], ["stratus"], ["cirrus"], ["cumulonimbus", "nimbus"]],
     "answer": "Cumulus clouds are puffy cotton balls that mean fair weather, though they can grow "
               "into towering cumulonimbus thunderclouds. Stratus clouds are flat gray sheets that "
               "blanket the sky and bring drizzle or overcast days. Cirrus clouds are thin, wispy "
               "streaks high up, made of ice crystals, and often mean a change in the weather is "
               "coming."},
    {"id": "weather.blizzard_snowstorm",
     "sides": [["blizzard", "blizzards"], ["snowstorm", "snowstorms", "snow storm", "snow storms"]],
     "answer": "A blizzard is defined by wind and visibility, not by how much snow falls: winds of "
               "at least 56 km/h (35 mph) with blowing snow cutting visibility below 400 m (a "
               "quarter mile) for three hours or more. A snowstorm is any storm dropping heavy "
               "snow, even in calm air, so a blizzard can happen with little new snow."},
    {"id": "weather.flood_flash_flood",
     "sides": [["flood", "floods", "flooding"], ["flash flood", "flash floods", "flash flooding"]],
     "answer": "A regular flood builds over hours or days as rivers rise from long rain or snowmelt, "
               "so there's usually time to prepare. A flash flood strikes within minutes to a few "
               "hours of intense rain, a dam break or a storm over dry ground, sending fast, deep "
               "water down streets and canyons. Never drive through flood water: 30 cm (a foot) "
               "can float a car."},
    {"id": "climate.climate_change_global_warming",
     "sides": [["global warming"], ["climate change"]],
     "answer": "Global warming is the rise in Earth's average surface temperature, about 1.2°C since "
               "the late 1800s, mainly from burning fossil fuels. Climate change is the broader "
               "term: that warming plus everything it sets off, like shifting rainfall, fiercer "
               "heat waves, melting ice and rising seas. Warming is one part of climate change."},
    {"id": "climate.greenhouse_effect_global_warming",
     "sides": [["greenhouse effect"], ["global warming", "climate change"]],
     "answer": "The greenhouse effect is natural and good for us: gases like carbon dioxide and "
               "water vapor trap some of the sun's heat, keeping Earth about 33°C warmer than it "
               "would otherwise be. Global warming is what happens when we add extra greenhouse "
               "gases by burning fossil fuels, strengthening that effect and heating the planet."},
    {"id": "climate.ozone_climate",
     "sides": [["ozone", "ozone layer", "ozone hole"], ["climate change", "global warming"]],
     "answer": "They're separate problems. The ozone hole is a thinning of the ozone layer, which "
               "blocks harmful UV rays, caused mainly by CFC chemicals from old sprays and fridges; "
               "it's slowly healing since they were banned under the 1987 Montreal Protocol. "
               "Climate change is warming caused by greenhouse gases like carbon dioxide trapping "
               "heat."},
    {"id": "space.rotation_revolution",
     "sides": [["rotation", "rotate", "rotates", "rotating", "spin", "spins", "spinning"],
               ["revolution", "revolve", "revolves", "revolving", "orbit", "orbits", "orbiting"]],
     "not": ["french", "american", "industrial", "war", "crop", "tires", "tire"],
     "answer": "Rotation is Earth spinning on its own axis, which takes about 24 hours and gives us "
               "day and night. Revolution is Earth traveling around the Sun, which takes about "
               "365¼ days, one year; together with Earth's tilted axis, it gives us the seasons."},
    {"id": "space.asteroid_comet_meteor",
     "sides": [["asteroid", "asteroids"], ["comet", "comets"],
               ["meteor", "meteors", "meteorite", "meteorites", "meteoroid", "meteoroids",
                "shooting star", "shooting stars"]],
     "answer": "Asteroids are rocky or metal chunks orbiting the Sun, mostly in the belt between "
               "Mars and Jupiter. Comets are balls of ice and dust from the outer solar system that "
               "grow glowing tails as they near the Sun. A meteor is the streak of light when a "
               "small space rock burns up in our atmosphere; any piece that reaches the ground is "
               "a meteorite."},
    {"id": "space.meteoroid_meteor_meteorite",
     "sides": [["meteoroid", "meteoroids"], ["meteor", "meteors", "shooting star", "shooting stars"],
               ["meteorite", "meteorites"]],
     "answer": "It's the same space rock at different stages. A meteoroid is a small rock drifting "
               "through space; when it plunges into Earth's atmosphere and burns up in a streak of "
               "light, that's a meteor, or shooting star; and if any of it survives to hit the "
               "ground, that piece is a meteorite."},
    {"id": "space.planet_star",
     "sides": [["planet", "planets"], ["star", "stars"]],
     "not": ["movie", "film", "hotel", "rating", "review", "reviews", "michelin"],
     "answer": "A star is a huge ball of hot gas that makes its own light and heat by nuclear "
               "fusion, like our Sun. A planet is a much smaller body that orbits a star and only "
               "shines by reflecting its light. In the night sky, stars twinkle, while planets "
               "usually shine with a steady glow."},
    {"id": "space.planet_dwarf_planet",
     "sides": [["planet", "planets", "regular planet", "full planet"], ["dwarf planet", "dwarf planets"]],
     "answer": "Both orbit the Sun and are round, but a full planet has also cleared its orbit of "
               "other large objects. A dwarf planet shares its path with lots of other bodies, "
               "which is why Pluto was reclassified in 2006: it orbits among many icy objects in "
               "the Kuiper Belt. Ceres, Eris and Makemake are dwarf planets too."},
    {"id": "space.moon_planet",
     "sides": [["moon", "moons"], ["planet", "planets"]],
     "answer": "A planet orbits a star, while a moon orbits a planet (or a dwarf planet or "
               "asteroid). Size doesn't decide it: Jupiter's moon Ganymede is bigger than the "
               "planet Mercury. Earth has one moon, Mars two, and Saturn well over a hundred."},
    {"id": "space.solar_lunar_eclipse",
     "sides": [["solar eclipse", "solar eclipses", "solar"], ["lunar eclipse", "lunar eclipses", "lunar"]],
     "also": [["eclipse", "eclipses"]],
     "answer": "In a solar eclipse the Moon passes between the Sun and Earth and blocks the Sun, by "
               "day at new moon, and only a narrow strip of Earth sees it total. In a lunar eclipse "
               "Earth passes between the Sun and the Moon, so Earth's shadow darkens the Moon, "
               "often turning it red, at full moon, and the whole night side can see it. Only look "
               "at a solar eclipse through eclipse glasses."},
    {"id": "space.galaxy_solar_system_universe",
     "sides": [["galaxy", "galaxies", "milky way"], ["solar system", "solar systems"], ["universe"]],
     "answer": "A solar system is one star with the planets, moons and other objects orbiting it, "
               "like our Sun and its eight planets. A galaxy is a vast collection of billions of "
               "stars, many with their own solar systems, held together by gravity; ours is the "
               "Milky Way. The universe is everything: all the galaxies and the space between them."},
    {"id": "space.inner_outer_planets",
     "sides": [["inner planets", "inner", "terrestrial planets", "terrestrial", "rocky planets", "rocky"],
               ["outer planets", "outer", "gas giants", "gas giant", "jovian", "ice giants"]],
     "also": [["planet", "planets", "solar system"]],
     "answer": "The inner planets, Mercury, Venus, Earth and Mars, are small, rocky, dense and close "
               "to the Sun, with few or no moons. The outer planets, Jupiter, Saturn, Uranus and "
               "Neptune, are giants made mostly of gas and ice, with rings and dozens of moons. The "
               "asteroid belt sits between the two groups."},
    {"id": "space.equinox_solstice",
     "sides": [["equinox", "equinoxes"], ["solstice", "solstices"]],
     "answer": "At a solstice one hemisphere is tilted furthest toward or away from the Sun, giving "
               "the longest day (around June 21 in the north) or the shortest (around December 21). "
               "At an equinox, around March 20 and September 22, neither hemisphere tilts toward "
               "the Sun, so day and night are roughly equal everywhere."},
    {"id": "space.astronomy_astrology",
     "sides": [["astronomy", "astronomer", "astronomers"], ["astrology", "astrologer", "horoscope", "horoscopes"]],
     "answer": "Astronomy is the science of space: stars, planets, galaxies and how they work, "
               "studied with telescopes, physics and math. Astrology is the belief that the "
               "positions of the Sun, Moon and planets shape personality and events, as in "
               "horoscopes; it has no scientific support. They shared roots in ancient sky-watching "
               "but split centuries ago."},
    {"id": "geo.latitude_longitude",
     "sides": [["latitude", "latitudes"], ["longitude", "longitudes"]],
     "answer": "Latitude lines run east to west and measure how far north or south you are from the "
               "equator, from 0° to 90°. Longitude lines run pole to pole and measure how far east "
               "or west you are from the prime meridian at Greenwich, London, from 0° to 180°. "
               "Together they pinpoint any spot: Paris is about 49°N, 2°E."},
    {"id": "geo.equator_prime_meridian",
     "sides": [["equator"], ["prime meridian", "greenwich meridian"]],
     "answer": "The equator is the 0° line of latitude circling Earth's middle, splitting it into "
               "the Northern and Southern Hemispheres. The prime meridian is the 0° line of "
               "longitude, running pole to pole through Greenwich in London, splitting Earth into "
               "the Eastern and Western Hemispheres."},
    {"id": "geo.ocean_sea",
     "sides": [["ocean", "oceans"], ["sea", "seas"]],
     "answer": "Oceans are the five huge connected bodies of salt water: the Pacific, Atlantic, "
               "Indian, Southern and Arctic. Seas are smaller and usually partly enclosed by land, "
               "often at an ocean's edge, like the Mediterranean, Caribbean or North Sea. In "
               "everyday speech people use the two words loosely for the same thing."},
    {"id": "geo.lake_pond",
     "sides": [["lake", "lakes"], ["pond", "ponds"]],
     "answer": "Ponds are smaller and shallower, so sunlight reaches the bottom everywhere and plants "
               "can root all the way across, and the water is about the same temperature top to "
               "bottom. Lakes are bigger and deeper, with a dark zone sunlight can't reach and "
               "layers of warmer and colder water. There's no official size cutoff."},
    {"id": "geo.river_stream_creek",
     "sides": [["river", "rivers"], ["stream", "streams"], ["creek", "creeks", "brook", "brooks"]],
     "not": ["streaming", "live", "twitch", "online", "netflix", "data"],
     "answer": "They're all flowing water; the difference is size. A river is large, wide and deep, "
               "usually flows all year and can carry boats, like the Mississippi. Streams are "
               "smaller, and creeks or brooks smaller still, often shallow enough to wade across. "
               "Streams and creeks usually feed into rivers."},
    {"id": "geo.bay_gulf",
     "sides": [["bay", "bays"], ["gulf", "gulfs"]],
     "answer": "Both are parts of the sea partly wrapped by land. A gulf is usually bigger and more "
               "enclosed with a narrower mouth, like the Gulf of Mexico, while a bay is generally "
               "smaller with a wider opening, like San Francisco Bay. The names aren't strict "
               "though: the Bay of Bengal is bigger than most gulfs."},
    {"id": "geo.island_peninsula",
     "sides": [["island", "islands"], ["peninsula", "peninsulas"]],
     "answer": "An island is land completely surrounded by water, like Madagascar or Hawaii's Big "
               "Island. A peninsula is surrounded by water on three sides but still joined to the "
               "mainland, like Florida, Italy or Korea."},
    {"id": "geo.mountain_hill",
     "sides": [["mountain", "mountains"], ["hill", "hills"]],
     "answer": "There's no official cutoff, but mountains are taller and steeper, often counted from "
               "about 300 to 600 meters (1,000 to 2,000 feet) up, with defined peaks and colder "
               "weather at the top. Hills are lower and more rounded, with gentler slopes you can "
               "walk up easily."},
    {"id": "geo.valley_canyon",
     "sides": [["valley", "valleys"], ["canyon", "canyons", "gorge", "gorges"]],
     "answer": "A valley is a low area between hills or mountains, usually wide with gently sloping "
               "sides, often carved by a river or glacier. A canyon or gorge is a deep, narrow "
               "valley with steep, cliff-like walls, cut by a river over millions of years, like "
               "the Grand Canyon, which is up to 1.8 km deep."},
    {"id": "geo.continent_country",
     "sides": [["continent", "continents"], ["country", "countries", "nation", "nations"]],
     "answer": "A continent is one of Earth's seven huge landmasses: Africa, Antarctica, Asia, "
               "Australia (Oceania), Europe, North America and South America. A country is a "
               "political nation with its own government and borders. Continents contain many "
               "countries, Africa has 54, while Australia is both a country and a continent."},
    {"id": "geo.country_state",
     "sides": [["country", "countries", "nation"], ["state", "states", "province", "provinces"]],
     "also": [["country", "countries", "nation", "us", "usa", "united states", "america", "canada",
               "government", "map"]],
     "not": ["school", "solid", "matter", "ssd", "park", "parks", "university"],
     "answer": "A country is an independent nation with its own government, borders, laws and "
               "international recognition, like France or Brazil. A state or province is a region "
               "within a country that runs some of its own affairs but answers to the national "
               "government, like Texas in the US or Ontario in Canada."},
    {"id": "geo.city_town_village",
     "sides": [["city", "cities"], ["town", "towns"], ["village", "villages"]],
     "answer": "Mostly size: a village is a small settlement, a town is bigger with its own shops "
               "and services, and a city is a large, densely populated urban area. Official rules "
               "vary by country; in the UK, for example, city status is granted by the monarch and "
               "historically went to places with a cathedral."},
    {"id": "geo.uk_britain_england",
     "sides": [["uk", "united kingdom", "u k"], ["great britain", "britain"], ["england"]],
     "answer": "England is one country. Great Britain is the island that holds England, Scotland "
               "and Wales. The United Kingdom adds Northern Ireland to those three, making four "
               "nations under one government in London. So all English people are British, but "
               "not all British people are English."},
    {"id": "geo.holland_netherlands",
     "sides": [["holland"], ["netherlands", "the netherlands"]],
     "answer": "The Netherlands is the whole country. Holland is technically just two of its twelve "
               "provinces, North and South Holland, home to Amsterdam, Rotterdam and The Hague. The "
               "government now prefers 'the Netherlands', though 'Holland' is still common in "
               "everyday speech."},
    {"id": "geo.arctic_antarctic",
     "sides": [["arctic", "north pole"], ["antarctic", "antarctica", "south pole"]],
     "answer": "The Arctic, around the North Pole, is a frozen ocean ringed by land, home to polar "
               "bears and Indigenous peoples like the Inuit. The Antarctic, around the South Pole, "
               "is a continent buried under ice up to about 4 km thick, colder than the Arctic, "
               "home to penguins, with no permanent residents, only researchers."},
    {"id": "geo.map_globe",
     "sides": [["map", "maps"], ["globe", "globes"]],
     "answer": "A globe is a ball-shaped model of Earth, so it shows sizes, shapes and distances "
               "correctly, but it can't show much detail and isn't easy to carry. A map is flat, so "
               "it can zoom in on a city or show the whole world at once, but flattening a sphere "
               "always distorts something, which is why Greenland looks huge on many world maps."},
    {"id": "geo.desert_types",
     "sides": [["hot desert", "hot deserts"], ["cold desert", "cold deserts"]],
     "answer": "A desert is defined by dryness, under about 250 mm (10 inches) of rain a year, not "
               "by heat. Hot deserts like the Sahara bake by day and can be cold at night. Cold "
               "deserts like the Gobi have freezing winters, and Antarctica is technically the "
               "largest desert of all."},
    {"id": "env.biodegradable",
     "sides": [["biodegradable"], ["non biodegradable", "nonbiodegradable"]],
     "answer": "Biodegradable materials can be broken down naturally by bacteria and fungi into "
               "harmless substances, like food scraps, paper, wood and cotton, usually within weeks "
               "to a few years. Non-biodegradable materials, like most plastics, glass and metal "
               "cans, resist that and can last hundreds of years, which is why recycling them "
               "matters."},
    {"id": "env.reduce_reuse_recycle",
     "sides": [["recycle", "recycling", "recycled"], ["reuse", "reusing", "reused"], ["reduce", "reducing"]],
     "answer": "Reducing means using less in the first place, like skipping plastic bags; reusing "
               "means using something again as it is, like refilling a water bottle or passing on "
               "clothes; recycling means breaking a material down to make something new, like "
               "turning cans into new cans. That's also the order of impact: reducing saves the "
               "most."},
    {"id": "env.recycling_composting",
     "sides": [["recycle", "recycling", "recycled"], ["compost", "composting", "composted"]],
     "answer": "Recycling turns materials like paper, glass, metal and certain plastics into new "
               "products. Composting lets food scraps, yard trimmings and other organic waste rot "
               "down into rich soil for gardens. They work together: recycle the packaging and "
               "compost the peels."},
    {"id": "env.conservation_preservation",
     "sides": [["conservation", "conserve", "conserving"], ["preservation", "preserve", "preserving"]],
     "also": [["nature", "natural", "environment", "environmental", "forest", "forests", "wildlife",
               "resources", "land", "park", "parks"]],
     "answer": "Conservation means using natural resources wisely so they last, like managed logging "
               "or fishing limits. Preservation means protecting nature from human use altogether, "
               "like keeping a wilderness untouched. US national forests follow conservation; "
               "national parks lean toward preservation."},
    {"id": "water.evaporation_transpiration",
     "sides": [["evaporation", "evaporate"], ["transpiration", "transpire"]],
     "answer": "Evaporation is liquid water turning into vapor from oceans, lakes, puddles and soil. "
               "Transpiration is the same thing through plants: they pull water up from their roots "
               "and release vapor through tiny pores in their leaves, and a big tree can give off "
               "hundreds of liters on a hot day. Together they're called evapotranspiration."},
    {"id": "water.condensation_precipitation",
     "sides": [["condensation", "condense"], ["precipitation"]],
     "answer": "Condensation is water vapor cooling into tiny droplets, which is how clouds form. "
               "Precipitation is when those droplets or ice crystals grow heavy enough to fall from "
               "the clouds as rain, snow, sleet or hail. Condensation comes first; precipitation is "
               "the payoff."},
    {"id": "ocean.tsunami_tidal_wave",
     "sides": [["tsunami", "tsunamis"], ["tidal wave", "tidal waves", "tide", "tides"]],
     "answer": "People often say 'tidal wave', but tsunami is the correct term: these giant waves "
               "are caused by undersea earthquakes, landslides or eruptions, not by tides. Tides are "
               "the regular daily rise and fall of the sea caused mainly by the Moon's gravity. A "
               "tsunami can cross an ocean at jetliner speed."},
    {"id": "ocean.high_low_tide",
     "sides": [["high tide", "high"], ["low tide", "low"]],
     "also": [["tide", "tides"]],
     "answer": "High tide is when the sea reaches its highest point up the shore and low tide its "
               "lowest. Most coasts get two of each a day, about 12 hours 25 minutes apart, mainly "
               "because the Moon's gravity pulls the oceans into bulges as Earth turns. The "
               "difference is biggest at spring tides, around full and new moon."},
    {"id": "weather.rainfall_types",
     "sides": [["convectional", "convection"], ["orographic", "relief"], ["frontal", "cyclonic"]],
     "also": [["rain", "rainfall", "precipitation"]],
     "answer": "Convectional rain happens when the sun heats the ground, warm moist air rises, cools "
               "and forms tall clouds, giving afternoon downpours in the tropics and summer storms. "
               "Orographic (relief) rain forms when wind pushes moist air up a mountain, so the "
               "windward side is wet and the far side stays dry. Frontal rain comes where warm air "
               "rides up over cold air along a weather front."},
    {"id": "climate.zones",
     "sides": [["tropical", "tropics"], ["temperate"], ["polar", "arctic climate"], ["arid", "dry climate", "desert climate"],
               ["continental"], ["mediterranean"]],
     "also": [["climate", "climates", "zone", "zones", "region", "regions"]],
     "answer": "Tropical climates near the equator are hot year-round, often with heavy rain. "
               "Temperate climates in the middle latitudes have four distinct seasons and moderate "
               "temperatures, like most of Europe and the US. Polar climates near the poles stay "
               "cold, with long dark winters. Arid climates are dry deserts, and Mediterranean ones "
               "have hot, dry summers and mild, wet winters."},
    {"id": "earth.layers",
     "sides": [["crust"], ["mantle"], ["outer core"], ["inner core"], ["core"]],
     "also": [["earth", "earth's", "layer", "layers", "planet"]],
     "not": ["pie", "pizza", "bread", "fireplace"],
     "answer": "The crust is the thin rocky outer skin, 5 to 70 km thick, that we live on. The mantle "
               "below is about 2,900 km of hot rock that flows very slowly, driving plate movement. "
               "The outer core is liquid iron and nickel whose swirling makes Earth's magnetic "
               "field, and the inner core is a solid iron ball about as hot as the Sun's surface, "
               "kept solid by enormous pressure."},
    {"id": "earth.geologic_time_units",
     "sides": [["eon", "eons"], ["era", "eras"], ["period", "periods"], ["epoch", "epochs"]],
     "also": [["geologic", "geological", "time scale", "jurassic", "cretaceous", "paleozoic", "mesozoic",
               "cenozoic", "dinosaurs", "eon", "eons", "epoch", "epochs", "geology"]],
     "answer": "They're nested units of Earth's history, from longest to shortest. Eons span billions "
               "of years (we're in the Phanerozoic). Eons split into eras, like the Mesozoic, the "
               "age of dinosaurs. Eras split into periods, like the Jurassic and Cretaceous, and "
               "periods into epochs, like the Holocene we live in, which began about 11,700 years "
               "ago."},
    {"id": "geo.plateau_plain_mesa",
     "sides": [["plateau", "plateaus", "plateaux"], ["plain", "plains"], ["mesa", "mesas"], ["butte", "buttes"]],
     "answer": "A plain is wide, flat, low-lying land, like the Great Plains, great for farming. A "
               "plateau is also fairly flat on top but raised well above the land around it, with "
               "at least one steep side, like the Tibetan Plateau. A mesa is a small, flat-topped "
               "hill with cliff sides, and a butte is an even narrower one, as in Monument Valley."},
    {"id": "community.urban_suburban_rural",
     "sides": [["urban", "city", "cities", "urban areas"], ["suburban", "suburbs", "suburb", "suburbia"],
               ["rural", "countryside", "rural areas", "country"]],
     "also": [["urban", "suburban", "suburbs", "suburb", "rural", "community", "communities", "area", "areas",
               "living", "live", "town"]],
     "not": ["music", "song", "songs", "dialect"],
     "answer": "Urban areas are cities: lots of people packed close together, tall buildings, public "
               "transport, jobs and entertainment nearby, but higher costs and less space. Suburban "
               "areas are the residential neighborhoods around cities, with houses, yards and "
               "schools, where people often drive to work. Rural areas are the countryside: farms, "
               "small towns, open space and longer trips to shops and services."},
    {"id": "geo.time_zones_daylight_saving",
     "sides": [["time zone", "time zones"], ["daylight saving", "daylight savings", "daylight saving time", "dst"]],
     "answer": "Time zones divide the world into regions that share a clock, roughly one per 15° of "
               "longitude, so noon happens when the sun is about overhead. Daylight saving time "
               "moves the clocks forward an hour in spring and back in fall to give longer evenings "
               "in summer. Many places, like most of Asia, Africa and Arizona, don't use it."},
    {"id": "weather.humidity_dew_point",
     "sides": [["humidity", "relative humidity"], ["dew point"]],
     "answer": "Relative humidity is how full of water vapor the air is compared with the most it "
               "could hold at that temperature, so it rises at night as air cools. The dew point is "
               "the temperature at which the air would become saturated and dew would form; it's "
               "the better comfort gauge: under about 13°C (55°F) feels dry, over 18°C (65°F) feels "
               "muggy."},
    {"id": "weather.wind_chill_heat_index",
     "sides": [["wind chill"], ["heat index"], ["feels like", "real feel", "actual temperature"]],
     "answer": "Both are 'feels like' temperatures. Wind chill applies in cold weather: wind strips "
               "heat from your skin, so -5°C with a strong wind can feel like -15°C and raise the "
               "risk of frostbite. The heat index applies in hot weather: humidity stops sweat from "
               "evaporating, so 32°C at high humidity can feel like 40°C, raising the risk of heat "
               "stroke."},
]
