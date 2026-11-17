"""Earth and space terms: landforms and geography, rocks and geology, the water cycle, weather,
climate and seasons, and astronomy."""

_EARTH = ["earth", "earth's", "planet", "layer", "layers", "geology", "crust", "mantle", "inner", "outer", "iron",
          "molten", "plates", "volcano", "volcanoes"]

TERMS = [
    # geography and landforms
    {"term": "continent",
     "def": "A continent is one of Earth's seven huge landmasses: Africa, Antarctica, Asia, Australia (Oceania), "
            "Europe, North America and South America. Asia is the largest and Australia the smallest.",
     "aka": ["seven continents", "7 continents", "the seven continents", "the 7 continents"]},
    {"term": "ocean",
     "def": "An ocean is a vast body of salt water; together the oceans cover about 71% of Earth's surface. There are "
            "five: the Pacific (the largest and deepest), Atlantic, Indian, Southern and Arctic.",
     "aka": ["five oceans", "5 oceans"]},
    {"term": "island",
     "def": "An island is a piece of land completely surrounded by water and smaller than a continent. Greenland is "
            "the largest island in the world, and Hawaii and Iceland were built by volcanoes."},
    {"term": "peninsula",
     "def": "A peninsula is a piece of land surrounded by water on three sides but still joined to the mainland. "
            "Florida, Italy and the Arabian Peninsula are well-known examples."},
    {"term": "archipelago",
     "def": "An archipelago is a group or chain of islands. Japan, Indonesia, the Philippines, Hawaii and the Greek "
            "islands are all archipelagos."},
    {"term": "isthmus",
     "def": "An isthmus is a narrow strip of land with water on both sides that connects two larger pieces of land. "
            "The Isthmus of Panama joins North and South America, and the Panama Canal cuts through it."},
    {"term": "mountain",
     "def": "A mountain is a landform that rises steeply far above the land around it, usually with a peak. Most form "
            "when tectonic plates collide and push the crust up, the way the Himalayas, home to Mount Everest, were "
            "made."},
    {"term": "volcano",
     "def": "A volcano is an opening in Earth's crust where molten rock (magma), ash and gases escape from deep "
            "underground. When magma reaches the surface it's called lava; Mount Etna, Mount Fuji and Kilauea in "
            "Hawaii are famous volcanoes."},
    {"term": "earthquake",
     "def": "An earthquake is a sudden shaking of the ground caused when huge slabs of Earth's crust, called "
            "tectonic plates, slip past each other along a fault and release built-up energy. Its strength is "
            "measured on the magnitude scale (often called the Richter scale)."},
    {"term": "tsunami",
     "def": "A tsunami is a series of huge ocean waves usually caused by an undersea earthquake, landslide or "
            "volcanic eruption. Out at sea the waves are low and fast, but they grow tall as they reach shallow "
            "water and can flood far inland."},
    {"term": "canyon",
     "def": "A canyon is a deep, narrow valley with steep rock walls, usually carved by a river wearing away the rock "
            "over millions of years. The Grand Canyon in Arizona, cut by the Colorado River, is about 1.8 km (over a "
            "mile) deep."},
    {"term": "valley",
     "def": "A valley is a low area of land between hills or mountains, often with a river running through it. "
            "V-shaped valleys are carved by rivers, and wider U-shaped valleys are scooped out by glaciers."},
    {"term": "plateau",
     "def": "A plateau is a large, flat area of land that sits high above the land around it, like a raised "
            "tabletop. The Tibetan Plateau, the highest in the world, is called the Roof of the World."},
    {"term": "plain", "sense": ["land", "landform", "landforms", "flat", "geography", "grass", "great", "plains"],
     "def": "A plain is a broad, mostly flat area of land with few trees, often covered in grass. The Great Plains of "
            "North America are huge plains used for farming wheat and corn."},
    {"term": "desert",
     "def": "A desert is a place that gets very little rain, usually less than 25 cm (10 inches) a year. Deserts can "
            "be hot, like the Sahara, or cold, like Antarctica, which is actually the largest desert on Earth."},
    {"term": "glacier",
     "def": "A glacier is a huge, slow-moving river of ice formed from snow piling up and packing down over many "
            "years. Glaciers carve valleys as they creep downhill, and they hold about two-thirds of the world's "
            "fresh water."},
    {"term": "delta", "sense": ["river", "rivers", "water", "sea", "geography", "land", "landform", "sediment",
                                "nile", "mississippi", "mouth"],
     "def": "A delta is a fan-shaped area of land that forms where a river meets the sea and drops the mud and sand it "
            "has carried. The Nile Delta in Egypt and the Mississippi Delta are famous for their rich farmland."},
    {"term": "river",
     "def": "A river is a large natural stream of fresh water that flows downhill across the land into a lake, sea "
            "or ocean. The Nile and the Amazon are the two longest rivers on Earth."},
    {"term": "bay", "sense": ["water", "ocean", "sea", "coast", "land", "geography", "gulf", "shore"],
     "def": "A bay is a body of water partly surrounded by land, with a wide opening to the sea. San Francisco Bay "
            "and the Bay of Bengal are examples; a gulf is similar but usually larger."},
    {"term": "equator",
     "def": "The equator is an imaginary line around the middle of Earth, halfway between the North and South Poles, "
            "at 0 degrees latitude. It splits the planet into the Northern and Southern Hemispheres, and places on it "
            "stay warm all year."},
    {"term": "prime meridian",
     "def": "The prime meridian is the imaginary line from the North Pole to the South Pole at 0 degrees longitude. "
            "It runs through Greenwich in London and divides Earth into the Eastern and Western Hemispheres."},
    {"term": "latitude",
     "def": "Latitude measures how far north or south of the equator a place is, in degrees from 0 at the equator to "
            "90 at the poles. Lines of latitude run east to west around the globe, parallel to the equator."},
    {"term": "longitude",
     "def": "Longitude measures how far east or west a place is from the prime meridian in Greenwich, England, from "
            "0 to 180 degrees. Lines of longitude run from pole to pole, and together with latitude they pinpoint any "
            "spot on Earth."},
    {"term": "hemisphere",
     "def": "A hemisphere is half of the Earth. The equator divides it into the Northern and Southern Hemispheres, and "
            "the prime meridian divides it into the Eastern and Western Hemispheres."},
    {"term": "map",
     "def": "A map is a flat drawing of an area, showing where places, roads and natural features are. Most maps have "
            "a title, a key (legend) explaining the symbols, a compass rose showing direction, and a scale for "
            "measuring distance."},
    {"term": "globe",
     "def": "A globe is a round model of the Earth. Because it's the same shape as the planet, it shows the true sizes "
            "and shapes of continents and oceans better than a flat map can."},
    {"term": "compass rose",
     "def": "A compass rose is the symbol on a map that shows directions: north, east, south and west, often with "
            "the in-between directions like northeast as well."},
    {"term": "atlas",
     "def": "An atlas is a book or collection of maps, usually covering the world, its countries and regions, often "
            "with facts about population, climate and landforms."},
    {"term": "landform",
     "def": "A landform is a natural feature of Earth's surface, like a mountain, valley, plateau, plain, canyon, "
            "island or peninsula. They're shaped over time by forces such as moving plates, erosion, wind and water."},
    # geology
    {"term": "tectonic plates", "aka": ["tectonic plate", "plate tectonics", "earth's plates", "plates"],
     "def": "Tectonic plates are the giant slabs of rock that make up Earth's outer shell. They float on the hot mantle "
            "and move a few centimeters a year, about as fast as your fingernails grow; where they collide, pull "
            "apart or grind past each other, you get earthquakes, volcanoes and mountains."},
    {"term": "crust",
     "def": "The crust is Earth's thin, rocky outer layer, the ground we live on. It's about 5 to 10 km thick under "
            "the oceans and up to about 70 km thick under big mountain ranges, and it's broken into tectonic plates."},
    {"term": "earth's crust", "aka": ["earths crust", "crust of the earth"],
     "def": "Earth's crust is the planet's thin, rocky outer layer, the ground we live on. It's about 5 to 10 km thick "
            "under the oceans and up to about 70 km thick under big mountains, and it's broken into tectonic plates."},
    {"term": "mantle",
     "def": "The mantle is the thick layer of hot rock between Earth's crust and its core, about 2,900 km deep. The "
            "rock is solid but flows very slowly, like extremely thick putty, and that slow movement drags the "
            "tectonic plates along."},
    {"term": "core", "sense": _EARTH + ["center", "centre"],
     "def": "Earth's core is its center, made mostly of iron and nickel. The outer core is liquid metal, and its "
            "swirling creates Earth's magnetic field; the inner core is a solid ball about as hot as the surface of "
            "the Sun."},
    {"term": "earth's core", "aka": ["earths core", "core of the earth", "inner core", "outer core"],
     "def": "Earth's core is the planet's center, made mostly of iron and nickel. The outer core is liquid metal whose "
            "swirling creates Earth's magnetic field, and the inner core is a solid ball about as hot as the surface "
            "of the Sun."},
    {"term": "layers of the earth", "aka": ["earth's layers", "earths layers", "layers of earth", "earth layers"],
     "def": "Earth has four main layers: the thin rocky crust we live on, the thick hot mantle beneath it, the liquid "
            "metal outer core, and the solid iron and nickel inner core at the very center."},
    {"term": "magma",
     "def": "Magma is melted rock beneath Earth's surface. When it rises and erupts out of a volcano it's called lava, "
            "and when it cools and hardens it forms igneous rock like granite or basalt."},
    {"term": "lava",
     "def": "Lava is molten rock that has erupted onto Earth's surface from a volcano. It can be over 1,000 °C when it "
            "comes out, and as it cools it hardens into igneous rock such as basalt."},
    {"term": "erosion",
     "def": "Erosion is when wind, water, ice or gravity carry away bits of rock and soil from one place to another. "
            "Rivers carving canyons, waves wearing down cliffs and wind blowing away farm soil are all erosion."},
    {"term": "weathering",
     "def": "Weathering is the slow breaking down of rocks into smaller pieces where they are, by rain, ice, wind, "
            "plant roots or chemicals. Water freezing and expanding in cracks can split a boulder; erosion then "
            "carries the pieces away."},
    {"term": "sediment",
     "def": "Sediment is loose material like sand, mud, pebbles and bits of shell that water, wind or ice carries and "
            "drops somewhere else. Over time, layers of sediment pile up and harden into sedimentary rock."},
    {"term": "rock", "sense": ["rocks", "geology", "mineral", "minerals", "igneous", "sedimentary", "metamorphic",
                               "earth", "science", "stone", "cycle", "types"],
     "def": "A rock is a natural solid made of one or more minerals. Geologists sort rocks into three types by how they "
            "form: igneous (cooled from magma), sedimentary (layers pressed together) and metamorphic (changed by "
            "heat and pressure)."},
    {"term": "igneous rock", "aka": ["igneous"],
     "def": "Igneous rock forms when molten rock (magma or lava) cools and hardens. Granite cools slowly underground "
            "and has big crystals, while basalt and pumice cool quickly at the surface."},
    {"term": "sedimentary rock", "aka": ["sedimentary"],
     "def": "Sedimentary rock forms when layers of sand, mud, shells and other sediment pile up and get pressed and "
            "cemented together over millions of years. Sandstone, limestone and shale are examples, and they're where "
            "most fossils are found."},
    {"term": "metamorphic rock", "aka": ["metamorphic"],
     "def": "Metamorphic rock is rock that has been changed by intense heat and pressure deep underground, without "
            "melting. Limestone turns into marble this way, and shale turns into slate."},
    {"term": "rock cycle",
     "def": "The rock cycle is the slow, never-ending process by which rocks change from one type into another. Magma "
            "cools into igneous rock, weathering breaks it into sediment that forms sedimentary rock, heat and "
            "pressure turn rocks metamorphic, and melting starts the cycle again."},
    {"term": "mineral", "sense": ["rock", "rocks", "geology", "crystal", "crystals", "quartz", "earth", "natural",
                                  "solid", "gem", "gems"],
     "def": "A mineral is a natural, solid, non-living substance with a regular crystal structure. Quartz, salt, "
            "diamond and gold are minerals, and rocks are made of one or more of them."},
    {"term": "fossil",
     "def": "A fossil is the preserved remains or trace of a plant or animal that lived long ago, usually turned to "
            "stone in sedimentary rock. Dinosaur bones, shells, leaf prints and footprints can all become fossils."},
    {"term": "soil",
     "def": "Soil is the loose top layer of the ground, a mix of tiny bits of rock, decayed plants and animals "
            "(humus), water, air and countless living organisms. Plants grow their roots in it and get water and "
            "nutrients from it."},
    {"term": "geyser",
     "def": "A geyser is a hot spring that shoots water and steam into the air from time to time, heated by hot rock "
            "deep underground. Old Faithful in Yellowstone National Park erupts roughly every 90 minutes."},
    {"term": "stalactite",
     "def": "A stalactite is an icicle-shaped rock formation that hangs from a cave ceiling. It grows as dripping "
            "water leaves behind tiny bits of minerals; one that grows up from the floor is a stalagmite."},
    {"term": "stalagmite",
     "def": "A stalagmite is a cone-shaped rock formation that grows up from a cave floor where mineral-rich water "
            "drips and leaves deposits. Ones that hang from the ceiling are stalactites (they hold tight to the "
            "ceiling)."},
    {"term": "richter scale", "aka": ["magnitude scale"],
     "def": "The Richter scale measures the strength (magnitude) of earthquakes. Each whole number is about ten times "
            "more shaking than the one below, so a magnitude 6 quake shakes about ten times more than a magnitude 5; "
            "scientists now mostly use the similar moment magnitude scale."},
    {"term": "fault line", "aka": ["fault"],
     "sense": ["earthquake", "earthquakes", "rock", "rocks", "plates", "plate", "crust", "geology", "san"],
     "def": "A fault is a crack in Earth's crust where blocks of rock move past each other. Earthquakes happen when "
            "stress builds up along a fault and the rocks suddenly slip; California's San Andreas Fault is a famous "
            "one."},
    {"term": "pangaea", "aka": ["pangea"],
     "def": "Pangaea was a supercontinent that held almost all of Earth's land about 300 to 200 million years ago. It "
            "slowly broke apart as tectonic plates moved, forming the continents we know today."},
    # water cycle
    {"term": "water cycle", "aka": ["hydrologic cycle", "hydrological cycle"],
     "def": "The water cycle is the way water keeps moving between Earth's surface and the sky. The Sun evaporates "
            "water from oceans, lakes and plants, the vapor cools and condenses into clouds, it falls back as rain or "
            "snow (precipitation), and it collects in rivers, lakes, oceans and underground to start again."},
    {"term": "precipitation",
     "def": "Precipitation is any water that falls from clouds to the ground: rain, snow, sleet or hail. It happens "
            "when water droplets or ice crystals in a cloud grow too heavy to stay up, and it's the step in the water "
            "cycle that returns water to Earth."},
    {"term": "transpiration",
     "def": "Transpiration is the water vapor plants give off, mostly through tiny pores called stomata on the "
            "undersides of their leaves. Roots pull water up through the plant to replace it, and one big tree can "
            "breathe out hundreds of liters a day, feeding moisture back into the water cycle."},
    {"term": "collection", "sense": ["water", "cycle", "rain", "precipitation", "oceans", "lakes", "rivers"],
     "def": "Collection is the step in the water cycle where water that fell as rain or snow gathers in oceans, lakes, "
            "rivers and underground. From there it evaporates again, so the cycle keeps going."},
    {"term": "runoff",
     "def": "Runoff is rain or melted snow that flows over the ground instead of soaking in, running into streams, "
            "rivers, lakes and the ocean. It can carry soil, fertilizer and litter with it, which is a big cause of "
            "water pollution."},
    {"term": "infiltration",
     "def": "Infiltration is when rain or melted snow soaks down into the soil. Some of that water feeds plant roots "
            "and some trickles deeper to become groundwater."},
    {"term": "groundwater", "aka": ["ground water"],
     "def": "Groundwater is water that has soaked into the ground and fills the tiny spaces in soil and rock. People "
            "reach it by digging wells, and it slowly feeds springs, rivers and lakes."},
    {"term": "aquifer",
     "def": "An aquifer is an underground layer of rock, sand or gravel that holds groundwater and lets it flow. Wells "
            "pump water up from aquifers, and they supply drinking water to billions of people."},
    {"term": "cloud",
     "def": "A cloud is a huge collection of tiny water droplets or ice crystals floating in the air. Clouds form when "
            "warm, moist air rises, cools and its water vapor condenses around specks of dust."},
    # weather
    {"term": "weather",
     "def": "Weather is what the air is doing at a certain place and time: how hot or cold, wet or dry, windy or calm, "
            "sunny or cloudy it is. It can change hour to hour, while climate is the usual weather of a place over "
            "many years."},
    {"term": "humidity",
     "def": "Humidity is the amount of water vapor in the air. High humidity makes hot days feel sticky because sweat "
            "can't evaporate easily to cool you; most people feel comfortable at around 30 to 50% relative humidity."},
    {"term": "dew",
     "def": "Dew is the water droplets that form on grass, cars and other cool surfaces overnight. When the air cools "
            "after sunset, it can't hold as much water vapor, so the extra condenses into drops."},
    {"term": "dew point",
     "def": "The dew point is the temperature the air has to cool to before its water vapor condenses into dew, fog "
            "or clouds. A dew point above about 18 °C (65 °F) means the air will feel muggy."},
    {"term": "frost",
     "def": "Frost is a thin layer of ice crystals that forms on cold surfaces when the temperature drops below "
            "freezing and water vapor in the air turns straight into ice. It usually appears on clear, calm nights."},
    {"term": "fog",
     "def": "Fog is a cloud that touches the ground. It forms when air near the surface cools enough for its water "
            "vapor to condense into tiny droplets, often on cool, calm mornings near water."},
    {"term": "hail",
     "def": "Hail is balls or lumps of ice that fall from thunderstorm clouds. Strong updrafts carry raindrops high up "
            "where they freeze, and they gather layers of ice as they bounce up and down until they're heavy enough "
            "to fall."},
    {"term": "sleet",
     "def": "Sleet is rain that freezes into small ice pellets before it hits the ground. It happens when snow melts "
            "falling through a warm layer of air, then refreezes passing through freezing air near the ground."},
    {"term": "snow",
     "def": "Snow is precipitation made of ice crystals that form in cold clouds when water vapor freezes. The "
            "crystals stick together into snowflakes, and they reach the ground without melting when the air below is "
            "around freezing or colder."},
    {"term": "drought",
     "def": "A drought is a long period with much less rain than normal, which leaves soil, rivers and reservoirs dry. "
            "It can ruin crops, cause water shortages and make wildfires more likely."},
    {"term": "flood",
     "def": "A flood is when water overflows onto land that's usually dry. Heavy rain, fast-melting snow, storm surges "
            "from hurricanes or a burst dam can cause one, and flash floods can rise within minutes."},
    {"term": "hurricane",
     "def": "A hurricane is a huge, spinning tropical storm with winds of at least 119 km/h (74 mph) that forms over "
            "warm ocean water. The calm center is called the eye, and the same storms are called typhoons in the "
            "western Pacific and cyclones in the Indian Ocean."},
    {"term": "tornado",
     "def": "A tornado is a violently spinning column of air that reaches from a thunderstorm cloud down to the "
            "ground. The strongest have winds over 300 km/h (200 mph); the central United States, often called "
            "Tornado Alley, gets more than anywhere else."},
    {"term": "thunderstorm",
     "def": "A thunderstorm is a storm with lightning and thunder, usually with heavy rain and gusty wind. It forms "
            "when warm, moist air rises quickly and builds a towering cumulonimbus cloud."},
    {"term": "lightning",
     "def": "Lightning is a giant spark of electricity in the sky. Ice and water bumping around inside a storm cloud "
            "build up electric charge, which suddenly jumps between clouds or to the ground, heating the air to about "
            "30,000 °C, hotter than the Sun's surface."},
    {"term": "thunder",
     "def": "Thunder is the sound lightning makes. The lightning heats the air so fast that it expands explosively, "
            "making a boom; count the seconds between the flash and the thunder and divide by three to get the "
            "distance in kilometers (or by five for miles)."},
    {"term": "monsoon", "aka": ["monsoon season", "monsoons", "the monsoon"],
     "def": "A monsoon is a seasonal shift in wind that brings a long rainy season. India's summer monsoon, from about "
            "June to September, delivers most of the country's yearly rain."},
    {"term": "blizzard",
     "def": "A blizzard is a severe snowstorm with strong winds of at least 56 km/h (35 mph) and blowing snow that "
            "cuts visibility to under about 400 meters (a quarter mile) for three hours or more."},
    {"term": "barometer",
     "def": "A barometer is an instrument that measures air pressure. Forecasters use it to predict the weather: "
            "falling pressure usually means clouds and storms are coming, and rising pressure means clearer skies."},
    {"term": "thermometer",
     "def": "A thermometer is a tool for measuring temperature. Some use a liquid that expands up a thin tube as it "
            "warms, and digital ones use a sensor; the readings are in degrees Celsius or Fahrenheit."},
    {"term": "weather front", "aka": ["cold front", "warm front", "front"],
     "sense": ["weather", "air", "cold", "warm", "rain", "storm", "storms", "mass", "masses", "temperature"],
     "def": "A weather front is the boundary where two air masses with different temperatures meet. A cold front "
            "often brings a burst of storms and then cooler, clearer weather, while a warm front brings steadier rain "
            "followed by warmer air."},
    {"term": "jet stream",
     "def": "The jet stream is a fast, narrow river of wind high in the atmosphere, about 10 km up, blowing west to "
            "east at up to 400 km/h. It steers storms and weather systems and can shorten eastbound flights."},
    {"term": "el nino", "aka": ["el niño"],
     "def": "El Niño is a natural climate pattern in which the ocean surface in the central and eastern tropical "
            "Pacific gets unusually warm every few years. It shifts weather around the world, bringing heavy rain to "
            "some places and droughts to others; La Niña is its cool opposite."},
    {"term": "heat index",
     "def": "The heat index is how hot it actually feels when humidity is combined with the air temperature. At "
            "32 °C (90 °F) with high humidity it can feel like over 40 °C (104 °F), because sweat can't evaporate "
            "to cool you."},
    {"term": "wind chill",
     "def": "Wind chill is how cold it feels on bare skin when wind is combined with the air temperature. Wind carries "
            "body heat away faster, so 0 °C with a strong wind can feel like -10 °C, and frostbite comes sooner."},
    {"term": "uv index",
     "def": "The UV index is a scale, usually 0 to 11+, of how strong the Sun's ultraviolet rays are. At 3 or above "
            "you should wear sunscreen and a hat, and at 8 or more unprotected skin can burn in under 15 minutes."},
    {"term": "wind",
     "def": "Wind is air moving from one place to another. It happens because the Sun heats Earth unevenly: warm air "
            "rises, and cooler, higher-pressure air rushes in to take its place."},
    # climate
    {"term": "climate",
     "def": "Climate is the usual weather a place has over a long time, typically 30 years or more: its average "
            "temperatures, rainfall and seasons. Weather is what happens today, while climate is what you expect; "
            "the Sahara has a hot, dry climate, for instance."},
    {"term": "climate zone", "aka": ["climate zones", "climate region", "main climate zones",
                                     "types of climate zones", "main types of climate zones"],
     "def": "Climate zones are regions with similar long-term weather. The main ones are tropical (hot and wet near "
            "the equator), dry (deserts), temperate (mild with four seasons), continental (hot summers, cold winters) "
            "and polar (cold all year)."},
    {"term": "tropical climate",
     "def": "A tropical climate is hot all year, with average temperatures above about 18 °C (64 °F) every month and "
            "lots of rain, often in a wet season. It's found near the equator, in places like the Amazon, Singapore "
            "and central Africa."},
    {"term": "temperate climate",
     "def": "A temperate climate has mild temperatures and four distinct seasons, without extreme heat or cold for "
            "long. Most of Europe, the eastern United States, Japan and New Zealand have temperate climates."},
    {"term": "polar climate",
     "def": "A polar climate is cold all year, with even the warmest month averaging under 10 °C (50 °F). It's found "
            "near the North and South Poles, in Antarctica, Greenland and the Arctic, where there's little rain and "
            "long dark winters."},
    {"term": "climate change",
     "def": "Climate change is the long-term shift in Earth's temperatures and weather patterns. Since the 1800s it's "
            "been driven mainly by people burning coal, oil and gas, which adds heat-trapping gases to the air; the "
            "results include hotter summers, melting ice, rising seas and more extreme storms."},
    {"term": "global warming",
     "def": "Global warming is the rise in Earth's average temperature, about 1.2 °C since the late 1800s, caused "
            "mainly by greenhouse gases from burning fossil fuels and cutting down forests. It's the main driver of "
            "climate change."},
    {"term": "greenhouse effect",
     "def": "The greenhouse effect is how gases in the atmosphere, like carbon dioxide and water vapor, trap some of "
            "the Sun's heat, the way a greenhouse's glass keeps it warm. Without it Earth would be frozen, but extra "
            "gases from burning fuel make it stronger and warm the planet."},
    {"term": "greenhouse gas", "aka": ["greenhouse gases", "greenhouse gasses"], "no_plural": True,
     "def": "A greenhouse gas is a gas in the atmosphere that traps heat, like carbon dioxide, methane, nitrous oxide "
            "and water vapor. They keep Earth warm enough to live on, but burning fossil fuels has added so much "
            "that the planet is heating up."},
    {"term": "atmosphere",
     "def": "The atmosphere is the blanket of gases surrounding Earth, held in place by gravity. It's mostly nitrogen "
            "(78%) and oxygen (21%), and it gives us air to breathe, keeps the planet warm and blocks harmful "
            "ultraviolet rays."},
    {"term": "ozone layer",
     "def": "The ozone layer is a band of ozone gas about 15 to 35 km above Earth that absorbs most of the Sun's "
            "harmful ultraviolet rays. Chemicals called CFCs once thinned it badly, but a 1987 treaty banned them and "
            "it's slowly healing."},
    {"term": "carbon footprint",
     "def": "A carbon footprint is the total amount of greenhouse gases a person, product or activity puts into the "
            "air, measured in tonnes of carbon dioxide. Driving, flying, heating your home and eating a lot of meat "
            "add to it."},
    # seasons and the sky
    {"term": "seasons", "aka": ["four seasons", "4 seasons", "the seasons"],
     "sense": ["why", "spring", "summer", "autumn", "fall", "winter", "earth", "tilt", "year", "weather", "four",
               "school", "science"],
     "def": "The four seasons are spring, summer, autumn (fall) and winter. They happen because Earth is tilted on its "
            "axis, so as it orbits the Sun each hemisphere takes turns leaning toward the Sun (summer, with longer, "
            "warmer days) and away from it (winter)."},
    {"term": "solstice", "aka": ["summer solstice", "winter solstice"],
     "def": "A solstice is the day the Sun reaches its highest or lowest point in the sky at noon. The summer solstice, "
            "around June 21 in the Northern Hemisphere, is the longest day of the year, and the winter solstice, "
            "around December 21, is the shortest."},
    {"term": "equinox", "aka": ["spring equinox", "autumn equinox", "fall equinox", "vernal equinox",
                                "autumnal equinox"],
     "def": "An equinox is one of the two days a year, around March 20 and September 22, when day and night are "
            "roughly equal everywhere on Earth. The Sun sits directly over the equator, marking the start of spring "
            "or autumn."},
    {"term": "axis", "sense": ["earth", "earth's", "tilt", "tilted", "spin", "spins", "rotate", "rotates", "planet",
                               "seasons", "rotation"],
     "def": "Earth's axis is the imaginary line it spins around, running through the North and South Poles. It's "
            "tilted about 23.5 degrees, which is what gives us seasons."},
    {"term": "rotation", "sense": ["earth", "earth's", "planet", "spin", "spins", "day", "night", "axis", "moon"],
     "def": "Rotation is a planet spinning on its axis. Earth makes one full rotation about every 24 hours, which "
            "gives us day on the side facing the Sun and night on the side facing away."},
    {"term": "revolution", "sense": ["earth", "planet", "orbit", "sun", "year", "moon", "orbits", "space"],
     "def": "A revolution is one full trip of a planet or moon around the object it orbits. Earth makes one revolution "
            "around the Sun every 365.25 days, which is a year."},
    # astronomy and space
    {"term": "solar system", "aka": ["our solar system"],
     "def": "The solar system is the Sun and everything that orbits it: eight planets (Mercury, Venus, Earth, Mars, "
            "Jupiter, Saturn, Uranus and Neptune), their moons, dwarf planets like Pluto, and countless asteroids "
            "and comets. It formed about 4.6 billion years ago."},
    {"term": "planet",
     "def": "A planet is a large, round body that orbits a star and has cleared its path of other big objects. Our "
            "solar system has eight: the rocky Mercury, Venus, Earth and Mars, and the giants Jupiter, Saturn, Uranus "
            "and Neptune."},
    {"term": "dwarf planet",
     "def": "A dwarf planet is round and orbits the Sun like a planet but hasn't cleared its orbit of other objects. "
            "Pluto, Ceres and Eris are dwarf planets; Pluto was reclassified as one in 2006."},
    {"term": "star",
     "def": "A star is a giant ball of hot, glowing gas, mostly hydrogen and helium, that makes its own light and heat "
            "by fusing atoms in its core. The Sun is our nearest star; the next closest, Proxima Centauri, is over 4 "
            "light-years away."},
    {"term": "sun", "aka": ["the sun", "our sun"],
     "def": "The Sun is the star at the center of our solar system, a huge ball of hot plasma about 109 times wider "
            "than Earth. Its light, which takes about 8 minutes to reach us, gives Earth the heat and energy that "
            "almost all life depends on."},
    {"term": "moon", "aka": ["the moon"],
     "def": "The Moon is Earth's only natural satellite, a rocky world about a quarter of Earth's width that orbits "
            "us every 27 days or so. It has no light of its own: it shines by reflecting sunlight, and its gravity "
            "causes the ocean tides."},
    {"term": "phases of the moon", "aka": ["moon phases", "lunar phases", "moon phase", "phases of moon"],
     "def": "The phases of the Moon are the changing shapes we see as it orbits Earth over about 29.5 days: new moon, "
            "waxing crescent, first quarter, waxing gibbous, full moon, then waning gibbous, last quarter and waning "
            "crescent. They happen because we see different amounts of its sunlit half."},
    {"term": "galaxy",
     "def": "A galaxy is an enormous system of stars, gas and dust held together by gravity. Our galaxy, the Milky Way, "
            "has hundreds of billions of stars, and the universe holds billions of galaxies."},
    {"term": "milky way", "aka": ["milky way galaxy", "the milky way"],
     "def": "The Milky Way is our home galaxy, a spiral of hundreds of billions of stars about 100,000 light-years "
            "across. On a dark night you can see part of it as a hazy band of light across the sky, and our Sun sits "
            "in one of its spiral arms."},
    {"term": "universe",
     "def": "The universe is everything that exists: all of space, time, matter and energy, including every planet, "
            "star and galaxy. It began with the Big Bang about 13.8 billion years ago and has been expanding ever "
            "since."},
    {"term": "big bang", "aka": ["big bang theory"],
     "sense": ["universe", "space", "began", "start", "started", "theory", "science", "astronomy", "billion",
               "expanding", "cosmos"],
     "def": "The Big Bang is the scientific explanation of how the universe began, about 13.8 billion years ago, when "
            "everything expanded from an incredibly hot, dense point. The universe is still expanding today, which is "
            "one of the main pieces of evidence."},
    {"term": "comet",
     "def": "A comet is a chunk of ice, dust and rock that orbits the Sun, often from far out in the solar system. "
            "When it nears the Sun, the ice turns to gas and forms a glowing head and a long tail; Halley's Comet "
            "returns about every 76 years."},
    {"term": "asteroid",
     "def": "An asteroid is a rocky or metallic object orbiting the Sun that's too small to be a planet, from a few "
            "meters to hundreds of kilometers across. Most are in the asteroid belt between Mars and Jupiter."},
    {"term": "asteroid belt",
     "def": "The asteroid belt is the ring-shaped region between Mars and Jupiter where most of the solar system's "
            "asteroids orbit the Sun. Its largest object is the dwarf planet Ceres."},
    {"term": "meteor", "aka": ["shooting star", "falling star"],
     "def": "A meteor, or shooting star, is the streak of light you see when a bit of space rock burns up as it rushes "
            "into Earth's atmosphere. If a piece survives and lands, it's called a meteorite."},
    {"term": "meteorite",
     "def": "A meteorite is a piece of rock or metal from space that survives its fiery trip through the atmosphere "
            "and lands on Earth. Most come from asteroids, and a few have even come from the Moon and Mars."},
    {"term": "meteoroid",
     "def": "A meteoroid is a small piece of rock or metal traveling through space, smaller than an asteroid. When it "
            "enters Earth's atmosphere and glows it's a meteor, and if it lands it's a meteorite."},
    {"term": "black hole",
     "def": "A black hole is a place in space where gravity is so strong that nothing, not even light, can escape. "
            "Many form when a giant star collapses at the end of its life, and a supermassive one sits at the center "
            "of the Milky Way."},
    {"term": "nebula",
     "def": "A nebula is a giant cloud of gas and dust in space. Some are nurseries where new stars form, like the "
            "Orion Nebula, and others are the glowing leftovers of dying stars."},
    {"term": "constellation",
     "def": "A constellation is a group of stars that forms a pattern in the night sky, often named after a myth, "
            "animal or object. Astronomers recognize 88, including Orion the hunter and Ursa Major, home of the Big "
            "Dipper."},
    {"term": "orbit",
     "def": "An orbit is the curved path one object takes around another because of gravity. Earth orbits the Sun once "
            "a year, and the Moon orbits Earth about once a month."},
    {"term": "light year", "aka": ["light-year", "lightyear"],
     "def": "A light-year is the distance light travels in one year, about 9.5 trillion kilometers (5.9 trillion "
            "miles). It measures distance, not time: the nearest star after the Sun is about 4.2 light-years away."},
    {"term": "eclipse",
     "def": "An eclipse is when one object in space blocks the light of another. In a solar eclipse the Moon passes "
            "between the Sun and Earth and darkens the day; in a lunar eclipse Earth's shadow falls on the Moon, often "
            "turning it reddish."},
    {"term": "solar eclipse",
     "def": "A solar eclipse is when the Moon passes between the Sun and Earth and blocks the Sun's light. In a total "
            "eclipse the sky goes dark for a few minutes; never look at one without special eclipse glasses."},
    {"term": "lunar eclipse",
     "def": "A lunar eclipse happens when Earth passes between the Sun and the Moon, so Earth's shadow falls on the "
            "full Moon. During a total lunar eclipse the Moon often glows a coppery red, and it's safe to watch with "
            "your bare eyes."},
    {"term": "telescope",
     "def": "A telescope is an instrument that uses lenses or mirrors to collect light and make faraway objects look "
            "bigger and brighter. Galileo used an early one in 1609 to spot Jupiter's moons, and the James Webb Space "
            "Telescope now sees galaxies billions of light-years away."},
    {"term": "satellite",
     "def": "A satellite is any object that orbits a planet or star. The Moon is Earth's natural satellite, and "
            "thousands of human-made satellites circle Earth for GPS, weather forecasts, TV and phone signals."},
    {"term": "astronaut",
     "def": "An astronaut is a person trained to travel and work in space. Yuri Gagarin was the first person in space "
            "in 1961, and Neil Armstrong was the first to walk on the Moon in 1969.",
     "use": "Astronauts travel to space and work there: they fly and maintain spacecraft, live for months on the "
            "International Space Station running science experiments, go on spacewalks to fix and build equipment, "
            "and study how space affects the human body. Twelve of them have walked on the Moon."},
    {"term": "international space station", "aka": ["space station", "iss"],
     "def": "The International Space Station is a large laboratory orbiting about 400 km above Earth, built by the "
            "US, Russia, Europe, Japan and Canada. Astronauts live aboard for months doing experiments, and it circles "
            "the planet about every 90 minutes."},
    {"term": "supernova",
     "def": "A supernova is the gigantic explosion of a star, so bright it can briefly outshine a whole galaxy. It "
            "happens when a very massive star runs out of fuel and collapses, scattering elements like iron and gold "
            "into space."},
    {"term": "aurora", "aka": ["northern lights", "aurora borealis", "southern lights", "aurora australis"],
     "def": "An aurora is a glowing curtain of light in the night sky near the poles, called the northern lights "
            "(aurora borealis) in the north. It happens when charged particles from the Sun hit gases high in the "
            "atmosphere, which glow green, pink or purple."},
    {"term": "gravity of the moon", "aka": ["moon's gravity", "moons gravity", "gravity on the moon"],
     "def": "The Moon's gravity is about one-sixth of Earth's, so a person who weighs 60 kg on Earth would feel like "
            "they weigh about 10 kg there. That's why astronauts could bounce along in big leaps."},
    {"term": "tide", "aka": ["tides", "high tide", "low tide"], "no_plural": True,
     "def": "Tides are the regular rise and fall of the sea, caused mainly by the Moon's gravity pulling on Earth's "
            "oceans. Most coasts get two high tides and two low tides about every 24 hours and 50 minutes."},
    {"term": "ocean current", "aka": ["ocean currents", "currents"],
     "def": "An ocean current is a steady flow of seawater in one direction, driven by wind, Earth's spin and "
            "differences in temperature and saltiness. The Gulf Stream carries warm water from the Gulf of Mexico "
            "across the Atlantic, keeping western Europe milder."},

    {"term": "wind speed",
     "def": "Wind speed is how fast the air is moving, measured with an anemometer in km/h, mph, meters per second or "
            "knots. A gentle breeze is about 10 to 20 km/h, and anything over about 60 km/h is a gale; forecasts "
            "often give gusts too, short bursts that are stronger than the average."},
    {"term": "anemometer",
     "def": "An anemometer is an instrument that measures wind speed, usually with small cups that spin faster as the "
            "wind gets stronger."},
    {"term": "beaufort scale", "aka": ["beaufort wind scale"],
     "def": "The Beaufort scale rates wind strength from 0 (calm) to 12 (hurricane force) by its effects, like smoke "
            "drifting at 1, small branches moving at 5 and trees uprooting at 10."},
    {"term": "geological time scale", "aka": ["geologic time scale", "geological time", "geologic time"],
     "def": "The geological time scale divides Earth's 4.6-billion-year history into eons, eras, periods and epochs, "
            "based on rock layers and fossils. The dinosaurs lived in the Mesozoic Era, and we live in the Cenozoic "
            "Era, in the Holocene epoch."},
    {"term": "heat wave", "aka": ["heatwave"],
     "def": "A heat wave is a stretch of several days of unusually hot weather for a place, often with high humidity. "
            "Drink plenty of water, stay in shade or air conditioning during the hottest hours and check on elderly "
            "neighbors."},
    {"term": "polar vortex",
     "def": "The polar vortex is a large swirl of cold air that normally circles high above the North Pole. When it "
            "weakens or stretches, frigid Arctic air can spill south, bringing extreme cold snaps to North America, "
            "Europe or Asia."},
    {"term": "cold snap", "aka": ["cold spell"],
     "def": "A cold snap is a sudden, short spell of very cold weather, often lasting a few days. Protect pipes from "
            "freezing, bring pets inside and cover tender plants."},
    {"term": "weather forecast", "aka": ["forecast", "weather forecasting"],
     "sense": ["weather", "rain", "meteorologist", "predict", "prediction", "accurate", "tomorrow", "week",
               "forecasts", "made", "work"],
     "def": "A weather forecast is a prediction of the weather for the coming hours and days, made by meteorologists "
            "using satellites, radar, weather stations and computer models. Forecasts are usually reliable about five "
            "to seven days ahead."},
    {"term": "meteorologist",
     "def": "A meteorologist is a scientist who studies the atmosphere and weather and makes forecasts, using data from "
            "satellites, radar, weather balloons and computer models."},
    {"term": "weather watch", "aka": ["weather warning", "storm watch", "storm warning", "tornado watch",
                                      "tornado warning", "watch and warning"],
     "def": "A weather watch means conditions are right for dangerous weather, like a tornado or storm, so stay alert; "
            "a warning means it's happening or about to, so take action and get to safety right away."},
    {"term": "storm surge",
     "def": "A storm surge is a rise in sea level pushed ashore by a hurricane's strong winds and low pressure. It can "
            "flood coastal areas several meters deep and is often the deadliest part of a hurricane."},
    {"term": "flash flood", "aka": ["flash flooding"],
     "def": "A flash flood is a flood that rises within minutes or a few hours of heavy rain, a dam break or fast snow "
            "melt, often in valleys and dry riverbeds. Never drive through floodwater; just 30 cm can sweep a car "
            "away."},
    {"term": "typhoon", "aka": ["cyclone", "tropical cyclone"],
     "def": "Typhoon and cyclone are other names for a hurricane: a huge rotating tropical storm with winds of at least "
            "119 km/h. They're called typhoons in the western Pacific and cyclones in the Indian Ocean and South "
            "Pacific."},
    {"term": "nor'easter", "aka": ["noreaster", "nor easter"],
     "def": "A nor'easter is a powerful storm along the US East Coast, named for its strong northeast winds. In winter "
            "it can dump heavy snow from Washington to Boston, and it brings coastal flooding and big waves."},
    {"term": "air quality index", "aka": ["aqi", "air quality"],
     "def": "The air quality index (AQI) rates how polluted the air is, from 0 to 500. Up to 50 is good, over 100 is "
            "unhealthy for sensitive groups like people with asthma, and over 150 is unhealthy for everyone, so limit "
            "time outdoors."},
    {"term": "pollen count",
     "def": "The pollen count measures how many pollen grains are in a cubic meter of air over a day. High counts, "
            "common on warm, dry, windy days in spring, mean a rough day for hay fever sufferers."},
    {"term": "microclimate",
     "def": "A microclimate is a small area whose climate differs from its surroundings, like a sunny, sheltered "
            "garden corner, a frost pocket in a valley or a city that's warmer than nearby countryside."},
    {"term": "weather balloon",
     "def": "A weather balloon is a large helium or hydrogen balloon that carries instruments high into the atmosphere "
            "to measure temperature, humidity, pressure and wind, sending data back for forecasts."},
    {"term": "seasons of the year", "aka": ["season of the year"],
     "def": "The seasons of the year are spring, summer, autumn (fall) and winter. They happen because Earth's axis is "
            "tilted, so each hemisphere gets more direct sunlight for part of the year (summer) and less for another "
            "part (winter)."},
]
