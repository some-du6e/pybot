"""Climate asks with no answer, or a general one, elsewhere (task #700, fourth batch): how much the
Earth has warmed so far, how scientists know past temperatures, whether today's warming is just a
natural cycle, whether melting sea ice raises the sea and how sea level is measured."""

_PLANET = ["earth", "earth's", "planet", "world", "world's", "global", "globe", "climate", "average temperature*"]

_SEA_LEVEL = ["sea level", "sea levels", "ocean level*", "sea rise", "rising seas", "seas rise", "oceans rise",
              "water level*"]


def _sea_ice(turn, ctx):
    text = " %s " % turn.text
    if any((" %s " % w) in text for w in ("sea level", "sea levels", "ocean level", "ocean levels", "raise", "raises",
                                          "rise", "rising", "water level", "flood", "flooding")):
        return ("No, melting sea ice barely changes sea level, because floating ice already displaces its own "
                "weight in water, like ice cubes melting in a glass. The rise comes from ice on land, the "
                "glaciers and the Greenland and Antarctic ice sheets, plus seawater expanding as it warms. "
                "Shrinking sea ice still matters: dark open water soaks up more sunlight and speeds up warming.")
    return ("Arctic sea ice in late summer now covers about 40% less area than when satellites started watching in "
            "1979, mostly because the Arctic is warming about four times faster than the planet as a whole. Less "
            "ice leaves dark open water that soaks up more sunlight, which warms the Arctic further, and scientists "
            "expect nearly ice-free Arctic summers as soon as the 2030s.")


ENTRIES = [
    {"id": "weather.climate.how_much_warmed",
     "any": ["how much", "how many degrees", "by how much", "how much warmer", "how much hotter", "warmed",
             "warming", "heated up", "hotter", "warmer", "risen", "gone up", "increased"],
     "also": [_PLANET,
              ["how much", "how many degrees", "by how much", "how far", "so far", "since", "already", "to date"],
              ["warm*", "hotter", "heated", "temperature*", "degrees", "risen", "rise", "gone up", "increase*"]],
     "not": ["mars", "venus", "core", "mantle", "the sun", "cost", "price", "money", "pay", "house", "room", "pool",
             "oven", "water heater", "body", "fever", "2050", "2100", "will it", "will the", "going to", "by the end"],
     "answers": ["About 1.3 °C (2.3 °F) since the late 1800s, most of it since the 1970s, at roughly 0.2 °C a "
                 "decade. Land has warmed faster than the oceans and the Arctic about four times faster than the "
                 "world as a whole, and 2024 was the hottest year on record, the first calendar year more than "
                 "1.5 °C above preindustrial levels."],
     "ask": ""},

    {"id": "weather.climate.past_temperatures",
     "any": ["ice core*", "tree ring*", "thousands of years ago", "millions of years ago", "hundreds of years ago",
             "ancient", "long ago", "before thermometers", "prehistoric", "ice age", "ice ages", "back then",
             "paleoclimate", "proxy", "proxies", "sediment*", "coral*", "in the past", "past climate*",
             "past temperature*"],
     "also": [["temperature", "temperatures", "climate", "climates", "how hot", "how cold", "how warm", "co2",
               "carbon dioxide", "weather"],
              ["how do", "how does", "how did", "how can", "how would", "how are", "know", "known", "tell",
               "measure*", "figure out", "work out", "find out", "study", "studies", "reconstruct*"]],
     "not": ["forecast*", "tomorrow", "today", "tonight", "this week", "dinosaur*", "movie", "film"],
     "answers": ["From natural records: ice cores drilled from Antarctica and Greenland hold bubbles of ancient air, "
                 "and the chemistry of each yearly layer, its mix of oxygen and hydrogen isotopes, shows how cold it "
                 "was when that snow fell, going back about 800,000 years. Tree rings, corals, cave formations and "
                 "lake and seafloor mud fill in other times and places, and thermometers cover the last 170 years "
                 "or so."],
     "ask": ""},

    {"id": "weather.climate.natural_cycles",
     "any": ["natural", "naturally", "always changing", "always changed", "changed before", "changes naturally",
             "natural cycle*", "natural variation*", "cycle", "cycles", "the sun", "solar cycle*", "sunspot*",
             "volcano", "volcanoes", "volcanic", "ice ages", "milankovitch"],
     "also": [["climate", "climate change", "global warming", "warming", "temperature", "temperatures"],
              ["natural", "naturally", "always", "before", "cycle", "cycles", "sun", "solar", "volcano", "volcanoes",
               "volcanic", "ice ages", "sunspot*", "milankovitch"]],
     "not": ["natural gas", "natural disaster*", "natural remed*", "naturally curly", "sunscreen", "solar panel*",
             "eclipse", "weather forecast", "life cycle*", "lifecycle*"],
     "answers": ["It does change naturally, but natural causes can't explain today's warming: the sun's output has "
                 "been flat since the 1950s, volcanoes cool the planet for only a year or two, and the orbital "
                 "cycles behind ice ages take tens of thousands of years. Today's rise of about 1.3 °C in 150 years "
                 "is roughly ten times faster than the warming after the last ice age, and it tracks the carbon "
                 "dioxide from fossil fuels, up from 280 to over 420 ppm."],
     "ask": ""},

    {"id": "weather.climate.sea_ice",
     "any": ["sea ice", "floating ice", "iceberg", "icebergs", "arctic ice", "arctic sea ice", "ice shelf",
             "ice shelves", "north pole ice", "pack ice", "polar ice"],
     "also": [_SEA_LEVEL + ["raise", "raises", "rise", "rising", "melt", "melts", "melting", "melted", "shrink*",
                            "disappear*", "matter", "matters", "why", "losing", "lost", "less", "decline*"]],
     "not": ["titanic", "lettuce", "movie", "film", "cruise", "photo*"],
     "answers": [_sea_ice],
     "ask": ""},

    {"id": "weather.climate.sea_level_measured",
     "any": ["measure", "measured", "measures", "measuring", "measurement*", "tide gauge*", "satellite*", "track",
             "tracked", "tracking", "monitor*", "how do they know", "how do we know", "how do scientists know"],
     "also": [_SEA_LEVEL,
              ["measure", "measured", "measures", "measuring", "measurement*", "tide gauge*", "satellite*", "track",
               "tracked", "tracking", "monitor*", "know"]],
     "answers": ["Two ways: tide gauges at ports, some running since the 1700s and 1800s, record the water level "
                 "against the land, and since 1993 satellites like TOPEX/Poseidon, the Jason series and Sentinel-6 "
                 "bounce radar off the ocean to map its height worldwide to within a few centimeters. Together they "
                 "show a rise of about 21 to 24 cm (8 to 9 inches) since 1880, now roughly 4 mm a year."],
     "ask": ""},
]
