"""Gardening asks the gardening rows miss: what to plant late in the season, before the first frost, in a
cold climate. Protecting plants from a coming frost is weather.cold.frost_plants. Also whether a community
garden plot is worth it. Also yellow lower leaves on vegetable plants."""

def _yellow_leaves(turn, ctx):
    tail = (" Brown spots with rings on those leaves point to early blight instead."
            if turn.wordset & {"tomato", "tomatoes"} else "")
    return ("A few yellow leaves at the bottom are normal: as the plant grows, it lets its oldest, shaded leaves die "
            "off, so just pinch them off. If the yellowing keeps climbing, soggy roots or a lack of nitrogen are the "
            "usual causes, so let the top inch of soil dry between waterings and feed with a balanced vegetable "
            "fertilizer." + tail)


ENTRIES = [
    {"id": "hobbies.garden.before_frost",
     "any": ["before the first frost", "before first frost", "before the frost", "before frost", "before it freezes",
             "before the ground freezes", "before winter", "before it gets cold", "early fall", "early autumn",
             "late summer", "late season", "cool season", "cool weather crops", "cold weather crops", "cold hardy",
             "cold tolerant", "frost tolerant", "frost hardy", "handle frost", "tolerate frost", "survive frost",
             "survive a frost", "cold winters", "cold climate*", "short growing season", "short season"],
     "also": [["vegetable*", "veggie*", "veg", "crop", "crops", "greens", "garden", "garlic", "lettuce", "spinach",
               "kale", "plant", "plants", "grow", "sow", "seeds"],
              ["what", "which", "can i", "can still", "should i", "still plant", "still grow", "anything",
               "something", "ideas", "suggest*", "recommend*", "best"]],
     "not": ["cover", "covers", "covering", "protect*", "frost cloth", "bring inside", "bring them in", "lawn",
             "grass", "tree*", "shrub*", "roses", "house plant*", "houseplant*", "indoor*", "pipes", "car",
             "harvest", "store", "storing", "flower*", "bulb*", "tulip*", "daffodil*", "perennial*", "mums",
             "chore*", "clean up", "cleanup", "prepare", "prep", "winterize", "mulch*", "prune", "pruning",
             "fertiliz*"],
     "answers": ["Go for quick, frost-tolerant crops: radishes are ready in about 4 weeks, and spinach, lettuce, "
                 "arugula, kale, turnips and Asian greens in 6 to 8, and kale and spinach even taste sweeter after a "
                 "light frost. Count back from your area's first frost date to time the sowing, and push garlic "
                 "cloves into the soil in mid-fall to dig up next summer."],
     "ask": ""},
    {"id": "hobbies.garden.community_plot_worth",
     "any": ["community garden*", "allotment*", "garden plot*", "shared garden*"],
     "also": [["worth", "should i join", "is it worth", "good idea", "join one", "join a", "joining", "get a plot",
               "rent a plot"]],
     "not": ["start a community garden", "starting a community garden", "start one", "set up", "organize", "create",
             "neighborhood", "neighbourhood", "for the community", "for a community", "kids", "school", "class",
             "students", "environment"],
     "answers": ["Usually yes, if you lack sunny space at home: a plot costs about $20 to $100 a year, and you get good "
                 "soil, water on site and neighbors who share seeds, tools and tips. The catch is commitment, since "
                 "most gardens expect you to visit a few times a week in summer and help with shared chores. Ask to "
                 "tour it first and check whether there's a waitlist."],
     "ask": ""},
    {"id": "hobbies.garden.yellow_lower_leaves",
     "any": ["yellow leaves", "leaves turning yellow", "leaves are turning yellow", "leaves turn yellow",
             "leaves have turned yellow", "leaves going yellow", "turning yellow", "turn yellow", "going yellow",
             "yellowing"],
     "also": [["bottom", "lower", "lowest", "older leaves", "oldest leaves", "base of the plant", "near the soil",
               "normal", "doing something wrong", "doing wrong", "should i worry", "worried", "is this bad"],
              ["tomato", "tomatoes", "pepper", "peppers", "plant", "plants", "cucumber*", "squash", "zucchini",
               "bean", "beans", "vegetable*", "veggie*", "seedling*", "potato*", "eggplant*", "garden"]],
     "not": ["houseplant*", "house plant*", "indoor*", "pothos", "monstera", "succulent*", "lawn", "grass", "tree",
             "trees", "shrub*", "hedge*", "dog", "cat", "skin", "nails", "teeth", "eyes", "urine"],
     "answers": [_yellow_leaves],
     "ask": ""},
]
