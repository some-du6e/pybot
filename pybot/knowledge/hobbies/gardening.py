"""Gardening as a hobby ("I'm interested in gardening. <ask>?"): when to plant, pests, easy first
plants, hardiness zones, getting started, benefits, time and cost. Soil, watering, sun, raised beds,
fertilizer and the other bed-by-bed asks are pybot/knowledge/home/garden.py's; composting is in
compost.py. Landscaping and lawns stay with Home."""

# Words that put the ask in a vegetable or flower garden.
_GARDEN = ["garden", "gardens", "gardening", "gardener", "gardeners", "vegetable*", "veggie*", "plants",
           "flowers", "crops", "herbs", "seeds", "seedlings", "raised bed*", "flower bed*", "yard", "backyard",
           "planting"]

# Other senses of plant and grow, indoor plants and other gardens.
_NOT_GARDEN = ["houseplant*", "house plant*", "indoor plant*", "succulent*", "cactus*", "cacti", "orchid*",
               "power plant*", "plant based", "plant cell*", "photosynthesis", "school project", "zen garden*",
               "beer garden*", "kindergarten*", "garden party", "olive garden", "madison square garden"]

# Asks about doing something in your own garden.
_DO = ["plant", "planting", "grow", "growing", "sow", "sowing", "what can i", "what should i", "what do i",
       "how do i", "how should i", "how can i", "prepare", "get ready", "tasks", "chores", "care for", "take care",
       "look after", "protect", "tips", "advice", "my garden", "my plants", "my vegetables", "my flowers", "to do"]

# Why plants change with the seasons is school science, not garden advice.
_SCIENCE = ["why do", "why does", "why are", "why is", "what happens", "how do plants", "how does a plant",
            "how do trees", "how do flowers", "dormant", "dormancy", "survive", "photosynthesis", "leaves change",
            "change color", "change colour", "lose their leaves", "hibernat*", "migrat*", "science", "project"]

ENTRIES = [
    {"id": "hobbies.garden.when_to_plant",
     "any": ["when should i plant", "when do i plant", "when can i plant", "when to plant", "when should i start planting",
             "when to start planting", "when do i start planting", "when should i start my garden",
             "when should i sow", "when to sow", "best time to plant", "best time of year to plant",
             "best time to start planting", "best time of year to start planting", "best time to start a garden",
             "best time of year to start a garden", "best time to start my garden", "best season to plant",
             "planting season", "what month should i plant", "what month to plant", "too late to plant",
             "too early to plant", "time of year to plant", "what time of year", "start planting",
             "when can i start planting"],
     "also": [_GARDEN + ["plant", "sow"]],
     "not": _NOT_GARDEN + _SCIENCE + ["tree*", "shrub*", "hedge*", "grass", "lawn", "sod", "bulb*", "tulip*", "daffodil*",
                           "garlic", "tomato*", "evidence", "idea*", "seed money", "seed round"],
     "answers": ["Most vegetables and flowers go in after your last spring frost, usually between March and May "
                 "depending on where you live. Peas, lettuce, spinach, radishes and potatoes can go in 2 to 4 weeks "
                 "before it, while tomatoes, peppers, squash, beans and basil wait until the soil is warm, a week or "
                 "two after. Garlic and spring bulbs like tulips are planted in the fall."]},
    {"id": "hobbies.garden.pests",
     "any": ["pest*", "bugs", "insects", "aphid*", "slugs", "snails", "caterpillar*", "beetles", "critters",
             "whitefl*", "spider mites", "hornworm*", "grubs", "cabbage worm*"],
     "also": [_GARDEN + ["my plants", "tomato*", "lettuce", "kale", "cabbage*", "leaves", "beans"],
              ["keep", "get rid", "rid of", "control*", "natural*", "organic*", "without chemicals",
               "without pesticides", "deal with", "stop", "prevent*", "protect*", "repel*", "deter*", "away",
               "eating", "kill*", "spray*", "safe", "what can i do", "how do i", "how can i", "what should i do",
               "help", "tips", "problem*"]],
     "not": _NOT_GARDEN + _SCIENCE + ["deer", "rabbit*", "squirrel*", "groundhog*", "raccoon*", "moles", "voles", "birds",
                           "pollinat*", "help plants", "food chain*",
                           "chipmunk*", "in my house", "in the house", "kitchen", "pantry", "bed bug*", "bedbug*",
                           "lawn", "grass", "dog", "dogs", "cat", "cats", "fleas", "ticks", "mosquito*", "wasp*",
                           "hornet*", "termite*", "cockroach*", "roach*", "mice", "rats", "types of", "kinds of",
                           "what are common", "compost*", "roses"],
     "answers": ["Start with prevention: healthy soil, plants spaced for airflow, and a look under the leaves every "
                 "few days. Hand-pick caterpillars and beetles, blast aphids off with a hose, and use insecticidal "
                 "soap or neem oil for bad outbreaks. Beer traps or copper tape stop slugs, and marigolds, dill and "
                 "alyssum bring in ladybugs and hoverflies that eat pests."]},
    {"id": "hobbies.garden.easy_plants",
     "any": ["easy plants", "easiest plants", "easy to grow", "easiest to grow", "easiest things to grow",
             "easy things to grow", "plants for beginners", "plants for a beginner", "beginner plants",
             "beginner friendly plants", "good plants for", "best plants for", "hard to kill", "low maintenance plants",
             "what should i grow first", "what should i plant first", "what to grow first", "what to plant first",
             "what should i grow", "what should i plant", "what can i grow", "what can i plant", "what to plant",
             "what to grow", "good first plants", "easy first plants"],
     "also": [["garden", "gardens", "gardening", "gardener*", "outdoor*", "yard", "backyard", "outside",
               "vegetable garden*", "flower bed*", "raised bed*"]],
     "not": _NOT_GARDEN + _SCIENCE + ["indoor*", "inside", "apartment", "office", "bedroom", "shade", "shady", "pots",
                           "containers", "balcony", "patio", "winter", "fall", "autumn", "vegetable*", "veggie*",
                           "herbs", "herb", "flower*", "tree*", "shrub*", "kids", "children", "school", "weed",
                           "marijuana", "cannabis", "beard", "hair", "business", "money", "aquarium", "fish tank",
                           "bees", "butterfl*", "pollinator*", "deer", "rabbit*"],
     "answers": ["Great first plants are lettuce, radishes, bush beans, zucchini and cherry tomatoes for vegetables, "
                 "basil, mint and chives for herbs, and marigolds, zinnias, sunflowers and nasturtiums for flowers. "
                 "They grow fast from seed or starter plants, forgive a missed watering, and do well in full sun, "
                 "6 or more hours a day."]},
    {"id": "hobbies.garden.zones",
     "any": ["hardiness zone*", "growing zone*", "gardening zone*", "garden zone*", "planting zone*", "usda zone*",
             "what zone", "my zone", "zone am i in", "zone i am in", "zone do i live in", "zone mean", "zone means",
             "plant hardiness"],
     "also": [["garden*", "plant*", "grow*", "hardiness", "usda", "perennial*", "seed*", "frost"]],
     "not": ["time zone*", "school zone*", "flood zone*", "red zone", "comfort zone", "end zone", "zone out",
             "friend zone", "war zone", "heart rate", "training", "zone 2", "zone two", "cardio", "parking"],
     "answers": ["A hardiness zone tells you which perennials, shrubs and trees survive the winter where you live. "
                 "The USDA map splits the US into zones 1 to 13 by the average coldest winter night, each zone 10°F "
                 "apart, so zone 6 winters drop to between -10 and 0°F. Look yours up by ZIP code on the USDA "
                 "website and choose plants rated for your zone or colder."]},
    {"id": "hobbies.garden.getting_started",
     "any": ["get started with gardening", "get started gardening", "getting started with gardening",
             "start gardening", "starting gardening", "begin gardening", "start a garden", "starting a garden",
             "start my first garden", "start a vegetable garden", "starting a vegetable garden",
             "start a veggie garden", "start my own garden", "start my garden", "new to gardening",
             "my first garden", "how do i get started", "how should i get started", "how can i get started",
             "where do i start", "where should i start", "where do i begin", "where should i begin",
             "how do i start", "how do i begin", "how should i start", "first steps", "first step"],
     "also": [["gardening", "garden", "gardener*", "vegetable garden*", "veggie garden*", "grow my own",
               "growing my own"]],
     "not": _NOT_GARDEN + ["school garden*", "community garden*", "rooftop", "balcony", "pots", "containers",
                           "indoor*", "inside", "apartment", "herb*", "rock garden*", "compost*", "flower bed*",
                           "flowerbed*", "raised bed*", "landscap*", "plan my garden", "plan a garden", "budget",
                           "tomato*", "pepper*", "potato*", "cucumber*", "zucchini", "lettuce", "strawberr*",
                           "rose", "roses", "seeds indoors", "start seeds", "lawn", "business", "blog",
                           "youtube channel", "club"],
     "answers": ["Start small: one raised bed or a plot about 3 by 3 meters (10 by 10 feet) in your sunniest spot, "
                 "with at least 6 hours of sun and a hose nearby. Dig in plenty of compost, pick five or six easy "
                 "crops you like to eat, such as lettuce, bush beans, zucchini, cherry tomatoes and herbs, then "
                 "water deeply and mulch to keep the weeds down."],
     "ask": "Are you thinking vegetables, flowers or both?"},
    {"id": "hobbies.garden.benefits",
     "any": ["benefit*", "good for you", "good for your health", "good for my health", "good for mental health",
             "mental health", "health benefits", "why should i garden", "is gardening good", "is gardening healthy",
             "good exercise", "count as exercise", "burn calories", "calories", "good for stress", "relieve stress"],
     "also": [["gardening", "gardener*"]],
     "not": ["community garden*", "school garden*", "raised bed*", "compost*", "mulch*", "companion planting",
             "cover crop*", "worms", "bees", "pollinator*", "trees", "native plants", "houseplant*", "indoor*",
             "zen garden*", "kids", "children", "seniors", "elderly", "dementia", "therapy program*"],
     "answers": ["Gardening is good for body and mind: digging, weeding and carrying count as moderate exercise, "
                 "burning roughly 250 to 400 calories an hour, and time outdoors lowers stress and lifts your mood. "
                 "You also get sunlight for vitamin D, stronger hands and better flexibility, and fresh vegetables "
                 "and herbs you grew yourself."]},
    {"id": "hobbies.garden.time",
     "any": ["how much time", "how many hours", "time consuming", "a lot of time", "how much work", "a lot of work",
             "time commitment", "hours a week", "how much effort", "a lot of effort"],
     "also": [["gardening", "garden", "vegetable garden*", "veggie garden*"]],
     "not": _NOT_GARDEN + ["school", "community", "plan*", "landscap*", "lawn", "job", "career", "business"],
     "answers": ["Less than you'd think: a raised bed or a few pots takes about 15 to 30 minutes a few times a week "
                 "for watering, weeding and picking, plus an afternoon or two of planting in spring. A thick layer of "
                 "mulch and a soaker hose or drip line cut the weeding and watering a lot."]},
    {"id": "hobbies.garden.cost",
     "any": ["expensive", "how much does it cost", "how much will it cost", "how much would it cost", "cost to start",
             "on a budget", "cheaply", "save money", "saves money", "affordable", "cost a lot", "costly", "pricey"],
     "also": [["gardening", "garden", "vegetable garden*", "veggie garden*", "grow my own", "growing my own"]],
     "not": _NOT_GARDEN + ["landscap*", "hire", "hiring", "gardener to", "garden design*", "patio", "pond", "fence",
                           "shed", "greenhouse", "irrigation system", "furniture", "lawn", "wedding", "venue"],
     "answers": ["It can be very cheap: a packet of seeds costs $2 to $4 and grows dozens of plants, a trowel, "
                 "pruners and gloves cost about $30 to $50, and a raised bed with soil runs about $100 to $200. "
                 "Starting from seed, making your own compost and growing pricey crops like herbs, salad greens and "
                 "cherry tomatoes is how a garden pays for itself."]},
    # Seasonal gardening: an ask about what to do in your own garden, never why plants change ("What
    # happens to plants in winter?" is a school science question).
    {"id": "hobbies.garden.fall",
     "any": ["in the fall", "in autumn", "in the autumn", "fall planting", "fall garden*", "autumn garden*",
             "plant in fall", "plant in the fall", "plant in autumn", "grow in the fall", "grow in fall", "grow in autumn",
             "fall vegetables", "autumn vegetables", "fall crops", "this fall", "this autumn"],
     "also": [_GARDEN + ["plant", "grow", "sow"], _DO],
     "not": _NOT_GARDEN + _SCIENCE + ["lawn", "grass", "rake", "raking", "fall over", "fall off", "falls over", "tree*",
                                      "decor*", "wreath*", "pumpkin carving"],
     "answers": ["Fall is a great time to plant: sow cool-season crops like lettuce, spinach, kale and radishes, plant "
                 "garlic and spring bulbs such as tulips and daffodils before the ground freezes, and put in perennials "
                 "and shrubs so their roots grow over winter. Then clear spent plants, spread compost and mulch, and sow "
                 "a cover crop on empty beds."]},
    {"id": "hobbies.garden.winter_prep",
     "any": ["prepare my garden for winter", "prepare the garden for winter", "prepare my garden for the winter",
             "get my garden ready for winter", "get the garden ready for winter", "winterize my garden",
             "winterizing my garden", "winterize the garden", "my garden for winter", "my garden for the winter", "before the first frost", "after the first frost",
             "end of the gardening season", "end of the growing season"],
     "not": _NOT_GARDEN + _SCIENCE + ["lawn", "pool", "sprinkler system", "pipes", "house", "car", "boat", "rv", "roses"],
     "answers": ["Before the first hard frost, pull spent annuals and diseased plants, cut back perennials or leave seed "
                 "heads for the birds, and spread compost plus 5 to 8 cm (2 to 3 inches) of mulch over the beds. Plant "
                 "garlic and spring bulbs, bring tender plants and pots indoors, and drain and store your hoses."]},
    {"id": "hobbies.garden.winter_grow",
     "any": ["grow in winter", "grow in the winter", "plant in winter", "plant in the winter", "winter vegetables",
             "winter crops", "vegetables in winter", "vegetables in the winter", "winter garden*", "garden in winter",
             "garden in the winter", "gardening in winter", "gardening in the winter", "grow during winter",
             "grow during the winter", "garden during winter", "garden during the winter"],
     "also": [_GARDEN + ["plant", "grow", "sow"]],
     "not": _NOT_GARDEN + _SCIENCE + ["lawn", "grass", "dog", "cat", "car", "pipes", "prepare", "winterize",
                                      "winterizing"],
     "answers": ["Where winters are mild, kale, spinach, chard, lettuce, carrots, onions and broad beans keep growing "
                 "outdoors, especially under a cold frame or row cover. Where the ground freezes, plant garlic in the "
                 "fall, grow herbs and microgreens on a sunny windowsill, and use the winter to plan beds and order "
                 "seeds."]},
    {"id": "hobbies.garden.spring",
     "any": ["in the spring", "in spring", "spring garden*", "spring planting", "plant in spring", "plant in the spring",
             "spring tasks", "spring chores", "get my garden ready for spring", "prepare my garden for spring",
             "get the garden ready for spring", "spring vegetables", "this spring", "early spring"],
     "also": [_GARDEN + ["plant", "grow", "sow"], _DO],
     "not": _NOT_GARDEN + _SCIENCE + ["bulb*", "tulip*", "daffodil*", "lawn", "grass", "spring break",
                                      "spring cleaning", "allerg*", "tree*", "roses"],
     "answers": ["In early spring, clear winter debris, add compost to the beds, and sow peas, lettuce, spinach and radishes "
                 "as soon as the soil can be worked, 2 to 4 weeks before the last frost. Start tomatoes and peppers "
                 "indoors 6 to 8 weeks before that frost date, then plant out tomatoes, beans, squash and basil once "
                 "frost has passed."]},
    {"id": "hobbies.garden.summer",
     "any": ["in the summer", "in summer", "summer garden*", "summer heat", "hot weather", "heat wave", "heatwave",
             "during a drought", "plant in summer", "plant in the summer", "this summer", "hot summer"],
     "also": [_GARDEN, _DO],
     "not": _NOT_GARDEN + _SCIENCE + ["lawn", "grass", "dog", "cat", "car", "pool", "camp*", "vacation", "kids"],
     "answers": ["In summer, water deeply in the early morning, a good soak two or three times a week rather than a daily "
                 "sprinkle, and mulch to keep roots cool and moist. Pick vegetables often so plants keep producing, give "
                 "tomatoes some afternoon shade in a heat wave, and sow a second round of beans, carrots and lettuce for "
                 "a fall harvest."]},
    {"id": "hobbies.garden.companions",
     "any": ["grow well together", "grow together", "plant together", "planted together", "planting together",
             "good companions", "companion plant*", "go well together", "next to each other", "plant next to",
             "plant near", "plant beside", "not be planted together", "not plant together", "keep apart", "near each other",
             "good neighbors", "bad neighbors"],
     "also": [_GARDEN + ["tomato*", "basil", "beans", "carrots", "onions", "cucumber*", "peppers", "squash", "corn",
                         "lettuce", "herbs", "marigold*", "plant", "grow"]],
     "not": _NOT_GARDEN + _SCIENCE + ["kids", "dogs", "cats", "fish", "aquarium", "tank", "chickens", "wine",
                                      "food pairing", "recipe*", "cook*", "eat"],
     "answers": ["Classic companions are tomatoes with basil and marigolds, carrots with onions or leeks, corn with beans "
                 "and squash (the 'Three Sisters'), lettuce with radishes, and cucumbers with dill or nasturtiums. Keep "
                 "beans and peas away from onions and garlic, and give fennel a spot of its own, since it stunts most "
                 "neighbors."]},
]
