"""Measurement in daily life: precise vs accurate on a real instrument,
measuring without the right tool (a teaspoon, a tree's height, grams with only cups), cup sizes,
butter sticks, oven thermometers, significant figures and why the US kept inches."""

ENTRIES = [
    {"id": "school.measure.precise_not_accurate",
     "any": ["every time", "each time", "same number", "same reading", "same result", "same weight",
             "consistently", "consistent", "always reads", "always shows", "always says", "always off", "reads about",
             "reads high", "reads low", "off by", "too high", "too low", "heavy", "repeat*", "same spot", "cluster*"],
     "also": [["precise", "precision"], ["accurate", "accuracy", "inaccurate"]],
     "answers": ["It's precise but not accurate. Precision means repeated readings agree with each other, and "
                 "accuracy means they match the true value, so an instrument that gives the same answer every time "
                 "but is always off by the same amount is precise and inaccurate. That steady offset is a "
                 "systematic error: recalibrate it, or just subtract the difference from each reading."],
     "ask": "", "weight": 0.15},
    {"id": "school.measure.estimate_spoon",
     "any": ["estimate", "estimating", "eyeball*", "guess", "without a teaspoon", "without a tablespoon",
             "without measuring", "without a measuring", "without spoons", "lost my", "do not have measuring",
             "do not have a measuring", "do not have a teaspoon", "do not have a tablespoon", "no measuring",
             "missing my", "approximat*", "thumb", "palm"],
     "also": [["teaspoon*", "tablespoon*", "tsp", "tbsp", "measuring spoon*"]],
     "not": ["how many teaspoons", "how many tablespoons", "in a cup", "per cup", "grams in", "ounces",
             "without a teaspoon of", "without a tablespoon of", "substitut*", "instead of", "replace*"],
     "answers": ["Use your hand: a teaspoon is about the size of the top joint of your thumb, and a tablespoon about "
                 "your whole thumb. From the cutlery drawer, a small coffee spoon, lightly heaped, holds about a "
                 "teaspoon and a soup spoon about a tablespoon. With salt, add a bit less than you think and taste, "
                 "since you can always add more."],
     "ask": ""},
    {"id": "school.measure.flour_cup_grams",
     "any": ["in grams", "grams", "gram", "g of flour", "weigh*"],
     "also": [["cup", "cups", "measuring cup*"], ["flour"]],
     "not": ["sugar", "butter", "protein", "calorie*"],
     "answers": ["Count about 120 to 125 grams per US cup of all-purpose or bread flour, spooned into the cup and "
                 "leveled off with a knife; scooping straight from the bag packs in up to 20 percent more. So 500 "
                 "grams is about 4 cups. A cheap kitchen scale is the surest fix if you bake often, since cups vary "
                 "so much with flour."],
     "ask": "", "weight": 0.05},
    {"id": "school.measure.tree_height",
     "any": ["height", "tall", "how high"],
     "also": [["tree", "trees", "building", "flagpole", "pole", "tower"],
              ["measure", "measuring", "estimate", "estimating", "figure out", "work out", "find out", "tell how",
               "calculate", "without climbing", "from the ground"]],
     "not": ["my height", "my child", "my kid", "grow taller", "growth"],
     "answers": ["Use shadows on a sunny day: measure the tree's shadow and the shadow of a stick of known height, "
                 "then tree height = stick height x tree shadow / stick shadow. No sun? Hold a stick upright at "
                 "arm's length, cut to the same length as your arm, and walk back until it covers the tree from "
                 "base to tip: your distance from the trunk is about the tree's height."],
     "ask": ""},
    {"id": "school.measure.dry_liquid_cups",
     "any": ["dry and liquid", "liquid and dry", "dry measuring cup*", "liquid measuring cup*", "dry vs liquid",
             "liquid vs dry", "dry versus liquid", "liquid versus dry", "dry cup*", "liquid cup*",
             "pyrex cup*", "measuring jug*"],
     "answers": ["Dry cups are meant to be filled to the brim and leveled off with a knife, which is why they come "
                 "in nested sizes, while a liquid cup is a clear jug with a spout and lines below the rim, so you can "
                 "fill to the mark without spilling and read it at eye level. They hold the same volume, but flour in "
                 "a liquid cup can't be leveled, so it usually comes out off."],
     "ask": "", "weight": 0.1},
    {"id": "school.measure.uk_us_cup",
     "any": ["uk", "british", "australia*", "metric cup*", "imperial", "canad*", "same size", "different size*",
             "american cup*", "us cup*"],
     "also": [["cup", "cups"]],
     "not": ["world cup*", "coffee", "tea", "bra"],
     "answers": ["Not quite. A US cup is about 240 ml, while the metric cup used in Australia, New Zealand and "
                 "Canada is 250 ml, and the old British imperial cup was 284 ml. The difference rarely ruins a "
                 "recipe, but most UK recipes now give grams and milliliters instead, so a kitchen scale and a "
                 "measuring jug sidestep the problem."],
     "ask": ""},
    {"id": "school.measure.butter_stick",
     "any": ["stick of butter", "sticks of butter", "butter stick*", "stick butter"],
     "answers": ["A US stick of butter weighs 113 grams (4 ounces), which is half a cup or 8 tablespoons, and the "
                 "wrapper is usually marked in tablespoons so you can cut off what you need. Four sticks make a pound."],
     "ask": "", "weight": 0.1},
    {"id": "school.measure.oven_temperature",
     "any": ["oven thermometer*", "oven temperature", "oven temp", "oven is accurate", "oven accurate",
             "oven runs hot", "oven runs cold", "oven is off", "oven is hotter", "oven is cooler", "true temperature"],
     "also": [["oven", "ovens", "thermometer*"]],
     "answers": ["Buy an oven thermometer, which costs a few dollars, hang it in the middle of the center rack, "
                 "preheat to 350 F (175 C) and read it after 20 minutes. Home ovens are often 15 to 25 degrees off, "
                 "and many let you adjust the setting in the menu; otherwise just set the dial higher or lower to "
                 "make up the difference."],
     "ask": ""},
    {"id": "school.measure.sig_figs",
     "any": ["significant figure*", "significant digit*", "sig fig*", "sigfig*"],
     "answers": ["Significant figures are the digits in a measurement you actually know, plus one estimated digit, "
                 "so they show how precise it is. All nonzero digits count, zeros between them count (205 has "
                 "three), leading zeros don't (0.004 has one), and trailing zeros count only after a decimal point "
                 "(2.50 has three). When you multiply or divide, round the answer to the fewest significant figures "
                 "in your numbers."],
     "ask": ""},
    {"id": "school.measure.us_customary",
     "any": ["inches", "inch", "feet", "foot", "miles", "pounds", "fahrenheit", "imperial", "customary",
             "metric system"],
     "also": [["metric", "go metric", "switch*", "still use", "still uses", "why does the us", "why do americans",
               "why does america", "why do we still"]],
     "not": ["convert", "how many", "how much is"],
     "answers": ["Mostly cost and habit. When the metric system spread in the 1800s, the US already had factories, "
                 "deeds and roads built on inches, feet and pounds, and the 1975 Metric Conversion Act made "
                 "switching voluntary, so most people never did. Science, medicine and the military use metric, and "
                 "Liberia and Myanmar are the only other countries that haven't officially adopted it."],
     "ask": ""},
]
