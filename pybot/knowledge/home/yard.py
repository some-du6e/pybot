"""Yard basics: mowing, watering the lawn, brown patches, seeding grass, weeds without chemicals, leaves
and getting the house and yard ready for winter. Plant care depth is task #118's; composting is the
fallback topic home.compost."""

_LAWN = ["lawn", "lawns", "grass", "yard", "turf", "garden", "backyard", "front yard", "back yard"]

ENTRIES = [
    {"id": "home.yard.mowing",
     "any": ["mow", "mows", "mowing", "mowed", "mown", "cut the grass", "cut my grass", "cutting the grass",
             "cut the lawn", "cutting the lawn", "cut my lawn", "cutting grass", "grass cut"],
     "also": [["how often", "how frequently", "how many times", "how high", "how short", "how low", "height", "when",
               "best time", "every week", "frequency", "schedule", "length", "tall", "long", "right way",
               "tips", "properly"]],
     "not": ["buy", "best mower", "which mower", "lawn mower brand*", "electric or gas", "gas or electric",
             "robot mower*", "start*", "will not start", "repair", "fix", "sharpen*", "oil change"],
     "answers": ["During the growing season, mow about once a week, every 5 to 7 days in spring when grass grows "
                 "fastest, and less often in summer heat or drought. Follow the one-third rule, never cutting more "
                 "than a third of the blade at a time, and keep most lawns at 6 to 9 cm (2.5 to 3.5 inches). Keep "
                 "the blade sharp and mow when the grass is dry."]},
    {"id": "home.yard.watering",
     "any": ["water the lawn", "water my lawn", "watering the lawn", "watering my lawn", "water the grass",
             "water my grass", "watering the grass", "watering my grass", "water grass", "water a lawn",
             "lawn watering", "watering grass", "sprinkler", "sprinklers", "water the yard", "water my yard",
             "watering the yard"],
     "also": [["how often", "how much", "how long", "when", "best time", "summer", "hot", "heat", "drought", "morning",
               "night", "evening", "minutes", "times a week", "every day", "daily", "should i", "too much",
               "enough", "schedule"]],
     "not": ["seed", "seeds", "new grass", "plants", "vegetable*", "tomato*", "flowers", "houseplant*", "sprinkler system install*",
             "kids", "play"],
     "answers": ["Water deeply but not often: about 2.5 cm (1 inch) a week including rain, in one or two long "
                 "sessions, so the roots grow deep. Water early in the morning, before 10 am, so less evaporates and "
                 "the grass dries before night, which prevents fungus. Set an empty tuna can on the lawn to time how "
                 "long your sprinkler takes to fill it to an inch."]},
    {"id": "home.yard.brown_patches",
     "any": ["brown patch*", "brown spot*", "dead patch*", "dead spot*", "bare patch*", "bare spot*", "yellow patch*",
             "yellow spot*", "turning brown", "going brown", "turned brown", "is brown", "are brown", "grass is dying",
             "lawn is dying", "dying grass", "dead grass", "brown grass", "dried out", "looks dead", "dying lawn",
             "patchy", "thinning", "thin grass", "turning yellow"],
     "also": [["grass", "lawn", "lawns", "yard", "turf"]],
     "not": ["houseplant*", "plant leaves", "tree", "trees", "hedge*", "shrub*", "christmas tree", "artificial"],
     "answers": ["The usual causes are uneven watering or drought, dog urine (brown spots ringed with dark green), grubs "
                 "eating the roots (the turf lifts up like a loose rug), fungus in hot, humid weather, or mowing too "
                 "short. Water deeply once or twice a week in the morning, raise the mower blade, and rake out the "
                 "dead grass and reseed bare spots in early fall or spring."]},
    {"id": "home.yard.grass_seed",
     "any": ["grass seed*", "seed the lawn", "seed my lawn", "seeding the lawn", "seeding my lawn", "overseed*",
             "over seed*", "reseed*", "re seed*", "plant grass", "planting grass", "sow grass", "sowing grass",
             "new lawn", "lawn seed", "grow grass", "growing grass", "start a lawn", "patch the lawn",
             "patch my lawn", "sod", "lay turf", "laying turf", "laying sod"],
     "not": ["houseplant*", "cat grass", "wheatgrass", "aquarium", "fish tank", "artificial"],
     "answers": ["For most cool-season lawns (fescue, ryegrass, bluegrass), early fall is best: the soil is still warm "
                 "and weeds are slowing down, with spring as the second choice. Warm-season grasses like Bermuda and "
                 "zoysia go in from late spring to early summer. Rake the soil loose, spread the seed evenly, press "
                 "it in, and keep the top lightly moist with short daily watering until it's about 5 cm (2 inches) "
                 "tall."]},
    {"id": "home.yard.weeds",
     "any": ["weed", "weeds", "weeding", "dandelion*", "crabgrass", "clover in my lawn", "clover in the lawn"],
     "also": [["without chemicals", "naturally", "natural", "organic", "non toxic", "no chemicals", "chemical free",
               "safe for pets", "safe for kids", "pet safe", "kid safe", "vinegar", "boiling water", "by hand",
               "get rid", "kill", "killing", "stop", "prevent", "control", "keep", "out of", "taking over",
               "everywhere", "pull", "pulling", "remove", "removing"]],
     "not": ["smoke weed", "smoking weed", "marijuana", "cannabis", "weed out", "weed through", "weeding out", "high",
             "edible*", "legal", "seaweed", "duckweed", "tumbleweed", "aquarium", "pond", "dispensary", "vape*",
             "gummies", "candidates", "applicants", "resume*"],
     "answers": ["Pull weeds by hand after rain, when the soil is soft and the whole root comes out, then cover bare soil "
                 "with 5 to 8 cm (2 to 3 inches) of mulch so new ones can't sprout. Pour boiling water on weeds in "
                 "paving cracks and hoe young weeds on dry days. In the lawn, mowing high and feeding the grass "
                 "crowds weeds out, and corn gluten meal in early spring stops some seeds sprouting."]},
    {"id": "home.yard.leaves",
     "any": ["rake leaves", "raking leaves", "rake the leaves", "raking the leaves", "rake my leaves", "leaf blower*",
             "fallen leaves", "leaf cleanup", "leaf clean up", "leaf removal", "fall leaves", "autumn leaves",
             "leaves on my lawn", "leaves on the lawn", "leaves in my yard", "leaves in the yard",
             "leaves off the lawn", "leaves from the lawn", "clear leaves", "clean up leaves", "pick up leaves",
             "get rid of leaves", "do with leaves", "do with the leaves", "do with fallen leaves", "bag leaves",
             "bagging leaves", "mulch leaves", "mulching leaves", "mulch the leaves", "pile of leaves",
             "piles of leaves", "leaves everywhere"],
     "not": ["poker", "money", "tea", "kids", "jump", "craft*", "art"],
     "answers": ["The fastest way is often not raking at all: run the mower over a thin layer of leaves to chop them "
                 "into mulch that feeds the lawn. For thick piles, rake or blow them onto a tarp and drag it to the "
                 "compost or curb instead of bagging as you go, and work with the wind, not against it. Do it when "
                 "the leaves are dry, with a wide, lightweight leaf rake and gloves."]},
    {"id": "home.yard.winter_prep",
     "any": ["ready for winter", "ready for fall", "ready for autumn", "prepare for winter", "preparing for winter",
             "prep for winter", "winterize", "winterise", "winterizing", "winterising", "winter proof",
             "before winter", "before the winter", "before it gets cold", "for the cold months", "for colder weather",
             "for cold weather", "for the cold weather", "fall cleanup", "fall clean up", "autumn cleanup",
             "put the garden to bed", "put my garden to bed", "fall yard", "autumn yard"],
     "also": [["yard", "garden", "lawn", "backyard", "garden beds", "flower beds", "outdoor", "outside", "patio"]],
     "not": ["car", "dog", "cat", "chicken*", "bee*", "pool", "boat", "rv", "motorcycle", "bike", "skin", "wardrobe",
             "clothes", "wear"],
     "answers": ["Rake or mulch the leaves, give the lawn a final mow and a fall feed, and plant spring bulbs before the "
                 "ground freezes. Drain and store hoses, shut off the outdoor faucets, clean and put away tools and "
                 "patio furniture, and spread mulch around shrubs and perennials to protect their roots."]},
    {"id": "home.house.winter_prep",
     "any": ["ready for winter", "ready for fall", "ready for autumn", "prepare for winter", "preparing for winter",
             "prep for winter", "winterize", "winterise", "winterizing", "winterising", "winter proof",
             "before winter", "before the winter", "before it gets cold", "for the cold months", "for colder weather",
             "for cold weather", "for the cold weather", "fall maintenance", "autumn maintenance", "fall checklist",
             "winter checklist", "fall home maintenance", "fall to do list", "winter home maintenance"],
     "also": [["house", "home", "apartment", "flat", "condo", "cabin", "roof", "gutters", "windows", "pipes",
               "furnace", "boiler", "heating", "property", "fall maintenance", "autumn maintenance", "fall checklist",
               "winter checklist", "fall home maintenance", "winter home maintenance"]],
     "not": ["yard", "garden", "lawn", "backyard", "car", "dog", "cat", "chicken*", "bee*", "pool", "boat", "rv",
             "motorcycle", "bike", "skin", "wardrobe", "clothes", "wear", "kids", "baby"],
     "answers": ["Before the cold sets in, clean the gutters, have the furnace or boiler serviced and change its filter, "
                 "test the smoke and carbon monoxide alarms, and seal drafts around doors and windows. Drain and shut "
                 "off the outdoor faucets, store the hoses, set ceiling fans to clockwise, and check the roof for "
                 "loose or missing shingles."]},
]
