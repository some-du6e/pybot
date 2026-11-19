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
     "answers": ["The mantle is mostly hot, dense silicate rock, minerals such as olivine packed with oxygen, silicon, "
                 "magnesium and iron. This layer reaches some 2,900 km down and holds most of the planet's volume, and "
                 "although it's solid, its rock is hot enough (roughly 1,000 to 3,700 °C) to creep like thick putty "
                 "over millions of years, which is what carries the tectonic plates."]},
    {"id": "school.earth.crust_thickness",
     "any": ["crust"],
     "also": [["thick*", "thin*", "deep", "how far down", "made of", "made up of", "composed", "consist*",
               "contain*", "types of crust", "kinds of crust", "oceanic", "continental"]],
     "not": ["pie*", "pizza*", "bread", "tart*", "dough", "pastry", "baking", "bake", "cheesecake", "crunchy",
             "soggy", "gluten", "flaky", "quiche", "graham", "crumb*", "snow", "salt", "skin", "scalp", "eye*",
             "baby", "cradle cap", "dog", "cat", "wound", "scab*"],
     "answers": ["It depends where you stand. Under the oceans the crust is thin, only 5 to 10 km, while under the "
                 "continents it averages 30 to 50 km and reaches about 70 km beneath ranges like the Himalayas. Ocean "
                 "crust is mostly heavy, dark basalt and continental crust is lighter, granite-like rock; next to the "
                 "whole planet, the crust is thinner than an apple's skin."]},
    {"id": "school.earth.core_temperature",
     "any": ["how hot", "temperature", "hottest", "how warm", "degrees", "heat"],
     "also": [_INSIDE, ["earth", "earth's", "planet", "inner", "outer"]],
     "not": _NOT_INSIDE + ["solid or liquid", "liquid or solid"],
     "answers": ["Earth's center is roughly 5,200 degrees Celsius (over 9,000 °F), close to the temperature of the "
                 "Sun's surface. Some of that heat is left over from the planet's birth 4.5 billion years ago and the "
                 "rest comes from radioactive elements slowly decaying, and it keeps the outer core molten and the "
                 "mantle slowly churning."]},
    {"id": "school.earth.core_state",
     "any": ["solid or liquid", "liquid or solid", "solid", "liquid", "molten", "melted", "lava", "made of lava"],
     "also": [_INSIDE, ["earth", "earth's", "planet", "inner", "outer"]],
     "not": _NOT_INSIDE,
     "answers": ["The very center is solid. The inner core, a ball of iron and nickel some 2,400 km wide, is wrapped "
                 "in an outer core of liquid metal. The inner core is actually the hottest part, but the crushing "
                 "pressure down there squeezes the iron so hard that it can't melt, and the swirling liquid outer core "
                 "is what makes Earth's magnetic field."]},
    # ---- plate tectonics ----
    {"id": "school.earth.plates_move",
     "any": ["tectonic plate*", "plates", "plate", "continents", "continent", "crust", "earth's plates"],
     "also": [["move", "moves", "moving", "movement", "movements", "drift*", "shift*", "slide", "slides", "float*"],
              ["tectonic", "earth", "earth's", "crust", "continent", "continents", "geology", "earthquake*",
               "mantle", "lithosphere", "pangaea"]],
     "not": _NOT_PLATES + ["collide*", "collision*", "crash*", "boundar*", "how many"],
     "answers": ["The plates ride on the mantle, which churns very slowly: rock warmed near the core rises, cools and "
                 "sinks again, and these convection currents drag the plates along. Gravity helps too, as the cold, "
                 "heavy edges of ocean plates sink back into the mantle and pull the rest behind them. The plates "
                 "creep a few centimeters a year, about the speed your fingernails grow."]},
    {"id": "school.earth.plate_boundaries",
     "any": ["collide", "collides", "colliding", "collision", "crash*", "push together", "pushed together",
             "push against", "meet", "meets", "pull apart", "pulls apart", "move apart", "moving apart",
             "spread apart", "slide past", "rub", "rubs", "grind", "boundar*", "converge*", "diverge*",
             "come together", "bump", "edges of plates", "plate edges"],
     "also": [["plate", "plates", "tectonic"]],
     "not": _NOT_PLATES,
     "answers": ["It depends on how they meet. Where an ocean plate runs into a continent, the heavier ocean plate "
                 "dives underneath and melts, feeding volcanoes like the Andes; where two continents push together, "
                 "the crust crumples into mountains like the Himalayas. Plates pulling apart open rift valleys and new "
                 "seafloor, and plates grinding sideways past each other set off earthquakes, as on California's San "
                 "Andreas Fault."]},
    {"id": "school.earth.plate_count",
     "any": ["how many", "major plates", "main plates", "major tectonic plates", "main tectonic plates",
             "names of the tectonic plates", "name the tectonic plates", "list of tectonic plates"],
     "also": [["tectonic plate*", "plates", "major plates"], ["tectonic", "earth", "earth's", "crust", "world",
                                                              "major", "geology"]],
     "not": _NOT_PLATES,
     "answers": ["There are seven big ones: the Pacific (the largest), Eurasian, African, Antarctic, Indo-Australian, "
                 "North American and South American plates. Add medium-sized plates like the Nazca, Arabian, Caribbean "
                 "and Philippine and you get about 15, plus dozens of tiny microplates."]},
    # ---- earthquakes ----
    {"id": "school.earth.quake_measure",
     "any": ["measure*", "measuring", "scale", "scales", "magnitude", "how strong", "strength", "record*",
             "detect*", "rate", "rated", "size of an earthquake", "how big"],
     "also": [["earthquake*", "quake*", "seismic"]],
     "not": ["safety", "safe", "prepare*", "kit", "insurance", "richter scale", "biggest", "largest",
             "strongest", "worst", "deadliest"],
     "answers": ["With instruments called seismometers, or seismographs, which sense the ground shaking and trace it "
                 "as a wavy line called a seismogram. From those readings scientists work out the quake's magnitude, "
                 "now on the moment magnitude scale that took over from the Richter scale, where each step up means "
                 "about 32 times more energy. A separate scale, the Mercalli scale, rates how strong the shaking felt "
                 "and the damage it caused."]},
    {"id": "school.earth.quakes_where",
     "any": ["where do most earthquakes", "where do earthquakes", "where are earthquakes", "where earthquakes",
             "where most earthquakes", "most earthquakes", "earthquakes most common", "earthquakes are most common",
             "where do volcanoes", "where are volcanoes", "where are most volcanoes", "where most volcanoes",
             "volcanoes found", "most volcanoes", "earthquake prone", "where do most volcanoes",
             "earthquakes happen most", "earthquakes occur most"],
     "not": ["safe", "safety", "prepare*", "kit", "what do i do", "what should i do"],
     "answers": ["Mostly along the edges of tectonic plates, where they grind, collide or pull apart, and above all "
                 "around the Ring of Fire, the belt circling the Pacific through Japan, Indonesia, New Zealand, Chile "
                 "and California, which gets most of the world's big quakes and volcanoes. A second belt stretches "
                 "from the Mediterranean through Turkey and Iran to the Himalayas."]},
    {"id": "school.earth.quake_predict",
     "any": ["predict*", "forecast*", "know when", "warn*", "warning", "tell when", "early warning", "see coming",
             "foresee"],
     "also": [["earthquake*", "quake*"]],
     "not": ["kit", "prepare*", "insurance", "dog", "dogs", "cat", "cats", "animals"],
     "answers": ["Not reliably: nobody can name the day or the place of the next big quake ahead of time. What "
                 "scientists can do is map active faults and estimate the odds of a strong quake in a region over the "
                 "coming decades, and early-warning systems catch the first fast waves and send alerts seconds to a "
                 "minute before the worst shaking arrives, enough time to stop trains and take cover."]},
    # ---- volcanoes ----
    {"id": "school.earth.volcano_predict",
     "any": ["predict*", "forecast*", "know when", "warn*", "warning", "tell when", "signs", "about to erupt",
             "going to erupt"],
     "also": [["volcano", "volcanoes", "volcanic", "eruption*", "erupt*"]],
     "not": ["kit", "insurance"],
     "answers": ["Often, though not to the exact day. Rising magma sets off swarms of small earthquakes, makes the "
                 "ground bulge and pushes out more gases like sulfur dioxide, so scientists watch volcanoes with "
                 "seismometers, GPS, satellites and gas sensors. Spotting those signs let them evacuate people before "
                 "Mount Pinatubo in the Philippines blew in 1991."]},
    {"id": "school.earth.volcano_status",
     "any": ["dormant", "extinct", "active", "inactive", "asleep", "sleeping"],
     "also": [["volcano", "volcanoes", "volcanic"]],
     "not": ["most active", "biggest", "largest", "tallest", "highest", "famous", "visit*", "hike*", "tour*",
             "trip", "pet", "dog", "cat"],
     "answers": ["Active ones have erupted within roughly the last 10,000 years and could go again, like Kilauea in "
                 "Hawaii or Mount Etna in Italy. Dormant means sleeping: no eruption for ages, but magma is still down "
                 "there, as with Mount Kilimanjaro. Extinct volcanoes have lost their magma supply for good, like "
                 "Arthur's Seat in Edinburgh, so they're not expected to ever erupt again."]},
    # ---- rocks ----
    {"id": "school.earth.igneous_form",
     "any": ["igneous"],
     "also": [["form", "forms", "formed", "forming", "formation", "made", "make", "creat*", "how", "where",
               "come from"]],
     "not": ["sedimentary", "metamorphic", "rock cycle", "three types", "3 types", "three main", "example*"],
     "answers": ["They start as melted rock. Magma that cools slowly deep underground has time to grow big crystals "
                 "and becomes coarse rock like granite, while lava that cools fast at the surface turns into "
                 "fine-grained basalt, glassy obsidian or bubbly pumice. The name igneous comes from the Latin word "
                 "for fire."]},
    {"id": "school.earth.sedimentary_form",
     "any": ["sedimentary"],
     "also": [["form", "forms", "formed", "forming", "formation", "made", "make", "creat*", "how", "where",
               "come from"]],
     "not": ["igneous", "metamorphic", "rock cycle", "three types", "3 types", "three main", "example*"],
     "answers": ["They build up in layers. Bits of sand, mud, pebbles and shells settle out of water, often on the "
                 "beds of lakes and seas, and over thousands to millions of years the weight of newer layers presses "
                 "the older ones down while minerals glue the grains together into sandstone, shale or limestone. "
                 "Because they bury things gently, these rocks hold most fossils."]},
    {"id": "school.earth.metamorphic_form",
     "any": ["metamorphic"],
     "also": [["form", "forms", "formed", "forming", "formation", "made", "make", "creat*", "how", "where",
               "come from"]],
     "not": ["igneous", "sedimentary", "rock cycle", "three types", "3 types", "three main", "example*"],
     "answers": ["They're made from other rocks. When a rock gets buried deep or squeezed where tectonic plates "
                 "collide, intense heat and pressure rearrange its minerals without melting it, so limestone becomes "
                 "marble, shale becomes slate and sandstone becomes quartzite. The squeezing often lines the minerals "
                 "up in bands or flat layers."]},
    {"id": "school.earth.igneous_examples",
     "any": ["igneous"],
     "also": [["example*", "types of", "kinds of", "list", "name some", "name a few", "common"]],
     "not": ["sedimentary", "metamorphic", "rock cycle"],
     "answers": ["Granite, basalt, obsidian, pumice, gabbro, diorite and andesite are all igneous. Granite and gabbro "
                 "cooled slowly underground and have big crystals you can see, while basalt, obsidian and pumice "
                 "cooled quickly from lava at the surface, so their grains are tiny or glassy."]},
    {"id": "school.earth.sedimentary_examples",
     "any": ["sedimentary"],
     "also": [["example*", "types of", "kinds of", "list", "name some", "name a few", "common"]],
     "not": ["igneous", "metamorphic", "rock cycle"],
     "answers": ["Sandstone (cemented sand), shale (pressed mud), limestone (mostly from shells and coral), "
                 "conglomerate (rounded pebbles stuck together), chalk, rock salt and coal are all sedimentary. They "
                 "form in layers, and they're where most fossils turn up."]},
    {"id": "school.earth.metamorphic_examples",
     "any": ["metamorphic"],
     "also": [["example*", "types of", "kinds of", "list", "name some", "name a few", "common"]],
     "not": ["igneous", "sedimentary", "rock cycle"],
     "answers": ["Marble (changed from limestone), slate (from shale), quartzite (from sandstone), schist and gneiss, "
                 "which forms from granite and has light and dark bands, are all metamorphic. Each one started as "
                 "another rock and was changed by heat and pressure deep underground."]},
    {"id": "school.earth.granite",
     "any": ["granite"],
     "also": [["made of", "made up of", "composed", "consist*", "contain*", "mineral*", "form", "formed", "forms",
               "made", "what kind of rock", "type of rock", "igneous"]],
     "not": ["countertop*", "counter*", "kitchen", "clean*", "seal*", "stain*", "polish*", "worktop*", "tile*",
             "pan", "pans", "cookware", "floor*", "headstone*", "price", "cost"],
     "answers": ["Three minerals you can see as speckles: pink or white feldspar, glassy gray quartz and black flakes "
                 "of mica or hornblende. Granite is an igneous rock that cools slowly from magma deep underground, "
                 "which gives those crystals time to grow big."]},
    {"id": "school.earth.pumice",
     "any": ["pumice"],
     "also": [["float*", "light", "lightweight", "holes", "bubbles", "sink", "water", "form*", "made"]],
     "not": ["foot", "feet", "callus*", "heel*", "pedicure", "skin"],
     "answers": ["Because it's full of tiny holes. Pumice comes from frothy, gas-filled lava that blasts out of a "
                 "volcano and cools so fast the bubbles get trapped, so the rock is mostly air and lighter than water. "
                 "Rafts of pumice from undersea eruptions can drift across oceans for months."]},
    # ---- fossils and geologic time ----
    {"id": "school.earth.fossil_age",
     "any": ["how old", "age of", "date", "dating", "dated", "dates", "how do scientists know",
             "how do we know", "how long ago"],
     "also": [["fossil", "fossils", "dinosaur bone*", "bones", "rock layer*"]],
     "not": ["date night", "dating app*", "relationship", "boyfriend", "girlfriend", "how old is the earth",
             "how old is earth", "fossil fuel*", "make a fossil", "make fossils"],
     "answers": ["Two ways. Relative dating reads the rock layers: deeper layers are usually older, so a fossil's "
                 "layer shows whether it's older or younger than others. Absolute dating measures radioactive elements "
                 "in volcanic ash layers above and below the fossil, which decay at a steady rate like a clock; "
                 "carbon-14 only works for remains younger than about 50,000 years."]},
    {"id": "school.earth.fossil_types",
     "any": ["types of fossil*", "kinds of fossil*", "different fossil*", "fossil types", "type of fossil*",
             "kind of fossil*", "ways fossils", "categories of fossil*", "different types of fossil*"],
     "not": ["fossil fuel*"],
     "answers": ["Body fossils (bones, teeth and shells), molds (an imprint left after the remains dissolve), casts (a "
                 "mold later filled in with minerals), trace fossils (footprints, burrows and droppings), petrified "
                 "fossils (wood or bone turned to stone), and whole creatures trapped in amber, ice or tar."]},
    {"id": "school.earth.fossils_found",
     "any": ["where"],
     "also": [["fossil", "fossils"], ["find", "found", "look", "located", "dig", "hunt*", "discover*"]],
     "not": ["fossil fuel*", "oil", "coal", "gas"],
     "answers": ["Look in sedimentary rock like limestone, sandstone and shale, which formed from mud and sand that "
                 "buried living things quickly. The best spots are places where erosion exposes old layers, like "
                 "cliffs, quarries, riverbanks, beaches and badlands; famous fossil beds include England's Jurassic "
                 "Coast, Dinosaur Provincial Park in Canada and the Gobi Desert."]},
    {"id": "school.earth.dinosaur_era",
     "any": ["era", "period", "time period", "geologic", "geological", "mesozoic", "jurassic", "triassic",
             "cretaceous"],
     "also": [["dinosaur", "dinosaurs"]],
     "not": ["movie*", "film*", "park", "world", "toy*", "game*", "museum", "extinct*", "die out", "died out",
             "asteroid"],
     "answers": ["The Mesozoic Era, which ran from roughly 252 million to 66 million years ago. It has three periods: "
                 "the Triassic, when the first dinosaurs appeared, the Jurassic, the time of giants like Brachiosaurus "
                 "and Stegosaurus, and the Cretaceous, home to T. rex and Triceratops, which ended when an asteroid "
                 "struck near Mexico."]},
    # ---- shaping the land ----
    {"id": "school.earth.glaciers_shape",
     "any": ["glacier", "glaciers", "ice sheet*", "glaciation"],
     "also": [["shape*", "change*", "carve*", "carving", "landform*", "affect*", "erode*", "erosion", "the land",
               "landscape*", "valley*", "leave behind", "left behind", "moraine*"]],
     "not": ["melting", "melt*", "climate change", "global warming", "warming", "national park", "visit*", "hike*",
             "trip", "tour*", "form", "formed", "forms"],
     "answers": ["Glaciers act like giant, slow bulldozers. As they creep downhill they pluck up rocks and grind the "
                 "ground beneath them, carving steep U-shaped valleys, sharp peaks and bowl-shaped hollows called "
                 "cirques. When they melt they leave piles of rock called moraines, and the hollows they scooped out "
                 "fill with water to make lakes like the Great Lakes."]},
    {"id": "school.earth.delta_form",
     "any": ["delta", "deltas"],
     "also": [["form", "forms", "formed", "made", "creat*", "how", "build*", "come from"],
              ["river", "rivers", "sediment*", "sea", "land", "nile", "mississippi", "mouth"]],
     "not": ["airline*", "flight*", "delta air*", "faucet*", "variant", "covid", "greek", "force", "sorority"],
     "answers": ["A delta grows where a river reaches a calm sea or lake: the water slows, and the sand, silt and mud "
                 "it was carrying settle out. Over thousands of years that sediment piles up into flat, fertile land "
                 "that often fans out in a triangle like the Greek letter delta, as with the Nile Delta in Egypt or "
                 "the Mississippi Delta."]},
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
                 "nutrients plants get, the shape of the land, from peaks and cliffs to caves and river gorges, makes "
                 "different habitats and local climates, and volcanoes and moving plates build new land and islands. "
                 "That's why a limestone hillside, a volcanic island and a granite mountain each support different "
                 "plants and animals."]},
    # ---- soil ----
    {"id": "school.soil.layers",
     "any": ["layers of soil", "soil layers", "soil layer", "soil horizon*", "layer of soil", "layers of the soil",
             "soil profile", "layers in soil", "layers in the soil", "topsoil and subsoil", "soil has layers"],
     "also": [["soil", "dirt", "ground", "earth", "topsoil"]],
     "answers": ["Soil is stacked in layers called horizons. On top is a thin layer of fallen leaves and rotting "
                 "plants, then dark, crumbly topsoil full of humus, roots, worms and microbes, where most plants grow. "
                 "Below that is paler subsoil, richer in clay and minerals washed down from above, then broken chunks "
                 "of weathered rock, and at the bottom solid bedrock."]},
    {"id": "school.soil.types",
     "any": ["types of soil", "kinds of soil", "soil types", "type of soil", "kind of soil", "different soils",
             "different soil", "main soils", "soil textures", "sand silt and clay", "sand silt clay"],
     "not": ["for my", "best soil for", "best for", "should i", "buy", "potting", "succulent*", "cactus", "orchid*",
             "tomato*", "lawn", "grass", "raised bed*", "garden bed*", "container*", "pot", "pots", "houseplant*",
             "indoor", "use for", "need for"],
     "answers": ["Soil comes in three basic textures: sandy soil, with big gritty grains that drain fast, silty soil, "
                 "which feels smooth and floury, and clay soil, with tiny sticky particles that hold lots of water. "
                 "Most soils mix all three, and loam, a balanced blend with plenty of humus, is the best for growing "
                 "plants because it holds water and nutrients but still drains well."]},
    {"id": "school.climate.tundra",
     "any": ["tundra"],
     "also": [["like", "climate", "weather", "cold", "temperature*", "describe", "characteristic*", "features",
               "where", "located", "found", "biome", "grow", "plants", "trees", "permafrost"]],
     "not": ["animals", "animal", "food chain", "food web", "adapt*", "toyota", "truck"],
     "answers": ["Cold, windy and treeless. Tundra covers the far north of Alaska, Canada, Scandinavia and Siberia, "
                 "and the tops of high mountains. Winters are long, dark and far below freezing and summers last only "
                 "6 to 10 weeks, and a layer of permanently frozen ground called permafrost stops trees from rooting, "
                 "so only mosses, lichens, grasses and low shrubs grow there."]},
    # ---- water and air ----
    {"id": "school.water.cycle_driver",
     "any": ["drive*", "driving", "power*", "energy", "fuel*", "makes the water cycle", "keeps the water cycle",
             "starts the water cycle", "main source", "engine", "sun", "the sun's", "gravity", "role of the sun",
             "what makes the water"],
     "also": [["water cycle", "hydrologic cycle", "hydrological cycle"]],
     "answers": ["Energy from the Sun. Its heat evaporates water from oceans, lakes, soil and plant leaves and lifts "
                 "it into the air as vapor, and then gravity takes over, pulling the condensed water back down as rain "
                 "and snow and making it run downhill through rivers and underground back to the sea."]},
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
     "answers": ["Water covers roughly 71% of the planet's surface, leaving about 29% as land. Nearly all of it, about "
                 "97%, is salty ocean; the fresh 3% is mostly locked in ice caps and glaciers or underground, so less "
                 "than 1% of all Earth's water sits in the lakes and rivers we can easily use."]},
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
     "answers": ["Mostly nitrogen, about 78%, with oxygen making up about 21%. The last 1% is mainly argon, plus tiny "
                 "amounts of carbon dioxide (about 0.04%), neon, helium and methane, and a varying bit of water vapor. "
                 "Gravity holds this blanket on, and it thins out with height: half of all the air is in the lowest "
                 "5.5 km (3.4 miles)."]},
    {"id": "school.earth.size",
     "any": ["how big is the earth", "how big is earth", "size of the earth", "size of earth", "earth's size",
             "how large is the earth", "how large is earth", "diameter of the earth", "diameter of earth",
             "earth's diameter", "circumference of the earth", "circumference of earth", "earth's circumference",
             "how wide is the earth", "how wide is earth", "how big the earth is", "how heavy is the earth",
             "how much does the earth weigh", "mass of the earth", "earth's mass", "weight of the earth",
             "how far around the earth", "distance around the earth"],
     "not": ["fly around", "flight", "travel around", "trip", "sail", "walk around", "drive around", "80 days",
             "how long", "compared to the sun", "compared to jupiter"],
     "answers": ["Earth measures roughly 12,700 km (7,900 miles) through the middle and a little over 40,000 km "
                 "(24,900 miles) around the equator. It's the biggest of the four rocky planets, though Jupiter is "
                 "about 11 times wider, and it weighs about 6 trillion trillion kilograms."]},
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
     "answers": ["They're losing the sea ice they hunt from. Polar bears catch seals at holes and edges in the Arctic "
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
     "answers": ["Warmer oceans are bleaching them. When the water stays even 1 °C above normal for weeks, corals push "
                 "out the colorful algae living inside them, which feed them, and turn white; if the heat lasts, they "
                 "starve and die. The Great Barrier Reef has had several mass bleachings since 2016, and the ocean is "
                 "also turning more acidic as it soaks up carbon dioxide, which makes it harder for corals to build "
                 "their skeletons."]},
    {"id": "school.climate.penguins",
     "any": ["penguin", "penguins"],
     "also": [_CLIMATE + _THREAT + ["ice", "sea ice"]],
     "not": ["zoo", "movie", "film", "batman", "pittsburgh", "hockey", "nhl", "linux", "book*", "toy*", "pet",
             "aquarium", "madagascar", "happy feet"],
     "weight": 0.05,
     "answers": ["It's hardest on the penguins that depend on sea ice. Emperor and Adélie penguins in Antarctica breed "
                 "on the ice and eat krill that live under it, so as warming shrinks the ice, some colonies are "
                 "failing; in 2022 thousands of emperor chicks drowned when the ice broke up before they grew "
                 "waterproof feathers. Warmer seas also push the fish and krill penguins eat farther away."]},
    {"id": "school.climate.sea_turtles",
     "any": ["sea turtle", "sea turtles", "turtle", "turtles"],
     "also": [_CLIMATE + _THREAT + ["sand", "nest*", "beach*"]],
     "not": ["pet", "pets", "tank", "aquarium", "ninja", "toy*", "feed*", "my turtle", "tortoise", "shell rot"],
     "weight": 0.05,
     "answers": ["Warming threatens sea turtles in a surprising way: how hot the sand is decides whether eggs hatch "
                 "male or female, and hotter nests make mostly females, so some beaches now produce almost no males. "
                 "Rising seas and stronger storms also wash away nesting beaches, and warmer water damages the coral "
                 "reefs and seagrass many turtles feed in."]},
]

# Someone describes a rock they found and asks what it is.
_ID_ASK = ["what kind", "what type", "what is it", "what could it be", "could it be", "identify", "what rock",
           "what is this", "what might it be", "what would it be", "is it", "what mineral", "what stone",
           "what crystal", "could this be", "is this", "might be", "what is that", "what do you think it is"]
_NOT_ID = ["countertop*", "kitchen", "jewelry", "jewellery", "ring", "necklace", "bracelet", "earring*", "car",
           "paint*", "tile*", "driveway", "aquarium", "fish tank", "buy", "price", "worth", "sell"]
_ROCK_ID = [
    ("obsidian", ["black rock", "black stone", "shiny black", "glassy", "volcanic glass", "black glass",
                  "sharp edges", "looks like glass", "like black glass", "glossy black", "glass-like"],
     "That sounds like obsidian, a natural volcanic glass that forms when lava cools too fast for crystals to grow. "
     "It's usually black and glossy and breaks into smooth, curved, razor-sharp edges, which is why ancient peoples "
     "made arrowheads and knives from it. A dull, heavy, grainy dark rock would more likely be basalt."),
    ("pumice", ["light rock", "lightweight rock", "rock that floats", "floating rock", "rock floats",
                "rock full of holes", "rock with holes", "full of holes", "spongy rock", "bubbly rock",
                "stone that floats", "floating stone", "rock that floated"],
     "That sounds like pumice, a volcanic rock so full of gas bubbles that it's lighter than water and floats. It "
     "forms when frothy lava cools almost instantly, trapping the bubbles, and it's usually pale gray or cream and "
     "feels rough, like a hard sponge. Heavier, darker rock with a few holes is more likely basalt."),
    ("pyrite", ["looks like gold", "gold colored", "gold coloured", "golden rock", "shiny gold", "gold cubes",
                "fool's gold", "fools gold", "gold in a rock", "gold specks", "gold flecks", "real gold",
                "gold nugget", "gold in it"],
     "It may well be pyrite, known as fool's gold: brassy, shiny and often in little cubes. Real gold is soft enough "
     "to dent with a pin, much heavier and leaves a gold streak when rubbed on unglazed tile, while pyrite is hard "
     "and brittle and leaves a greenish-black streak. Glittery gold flakes that peel off in sheets are usually mica."),
    ("quartz", ["clear crystal", "white crystal", "clear rock", "white rock", "milky white", "see-through rock",
                "clear stone", "white stone", "translucent rock", "clear crystals", "white crystals"],
     "It's most likely quartz, the most common crystal on Earth. Quartz is usually clear, milky white or pale pink, "
     "often grows as six-sided pointed crystals, and is hard enough to scratch glass, which is an easy test; it "
     "fills cracks in rock as white veins and makes up most beach sand."),
    ("mica", ["flaky", "peels", "thin sheets", "sparkly flakes", "glittery", "sparkly rock", "glitter in",
              "sparkles in", "flakes off", "shiny flakes", "layers that peel"],
     "That sounds like mica, a mineral that splits into paper-thin, shiny, see-through sheets you can peel apart "
     "with a fingernail. It's what makes granite and many sandy rocks glitter, and it comes in silvery muscovite "
     "and dark brown or black biotite."),
]
ENTRIES += [{"id": "school.earth.rock_id_" + key, "any": desc, "also": [_ID_ASK], "not": _NOT_ID,
             "answers": [text]} for key, desc, text in _ROCK_ID]

ENTRIES += [
    {"id": "school.earth.quartz_origin",
     "any": ["quartz"],
     "also": [["come from", "where", "form", "forms", "formed", "made", "common", "found", "natural"]],
     "not": ["clean*", "seal*", "stain*", "scratch*", "heat", "hot pan*", "price", "cost", "vs", "versus",
             "better", "durable", "install*", "watch", "watches", "clock", "healing", "energy", "meaning"],
     "answers": ["Natural quartz is made of silicon and oxygen, the two most common elements in Earth's crust. It "
                 "crystallizes as magma cools into rocks like granite and grows in cracks from hot, mineral-rich "
                 "water, making white veins and pointed crystals. It's so hard and slow to weather that it outlasts "
                 "other minerals, which is why most sand is quartz; quartz countertops are mostly crushed natural "
                 "quartz bound with resin."]},
    {"id": "school.soil.parent_rock",
     "any": ["rock underneath", "rock beneath", "rock below", "bedrock", "underlying rock", "parent rock",
             "rocks underneath", "rocks beneath", "rock under", "rocks under", "rocks below", "rock type",
             "type of rock", "kind of rock"],
     "also": [["soil", "plants", "plant", "grow", "growing", "garden*"],
              ["affect*", "matter*", "change*", "influence*", "different", "differ*", "decide*", "determin*", "why",
               "does", "because"]],
     "answers": ["Yes, a lot. Soil forms as the rock beneath it weathers, so the bedrock sets much of its texture and "
                 "chemistry: limestone and chalk give alkaline soil that suits lavender and clematis, granite and "
                 "sandstone give sandy, acidic soil where blueberries and azaleas thrive, and shale breaks down into "
                 "heavy clay. That's why soil can change from one yard to the next; a cheap soil test shows its pH "
                 "and what will grow well."]},
    {"id": "school.earth.stone_weathering",
     "any": ["gravestone*", "headstone*", "tombstone*", "grave stone*", "statue", "statues", "stone building*",
             "old buildings", "monument*", "stone walls", "marble statue*", "carvings", "stone steps", "old stone",
             "stone carving*"],
     "also": [["worn", "wear*", "fade*", "faded", "hard to read", "eroded", "erode*", "erosion", "crumbl*",
               "smooth*", "weather*", "dissolv*", "blackened", "flak*", "pitted", "decay*", "worn down",
               "worn away"]],
     "not": ["how do i clean", "how to clean", "clean*", "restore*", "repair*", "buy", "cost", "price", "design*"],
     "answers": ["That's weathering. Rain is slightly acidic, so over the decades it slowly dissolves stone like "
                 "marble and limestone and softens carved letters, while water freezing in tiny cracks expands and "
                 "flakes the surface away, and lichens and moss eat into it too. Hard granite stays crisp for "
                 "centuries, which is why the oldest marble and sandstone stones are often the hardest to read."]},
    {"id": "school.weather.seasons_distance_myth",
     "any": ["closer to the sun", "nearer to the sun", "distance from the sun", "summer and winter",
             "winter and summer", "close to the sun", "far from the sun", "farther from the sun",
             "further from the sun", "closer to the sun in summer", "farther away in winter", "closest to the sun",
             "nearer the sun", "farthest from the sun", "furthest from the sun", "distance to the sun"],
     "also": [["why", "because", "cause*", "reason", "what makes", "how come", "is it", "if"]],
     "not": ["planet", "planets", "mercury", "venus", "mars", "spacecraft", "probe", "parker"],
     "answers": ["No, it's Earth's tilt, not its distance. The axis leans about 23.5 degrees, so for part of the "
                 "year your half of the planet tips toward the Sun and gets higher, more direct sunlight and longer "
                 "days, which is summer, and six months later it tips away, which is winter. In fact our orbit "
                 "brings us nearest the Sun around January 3, right in the middle of the northern winter."]},
    {"id": "school.earth.magnetic_reversal",
     "any": ["swap*", "flip*", "reverse*", "reversal*", "switch*", "trade places", "change places",
             "swap places"],
     "also": [["pole", "poles", "magnetic field", "magnetic north", "north pole", "south pole"],
              ["magnetic", "compass", "earth", "earth's", "field", "north and south"]],
     "not": ["fridge", "refrigerator", "two magnets", "bar magnet*", "pole vault*", "pole dance*", "fishing pole*",
             "tent pole*", "flagpole*", "travel*", "trip", "visit*", "santa", "battery", "batteries", "outlet"],
     "answers": ["Yes, for the magnetic poles, not the geographic ones. Earth's magnetic field has flipped hundreds of "
                 "times, so in the past a compass would have pointed south; the last full reversal was about 780,000 "
                 "years ago. A flip takes roughly a thousand to several thousand years, the field weakens and gets "
                 "messy along the way, and nothing suggests one is about to happen or that past ones harmed life."]},
    {"id": "school.climate.similar_far_apart",
     "any": ["similar weather", "similar climate", "similar climates", "same weather", "same climate",
             "weather is similar", "climate is similar", "climates are similar", "weather so similar",
             "climate so similar", "the same kind of weather", "same kind of climate"],
     "also": [["why", "how come", "reason", "how can", "how is", "how do"]],
     "not": ["tomorrow", "today", "this week", "forecast", "pack", "packing"],
     "answers": ["Climate depends more on a place's setting than on distance: latitude, whether it's on a coast or "
                 "inland, which way the winds blow, nearby ocean currents and height above sea level. Two cities at "
                 "similar latitudes on the west coasts of their continents, like Vancouver and Dublin, both get mild, "
                 "damp air blowing in off the ocean, so they share cool summers, mild winters and lots of drizzle."]},
    {"id": "school.water.pavement_runoff",
     "any": ["pavement", "paved", "concrete", "asphalt", "impervious", "parking lot*", "blacktop",
             "hard surfaces", "city streets", "roads", "streets", "street"],
     "also": [["runoff", "run off", "flood", "floods", "flooding", "soak in", "soak", "absorb*", "puddle*",
               "storm drain*"],
              ["why", "how", "cause*", "more", "does"]],
     "not": ["seal*", "crack*", "repair*", "clean*", "stain*", "pour*", "basement", "insurance", "drive through",
             "driving", "safe to drive", "car", "insurance", "flash flood warning", "evacuat*"],
     "answers": ["Pavement is waterproof, so rain can't soak in the way it does into a park's soil, roots and grass. "
                 "Instead it all races across the surface into gutters and storm drains at once, and when heavy rain "
                 "overwhelms the drains, streets flood. Parks act like sponges, which is why cities add rain gardens, "
                 "green roofs and permeable pavement to cut runoff."]},
    {"id": "school.water.transpiration_factors",
     "any": ["transpir*"],
     "also": [["weather", "hot", "heat", "temperature", "wind", "windy", "humid*", "humidity", "sun", "sunny",
               "sunlight", "light", "affect*", "faster", "more", "rate", "factors", "dry", "speed*", "slow*",
               "increase*", "decrease*"]],
     "answers": ["Yes, a lot. Plants transpire fastest when it's hot, sunny, dry and windy: heat and light open the "
                 "leaf pores and speed evaporation, dry air pulls moisture out, and wind sweeps away the damp air "
                 "around the leaves. On cool, humid or still days they lose much less, so on hot days water deeply "
                 "in the morning and mulch to keep the soil moist."]},
]
