"""Earth-science terms the school tables were missing (task #15): Earth's layers, plate tectonics,
earthquakes, volcanoes, common rocks, fossils, landforms, soil and the atmosphere's layers. Format
in pybot/modules/glossary.py. Process and fact asks (how plates move, how fossils are dated, what
air is made of) are knowledge entries in pybot/knowledge/school/earth_science.py."""

# Words that put an ambiguous name (a note app, a film, a lawsuit) in its earth-science sense.
_GEO = ["rock", "rocks", "stone", "stones", "volcano", "volcanoes", "volcanic", "lava", "magma", "geology",
        "geologist", "mineral", "minerals", "earth", "earth's", "school", "science", "formed", "form", "forms",
        "made", "crystal", "crystals", "land", "landform", "landforms", "erosion", "sediment", "sediments",
        "river", "rivers", "ocean", "sea", "desert", "wind", "glacier", "glaciers", "soil", "fossil", "fossils",
        "earthquake", "earthquakes", "plate", "plates", "tectonic", "geography", "weathering"]

TERMS = [
    # ---- Earth's structure and plates ----
    {"term": "lithosphere", "aka": ["the lithosphere", "earth's lithosphere"],
     "def": "The lithosphere is Earth's rigid outer shell: the crust plus the very top of the mantle, about 100 km "
            "(60 miles) thick. It's broken into the tectonic plates, which ride slowly on the hotter, softer layer "
            "below it, the asthenosphere."},
    {"term": "earth's axis", "aka": ["axis of the earth", "earth axis", "the earth's axis", "earths axis",
                                     "axis of earth"],
     "def": "Earth's axis is an imaginary line through the North and South Poles that the planet spins around once "
            "every 24 hours, giving us day and night. It's tilted about 23.5 degrees, so as Earth orbits the Sun each "
            "hemisphere takes turns leaning toward it, which gives us the seasons."},
    {"term": "asthenosphere",
     "def": "The asthenosphere is the hot, soft layer of the upper mantle just below Earth's rigid plates, roughly "
            "100 to 700 km down. Its rock is solid but flows very slowly, like warm putty, which lets the tectonic "
            "plates above it slide around."},
    {"term": "continental drift", "aka": ["theory of continental drift", "the theory of continental drift"],
     "def": "Continental drift is the idea, put forward by Alfred Wegener in 1912, that the continents slowly move "
            "across Earth's surface. About 300 million years ago they were joined in one supercontinent, Pangaea, "
            "which is why South America and Africa fit together like puzzle pieces. Plate tectonics later explained "
            "how they move."},
    {"term": "supercontinent", "aka": ["super continent"],
     "def": "A supercontinent is a giant landmass made of most or all of Earth's continents joined together. The "
            "most recent was Pangaea, which began breaking apart about 200 million years ago, and scientists think "
            "the continents will drift back together into a new one in about 200 to 300 million years."},
    {"term": "subduction", "aka": ["subduction zone", "subduction zones"],
     "def": "Subduction is when one tectonic plate dives underneath another and sinks into the mantle, usually a "
            "heavy ocean plate sliding under a continent or a younger ocean plate. Subduction zones make deep ocean "
            "trenches, chains of volcanoes and the biggest earthquakes, as around Japan and along the Andes."},
    {"term": "rift valley", "aka": ["rift valleys", "rift"], "sense": _GEO + ["valley", "africa", "crust"],
     "def": "A rift valley is a long, low valley that forms where Earth's crust is pulling apart and the land between "
            "the cracks sinks. East Africa's Great Rift Valley is the most famous, and it's slowly splitting the "
            "continent; rift valleys under the sea run along the mid-ocean ridges."},
    {"term": "mid-ocean ridge", "aka": ["mid ocean ridge", "mid-ocean ridges", "mid-atlantic ridge",
                                        "mid atlantic ridge", "ocean ridge"],
     "def": "A mid-ocean ridge is an underwater mountain range where two tectonic plates are pulling apart and magma "
            "rises to make new ocean floor. The Mid-Atlantic Ridge runs down the middle of the Atlantic Ocean and "
            "pokes above the sea in Iceland."},
    {"term": "ocean trench", "aka": ["ocean trenches", "deep sea trench", "oceanic trench", "trench"],
     "sense": _GEO + ["deep", "deepest", "mariana", "marianas", "underwater"],
     "def": "An ocean trench is a long, narrow, very deep valley in the seafloor, made where one tectonic plate "
            "sinks under another. The Mariana Trench in the Pacific is the deepest, about 11 km (7 miles) down at "
            "the Challenger Deep."},
    {"term": "hot spot", "aka": ["hotspot volcano", "hot spot volcano", "hot spot volcanoes", "volcanic hot spot",
                                 "mantle plume", "hot spots"],
     "sense": ["volcano", "volcanoes", "volcanic", "hawaii", "magma", "mantle", "plume", "plate", "plates",
               "geology", "yellowstone", "island", "islands", "earth", "lava"],
     "def": "A hot spot is a place where an unusually hot plume of rock rises from deep in the mantle and melts "
            "through the plate above, making volcanoes far from any plate edge. As the plate slides over it, the "
            "hot spot builds a chain of volcanoes, like the Hawaiian Islands; Yellowstone sits on one too."},
    # ---- earthquakes and volcanoes ----
    {"term": "seismograph", "aka": ["seismometer", "seismometers", "seismographs", "seismogram"],
     "def": "A seismograph is an instrument that records the shaking of the ground as a zigzag line called a "
            "seismogram. Scientists compare readings from seismographs around the world to find where an "
            "earthquake started and how strong it was."},
    {"term": "seismic wave", "aka": ["seismic waves", "earthquake waves", "p waves", "s waves", "p wave", "s wave"],
     "def": "Seismic waves are the vibrations that travel through the Earth from an earthquake. Fast P waves push and "
            "pull the rock and arrive first, slower S waves shake it side to side, and surface waves rolling along "
            "the ground do most of the damage."},
    {"term": "epicenter", "aka": ["epicentre", "epicenter of an earthquake", "earthquake epicenter",
                                  "epicentre of an earthquake", "hypocenter", "hypocentre"],
     "def": "The epicenter is the spot on Earth's surface directly above where an earthquake starts underground (that "
            "starting point is called the focus or hypocenter). The shaking is usually strongest near the epicenter "
            "and weakens farther away."},
    {"term": "aftershock", "aka": ["aftershocks", "earthquake aftershock"],
     "def": "An aftershock is a smaller earthquake that follows a big one in the same area, as the rocks around the "
            "broken fault settle into their new positions. Aftershocks can go on for days, months or even years, "
            "usually getting weaker and less frequent."},
    {"term": "seismology", "aka": ["seismologist", "seismologists"],
     "def": "Seismology is the science of earthquakes and the waves they send through the Earth, and a seismologist "
            "is a scientist who studies them. Seismologists use seismographs to locate quakes, measure their size "
            "and even map Earth's hidden insides from how the waves bend and bounce."},
    {"term": "ring of fire", "aka": ["pacific ring of fire", "the ring of fire"],
     "def": "The Ring of Fire is a horseshoe-shaped belt about 40,000 km (25,000 miles) long around the edges of the "
            "Pacific Ocean, where tectonic plates meet. It has about three quarters of the world's active volcanoes "
            "and most of its earthquakes, running through Japan, Indonesia, New Zealand, Chile and the west coast of "
            "North America."},
    {"term": "caldera", "aka": ["calderas"],
     "def": "A caldera is a huge bowl-shaped hollow that forms when a volcano empties its magma chamber in a giant "
            "eruption and the ground above collapses. Crater Lake in Oregon fills one, and Yellowstone sits inside "
            "a caldera about 70 km (45 miles) across."},
    {"term": "volcanologist", "aka": ["vulcanologist", "volcanologists", "volcanology"],
     "def": "A volcanologist is a scientist who studies volcanoes: how they form, why they erupt and how to predict "
            "eruptions. They measure earthquakes, gases and ground swelling around active volcanoes and collect "
            "lava and ash samples to warn people living nearby."},
    {"term": "magnitude", "sense": ["earthquake", "earthquakes", "quake", "quakes", "seismic", "richter", "scale"],
     "def": "An earthquake's magnitude is a number for how much energy it released, measured from the size of the "
            "seismic waves. Each step up means about 32 times more energy, so a magnitude 7 releases about 1,000 "
            "times more than a magnitude 5; anything above 7 is a major quake."},
    {"term": "landslide", "aka": ["landslides", "mudslide", "mudslides", "rockslide"],
     "sense": _GEO + ["hill", "hillside", "slope", "rain", "mud", "ground", "cause", "causes", "happen"],
     "def": "A landslide is a mass of rock, soil or mud sliding suddenly down a slope. They're usually set off by "
            "heavy rain soaking a hillside, an earthquake, or people cutting away the bottom of a slope, and "
            "fast-moving mudslides can bury roads and houses in minutes."},
    {"term": "sinkhole", "aka": ["sinkholes"],
     "def": "A sinkhole is a hole in the ground that forms when water dissolves soft rock like limestone underneath, "
            "leaving a hollow that the surface collapses into. Some open slowly, others suddenly swallow roads, cars "
            "or houses; Florida has thousands of them."},
    # ---- rocks and minerals ----
    {"term": "mohs scale", "aka": ["mohs hardness scale", "mohs scale of hardness", "mohs scale of mineral hardness",
                                   "moh's scale", "mohs hardness", "moh scale", "the mohs scale"],
     "def": "The Mohs scale ranks minerals from 1 to 10 by hardness, meaning which ones can scratch which. Talc is the "
            "softest at 1, a fingernail is about 2.5, steel about 5.5, quartz 7 and diamond the hardest at 10; each "
            "mineral scratches every one below it."},
    {"term": "granite", "aka": ["granite rock"],
     "def": "Granite is a hard, speckled igneous rock that forms when magma cools slowly deep underground, so its "
            "crystals grow big enough to see: pink or white feldspar, glassy quartz and black mica. Because it's so "
            "tough, it's used for buildings, countertops and monuments, and Yosemite's Half Dome is made of it."},
    {"term": "basalt", "aka": ["basalt rock"],
     "def": "Basalt is a dark, fine-grained igneous rock made when runny lava cools quickly at or near the surface. It "
            "makes up most of the ocean floor and islands like Hawaii and Iceland, and it sometimes cracks into "
            "columns, as at the Giant's Causeway in Northern Ireland."},
    {"term": "obsidian", "aka": ["obsidian rock", "volcanic glass"],
     "sense": _GEO + ["glass", "black", "sharp", "arrowhead", "arrowheads"],
     "def": "Obsidian is a natural black glass made when lava cools so fast that crystals don't have time to form. "
            "It breaks into razor-sharp curved edges, so ancient peoples used it for knives and arrowheads.",
     "cause": "Obsidian forms when thick, silica-rich lava cools so quickly, often at the edge of a lava flow or in "
              "water, that its atoms can't line up into crystals and freeze into glass instead. That's why it's smooth "
              "and shiny and breaks with sharp, curved edges."},
    {"term": "pumice", "aka": ["pumice stone", "pumice rock"],
     "def": "Pumice is a light, bubbly volcanic rock made when frothy, gas-filled lava cools so fast that the bubbles "
            "get trapped. It's so full of holes that it floats on water, and people use it to scrub rough skin off "
            "their feet."},
    {"term": "limestone", "aka": ["limestone rock"],
     "def": "Limestone is a sedimentary rock made mostly of calcite, often from the shells and skeletons of sea "
            "creatures piled up on ancient seafloors. Rainwater slowly dissolves it, which carves caves full of "
            "stalactites, and it's used for buildings, cement and chalk."},
    {"term": "sandstone", "aka": ["sandstone rock"],
     "def": "Sandstone is a sedimentary rock made of grains of sand cemented together, often in visible layers from "
            "ancient beaches, rivers or deserts. Its warm reds and tans color places like the Grand Canyon and Petra "
            "in Jordan."},
    {"term": "shale", "aka": ["shale rock"],
     "def": "Shale is a soft sedimentary rock made of mud and clay pressed into thin layers that split apart easily. "
            "It's the most common sedimentary rock, often holds fossils, and turns into slate when heat and pressure "
            "change it."},
    {"term": "marble", "aka": ["marble rock", "marble stone"],
     "sense": _GEO + ["metamorphic", "limestone", "statue", "statues", "sculpture", "made"],
     "def": "Marble is a metamorphic rock made when limestone is squeezed and heated deep underground until its "
            "calcite recrystallizes. It's smooth, often white with gray swirls, and easy to carve, which is why "
            "Michelangelo's David and the Taj Mahal are made of it."},
    {"term": "slate", "aka": ["slate rock"],
     "sense": _GEO + ["metamorphic", "shale", "roof", "roofs", "roofing", "made"],
     "def": "Slate is a metamorphic rock made when shale is squeezed by heat and pressure. It splits into thin, flat, "
            "waterproof sheets, so it's used for roof tiles, floors and old school chalkboards."},
    {"term": "quartz", "aka": ["quartz crystal", "quartz crystals"],
     "def": "Quartz is one of the most common minerals on Earth, a hard crystal of silicon and oxygen that scores 7 on "
            "the Mohs scale. Most sand is made of quartz grains, and colored kinds include purple amethyst; it's also "
            "used in glass and to keep time in quartz watches."},
    {"term": "ore", "aka": ["ores", "metal ore", "mineral ore"],
     "sense": _GEO + ["metal", "metals", "iron", "copper", "mine", "mining", "mined", "aluminum", "gold"],
     "def": "An ore is a rock that holds enough of a valuable metal or mineral to be worth mining. Hematite is an iron "
            "ore, bauxite is aluminum ore, and the metal is taken out by crushing the rock and heating or treating "
            "it chemically."},
    # ---- fossils ----
    {"term": "paleontologist", "aka": ["palaeontologist", "paleontologists", "palaeontologists", "paleontology",
                                       "palaeontology"],
     "def": "A paleontologist is a scientist who studies fossils to learn about life long ago, from dinosaurs and "
            "ancient plants to early humans. They dig fossils out of rock, clean and study them in labs and museums, "
            "and work out how those living things looked, lived and changed over time.",
     "use": "A paleontologist finds and studies fossils to learn about ancient life. They dig carefully in rock layers "
            "with picks and brushes, record where each bone lies, clean and rebuild the fossils in labs, and compare "
            "them to work out how creatures like dinosaurs looked, lived and evolved."},
    {"term": "fossil record",
     "def": "The fossil record is all the fossils ever found, put in order by the age of the rock layers they came "
            "from. It shows how life on Earth changed over billions of years, from simple sea creatures to "
            "dinosaurs and mammals, though it's patchy because only a tiny share of living things ever fossilized."},
    {"term": "trace fossil", "aka": ["trace fossils"],
     "def": "A trace fossil is a sign an animal left behind rather than its body, like a footprint, burrow, nest, "
            "tooth mark or fossilized droppings. Dinosaur trackways show how fast they walked and whether they "
            "traveled in herds."},
    {"term": "petrified wood", "aka": ["petrified tree", "petrified trees", "petrified forest", "petrification"],
     "def": "Petrified wood is a fossil tree turned to stone: buried in mud or volcanic ash, its wood was slowly "
            "replaced by minerals like quartz carried in groundwater, copying every ring and knot. Arizona's "
            "Petrified Forest has logs over 200 million years old."},
    {"term": "index fossil", "aka": ["index fossils", "guide fossil"],
     "def": "An index fossil is a fossil of a creature that lived for a fairly short time but spread widely, like "
            "certain trilobites or ammonites. Finding one tells geologists roughly how old a rock layer is, and lets "
            "them match layers of the same age in different places."},
    {"term": "carbon dating", "aka": ["radiocarbon dating", "carbon 14 dating", "carbon-14 dating", "radiometric dating",
                                      "radioactive dating"],
     "def": "Radiometric dating finds the age of rocks and remains by measuring radioactive elements, which decay at "
            "a steady rate like a clock. Carbon-14 dating works on things that were once alive and are younger than "
            "about 50,000 years, while uranium and potassium dating can date rocks billions of years old."},
    {"term": "amber", "aka": ["fossil amber"],
     "sense": ["fossil", "fossils", "insect", "insects", "tree", "trees", "resin", "sap", "preserved", "formed",
               "form", "made", "jurassic", "dinosaur", "dinosaurs"],
     "def": "Amber is fossilized tree resin, the sticky sap that oozed from ancient trees and hardened over millions "
            "of years into a golden, see-through stone. Insects, spiders and even tiny lizards trapped in the sap are "
            "preserved inside in amazing detail."},
    # ---- weathering and landforms ----
    {"term": "chemical weathering",
     "def": "Chemical weathering is when rock breaks down because its minerals react with water, air or acids and "
            "change into new substances. Rainwater, which is slightly acidic, slowly dissolves limestone to make "
            "caves, and iron in rocks rusts and crumbles."},
    {"term": "physical weathering", "aka": ["mechanical weathering"],
     "def": "Physical weathering, also called mechanical weathering, breaks rock into smaller pieces without changing "
            "what it's made of. Water freezing and expanding in cracks, plant roots pushing rock apart, and waves "
            "and wind grinding stones together are all examples."},
    {"term": "biological weathering",
     "def": "Biological weathering is when living things break down rock: tree roots grow into cracks and pry them "
            "open, burrowing animals loosen rock, and lichens and mosses release acids that slowly eat into stone."},
    {"term": "deposition", "aka": ["sediment deposition"],
     "sense": ["erosion", "sediment", "sediments", "river", "rivers", "rock", "rocks", "geology", "earth", "water",
               "wind", "glacier", "glaciers", "land", "landform", "landforms", "weathering", "sand", "science",
               "school", "delta", "beach", "process"],
     "def": "Deposition is when wind, water or ice drop the sand, soil and rock they were carrying, usually because "
            "they slow down. It's the step after weathering and erosion, and it builds things like river deltas, "
            "sandy beaches and sand dunes."},
    {"term": "meander", "aka": ["meanders", "river meander"],
     "sense": ["river", "rivers", "stream", "landform", "landforms", "geography", "erosion", "oxbow", "bend", "bends"],
     "def": "A meander is a big loop or bend in a river. Water flows faster on the outside of the bend, wearing the "
            "bank away, and slower on the inside, dropping sand, so over time the loops grow wider and sometimes cut "
            "off to leave an oxbow lake."},
    {"term": "oxbow lake", "aka": ["oxbow lakes", "oxbow"],
     "def": "An oxbow lake is a U-shaped lake left behind when a river cuts across the neck of one of its loops, "
            "usually during a flood, and the old bend is sealed off with sediment. You often see them beside winding "
            "rivers like the Mississippi."},
    {"term": "floodplain", "aka": ["flood plain", "floodplains", "flood plains"],
     "def": "A floodplain is the flat land beside a river that gets covered with water when the river floods. Each "
            "flood leaves a layer of fine mud called silt, which makes floodplains some of the most fertile farmland "
            "in the world, like the land along the Nile."},
    {"term": "moraine", "aka": ["moraines"],
     "def": "A moraine is a ridge or pile of rock, gravel and sand that a glacier pushed along or dropped as it melted. "
            "Moraines mark where glaciers once reached, and Long Island in New York is largely made of them."},
    {"term": "cirque", "aka": ["cirques"],
     "def": "A cirque is a bowl-shaped hollow carved into a mountainside by a glacier at its head. When the ice melts, "
            "many cirques fill with small, round mountain lakes called tarns."},
    {"term": "alluvial fan", "aka": ["alluvial fans"],
     "def": "An alluvial fan is a fan-shaped spread of sand and gravel at the bottom of a steep slope, where a stream "
            "rushing out of the mountains slows down and drops its load. They're common in deserts like Death Valley."},
    {"term": "mesa", "aka": ["mesas"],
     "sense": _GEO + ["landform", "flat", "butte", "arizona", "utah", "southwest"],
     "def": "A mesa is a flat-topped hill with steep cliff sides, wider than it is tall. It forms when a hard top layer "
            "of rock protects the softer rock below while the land around it erodes away, as in the American "
            "Southwest."},
    {"term": "butte", "aka": ["buttes"],
     "def": "A butte is an isolated hill with steep sides and a small flat top, taller than it is wide. It's usually a "
            "mesa that has eroded down to a narrow tower, like the famous buttes of Monument Valley."},
    {"term": "sand dune", "aka": ["sand dunes", "dune", "dunes"],
     "sense": _GEO + ["sand", "beach", "beaches", "sahara", "landform", "formed"],
     "def": "A sand dune is a hill of loose sand piled up by the wind, found in deserts and along beaches. Wind blows "
            "sand up the gentle side and it slides down the steep side, so dunes slowly creep along; some in the "
            "Sahara are over 150 m (500 feet) tall."},
    {"term": "estuary", "aka": ["estuaries"],
     "def": "An estuary is where a river meets the sea, so fresh water mixes with salty tide water. They're among the "
            "richest habitats on Earth, sheltering young fish, crabs and birds, like Chesapeake Bay in the United "
            "States."},
    {"term": "watershed", "aka": ["watersheds", "drainage basin", "river basin", "catchment area"],
     "sense": ["water", "river", "rivers", "rain", "land", "geography", "lake", "lakes", "stream", "streams",
               "drain", "drains", "school", "science", "area", "basin"],
     "def": "A watershed is all the land that drains into one river, lake or sea: rain falling anywhere on it flows "
            "downhill into the same body of water. The Mississippi's watershed covers about 40% of the lower 48 "
            "United States."},
    {"term": "water table", "aka": ["the water table", "groundwater table"],
     "def": "The water table is the top of the groundwater, the level below which the soil and rock are soaked with "
            "water. It rises after wet seasons and drops in droughts, and a well only works if it's dug below it."},
    # ---- soil ----
    {"term": "humus",
     "sense": ["soil", "dirt", "garden", "compost", "earth", "plants", "decay", "decomposed", "layer", "topsoil",
               "science", "school", "leaves", "organic"],
     "def": "Humus is the dark, crumbly part of soil made from fully rotted leaves, roots and dead animals. It holds "
            "water and nutrients like a sponge and feeds plants, which is why rich topsoil is so dark."},
    {"term": "topsoil", "aka": ["top soil"],
     "def": "Topsoil is the top layer of soil, usually 5 to 30 cm (2 to 12 inches) deep, dark with humus and full of "
            "roots, worms and microbes. It's where most plants get their nutrients, and it can take centuries to "
            "form, so wind and water eroding it is a big problem for farms."},
    {"term": "bedrock",
     "def": "Bedrock is the solid rock under all the loose soil, sand and gravel on Earth's surface. It may be just "
            "below the ground or hundreds of meters down, and soil slowly forms above it as it weathers."},
    {"term": "loam", "aka": ["loamy soil", "loam soil"],
     "def": "Loam is soil with a good mix of sand, silt and clay, roughly 40%, 40% and 20%, plus plenty of humus. It "
            "holds water and nutrients but still drains well and lets air reach roots, so gardeners and farmers "
            "consider it the best soil for growing most plants."},
    {"term": "silt",
     "def": "Silt is fine grains of rock and minerals, smaller than sand but bigger than clay, that feel smooth like "
            "flour. Rivers carry it and drop it where they slow down or flood, which makes river valleys and deltas "
            "very fertile."},
    # ---- atmosphere ----
    {"term": "troposphere",
     "def": "The troposphere is the lowest layer of the atmosphere, from the ground up to about 12 km (7 miles), and "
            "it holds about 80% of all the air. Almost all weather, clouds and rain happen here, and it gets colder "
            "the higher you go."},
    {"term": "stratosphere",
     "def": "The stratosphere is the layer of the atmosphere from about 12 to 50 km (7 to 31 miles) up, above the "
            "weather. It holds the ozone layer, which absorbs harmful ultraviolet light from the Sun, and jet planes "
            "often cruise at its bottom edge where the air is calm."},
    {"term": "mesosphere",
     "def": "The mesosphere is the layer of the atmosphere from about 50 to 85 km (31 to 53 miles) up. It's the "
            "coldest layer, down to about -90 °C, and it's where most meteors burn up as shooting stars."},
    {"term": "thermosphere",
     "def": "The thermosphere is the layer of the atmosphere from about 85 to 600 km up, where the air is extremely "
            "thin. The Sun's energy heats it to over 1,000 °C, the northern and southern lights glow there, and the "
            "International Space Station orbits inside it."},
    {"term": "exosphere",
     "def": "The exosphere is the outermost layer of Earth's atmosphere, starting about 600 km up and fading into "
            "space. The air is so thin that its few atoms rarely bump into each other, and many satellites orbit "
            "there."},
    {"term": "magnetosphere", "aka": ["earth's magnetosphere"],
     "def": "The magnetosphere is the invisible bubble around Earth made by its magnetic field. It deflects most of "
            "the charged particles streaming from the Sun, protecting the atmosphere and life, and particles that "
            "slip in near the poles make the auroras."},
    {"term": "gulf stream", "aka": ["the gulf stream"],
     "def": "The Gulf Stream is a strong, warm ocean current that flows from the Gulf of Mexico up the east coast of "
            "North America and across the Atlantic. It carries tropical heat north, which is why western Europe is "
            "much milder in winter than places as far north in Canada."},
    {"term": "tropic of cancer", "aka": ["tropic of capricorn", "the tropics", "tropics"],
     "sense": ["latitude", "equator", "line", "lines", "map", "earth", "sun", "geography", "north", "south",
               "where", "capricorn", "cancer"],
     "def": "The Tropic of Cancer and the Tropic of Capricorn are lines of latitude about 23.4 degrees north and south "
            "of the equator. They mark the farthest points where the Sun can be straight overhead at noon, and the "
            "warm region between them is called the tropics."},
    {"term": "non-renewable resource", "aka": ["non-renewable resources", "nonrenewable resource",
                                               "nonrenewable resources", "non renewable resource",
                                               "non renewable resources"],
     "def": "A non-renewable resource is one that nature can't replace within a human lifetime, so it runs out as we "
            "use it. Coal, oil and natural gas took millions of years to form, and metals and minerals like iron, "
            "copper and gold are only found in limited amounts."},
]
