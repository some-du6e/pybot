"""Snow and avalanche asks that got a generic snow tip or the wrong entry (task #700, fourth batch):
skiing on machine-made snow, what snowmaking costs in water and power, shorter ski seasons, eating
snow, why snow is quiet and why it squeaks, igloos and snow forts, sledding safely, whether two
snowflakes match, when to salt, whether a snow blower is worth it, what closes schools, what to do
in an avalanche, the avalanche danger scale and avalanche courses."""

_MADE = ["man made snow", "manmade snow", "artificial snow", "fake snow", "machine made snow", "made snow",
         "snowmaking", "snow making", "snow gun", "snow guns", "snow cannon*", "making snow", "make snow",
         "makes snow", "make their own snow", "make its own snow"]

_SNOW = ["snow", "snows", "snowing", "snowed", "snowfall", "snowy"]

# What snowmaking costs: "water" only as usage, since every how-it-works ask says snow guns spray water.
_COST = ["how much water", "lot of water", "lots of water", "use water", "uses water", "using water", "water use",
         "water usage", "much water", "environment*", "environmental*", "energy", "electricity", "eco",
         "sustainab*", "bad for", "waste*", "wasteful", "chemical*", "additive*", "harm*", "carbon", "footprint"]

_AVALANCHE = ["avalanche", "avalanches", "avy"]

_SIX = ("six", "6", "sides", "sided", "hexagon", "hexagonal", "symmetrical", "symmetry")


def _snowflakes(turn, ctx):
    words = turn.wordset
    if any(w in words for w in _SIX) and not any(w in words for w in ("different", "unique", "alike", "identical")):
        return ("Because of how water molecules fit together when they freeze: each one bonds to its neighbors at "
                "fixed angles, which locks ice into a hexagonal pattern, so every crystal starts as a tiny "
                "six-sided plate. The six arms then grow out from its corners, and since all six meet the same "
                "temperature and humidity as the flake falls, they grow nearly alike, which is why snowflakes "
                "are so symmetrical.")
    return ("Practically, yes: a snowflake is built from about a quintillion water molecules, and as it tumbles "
            "through the cloud each arm branches according to the exact temperature and humidity it meets, so two "
            "complex flakes matching is essentially impossible. They're all six-sided because water molecules lock "
            "into a hexagonal pattern as they freeze, and tiny simple crystals can look alike: in 1988 a scientist "
            "found two identical ones in a storm cloud sample.")


_HOW = ["how do", "how to", "how can", "how should", "build", "building", "built", "make", "making", "made", "dig",
        "digging", "tips", "safe", "safely", "collapse*", "best way", "steps"]

ENTRIES = [
    {"id": "weather.snow.manmade_vs_natural",
     "any": _MADE + ["natural snow", "real snow", "fresh snow", "powder", "different", "difference", "differ",
                     "icier", "icy", "harder", "faster", "feel", "feels"],
     "also": [_MADE,
              ["natural snow", "real snow", "fresh snow", "powder", "different", "difference", "differ", "icier",
               "icy", "harder", "faster", "feel", "feels", "vs", "versus", "compare*", "same", "better", "worse",
               "like"]],
     "not": ["christmas", "decoration*", "craft*", "spray", "village", "display", "slime", "diy fake snow"],
     "answers": ["Yes, it skis differently: machine-made snow is tiny, dense ice pellets rather than lacy flakes, "
                 "so it packs harder, runs faster and turns icy sooner, especially late in the day. Freshly "
                 "groomed it's firm and grippy, but it never has the soft, floaty feel of natural powder, so keep "
                 "your edges sharp. Most resorts lay machine snow as a base early in the season and count on "
                 "natural snow on top."],
     "ask": ""},

    {"id": "weather.snow.snowmaking_cost",
     "any": _MADE + _COST,
     "also": [_MADE, _COST],
     "not": ["christmas", "decoration*", "craft*", "spray", "slime", "diy fake snow"],
     "answers": ["It uses a lot of water, but most isn't lost: resorts pump it from rivers, lakes or storage ponds, "
                 "and roughly 80% flows back into the watershed when the snow melts in spring, while the rest "
                 "evaporates. The bigger costs are the electricity for pumps and compressors and taking water from "
                 "streams in winter, when they run low, so many resorts now fill ponds from spring runoff, use "
                 "efficient fan guns and buy renewable power."],
     "ask": ""},

    {"id": "weather.snow.ski_seasons_climate",
     "any": ["ski season*", "skiing season*", "ski resort*", "ski area*", "ski", "skiing", "snow season*",
             "ski industry"],
     "also": [["climate change", "global warming", "warming", "warmer winters", "warmer winter", "less snow",
               "shorter", "shrinking", "future", "disappear*", "dying", "end of skiing", "climate"]],
     "not": ["jacket", "pants", "gear", "boots", "lesson*", "price*", "cost", "pass", "passes"],
     "answers": ["Warming is already shortening them: many resorts open later, close earlier and lean harder on "
                 "snowmaking, and the Alps now have snow on the ground about a month less each year than the "
                 "long-term average. Low and mid-altitude resorts are hit hardest, while high resorts in the Alps, "
                 "the Rockies and Japan should keep reliable snow for decades, so for the safest bet book higher "
                 "terrain between January and March."],
     "ask": ""},

    {"id": "weather.snow.eat_snow",
     "any": ["eat snow", "eating snow", "eat the snow", "eating the snow", "eat fresh snow", "eat clean snow",
             "eat freshly fallen snow", "ate snow", "ate some snow", "eat some snow", "eats snow",
             "snow safe to eat", "snow ok to eat", "snow okay to eat", "safe to eat snow", "snow edible",
             "snow cream", "snow ice cream", "drink melted snow", "drinking melted snow", "melted snow safe",
             "eat snowflakes", "eating snowflakes", "catch snowflakes on"],
     "not": ["bird*", "deer", "animal*", "dog", "dogs", "cat", "cats", "horse*", "chicken*", "squirrel*",
             "rabbit*", "wildlife", "pet", "pets", "cow*", "sheep"],
     "answers": ["A little fresh, clean snow is fine to eat: it's mostly water, though it picks up some dust and "
                 "pollution as it falls, so wait until it's been snowing for an hour or two, when the air has been "
                 "washed cleaner, and scoop from the top layer away from roads. Skip yellow, gray or plowed snow, "
                 "and boil or filter melted snow before drinking it outdoors."],
     "ask": ""},

    {"id": "weather.snow.quiet",
     "any": ["quiet", "quieter", "silent", "silence", "hushed", "hush", "muffled", "muffle*", "sound", "sounds",
             "noise", "noises", "peaceful"],
     "also": [_SNOW,
              ["why", "how come", "what makes", "reason", "is it true", "does snow", "does it", "how does"]],
     "not": ["snowboard*", "snow blower*", "snowblower*", "plow*", "machine*", "car", "tires", "boots",
             "crunch*", "squeak*", "creak*", "roof", "white noise", "machine", "music", "song", "movie",
             "neighbor*", "neighbour*"],
     "answers": ["Fresh snow is full of tiny air pockets between the flakes, so it soaks up sound like acoustic "
                 "foam, especially high-pitched noise, and even a few inches can noticeably hush a street. Fewer "
                 "cars and people out adds to it. Once the snow melts and refreezes into a hard crust, it reflects "
                 "sound instead, and noises can carry farther than usual."],
     "ask": ""},

    {"id": "weather.snow.squeak",
     "any": ["squeak*", "squeaky", "crunch*", "crunchy", "creak*", "creaky"],
     "also": [_SNOW, ["why", "how come", "what makes", "reason", "does", "when"]],
     "not": ["shoes", "floor*", "bed", "door*", "hinge*", "brakes", "car", "tire*", "tires", "teeth", "knee*",
             "joint*", "roof"],
     "answers": ["Snow squeaks when it's really cold, below about -10 °C (14 °F): the ice crystals are too cold to "
                 "melt a thin, slippery film under your boots, so they snap and grind against each other, which "
                 "makes that squeaky crunch. In milder snow near freezing the crystals slide over a film of water, "
                 "so you get a soft crunch or hardly any sound."],
     "ask": ""},

    {"id": "weather.snow.igloo_fort",
     "any": ["igloo", "igloos", "snow fort*", "snowfort*", "quinzhee*", "quinzee*", "snow cave*", "snow house*",
             "snow castle*", "snow wall*"] + _HOW,
     "also": [["igloo", "igloos", "snow fort*", "snowfort*", "quinzhee*", "quinzee*", "snow cave*", "snow house*",
               "snow castle*", "snow wall*"], _HOW],
     "not": ["minecraft", "game", "cooler", "tent", "hotel", "restaurant", "dome"],
     "answers": ["Use wet, packable snow near freezing. Either heap snow into a big mound, stamp it down, let it set "
                 "for an hour or two and hollow it out (a quinzhee), or pack snow into a plastic storage tub, tip "
                 "out the blocks and stack them in a rising spiral, leaning each row in a little. Keep the walls at "
                 "least 30 cm (1 foot) thick, poke an air hole in the roof, and never let kids dig into roadside "
                 "snowbanks, where plows can bury them."],
     "ask": ""},

    {"id": "weather.snow.sledding",
     "any": ["sled", "sleds", "sledding", "sledge", "sledges", "sledging", "toboggan*", "saucer sled*",
             "snow tube", "snow tubes", "snow tubing"],
     "also": [["safe", "safely", "safety", "safest", "helmet*", "kids", "children", "toddler*", "little ones",
               "child", "tips", "hill", "hills", "injur*", "dangerous", "careful", "son", "daughter"]],
     "not": ["dog sled*", "dogsled*", "dog sledding", "husky", "huskies", "bobsled*", "skeleton", "luge",
             "olympic*", "buy", "best sled", "brand*", "lapland", "tour", "tours"],
     "answers": ["Pick a gentle hill with a long, flat run-out, well away from roads, trees, fences, ponds and "
                 "parking lots, and ride feet-first, sitting up, never head-first. Put a helmet on kids (a ski or "
                 "bike helmet works), send them down one at a time and have them walk back up along the side, and "
                 "use a sled they can steer rather than an inner tube. Little ones should ride with an adult."],
     "ask": ""},

    {"id": "weather.snow.snowflakes_unique",
     "any": ["snowflake", "snowflakes", "snow flake", "snow flakes", "snow crystal*", "six", "6", "sides", "sided",
             "hexagon*", "different", "unique", "alike", "identical", "symmetr*"],
     "also": [["snowflake", "snowflakes", "snow flake", "snow flakes", "snow crystal*"],
              ["different", "unique", "alike", "identical", "same", "two", "match*", "six", "6", "sides", "sided",
               "shape", "shapes", "shaped", "hexagon*", "symmetr*"]],
     "not": ["craft*", "paper", "cut out", "decoration*", "ornament*", "draw*", "insult", "generation", "politic*",
             "woke", "snowflake generation", "cookie*", "tattoo*"],
     "answers": [_snowflakes],
     "ask": ""},

    {"id": "weather.snow.salt_timing",
     "any": ["salt", "salting", "salted", "rock salt", "road salt", "de icer*", "deicer*", "de icing", "deicing",
             "ice melt", "brine", "grit", "gritting", "calcium chloride"],
     "also": [_SNOW + ["ice", "icy", "freez*", "frozen", "driveway*", "sidewalk*", "pavement*", "path", "paths",
                       "steps", "walkway*", "porch", "road", "roads", "cold", "colder", "winter", "below zero"],
              ["before", "after", "when", "timing", "work", "works", "working", "stop*", "too cold", "cold",
               "temperature*", "how much", "best", "better", "which", "should i", "does"]],
     "not": ["cook*", "food", "recipe*", "pasta", "water softener*", "pool", "bath", "epsom", "lamp", "diet",
             "sodium", "blood pressure", "pet", "dog", "dogs", "paws", "paw", "cat", "car wash", "rust*",
             "corrod*", "damage*", "ruin*", "bad for", "harm*", "lawn", "grass", "plants", "sea salt", "salt water"],
     "answers": ["Do both, lightly: before the storm, spray brine or scatter a thin layer of salt so ice can't bond "
                 "to the pavement, then shovel first and salt after, since salt on deep snow just makes slush. A "
                 "12-ounce (350 ml) coffee mug is enough for a 20-foot driveway. Rock salt slows down below about "
                 "-9 °C (15 °F) and barely works under -18 °C (0 °F), so in deep cold switch to calcium chloride "
                 "or use sand for grip."],
     "ask": ""},

    {"id": "weather.snow.snow_blower",
     "any": ["snow blower*", "snowblower*", "snow thrower*", "snowthrower*", "plow service", "hire a plow",
             "snow removal service*"],
     "also": [["worth", "buy", "buying", "get one", "need one", "should i", "vs", "versus", "or", "instead",
               "better", "which", "what kind", "single stage", "two stage", "size", "type", "types"]],
     "answers": ["It's worth it if you have a long or wide driveway, get several big snowfalls a winter, or have a "
                 "bad back or heart trouble; for a short path and light snow, a good ergonomic shovel is cheaper "
                 "and fine. A single-stage blower ($300 to $700) handles up to about 20 cm (8 inches) on pavement, "
                 "and a two-stage model ($800 to $2,000) chews through deep, wet snow and the heavy ridge the plow "
                 "leaves at the end of the driveway."],
     "ask": ""},

    {"id": "weather.snow.school_closures",
     "any": ["snow day", "snow days", "cancel school", "school cancel*", "schools close", "school closing*",
             "school closure*", "close school*", "closes school*", "school closed", "schools closed",
             "close the school*", "delay*", "cancel*", "close", "closed", "closing"],
     "also": [["school", "schools", "classes", "class", "snow day", "snow days"],
              _SNOW + ["ice", "icy", "cold", "weather", "inches", "cm", "snowstorm*", "blizzard*"],
              ["how much", "how many inches", "how many", "what decides", "who decides", "how do they decide",
               "decide*", "when do", "why do", "how cold", "what makes", "criteria", "reason", "how bad"]],
     "answers": ["There's no set amount: it depends on where you live and whether the roads are safe for buses. "
                 "In snowy places like Minnesota or Buffalo schools often stay open through 15 cm (6 inches) or "
                 "more because the plows are ready, while in the South an inch or two of snow, or any ice, can "
                 "close them. Ice, dangerous wind chills and snow falling during the morning commute matter as "
                 "much as the total."],
     "ask": ""},

    {"id": "weather.snow.avalanche_caught",
     "any": ["caught", "buried", "survive", "surviving", "survived", "swept", "trapped", "air pocket",
             "what to do", "what should i do", "what do i do", "what do you do", "in an avalanche",
             "during an avalanche", "if an avalanche"],
     "also": [_AVALANCHE,
              ["caught", "buried", "survive", "surviving", "survived", "swept", "trapped", "hit", "hits",
               "in an avalanche", "during an avalanche", "if an avalanche", "under the snow"]],
     "not": ["buried treasure", "beacon", "beacons", "probe", "shovel", "gear", "kit", "course", "forecast*"],
     "answers": ["Yell, then try to get off the slide to the side, ditch your poles and fight to stay on the surface "
                 "with swimming or rolling moves, grabbing a tree if you can. As it slows, push one hand up toward "
                 "the surface and cup the other arm in front of your face to make an air pocket, taking a deep "
                 "breath before it stops, since the snow sets like concrete. Then stay calm to save air: most "
                 "people who survive a burial are dug out by their partners within 15 minutes."],
     "ask": ""},

    {"id": "weather.snow.avalanche_danger_scale",
     "any": ["danger rating*", "danger level*", "danger scale", "rating", "ratings", "level", "levels", "scale",
             "considerable", "moderate", "avalanche forecast*", "avalanche report*", "avalanche bulletin*"],
     "also": [_AVALANCHE,
              ["mean", "means", "meaning", "what is", "what are", "what do", "what does", "explain*", "levels",
               "ratings", "scale", "considerable", "moderate", "read", "understand"]],
     "answers": ["Avalanche forecasts in North America and Europe use five levels: 1 Low (generally safe, watch for "
                 "isolated unstable spots), 2 Moderate (danger on specific slopes), 3 Considerable (dangerous, "
                 "careful route-finding essential, and the level where most fatal accidents happen), 4 High (stay "
                 "off avalanche terrain) and 5 Extreme (avoid all avalanche terrain). Check your regional "
                 "avalanche center every morning, since the rating changes with elevation and slope direction."],
     "ask": ""},

    {"id": "weather.snow.avalanche_course",
     "any": ["course", "courses", "class", "classes", "training", "trained", "certification*", "certified",
             "aiare", "level 1", "lesson*", "learn"],
     "also": [_AVALANCHE + ["backcountry", "back country", "off piste", "ski touring", "splitboard*"],
              ["course", "courses", "class", "classes", "training", "trained", "certification*", "certified",
               "aiare", "level 1", "lesson*", "learn"]],
     "not": ["ski school", "beginner lesson*", "first time skiing", "snowboard lesson*", "kids lesson*"],
     "answers": ["Yes, before your first backcountry trip take a recreational Level 1 avalanche course (AIARE 1 in "
                 "the US, AST 1 in Canada): about three days, partly out in the snow, usually a few hundred "
                 "dollars. It teaches you to read the avalanche forecast, pick safer terrain and run a companion "
                 "rescue with beacon, probe and shovel, and your group should practice beacon searches every "
                 "season."],
     "ask": ""},
]
