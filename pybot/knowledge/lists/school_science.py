"""School science: matter, energy, forces, machines, light, Earth, weather, space and environment."""

LISTS = [
    # ---- physical science
    {"id": "sci.states_of_matter",
     "any": ["states of matter", "state of matter", "phases of matter", "forms of matter", "matter"],
     "not": ["does not matter", "no matter", "what is the matter"],
     "answers": ["Matter comes in three main states: solid (keeps its shape, like ice), liquid (flows and takes the "
                 "shape of its container, like water) and gas (spreads out to fill any space, like steam). Plasma, "
                 "the glowing gas in lightning and stars, is often counted as a fourth."]},
    {"id": "sci.energy_types",
     "any": ["energy", "forms of energy", "types of energy", "kinds of energy", "energy type*"],
     "not": ["renewable*", "non renewable*", "nonrenewable*", "drink*", "bill*", "efficien*", "saving*", "save",
             "tired", "level*", "boost*", "food*", "snack*", "bar", "bars", "solar panel*", "clean energy",
             "source*", "home", "house", "upgrade*"],
     "answers": ["The main forms of energy are kinetic (motion), potential (stored, like a stretched spring or "
                 "water behind a dam), thermal (heat), chemical (in food, fuel and batteries), electrical, "
                 "radiant or light, sound and nuclear energy. Energy changes from one form to another but is "
                 "never created or destroyed."]},
    {"id": "sci.renewable_energy",
     "any": ["renewable*", "clean energy", "green energy", "alternative energy", "renewable energy source*"],
     "not": ["non renewable*", "nonrenewable*", "fossil*"],
     "answers": ["The main renewable energy sources are solar, wind, hydroelectric (moving water), geothermal "
                 "(heat from inside the Earth) and biomass (plant and animal material), with tidal and wave "
                 "power growing too. They are replaced naturally, unlike coal, oil and natural gas."]},
    {"id": "sci.energy_sources",
     "any": ["sources of energy", "energy source*", "sources of power", "power source*", "ways to make electricity",
             "ways to generate electricity", "sources of electricity"],
     "not": ["renewable*", "alternative*", "clean energy", "green energy", "clean power", "green power", "food*",
             "body", "tired", "snack*", "breakfast"],
     "answers": ["The main sources of energy are fossil fuels (coal, oil and natural gas), nuclear power, and "
                 "renewables like solar, wind, hydroelectric, geothermal and biomass. Fossil fuels still supply "
                 "most of the world's energy, but solar and wind are growing fastest."]},
    {"id": "sci.nonrenewable_energy",
     "any": ["non renewable*", "nonrenewable*", "fossil fuel*"],
     "answers": ["The main non-renewable energy sources are coal, oil (petroleum), natural gas and nuclear power "
                 "from uranium. The first three are fossil fuels, formed from ancient plants and animals over "
                 "millions of years, and burning them releases carbon dioxide."]},
    {"id": "sci.forces",
     "any": ["force", "forces", "fundamental force*", "forces of nature", "forces in nature", "types of force*"],
     "not": ["air force", "police force", "workforce", "labor force", "task force", "armed forces", "join forces",
             "force field*"],
     "answers": ["Scientists count four fundamental forces: gravity, electromagnetism (which includes magnetism "
                 "and static electricity), and the strong and weak nuclear forces inside atoms. Everyday forces "
                 "like friction, air resistance, buoyancy, tension and pushes and pulls all come from these."]},
    {"id": "sci.simple_machines",
     "any": ["simple machine*", "machines"],
     "also": [["simple", "six", "6", "types of machine*", "lever*", "pulley*"]],
     "not": ["washing", "slot", "vending", "cardio", "gym", "exercise*"],
     "answers": ["There are six simple machines: the lever (a seesaw), the wheel and axle (a doorknob), the pulley "
                 "(a flagpole rope), the inclined plane or ramp, the wedge (an axe blade) and the screw (a jar lid). "
                 "Each one makes work easier by changing the size or direction of a force."]},
    {"id": "sci.levers",
     "any": ["lever*", "classes of lever*", "types of lever*"],
     "answers": ["There are three classes of lever. First class has the fulcrum in the middle (seesaw, "
                 "scissors), second class has the load in the middle (wheelbarrow, nutcracker), and third class "
                 "has the effort in the middle (tweezers, a fishing rod, your forearm)."]},
    {"id": "sci.chemical_changes",
     "any": ["chemical change*", "chemical reaction*"],
     "also": [["example*", "everyday", "some", "types", "kinds"]],
     "answers": ["Everyday examples of chemical changes are burning wood, rusting iron, baking a cake, cooking "
                 "an egg, milk going sour, fruit rotting and fireworks exploding. A new substance forms, often "
                 "with a color change, gas, heat or light, and it usually can't be undone."]},
    {"id": "sci.physical_changes",
     "any": ["physical change*"],
     "answers": ["Examples of physical changes are melting ice, boiling water, freezing juice into ice pops, "
                 "cutting paper, crushing a can, dissolving sugar in water and breaking glass. The substance "
                 "stays the same, only its shape, size or state changes."]},
    {"id": "sci.conductors",
     "any": ["conductor*", "insulator*", "conductive material*", "materials that conduct"],
     "answers": ["Good conductors of electricity are metals like copper, silver, gold and aluminum, plus "
                 "graphite and salt water. Insulators, which block electricity, include rubber, plastic, glass, "
                 "wood, ceramic and dry air, which is why wires are copper wrapped in plastic."]},
    {"id": "sci.magnetic_materials",
     "any": ["magnetic material*", "magnetic metal*", "things that are magnetic", "attracted to magnet*",
             "magnetic object*", "objects that are magnetic", "metals that are magnetic", "magnetic things"],
     "answers": ["The metals that are magnetic are iron, nickel and cobalt, and alloys that contain them like "
                 "steel. Paper clips, nails and fridge doors stick to magnets, while aluminum cans, copper "
                 "coins, gold, plastic, wood and glass do not."]},
    {"id": "sci.magnets",
     "any": ["magnet", "magnets", "types of magnet*", "kinds of magnet*"],
     "not": ["fridge magnet* for", "attracted"],
     "answers": ["The main types of magnets are permanent magnets (like fridge magnets and strong neodymium "
                 "magnets), temporary magnets (iron that is magnetic only near another magnet) and "
                 "electromagnets (a coil of wire that is magnetic only when current flows). Every magnet has a "
                 "north and a south pole."]},
    {"id": "sci.primary_colors",
     "any": ["primary colo*", "primary colour*"],
     "answers": ["The traditional primary colors in art are red, yellow and blue; mixing them gives the "
                 "secondary colors orange, green and purple. For light, like on screens, the primaries are red, "
                 "green and blue (RGB)."]},
    {"id": "sci.secondary_colors",
     "any": ["secondary colo*", "secondary colour*"],
     "answers": ["The secondary colors are orange (red plus yellow), green (yellow plus blue) and purple (blue "
                 "plus red). Mixing a primary with a secondary color next to it gives tertiary colors like "
                 "red-orange and blue-green."]},
    {"id": "sci.rainbow",
     "any": ["rainbow*", "colors of the rainbow", "colours of the rainbow", "visible spectrum", "colors of light"],
     "answers": ["A rainbow's colors run red, orange, yellow, green, blue, indigo and violet, easy to remember as "
                 "ROY G. BIV. It appears when raindrops bend sunlight and split it into its colors, so you see one "
                 "with the Sun behind you."]},
    {"id": "sci.warm_cool_colors",
     "any": ["warm colo*", "cool colo*", "warm and cool colo*", "complementary colo*"],
     "answers": ["Warm colors are red, orange and yellow, which feel energetic and cozy; cool colors are blue, "
                 "green and purple, which feel calm. Complementary colors sit opposite each other on the color "
                 "wheel, like red and green, blue and orange, or yellow and purple."]},
    {"id": "sci.light_sources",
     "any": ["source* of light", "light source*", "things that give off light", "luminous object*"],
     "answers": ["Natural light sources are the Sun, other stars, lightning, fire and glowing animals like "
                 "fireflies; man-made ones include light bulbs, candles, flashlights, lasers and screens. The "
                 "Moon isn't a light source: it reflects sunlight."]},
    {"id": "sci.sound",
     "any": ["sound*"],
     "also": [["example*", "types", "kinds", "loud", "high pitch*", "low pitch*", "sources"]],
     "not": ["music", "speaker*", "song*", "sleep*"],
     "answers": ["Sounds come from vibrations: loud ones include thunder, jet engines and fireworks, quiet ones "
                 "whispers and rustling leaves; high-pitched sounds are a whistle or a bird's song, low-pitched "
                 "ones a drum or a foghorn. Sound travels as waves through air, water and solids."]},
    {"id": "sci.elements",
     "any": ["element*", "chemical element*"],
     "also": [["chemical", "periodic table", "common", "chemistry", "examples", "noble", "metal*"]],
     "not": ["design", "art", "story", "stories", "performance"],
     "answers": ["Common chemical elements are hydrogen (H), oxygen (O), carbon (C), nitrogen (N), iron (Fe), "
                 "gold (Au), silver (Ag), copper (Cu), sodium (Na) and helium (He). The periodic table lists all "
                 "118, grouped into metals, nonmetals and noble gases like neon and argon."]},
    {"id": "sci.noble_gases",
     "any": ["noble gas*", "inert gas*"],
     "answers": ["Helium, neon, argon, krypton, xenon and radon make up the noble gases, along with man-made "
                 "oganesson. Their outer electron shells are full, so they almost never react: that's why helium is "
                 "safe in party balloons and neon glows in signs."]},
    {"id": "sci.acids_bases",
     "any": ["acid*", "base*", "alkali*"],
     "also": [["example*", "everyday", "household", "common", "and bases"]],
     "not": ["data*", "fan*", "army", "military", "base camp*", "baseball", "acid reflux"],
     "answers": ["Common acids are lemon juice and other citrus (citric acid), vinegar (acetic acid), soda, "
                 "coffee and stomach acid. Common bases are baking soda, soap, bleach, ammonia cleaners and "
                 "antacid tablets. On the pH scale acids are below 7, bases above 7 and pure water is 7."]},
    {"id": "sci.solar_system_planets",
     "any": ["planet*"],
     "not": ["dwarf planet*", "inner planet*", "outer planet*", "rocky planet*", "gas giant*", "planet earth",
             "save the planet", "for the planet", "eco"],
     "answers": ["Going out from the Sun, the eight planets are Mercury (the smallest), Venus (the hottest), Earth, "
                 "Mars (the red planet), Jupiter (the biggest), Saturn (famous for its rings), Uranus and Neptune. A "
                 "handy memory trick: My Very Educated Mother Just Served Us Noodles."]},
    {"id": "sci.inner_planets",
     "any": ["inner planet*", "rocky planet*", "terrestrial planet*"],
     "answers": ["Mercury, Venus, Earth and Mars are the inner planets: small, dense worlds of rock and metal close "
                 "to the Sun. Beyond the asteroid belt, the outer planets Jupiter, Saturn, Uranus and Neptune are "
                 "giants made mostly of gas and ice."]},
    {"id": "sci.outer_planets",
     "any": ["outer planet*", "gas giant*", "ice giant*", "giant planet*"],
     "answers": ["Jupiter, Saturn, Uranus and Neptune make up the outer planets. Jupiter and Saturn are gas giants, "
                 "mostly hydrogen and helium, while Uranus and Neptune are icy giants, and all four have rings and "
                 "dozens of moons."]},
    {"id": "sci.dwarf_planets",
     "any": ["dwarf planet*"],
     "answers": ["The five officially recognized dwarf planets are Ceres (in the asteroid belt), Pluto, Haumea, "
                 "Makemake and Eris, all but Ceres out beyond Neptune. Eris is about the same size as Pluto."]},
    {"id": "sci.moon_phases",
     "any": ["phase*", "stage*"],
     "also": [["moon", "lunar"]],
     "answers": ["The Moon cycles through eight phases about every 29.5 days: new moon (dark), waxing crescent, "
                 "first quarter (half lit), waxing gibbous, full moon (fully lit), waning gibbous, last quarter and "
                 "waning crescent. 'Waxing' means the lit part is growing, 'waning' that it is shrinking."]},
    {"id": "sci.space_objects",
     "any": ["objects in space", "things in space", "space object*", "celestial bod*", "celestial object*"],
     "answers": ["Objects in space include stars like our Sun, planets, dwarf planets, moons, asteroids, comets, "
                 "meteoroids, nebulas (clouds of gas and dust where stars form), galaxies and black holes, plus "
                 "human-made satellites and space stations."]},
    {"id": "sci.galaxies",
     "any": ["galax*"],
     "answers": ["The three main types of galaxies are spiral (like our Milky Way and Andromeda), elliptical "
                 "(smooth, oval and full of older stars) and irregular (no clear shape, like the Magellanic "
                 "Clouds). Our nearest big neighbor, Andromeda, is about 2.5 million light-years away."]},
    {"id": "sci.constellations",
     "any": ["constellation*"],
     "answers": ["Well-known constellations are Orion (with its three-star belt), Ursa Major (which contains the "
                 "Big Dipper), Ursa Minor, Cassiopeia (a W shape), Scorpius, Leo, Cygnus and the Southern Cross "
                 "in the southern sky. Orion is the easiest to spot on winter evenings."]},
    {"id": "sci.stars_types",
     "any": ["types of star*", "kinds of star*", "star type*"],
     "answers": ["Main types of stars include red dwarfs (small, cool and the most common), yellow dwarfs like "
                 "our Sun, blue giants (huge and very hot), red giants and supergiants (old stars that have "
                 "swelled up), white dwarfs (cooling cores) and neutron stars."]},
    {"id": "sci.astronauts",
     "any": ["astronaut*", "space explorer*"],
     "answers": ["Famous astronauts include Yuri Gagarin (the first human in space, 1961), Neil Armstrong and "
                 "Buzz Aldrin (first Moon landing, 1969), Valentina Tereshkova (the first woman in space), Sally "
                 "Ride (the first American woman) and Chris Hadfield, known for his videos from the ISS."]},
    # ---- Earth science
    {"id": "earth.layers",
     "any": ["layer*", "parts of the earth", "parts of earth"],
     "also": [["earth"]],
     "not": ["atmosphere", "air", "sky", "skin", "soil", "ocean"],
     "answers": ["Earth is built in four main layers: the crust (the thin rocky shell we live on), the mantle "
                 "(hot, slowly flowing rock and the thickest layer), the liquid outer core and the solid inner "
                 "core, both mostly iron and nickel. The inner core is about as hot as the surface of the Sun."]},
    {"id": "earth.atmosphere_layers",
     "any": ["layer*", "parts"],
     "also": [["atmosphere", "sky", "air"]],
     "answers": ["From the ground up, the layers of the atmosphere are the troposphere (where weather happens), "
                 "the stratosphere (home of the ozone layer), the mesosphere (where meteors burn up), the "
                 "thermosphere (where auroras form and the International Space Station orbits) and the "
                 "exosphere, which fades into space."]},
    {"id": "earth.ocean_layers",
     "any": ["layer*", "zone*"],
     "also": [["ocean*", "sea"]],
     "answers": ["The ocean's layers are the sunlight zone (top 200 m, where most sea life lives), the twilight "
                 "zone (200 to 1,000 m), the midnight zone (1,000 to 4,000 m, completely dark), the abyss and "
                 "the deep ocean trenches like the Mariana Trench, nearly 11 km down."]},
    {"id": "earth.rocks",
     "any": ["rock", "rocks", "types of rock*", "kinds of rock*", "rock type*"],
     "not": ["rock music", "rock band*", "rock and roll", "rock climbing", "rock song*", "rock star*", "rock 'n'"],
     "answers": ["There are three main types of rock: igneous (formed when magma or lava cools, like granite and "
                 "basalt), sedimentary (layers of sand, mud and shells pressed together, like sandstone and "
                 "limestone) and metamorphic (rock changed by heat and pressure, like marble and slate)."]},
    {"id": "earth.minerals",
     "any": ["mineral*", "gemstone*", "gems", "crystals"],
     "also": [["rock*", "earth", "common", "example*", "types", "kinds", "gem*", "crystal*", "geolog*"]],
     "not": ["vitamin*", "diet", "body", "health*", "water"],
     "answers": ["Common minerals include quartz (the most common in Earth's crust), feldspar, mica, calcite, "
                 "halite (rock salt), gypsum, talc and pyrite (fool's gold). Precious gemstones like diamond, "
                 "ruby, sapphire and emerald are minerals too."]},
    {"id": "earth.volcanoes",
     "any": ["volcano*", "volcanoes", "types of volcano*"],
     "not": ["experiment*", "baking soda", "science project*"],
     "answers": ["The main types of volcanoes are shield volcanoes (broad and gentle, like Mauna Loa in Hawaii), "
                 "composite or stratovolcanoes (tall, steep and explosive, like Mount Fuji and Mount St. "
                 "Helens), cinder cones (small, steep hills of ash and cinders) and lava domes."]},
    {"id": "earth.plate_boundaries",
     "any": ["plate boundar*", "boundar*", "plate movement*"],
     "also": [["plate*", "tectonic*"]],
     "answers": ["There are three main types of plate boundaries: divergent (plates pull apart, like the "
                 "Mid-Atlantic Ridge), convergent (plates collide, building mountains and volcanoes, like the "
                 "Himalayas and the Andes) and transform (plates slide past each other, like California's San "
                 "Andreas Fault)."]},
    {"id": "earth.weathering",
     "any": ["weathering", "erosion", "types of weathering", "agents of erosion"],
     "answers": ["The three types of weathering are physical or mechanical (rocks cracked by ice, heat or roots), "
                 "chemical (rocks dissolved or changed by water, acid rain and oxygen, like rust) and biological "
                 "(plants and animals breaking rock). Erosion then carries the pieces away by water, wind, ice "
                 "and gravity."]},
    {"id": "earth.natural_resources",
     "any": ["natural resource*", "earth's resource*", "resources"],
     "also": [["natural", "earth", "renewable", "planet"]],
     "answers": ["Examples of natural resources are water, air, sunlight, soil, forests and wood, minerals and "
                 "metals like iron and copper, fossil fuels (coal, oil and natural gas), wind, and fish and "
                 "wildlife. Renewable ones like sunlight, wind and forests can be replaced; non-renewable ones "
                 "like oil and coal cannot."]},
    {"id": "earth.landforms",
     "any": ["landform*", "land form*", "features of the land", "land feature*"],
     "answers": ["Common landforms are mountains, hills, plateaus, plains, valleys, canyons, deserts, islands and "
                 "peninsulas, plus coastal features like beaches, cliffs, bays and river deltas. Most are shaped "
                 "over time by plate movements, erosion and weathering."]},
    {"id": "earth.water_cycle",
     "any": ["stage*", "step*", "part*", "process*", "phase*"],
     "also": [["water cycle", "hydrologic cycle"]],
     "answers": ["The main stages of the water cycle are evaporation (the Sun heats water into vapor), "
                 "condensation (vapor cools into clouds), precipitation (rain, snow, sleet or hail) and "
                 "collection (water gathers in oceans, lakes, rivers and underground). Plants add water vapor "
                 "too, through transpiration."]},
    {"id": "earth.continents",
     "any": ["continent*"],
     "answers": ["The seven continents are Africa, Antarctica, Asia, Australia (or Oceania), Europe, North "
                 "America and South America. Asia is the largest and most populous, and Australia is the "
                 "smallest."]},
    {"id": "earth.oceans",
     "any": ["ocean", "oceans", "five oceans", "world's oceans"],
     "not": ["layer*", "zone*", "animal*", "creature*", "life", "fish", "pollut*", "plastic", "activit*", "sport*",
             "view*", "cruise*", "beach*", "resort*", "hotel*", "vacation*"],
     "answers": ["The five oceans are the Pacific (the largest and deepest), the Atlantic, the Indian, the "
                 "Southern (around Antarctica) and the Arctic (the smallest). Together they cover about 71% of "
                 "Earth's surface."]},
    {"id": "earth.largest_countries",
     "any": ["countries", "country", "nations"],
     "also": [["largest", "biggest", "by area", "by size"]],
     "not": ["populat*", "people", "economy", "economies"],
     "answers": ["By area, Russia is by far the largest country, followed by Canada, the United States, China and "
                 "Brazil, then Australia, India, Argentina, Kazakhstan and Algeria. Russia alone covers about an "
                 "eighth of the world's land."]},
    {"id": "earth.populous_countries",
     "any": ["countries", "country", "nations"],
     "also": [["populat*", "most people", "most populated", "most populous"]],
     "answers": ["India has the most people, more than 1.4 billion after passing China in 2023. China comes next, "
                 "then the United States, Indonesia and Pakistan, followed by Nigeria, Brazil and Bangladesh."]},
    {"id": "earth.rivers",
     "any": ["river*", "longest river*", "major river*"],
     "not": ["cruise*", "rafting", "fishing"],
     "answers": ["The longest rivers in the world are the Nile in Africa (about 6,650 km), the Amazon in South "
                 "America (which carries the most water), the Yangtze in China, the Mississippi-Missouri in the "
                 "US, the Yenisei in Russia and the Yellow River in China."]},
    {"id": "earth.mountains",
     "any": ["mountain range*", "mountains", "highest mountain*", "tallest mountain*", "famous mountain*"],
     "not": ["ski*", "hik*", "retreat*", "cabin*", "bike*"],
     "answers": ["Famous mountain ranges are the Himalayas (with Mount Everest, the highest peak on Earth at "
                 "8,849 m), the Andes (the longest), the Rockies, the Alps, the Appalachians, the Urals and the "
                 "Atlas Mountains. Other famous peaks are K2, Kilimanjaro, Mont Blanc and Denali."]},
    {"id": "earth.deserts",
     "any": ["desert*"],
     "not": ["dessert*", "plant*", "animal*"],
     "answers": ["The largest deserts are Antarctica and the Arctic (cold deserts), then the Sahara (the largest "
                 "hot desert), the Arabian, the Gobi, the Kalahari, Australia's Great Victoria Desert and the "
                 "Mojave in the US, home to Death Valley."]},
    {"id": "earth.desert_animals",
     "any": ["animal*", "creature*", "plant*", "wildlife"],
     "also": [["desert*"]],
     "answers": ["Desert animals include camels, fennec foxes, scorpions, rattlesnakes, roadrunners, meerkats, "
                 "jerboas and desert tortoises, and desert plants include cacti like the saguaro, agave, Joshua "
                 "trees and creosote bushes. Many sleep through the hot day and come out at night."]},
    {"id": "earth.ocean_animals",
     "any": ["animal*", "creature*", "life", "wildlife", "sea creature*"],
     "also": [["ocean*", "sea", "marine", "underwater", "coral reef*"]],
     "answers": ["Ocean animals include whales, dolphins, sharks, sea turtles, octopuses, jellyfish, starfish, "
                 "seals, crabs and clownfish, plus coral, which is an animal too. The blue whale is the largest "
                 "animal that has ever lived."]},
    {"id": "earth.rainforest_animals",
     "any": ["animal*", "creature*", "plant*", "wildlife"],
     "also": [["rainforest*", "rain forest*", "jungle*", "amazon"]],
     "answers": ["Rainforest animals include jaguars, sloths, toucans, macaws, poison dart frogs, orangutans, "
                 "gorillas, howler monkeys, anacondas and leafcutter ants. Tropical rainforests hold more than "
                 "half of all the land species on Earth."]},
    {"id": "earth.arctic_animals",
     "any": ["animal*", "creature*", "wildlife"],
     "also": [["arctic", "polar", "antarctic*", "tundra", "north pole", "south pole", "cold"]],
     "answers": ["Polar animals include polar bears, arctic foxes, walruses, seals, snowy owls, caribou and "
                 "narwhals in the Arctic, and penguins, leopard seals and orcas around Antarctica. Thick fur, "
                 "blubber and white coats help them survive the cold."]},
    # ---- weather and climate
    {"id": "weather.rainfall",
     "any": ["rainfall", "types of rain", "kinds of rain", "forms of rain"],
     "answers": ["The three main types of rainfall are convectional (the Sun heats the ground, warm moist air "
                 "rises and forms showers or thunderstorms), relief or orographic (air is forced up over "
                 "mountains and rains on the windward side) and frontal (warm air rises over cold air along a "
                 "weather front)."]},
    {"id": "weather.precipitation",
     "any": ["precipitation*"],
     "answers": ["The main types of precipitation are rain, drizzle, snow, sleet (ice pellets), freezing rain "
                 "and hail. Which one falls depends on the temperatures of the air layers between the cloud and "
                 "the ground."]},
    {"id": "weather.clouds",
     "any": ["cloud", "clouds", "types of cloud*", "kinds of cloud*", "cloud type*"],
     "not": ["cloud storage", "cloud service*", "icloud", "cloud computing", "cloud backup*", "cloud drive*"],
     "answers": ["The main types of clouds are cirrus (high, thin and wispy), cumulus (puffy fair-weather "
                 "clouds), stratus (flat gray layers that bring drizzle) and cumulonimbus (towering storm clouds "
                 "with thunder and lightning). Others, like altostratus and nimbostratus, combine these names "
                 "by height and shape."]},
    {"id": "weather.storms",
     "any": ["storm", "storms", "types of storm*", "kinds of storm*", "severe weather", "extreme weather",
             "weather event*"],
     "not": ["brainstorm*"],
     "answers": ["The main types of storms are thunderstorms (the most common, with lightning), hurricanes (called "
                 "typhoons or cyclones in other oceans), tornadoes (spinning columns of air), blizzards, hailstorms, "
                 "ice storms, dust storms and tropical storms."]},
    {"id": "weather.natural_disasters",
     "any": ["natural disaster*", "natural hazard*", "disasters"],
     "answers": ["Common natural disasters include floods (the most frequent worldwide), hurricanes and tornadoes, "
                 "earthquakes and the tsunamis they can trigger, wildfires, droughts and heat waves, volcanic "
                 "eruptions, landslides and blizzards."]},
    {"id": "weather.instruments",
     "any": ["weather instrument*", "weather tool*", "instrument*", "tools"],
     "also": [["weather", "meteorolog*", "forecast*"]],
     "answers": ["Common weather instruments are the thermometer (temperature), barometer (air pressure), "
                 "anemometer (wind speed), wind vane (wind direction), rain gauge (rainfall) and hygrometer "
                 "(humidity). Forecasters also use weather balloons, radar and satellites."]},
    {"id": "weather.climate_zones",
     "any": ["climate zone*", "climate type*", "types of climate*", "kinds of climate*", "climates",
             "climate region*"],
     "answers": ["The main climate zones are tropical (hot and wet near the equator), dry or arid (deserts), "
                 "temperate (mild with four seasons), continental (hot summers and cold winters) and polar "
                 "(very cold all year). Mountain or highland climates change with altitude."]},
    {"id": "weather.climate_factors",
     "any": ["factor*", "things that affect", "causes", "what affects"],
     "also": [["climate"]],
     "not": ["change"],
     "answers": ["The main factors that affect a place's climate are latitude (distance from the equator), "
                 "altitude, distance from the sea, ocean currents, prevailing winds and landforms like "
                 "mountains. Over long periods, greenhouse gases, the Sun's output and volcanic eruptions change "
                 "the climate too."]},
    {"id": "weather.climate_change_factors",
     "any": ["factor*", "cause*", "contributor*", "driver*"],
     "also": [["climate change", "global warming"]],
     "answers": ["The main causes of climate change are burning coal, oil and gas for electricity, transport and "
                 "industry, cutting down forests, farming (especially cattle, which release methane, and "
                 "fertilizers), and waste in landfills. These add carbon dioxide and other greenhouse gases that "
                 "trap heat."]},
    {"id": "weather.seasons",
     "any": ["four seasons", "4 seasons", "the seasons", "seasons of the year", "seasons"],
     "not": ["fashion", "colo*", "trend*", "wear", "style*", "show*", "series", "tv", "fruit*", "vegetable*",
             "produce", "sport*", "allerg*"],
     "answers": ["The four seasons are spring, summer, autumn (fall) and winter. They happen because Earth's "
                 "axis is tilted about 23.5 degrees, so each hemisphere leans toward the Sun in its summer and "
                 "away from it in winter."]},
    {"id": "weather.winter_clothing",
     "any": ["winter clothes", "winter clothing", "winter essentials", "cold weather gear", "cold weather clothes",
             "winter gear", "winter wardrobe", "clothes for cold weather", "winter outfit*"],
     "answers": ["Winter essentials are a warm insulated coat, thermal base layers, a wool or fleece sweater, a "
                 "hat that covers your ears, gloves or mittens, a scarf, wool socks and waterproof boots with "
                 "good grip. Layering lets you adjust as you go in and out."]},
    {"id": "weather.rainy_day",
     "any": ["thing* to do", "activit*", "ideas"],
     "also": [["rainy day*", "when it rains", "rainy weather", "in the rain", "rain"]],
     "not": ["rainfall", "kids", "children"],
     "answers": ["Fun rainy-day activities are a movie marathon, baking something new, board games or a jigsaw "
                 "puzzle, reading with a hot drink, visiting a museum, aquarium or indoor climbing gym, a home "
                 "spa afternoon, or finally starting a craft project."]},
    # ---- environment
    {"id": "env.pollution",
     "any": ["pollution", "types of pollution", "kinds of pollution", "pollutant*"],
     "answers": ["The main types of pollution are air pollution (from cars, factories and burning fuels), water "
                 "pollution (sewage, chemicals and plastic in rivers and oceans), soil or land pollution "
                 "(litter, pesticides, waste), noise pollution, light pollution and plastic pollution."]},
    {"id": "env.recycling",
     "any": ["recycl*", "items that can be recycled", "things that can be recycled", "recyclable*"],
     "not": ["benefit*", "advantage*", "reason*"],
     "answers": ["Items you can usually recycle are paper, cardboard, newspapers and magazines, glass bottles "
                 "and jars, aluminum and steel cans, and plastic bottles and tubs (often marked 1 and 2). Rinse "
                 "them first; plastic bags, greasy pizza boxes and broken glass usually need the trash or a "
                 "special drop-off."]},
    {"id": "env.reduce_waste",
     "any": ["ways to reduce waste", "reduce waste", "zero waste", "waste reduction", "reduce my waste",
             "less waste", "reduce plastic"],
     "answers": ["Easy ways to cut waste are carrying a reusable bag, bottle and coffee cup, buying in bulk or "
                 "with less packaging, composting food scraps, planning meals to avoid food waste, repairing or "
                 "donating things instead of tossing them, and choosing refillable products."]},
    {"id": "env.greenhouse_gases",
     "any": ["greenhouse gas*", "greenhouse gasses"],
     "answers": ["The main greenhouse gases are carbon dioxide (from burning fossil fuels), methane (from "
                 "livestock, landfills and gas leaks), nitrous oxide (from fertilizers), water vapor, and "
                 "fluorinated gases used in refrigeration. Carbon dioxide causes most of today's warming."]},
    {"id": "env.ecosystems",
     "any": ["ecosystem*", "biome*", "habitat*", "types of environment*"],
     "not": ["animal*", "creature*", "plant*", "food chain*", "food web*"],
     "answers": ["Major types of ecosystems are forests (tropical rainforest, temperate and boreal), grasslands "
                 "and savannas, deserts, tundra, freshwater (lakes, rivers and wetlands) and marine (oceans and "
                 "coral reefs). Each has plants and animals adapted to its climate."]},
    {"id": "env.endangered",
     "any": ["endangered*", "threatened species", "animals at risk", "species at risk"],
     "answers": ["Well-known endangered animals include tigers, Amur leopards, mountain gorillas, orangutans, "
                 "black rhinos, sea turtles, African forest elephants, blue whales and the vaquita, the world's "
                 "rarest porpoise. Habitat loss, poaching and climate change are the main threats."]},
    {"id": "env.eco_habits",
     "any": ["eco friendly habit*", "green habit*", "ways to help the environment", "ways to go green",
             "help the planet", "save the planet", "eco friendly", "sustainable habit*", "environmentally friendly"],
     # "eco-friendly fashion brands" wants brands (fashion.sustainable_brands), not habits
     "not": ["brand*", "fashion", "clothing", "clothes", "wardrobe"],
     "answers": ["Eco-friendly habits that make a difference are walking, cycling or taking transit, eating more "
                 "plant-based meals, cutting food waste, using reusable bags and bottles, switching to LED "
                 "bulbs, washing clothes cold, buying second-hand and recycling properly."]},
    {"id": "weather.stay_warm",
     "any": ["stay warm", "keep warm", "staying warm", "keeping warm", "stay cozy"],
     "answers": ["To stay warm, dress in layers (a thermal base, a fleece or wool middle and a windproof coat), "
                 "cover your head, hands and feet, drink warm drinks and keep moving. At home, seal drafts, close "
                 "thick curtains at night and use a heated blanket; wool socks and a hat make a surprising "
                 "difference."]},
    {"id": "weather.stay_cool",
     "any": ["stay cool", "keep cool", "staying cool", "beat the heat", "cool down"],
     "answers": ["To stay cool in hot weather, drink water often, wear loose, light-colored cotton or linen, keep "
                 "blinds closed during the day, use fans with a bowl of ice in front, take cool showers and stay "
                 "in the shade from about 11 am to 3 pm. Cold wet cloths on your wrists and neck help fast."]},
]
