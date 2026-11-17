"""Grade-school geology asks a definition can't answer: what soil is made of, how crystals
form and how caves form.

Volcanoes, mountains, fossils and tides are in earth_weather_basics.py; the glossary defines
rocks, minerals, magma, erosion, tectonic plates and geologists; rock vs mineral and weathering
vs erosion are compare pairs."""

ENTRIES = [
    {"id": "school.earth.soil",
     "any": ["soil made of", "soil made from", "soil is made", "what is in soil", "soil contain", "soil contains",
             "soil consist", "soil formed", "soil form", "soil forms", "how is soil made", "how soil is made",
             "where does soil come from", "soil come from", "layers of soil", "soil layers", "dirt made of",
             "ingredients of soil", "components of soil", "parts of soil", "what makes soil", "soil composition",
             "soil made up of"],
     "not": ["potting", "garden*", "lawn", "test", "testing", "ph", "acid*", "plant*", "grow*", "compost*",
             "fertiliz*", "buy", "bag", "worm bin", "contaminat*", "clay soil", "sandy soil", "drain*", "pot",
             "pots", "laundry", "stain*", "carpet"],
     "answers": ["Soil is a mix of tiny bits of broken-down rock (sand, silt and clay), humus from rotted plants and "
                 "animals, water and air, all full of living things like worms, fungi and bacteria. It forms very "
                 "slowly as weather breaks rock apart and dead things decay into it: making just 2 or 3 cm can take "
                 "hundreds of years."]},
    {"id": "school.earth.crystals",
     "any": ["crystals form", "crystal form", "crystals formed", "crystals are formed", "crystals grow",
             "crystal grow", "crystals made", "crystals are made", "crystal made", "how are crystals",
             "how do crystals", "crystals come from", "where do crystals come from", "make crystals",
             "grow crystals", "grow a crystal", "crystal is formed", "crystals created", "crystal forms"],
     "not": ["meth", "crystal meth", "healing", "chakra", "energy", "spiritual", "crystal ball", "glass*",
             "ice crystal*", "snowflake*", "snow", "lens", "screen", "lcd", "watch", "kidney", "urine", "cat", "dog"],
     "answers": ["Crystals form when atoms or molecules line up in a neat, repeating pattern as a liquid cools or as "
                 "water carrying dissolved minerals evaporates. Slow cooling deep underground gives magma time to "
                 "grow big crystals like quartz, while fast cooling makes tiny ones. You can grow your own by letting "
                 "a strong salt or sugar solution evaporate on a string."]},
    {"id": "school.earth.caves",
     "any": ["caves form", "caves formed", "caves are formed", "cave form", "cave formed", "cave is formed",
             "caves made", "caves are made", "cave made", "how are caves", "how do caves", "caves created",
             "where do caves come from", "stalactites form", "stalactite form", "stalagmites form",
             "stalagmite form", "stalactites and stalagmites"],
     "not": ["man cave", "visit*", "tour*", "travel*", "trip", "explore", "exploring", "caving gear", "hike",
             "minecraft", "game"],
     "answers": ["Most caves form in limestone over hundreds of thousands of years. Rainwater picks up a little carbon "
                 "dioxide and becomes a weak acid, which seeps into cracks and slowly dissolves the rock, widening "
                 "them into tunnels and chambers. Dripping water then leaves behind minerals that build stalactites "
                 "hanging from the ceiling and stalagmites rising from the floor."]},
]
