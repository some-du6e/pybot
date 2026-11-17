"""Grade-school earth science asks a definition can't answer (task #15): what the layers are made of
and how hot they are, how plates move and what happens where they meet, measuring, locating and
predicting earthquakes, volcano status, how each rock type forms, dating and finding fossils, the
dinosaur era, how glaciers, rivers and deltas shape land, soil layers and types, what drives the
water cycle, how much of Earth is water, what air is made of, Earth's size, why to conserve
resources, and what climate change is doing to particular animals.

Plain "what is X" definitions are in pybot/glossary/earth_science.py. Probe messages are in
tests/probes_earth.py."""

# Asks about the planet's insides, so "core workout" and "CPU core temperature" stay out.
_INSIDE = ["core", "center of the earth", "centre of the earth", "middle of the earth", "inside the earth",
           "inside of the earth", "earth's interior", "interior of the earth", "deep inside the earth",
           "center of our planet", "centre of our planet", "earth's center", "earth's centre"]
_NOT_INSIDE = ["oven", "cook*", "meat", "chicken", "pork", "beef", "steak", "fish", "turkey", "body", "cpu*",
               "processor*", "computer", "laptop", "phone", "gpu", "workout*", "strength", "abs", "exercise*",
               "muscle*", "plank*", "apple", "reactor", "lava cake", "lava lamp", "chocolate", "candy"]
# Dinner plates, number plates and home plate, so packing and baseball asks stay out of plate tectonics.
_NOT_PLATES = ["dinner plate*", "dishes", "dish", "kitchen", "pack*", "box*", "moving house", "moving out",
               "moving day", "license plate*", "licence plate*", "number plate*", "home plate", "baseball",
               "food", "eat", "eating", "weight plate*", "barbell*", "dumbbell*", "gym", "paper plate*",
               "growth plate*", "plate armor"]
_CLIMATE = ["climate change", "global warming", "climate", "warming", "warmer", "rising temperatures",
            "heat", "hotter"]
_THREAT = ["melting", "melt*", "happening", "affect*", "endangered", "extinct*", "dying", "die", "threat*",
           "decline*", "survive", "future", "trouble", "danger*"]

ENTRIES = [
    # ---- Earth's layers ----
    {"id": "school.earth.mantle",
     "any": ["mantle"],
     "also": [["earth", "earth's", "layer", "layers", "crust", "core", "made of", "made up of", "composed",
               "consist*", "rock", "rocks", "magma", "geology", "planet", "hot", "thick*", "solid", "liquid"]],
     "not": ["fireplace", "mantel*", "mantelpiece", "mantlepiece", "lantern", "gas mantle", "decor*", "stocking*",
             "christmas", "shelf", "squid", "octopus", "snail*", "clam*", "mollusk*", "mollusc*", "garland"],
     "answers": ["Earth's mantle is a layer of hot, dense rock about 2,900 km (1,800 miles) thick, made mostly of "
                 "silicate minerals like olivine that are rich in oxygen, silicon, magnesium and iron. It's solid, "
                 "but at about 1,000 to 3,700 °C it slowly flows like very thick putty over millions of years, "
                 "which is what carries the tectonic plates around."]},
    {"id": "school.earth.crust_thickness",
     "any": ["crust"],
     "also": [["thick*", "thin*", "deep", "how far down", "made of", "made up of", "composed", "consist*",
               "contain*", "types of crust", "kinds of crust", "oceanic", "continental"]],
     "not": ["pie*", "pizza*", "bread", "tart*", "dough", "pastry", "baking", "bake", "cheesecake", "crunchy",
             "soggy", "gluten", "flaky", "quiche", "graham", "crumb*", "snow", "salt", "skin", "scalp", "eye*",
             "baby", "cradle cap", "dog", "cat", "wound", "scab*"],
     "answers": ["Earth's crust is about 5 to 10 km (3 to 6 miles) thick under the oceans and 30 to 50 km (20 to 30 "
                 "miles) under the continents, reaching about 70 km beneath big mountain ranges like the Himalayas. "
                 "Ocean crust is mostly dark, heavy basalt and continental crust is lighter, granite-like rock. "
                 "Compared with the whole planet, the crust is thinner than an apple's skin."]},
    {"id": "school.earth.core_temperature",
     "any": ["how hot", "temperature", "hottest", "how warm", "degrees", "heat"],
     "also": [_INSIDE, ["earth", "earth's", "planet", "inner", "outer"]],
     "not": _NOT_INSIDE + ["solid or liquid", "liquid or solid"],
     "answers": ["Earth's inner core is about 5,200 °C (9,400 °F), roughly as hot as the surface of the Sun. That heat "
                 "is partly left over from when the planet formed 4.5 billion years ago and partly made by "
                 "radioactive elements slowly breaking down, and it keeps the outer core molten and the mantle "
                 "slowly churning."]},
    {"id": "school.earth.core_state",
     "any": ["solid or liquid", "liquid or solid", "solid", "liquid", "molten", "melted", "lava", "made of lava"],
     "also": [_INSIDE, ["earth", "earth's", "planet", "inner", "outer"]],
     "not": _NOT_INSIDE,
     "answers": ["Earth's center is solid: the inner core is a ball of iron and nickel about 2,440 km (1,500 miles) "
                 "across, while the outer core around it is liquid metal. The inner core is the hottest part, about "
                 "5,200 °C, but the crushing pressure there squeezes the iron so hard that it can't melt. The "
                 "swirling liquid outer core is what makes Earth's magnetic field."]},
    # ---- plate tectonics ----
    {"id": "school.earth.plates_move",
     "any": ["tectonic plate*", "plates", "plate", "continents", "continent", "crust", "earth's plates"],
     "also": [["move", "moves", "moving", "movement", "movements", "drift*", "shift*", "slide", "slides", "float*"],
              ["tectonic", "earth", "earth's", "crust", "continent", "continents", "geology", "earthquake*",
               "mantle", "lithosphere", "pangaea"]],
     "not": _NOT_PLATES + ["collide*", "collision*", "crash*", "boundar*", "how many"],
     "answers": ["Tectonic plates move because the hot mantle beneath them slowly churns: rock heated by the core "
                 "rises, cools and sinks again, and these convection currents drag the plates along. Gravity helps "
                 "too, pulling the cold, heavy edges of ocean plates down into the mantle. The plates creep about 2 "
                 "to 10 cm (1 to 4 inches) a year, roughly as fast as your fingernails grow."]},
    {"id": "school.earth.plate_boundaries",
     "any": ["collide", "collides", "colliding", "collision", "crash*", "push together", "pushed together",
             "push against", "meet", "meets", "pull apart", "pulls apart", "move apart", "moving apart",
             "spread apart", "slide past", "rub", "rubs", "grind", "boundar*", "converge*", "diverge*",
             "come together", "bump", "edges of plates", "plate edges"],
     "also": [["plate", "plates", "tectonic"]],
     "not": _NOT_PLATES,
     "answers": ["It depends on how the plates meet. When an ocean plate hits a continent, the heavier ocean plate "
                 "dives underneath and melts, building volcanoes like the Andes; when two continents collide, the "
                 "crust crumples up into mountains like the Himalayas. Plates pulling apart open rift valleys and "
                 "new ocean floor, and plates grinding past each other cause earthquakes, as on California's San "
                 "Andreas Fault."]},
    {"id": "school.earth.plate_count",
     "any": ["how many", "major plates", "main plates", "major tectonic plates", "main tectonic plates",
             "names of the tectonic plates", "name the tectonic plates", "list of tectonic plates"],
     "also": [["tectonic plate*", "plates", "major plates"], ["tectonic", "earth", "earth's", "crust", "world",
                                                              "major", "geology"]],
     "not": _NOT_PLATES,
     "answers": ["Earth's outer shell is broken into seven major tectonic plates: the Pacific, North American, South "
                 "American, Eurasian, African, Antarctic and Indo-Australian plates. Counting medium-sized ones like "
                 "the Nazca, Caribbean, Arabian and Philippine plates there are about 15, plus dozens of tiny "
                 "microplates. The Pacific Plate is the biggest."]},
    # ---- earthquakes ----
    {"id": "school.earth.quake_measure",
     "any": ["measure*", "measuring", "scale", "scales", "magnitude", "how strong", "strength", "record*",
             "detect*", "rate", "rated", "size of an earthquake", "how big"],
     "also": [["earthquake*", "quake*", "seismic"]],
     "not": ["safety", "safe", "prepare*", "kit", "insurance", "richter scale", "biggest", "largest",
             "strongest", "worst", "deadliest"],
     "answers": ["Scientists measure earthquakes with seismometers, which record the ground's shaking as a wavy line "
                 "called a seismogram. A quake's size is given as a magnitude, today on the moment magnitude scale "
                 "that replaced the Richter scale: each step up means about 32 times more energy. The Mercalli scale "
                 "rates how strongly the shaking was felt and how much damage it did."]},
    {"id": "school.earth.quakes_where",
     "any": ["where do most earthquakes", "where do earthquakes", "where are earthquakes", "where earthquakes",
             "where most earthquakes", "most earthquakes", "earthquakes most common", "earthquakes are most common",
             "where do volcanoes", "where are volcanoes", "where are most volcanoes", "where most volcanoes",
             "volcanoes found", "most volcanoes", "earthquake prone", "where do most volcanoes",
             "earthquakes happen most", "earthquakes occur most"],
     "not": ["safe", "safety", "prepare*", "kit", "what do i do", "what should i do"],
     "answers": ["Most earthquakes and volcanoes happen along the edges of tectonic plates, where they grind, collide "
                 "or pull apart. About 80% of the world's biggest quakes strike around the Ring of Fire, the belt "
                 "circling the Pacific Ocean through Japan, Indonesia, New Zealand, Chile and California, and "
                 "another belt runs from the Mediterranean through Turkey and Iran to the Himalayas."]},
    {"id": "school.earth.quake_predict",
     "any": ["predict*", "forecast*", "know when", "warn*", "warning", "tell when", "early warning", "see coming",
             "foresee"],
     "also": [["earthquake*", "quake*"]],
     "not": ["kit", "prepare*", "insurance", "dog", "dogs", "cat", "cats", "animals"],
     "answers": ["Not yet: no one can predict exactly when and where an earthquake will strike. Scientists can map "
                 "active faults and give the odds of a big quake in an area over the next few decades, and "
                 "early-warning systems detect the first fast waves and send alerts seconds to a minute before the "
                 "strong shaking arrives, long enough to stop trains and take cover."]},
    # ---- volcanoes ----
    {"id": "school.earth.volcano_predict",
     "any": ["predict*", "forecast*", "know when", "warn*", "warning", "tell when", "signs", "about to erupt",
             "going to erupt"],
     "also": [["volcano", "volcanoes", "volcanic", "eruption*", "erupt*"]],
     "not": ["kit", "insurance"],
     "answers": ["Often, though not to the exact day. Rising magma sets off swarms of small earthquakes, makes the "
                 "ground swell and pushes out more gases like sulfur dioxide, so scientists watch volcanoes with "
                 "seismometers, GPS, satellites and gas sensors. Those signs let them warn people in time before "
                 "Mount Pinatubo in the Philippines erupted in 1991."]},
    {"id": "school.earth.volcano_status",
     "any": ["dormant", "extinct", "active", "inactive", "asleep", "sleeping"],
     "also": [["volcano", "volcanoes", "volcanic"]],
     "not": ["most active", "biggest", "largest", "tallest", "highest", "famous", "visit*", "hike*", "tour*",
             "trip", "pet", "dog", "cat"],
     "answers": ["An active volcano has erupted in roughly the last 10,000 years and could erupt again, like Kilauea "
                 "in Hawaii or Mount Etna in Italy. A dormant volcano hasn't erupted in a very long time but still "
                 "could, like Mount Kilimanjaro. An extinct volcano has lost its supply of magma and isn't expected "
                 "to ever erupt again, like Arthur's Seat in Edinburgh."]},
    # ---- rocks ----
    {"id": "school.earth.igneous_form",
     "any": ["igneous"],
     "also": [["form", "forms", "formed", "forming", "formation", "made", "make", "creat*", "how", "where",
               "come from"]],
     "not": ["sedimentary", "metamorphic", "rock cycle", "three types", "3 types", "three main", "example*"],
     "answers": ["Igneous rocks form when melted rock cools and hardens. Magma that cools slowly deep underground "
                 "grows big crystals and makes coarse rocks like granite, while lava that cools quickly at the "
                 "surface makes fine-grained basalt, glassy obsidian or bubbly pumice. The name comes from the Latin "
                 "word for fire."]},
    {"id": "school.earth.sedimentary_form",
     "any": ["sedimentary"],
     "also": [["form", "forms", "formed", "forming", "formation", "made", "make", "creat*", "how", "where",
               "come from"]],
     "not": ["igneous", "metamorphic", "rock cycle", "three types", "3 types", "three main", "example*"],
     "answers": ["Sedimentary rocks form from bits of sand, mud, pebbles and shells that settle in layers, often at "
                 "the bottom of lakes and seas. Over thousands to millions of years the weight of new layers presses "
                 "the older ones together and minerals cement the grains into rock like sandstone, shale or "
                 "limestone, which is why most fossils are found in these rocks."]},
    {"id": "school.earth.metamorphic_form",
     "any": ["metamorphic"],
     "also": [["form", "forms", "formed", "forming", "formation", "made", "make", "creat*", "how", "where",
               "come from"]],
     "not": ["igneous", "sedimentary", "rock cycle", "three types", "3 types", "three main", "example*"],
     "answers": ["Metamorphic rocks form when an existing rock is buried deep underground or squeezed where tectonic "
                 "plates collide, and intense heat and pressure change its minerals without melting it. Limestone "
                 "turns into marble, shale into slate and sandstone into quartzite, and the pressure often lines the "
                 "minerals up in bands or flat layers."]},
    {"id": "school.earth.igneous_examples",
     "any": ["igneous"],
     "also": [["example*", "types of", "kinds of", "list", "name some", "name a few", "common"]],
     "not": ["sedimentary", "metamorphic", "rock cycle"],
     "answers": ["Common igneous rocks include granite, basalt, obsidian, pumice, gabbro, diorite and andesite. "
                 "Granite and gabbro cooled slowly underground and have big crystals you can see, while basalt, "
                 "obsidian and pumice cooled quickly from lava at the surface, so their grains are tiny or glassy."]},
    {"id": "school.earth.sedimentary_examples",
     "any": ["sedimentary"],
     "also": [["example*", "types of", "kinds of", "list", "name some", "name a few", "common"]],
     "not": ["igneous", "metamorphic", "rock cycle"],
     "answers": ["Common sedimentary rocks include sandstone (cemented sand), shale (pressed mud), limestone (mostly "
                 "from shells and coral), conglomerate (rounded pebbles stuck together), chalk, rock salt and coal. "
                 "They form in layers, and they're where most fossils are found."]},
    {"id": "school.earth.metamorphic_examples",
     "any": ["metamorphic"],
     "also": [["example*", "types of", "kinds of", "list", "name some", "name a few", "common"]],
     "not": ["igneous", "sedimentary", "rock cycle"],
     "answers": ["Common metamorphic rocks include marble (changed from limestone), slate (from shale), quartzite "
                 "(from sandstone), schist and gneiss, which forms from granite and has light and dark bands. Each "
                 "one started as another rock and was changed by heat and pressure deep underground."]},
    {"id": "school.earth.granite",
     "any": ["granite"],
     "also": [["made of", "made up of", "composed", "consist*", "contain*", "mineral*", "form", "formed", "forms",
               "made", "what kind of rock", "type of rock", "igneous"]],
     "not": ["countertop*", "counter*", "kitchen", "clean*", "seal*", "stain*", "polish*", "worktop*", "tile*",
             "pan", "pans", "cookware", "floor*", "headstone*", "price", "cost"],
     "answers": ["Granite is made mostly of three minerals you can see as speckles: pink or white feldspar, glassy "
                 "gray quartz and black flakes of mica or hornblende. It's an igneous rock that forms when magma "
                 "cools slowly deep underground, which gives the crystals time to grow big."]},
    {"id": "school.earth.pumice",
     "any": ["pumice"],
     "also": [["float*", "light", "lightweight", "holes", "bubbles", "sink", "water", "form*", "made"]],
     "not": ["foot", "feet", "callus*", "heel*", "pedicure", "skin"],
     "answers": ["Pumice floats because it's full of tiny holes. It forms when frothy, gas-filled lava blasts out of "
                 "a volcano and cools so fast that the gas bubbles get trapped in the rock, so it's mostly air and "
                 "lighter than water. Rafts of floating pumice from undersea eruptions can drift across oceans for "
                 "months."]},
    # ---- fossils and geologic time ----
    {"id": "school.earth.fossil_age",
     "any": ["how old", "age of", "date", "dating", "dated", "dates", "how do scientists know",
             "how do we know", "how long ago"],
     "also": [["fossil", "fossils", "dinosaur bone*", "bones", "rock layer*"]],
     "not": ["date night", "dating app*", "relationship", "boyfriend", "girlfriend", "how old is the earth",
             "how old is earth", "fossil fuel*", "make a fossil", "make fossils"],
     "answers": ["Scientists date fossils in two ways. Relative dating uses rock layers: deeper layers are usually "
                 "older, so a fossil's layer shows whether it's older or younger than others. Absolute dating "
                 "measures radioactive elements in volcanic ash layers above and below the fossil, which decay at a "
                 "steady rate like a clock; carbon-14 dating only works for remains younger than about 50,000 "
                 "years."]},
    {"id": "school.earth.fossil_types",
     "any": ["types of fossil*", "kinds of fossil*", "different fossil*", "fossil types", "type of fossil*",
             "kind of fossil*", "ways fossils", "categories of fossil*", "different types of fossil*"],
     "not": ["fossil fuel*"],
     "answers": ["The main types of fossils are body fossils (bones, teeth and shells), molds (an imprint left in "
                 "rock after the remains dissolve), casts (a mold later filled with minerals), trace fossils "
                 "(footprints, burrows and droppings), petrified fossils (wood or bone turned to stone), and whole "
                 "creatures preserved in amber, ice or tar."]},
    {"id": "school.earth.fossils_found",
     "any": ["where"],
     "also": [["fossil", "fossils"], ["find", "found", "look", "located", "dig", "hunt*", "discover*"]],
     "not": ["fossil fuel*", "oil", "coal", "gas"],
     "answers": ["Fossils are usually found in sedimentary rocks like limestone, sandstone and shale, which formed "
                 "from mud and sand that buried living things quickly. The best spots are where erosion exposes old "
                 "rock layers, like cliffs, quarries, riverbanks, beaches and badlands; famous fossil beds include "
                 "England's Jurassic Coast, Dinosaur Provincial Park in Canada and the Gobi Desert."]},
    {"id": "school.earth.dinosaur_era",
     "any": ["era", "period", "time period", "geologic", "geological", "mesozoic", "jurassic", "triassic",
             "cretaceous"],
     "also": [["dinosaur", "dinosaurs"]],
     "not": ["movie*", "film*", "park", "world", "toy*", "game*", "museum", "extinct*", "die out", "died out",
             "asteroid"],
     "answers": ["Dinosaurs lived in the Mesozoic Era, from about 252 to 66 million years ago, which has three "
                 "periods: the Triassic, when the first dinosaurs appeared, the Jurassic, the age of giants like "
                 "Brachiosaurus and Stegosaurus, and the Cretaceous, home to T. rex and Triceratops. It ended when an "
                 "asteroid hit near Mexico 66 million years ago."]},
    # ---- shaping the land ----
    {"id": "school.earth.glaciers_shape",
     "any": ["glacier", "glaciers", "ice sheet*", "glaciation"],
     "also": [["shape*", "change*", "carve*", "carving", "landform*", "affect*", "erode*", "erosion", "the land",
               "landscape*", "valley*", "leave behind", "left behind", "moraine*"]],
     "not": ["melting", "melt*", "climate change", "global warming", "warming", "national park", "visit*", "hike*",
             "trip", "tour*", "form", "formed", "forms"],
     "answers": ["Glaciers act like giant, slow bulldozers. As they creep downhill, they pluck up rocks and grind the "
                 "ground beneath them, carving steep U-shaped valleys, sharp peaks and bowl-shaped hollows called "
                 "cirques. When they melt they leave piles of rock called moraines, and the hollows they scooped out "
                 "fill with water to make lakes like the Great Lakes."]},
    {"id": "school.earth.delta_form",
     "any": ["delta", "deltas"],
     "also": [["form", "forms", "formed", "made", "creat*", "how", "build*", "come from"],
              ["river", "rivers", "sediment*", "sea", "land", "nile", "mississippi", "mouth"]],
     "not": ["airline*", "flight*", "delta air*", "faucet*", "variant", "covid", "greek", "force", "sorority"],
     "answers": ["A river delta forms where a river flows into a calm sea or lake, slows down and drops the sand, "
                 "silt and mud it was carrying. Over thousands of years those sediments pile up into flat, fertile "
                 "land that often fans out in a triangle like the Greek letter delta, as with the Nile Delta in "
                 "Egypt or the Mississippi Delta."]},
    {"id": "school.earth.valley_form",
     "any": ["valley", "valleys"],
     "also": [["form", "forms", "formed", "forming", "made", "creat*", "carve*", "carved", "how", "come from"]],
     "not": ["silicon valley", "napa", "visit*", "trip", "tour*", "wine*", "uncanny", "girl", "lily"],
     "answers": ["Most valleys are carved by rivers, which cut down through rock over thousands to millions of years "
                 "and wear the sides into a V shape. Glaciers grinding through river valleys scoop them into wide U "
                 "shapes, as in Yosemite, and rift valleys form where the crust pulls apart and sinks, like East "
                 "Africa's Great Rift Valley."]},
    {"id": "school.earth.geology_ecosystems",
     "any": ["geology", "geological", "geologic", "rocks", "landforms", "landform", "rock types"],
     "also": [["ecosystem*", "habitat*", "living things", "wildlife", "plants", "animals", "life",
               "biodiversity", "environment"],
              ["impact*", "affect*", "effect*", "influence*", "shape*", "role", "relationship", "connect*", "link*",
               "important", "matter*", "how does", "how do", "why"]],
     "not": ["pet rock*", "aquarium", "fish tank", "garden rock*", "rock garden*", "music", "band*"],
     "answers": ["Geology sets the stage for every ecosystem. The rock underneath decides what soil forms and which "
                 "nutrients plants get, landforms like mountains, valleys and canyons create different habitats and "
                 "local climates, and volcanoes and moving plates build new land and islands. That's why a limestone "
                 "hillside, a volcanic island and a granite mountain each support different plants and animals."]},
    # ---- soil ----
    {"id": "school.soil.layers",
     "any": ["layers of soil", "soil layers", "soil layer", "soil horizon*", "layer of soil", "layers of the soil",
             "soil profile", "layers in soil", "layers in the soil", "topsoil and subsoil", "soil has layers"],
     "also": [["soil", "dirt", "ground", "earth", "topsoil"]],
     "answers": ["Soil has layers called horizons. On top is a thin layer of fallen leaves and rotting plants, then "
                 "dark, crumbly topsoil full of humus, roots, worms and microbes, where most plants grow. Below that "
                 "is subsoil, paler and richer in clay and minerals washed down from above, then broken chunks of "
                 "weathered rock, and at the bottom solid bedrock."]},
    {"id": "school.soil.types",
     "any": ["types of soil", "kinds of soil", "soil types", "type of soil", "kind of soil", "different soils",
             "different soil", "main soils", "soil textures", "sand silt and clay", "sand silt clay"],
     "not": ["for my", "best soil for", "best for", "should i", "buy", "potting", "succulent*", "cactus", "orchid*",
             "tomato*", "lawn", "grass", "raised bed*", "garden bed*", "container*", "pot", "pots", "houseplant*",
             "indoor", "use for", "need for"],
     "answers": ["The three main types of soil are sand, with big gritty grains that drain fast, silt, which feels "
                 "smooth and floury, and clay, with tiny sticky particles that hold lots of water. Most soils are a "
                 "mix, and loam, roughly 40% sand, 40% silt and 20% clay, is the best for growing plants because it "
                 "holds water and nutrients but still drains well."]},
    {"id": "school.climate.tundra",
     "any": ["tundra"],
     "also": [["like", "climate", "weather", "cold", "temperature*", "describe", "characteristic*", "features",
               "where", "located", "found", "biome", "grow", "plants", "trees", "permafrost"]],
     "not": ["animals", "animal", "food chain", "food web", "adapt*", "toyota", "truck"],
     "answers": ["The tundra is a cold, treeless plain in the far north of Alaska, Canada, Scandinavia and Siberia, "
                 "and high on mountains. Winters are long, dark and far below freezing and summers last only 6 to 10 "
                 "weeks, and a layer of permanently frozen ground called permafrost stops trees from rooting, so "
                 "only mosses, lichens, grasses and low shrubs grow there."]},
    # ---- water and air ----
    {"id": "school.water.cycle_driver",
     "any": ["drive*", "driving", "power*", "energy", "fuel*", "makes the water cycle", "keeps the water cycle",
             "starts the water cycle", "main source", "engine", "sun", "the sun's", "gravity", "role of the sun",
             "what makes the water"],
     "also": [["water cycle", "hydrologic cycle", "hydrological cycle"]],
     "answers": ["The Sun drives the water cycle. Its heat evaporates water from oceans, lakes, soil and plant leaves, "
                 "lifting it into the air as vapor, and gravity does the rest, pulling condensed water back down as "
                 "rain and snow and making it flow downhill through rivers and underground back to the sea."]},
    {"id": "school.earth.water_coverage",
     "any": ["covered by water", "covered in water", "covered with water", "percent of the earth",
             "percentage of the earth", "percent of earth", "percentage of earth", "much of the earth",
             "much of earth", "much of the planet", "much water is on earth", "much water on earth",
             "much water does the earth", "how much water", "earth is water", "earth is covered", "planet covered",
             "surface is water", "of the earth's surface", "of earth's surface", "fresh water on earth",
             "freshwater on earth", "earth is land", "much land", "covered by oceans", "covered by ocean"],
     "also": [["earth", "earth's", "planet", "world", "world's", "ocean*", "surface", "globe"]],
     "not": ["drink*", "should i", "per day", "a day", "daily", "plant*", "garden", "cook*", "rice", "pasta",
             "bath", "shower", "bill", "dog", "cat", "body", "my", "flood*", "sea level*"],
     "answers": ["About 71% of Earth's surface is covered by water, and the other 29% is land. About 97% of all that "
                 "water is the salty ocean; only about 3% is fresh, and most of it is frozen in ice caps and glaciers "
                 "or hidden underground, so less than 1% is in the lakes and rivers we can easily use."]},
    {"id": "school.earth.air_made_of",
     "any": ["atmosphere made of", "atmosphere is made", "atmosphere made up", "atmosphere composed",
             "atmosphere consist*", "atmosphere contain*", "composition of the atmosphere", "composition of air",
             "gases in the atmosphere", "gases in the air", "gases make up", "gas in the air", "air made of",
             "air is made", "air made up", "air composed", "air consist*", "what is in the air", "air contain*",
             "main gas in", "most common gas", "most of the air", "percent oxygen", "how much oxygen",
             "percentage of oxygen", "how much nitrogen", "gases are in the air", "gases are in the atmosphere"],
     "not": ["pollution", "polluted", "purifier*", "quality", "conditioner*", "fryer*", "tire*", "tyre*",
             "balloon*", "car", "fart*", "stomach", "lungs", "blood", "tank", "scuba", "mars", "venus", "jupiter",
             "moon", "greenhouse", "warming", "climate", "plane", "room", "house", "home", "pump"],
     "answers": ["Earth's air is about 78% nitrogen and 21% oxygen. The last 1% is mostly argon, plus tiny amounts of "
                 "carbon dioxide (about 0.04%), neon, helium and methane, and a varying bit of water vapor. Gravity "
                 "holds it on, and it thins out with height: half of all the air is in the lowest 5.5 km (3.4 "
                 "miles)."]},
    {"id": "school.earth.size",
     "any": ["how big is the earth", "how big is earth", "size of the earth", "size of earth", "earth's size",
             "how large is the earth", "how large is earth", "diameter of the earth", "diameter of earth",
             "earth's diameter", "circumference of the earth", "circumference of earth", "earth's circumference",
             "how wide is the earth", "how wide is earth", "how big the earth is", "how heavy is the earth",
             "how much does the earth weigh", "mass of the earth", "earth's mass", "weight of the earth",
             "how far around the earth", "distance around the earth"],
     "not": ["fly around", "flight", "travel around", "trip", "sail", "walk around", "drive around", "80 days",
             "how long", "compared to the sun", "compared to jupiter"],
     "answers": ["Earth is about 12,742 km (7,918 miles) across and about 40,075 km (24,901 miles) around the equator. "
                 "It's the biggest of the four rocky planets, though Jupiter is about 11 times wider, and it weighs "
                 "about 6 trillion trillion kilograms."]},
    # ---- resources ----
    {"id": "school.earth.conserve_why",
     "any": ["important to conserve", "why conserve", "why should we conserve", "why do we need to conserve",
             "why do we conserve", "importance of conserv*", "why is conserving", "why is conservation",
             "why should we save", "important to save natural", "important to protect natural",
             "why protect natural", "why should we protect natural", "conserve natural resources",
             "conserving natural resources", "conservation of natural resources", "save natural resources",
             "protect natural resources", "conserve resources", "conserving resources"],
     "also": [["why", "important", "importance", "matter", "matters", "need", "benefit*", "reason*"]],
     "answers": ["Because many resources are limited or slow to replace. Coal, oil, gas and metals took millions of "
                 "years to form and will run out, and even renewable ones like fresh water, forests, soil and fish "
                 "disappear when we use them faster than nature restores them. Using less also means less pollution "
                 "and fewer greenhouse gases, and it protects the habitats plants and animals depend on."]},
    # ---- climate change and particular animals ----
    {"id": "school.climate.polar_bears",
     "any": ["polar bear", "polar bears"],
     "also": [_CLIMATE + _THREAT + ["ice", "sea ice", "starving", "thin", "hungry"]],
     "not": ["zoo", "movie", "documentary", "toy", "stuffed", "costume", "plush", "drawing", "cartoon", "draw"],
     "weight": 0.05,
     "answers": ["Polar bears are losing the sea ice they hunt from. They catch seals at holes and edges in the Arctic "
                 "ice, and as the climate warms the ice melts earlier in spring and freezes later in autumn, so the "
                 "bears spend longer stranded on land with little to eat. Many are thinner and raise fewer cubs, and "
                 "the western Hudson Bay population has shrunk by about 30% since the 1980s."]},
    {"id": "school.climate.coral_reefs",
     "any": ["coral", "corals", "coral reef*", "reef", "reefs", "great barrier reef"],
     "also": [_CLIMATE + _THREAT + ["bleach*", "acid*"]],
     "not": ["aquarium", "fish tank", "tank", "snorkel*", "dive", "diving", "visit*", "trip", "travel", "vacation",
             "holiday", "sunscreen", "color", "colour", "paint*", "dress", "lipstick", "nail*", "makeup", "decor*",
             "wedding", "outfit"],
     "weight": 0.05,
     "answers": ["Warmer oceans are bleaching coral reefs. When the water stays even 1 °C above normal for weeks, "
                 "corals push out the colorful algae living in them, which feed them, and turn white; if the heat "
                 "lasts, they starve and die. The Great Barrier Reef has had several mass bleachings since 2016, and "
                 "the ocean is also turning more acidic as it soaks up carbon dioxide, which makes it harder for "
                 "corals to build their skeletons."]},
    {"id": "school.climate.penguins",
     "any": ["penguin", "penguins"],
     "also": [_CLIMATE + _THREAT + ["ice", "sea ice"]],
     "not": ["zoo", "movie", "film", "batman", "pittsburgh", "hockey", "nhl", "linux", "book*", "toy*", "pet",
             "aquarium", "madagascar", "happy feet"],
     "weight": 0.05,
     "answers": ["It's hitting penguins that depend on sea ice hardest. Emperor and Adélie penguins in Antarctica "
                 "breed on the ice and eat krill that live under it, so as warming shrinks the ice, some colonies are "
                 "failing; in 2022 thousands of emperor chicks drowned when the ice broke up before they grew "
                 "waterproof feathers. Warmer seas also push the fish and krill penguins eat farther away."]},
    {"id": "school.climate.sea_turtles",
     "any": ["sea turtle", "sea turtles", "turtle", "turtles"],
     "also": [_CLIMATE + _THREAT + ["sand", "nest*", "beach*"]],
     "not": ["pet", "pets", "tank", "aquarium", "ninja", "toy*", "feed*", "my turtle", "tortoise", "shell rot"],
     "weight": 0.05,
     "answers": ["Warming threatens sea turtles in a surprising way: the temperature of the sand decides whether eggs "
                 "hatch male or female, and hotter nests make mostly females, so some beaches now produce almost no "
                 "males. Rising seas and stronger storms also wash away nesting beaches, and warmer water damages the "
                 "coral reefs and seagrass many turtles feed in."]},
]
