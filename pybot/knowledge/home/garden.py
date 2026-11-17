"""Garden asks in the pool's shape ("I'm starting a garden. <ask>?", task #49): watering, sun, soil, raised
beds, pots and balconies, herbs indoors, easy and shade plants, starting seeds, planning, flower beds,
bulbs, planting a tree, compost, fertilizer, roses, pollinators, deer and rabbits, landscaping and mowers.
Lawn care is yard.py's; "what types of X" lists are pybot/knowledge/lists/home.py rows."""

# Words that say the ask is about an outdoor garden.
_GARDEN = ["garden", "gardens", "gardening", "vegetable*", "veggie*", "tomato*", "raised bed*", "flower bed*",
           "flowerbed*", "seedling*", "planted", "plants", "flowers", "herbs", "crops", "yard", "backyard",
           "back yard", "perennials", "shrubs"]

# Other senses of plant, grow, seed and soil words, and indoor plants (the fallback's houseplant topic).
_NOT_GARDEN = ["houseplant*", "house plant*", "indoor*", "succulent*", "cactus*", "cacti", "orchid*", "pothos",
               "snake plant*", "fiddle leaf", "power plant*", "plant based", "plant cell*", "photosynthesis",
               "school project"]

# "only gets about four hours of sun a day": part shade; six or more hours is full sun
_FEW_HOURS = ("one", "two", "three", "four", "1", "2", "3", "4", "a few", "a couple", "a couple of", "only a few",
              "two or three", "three or four", "2 or 3", "3 or 4", "2 to 3", "3 to 4")

ENTRIES = [
    {"id": "home.garden.watering",
     "any": ["how often should i water", "how often do i water", "how often to water", "how often i should water",
             "how much should i water", "how much water", "when should i water", "when to water",
             "best time to water", "watering schedule", "water them", "water it", "watering"],
     "also": [["garden", "gardens", "gardening", "vegetable*", "veggie*", "tomato*", "pepper plants", "raised bed*", "flower bed*",
               "flowerbed*", "seedling*", "planted", "new plants", "outdoor plants", "garden plants", "perennials",
               "shrubs", "herb garden", "flowers", "zucchini", "cucumber*"]],
     "not": _NOT_GARDEN + ["lawn", "lawns", "grass", "sod", "drink*", "dog", "dogs", "cat", "cats", "pet", "pets",
                           "baby", "fish", "chicken*", "hydrat*", "skin", "hair", "tea", "coffee", "cook*", "boil*",
                           "rice", "pasta", "bouquet", "vase", "cut flowers"],
     "answers": ["Most vegetable and flower gardens need about 2.5 cm (1 inch) of water a week, counting rain, given "
                 "as one or two deep soakings rather than a daily sprinkle, so the roots grow deep. Water early in "
                 "the morning at the base of the plants, and check first: if the soil is dry about 5 cm (2 inches) "
                 "down, it's time. Seedlings and pots dry out faster and may need water every day in hot weather."]},
    {"id": "home.garden.sun_needs",
     "any": ["how much sun", "how much sunlight", "how many hours of sun", "how many hours of sunlight",
             "how much direct sun", "need full sun", "need sun", "need sunlight", "enough sun", "enough sunlight"],
     "also": [["vegetable*", "veggie*", "garden", "gardens", "gardening", "tomato*", "herbs", "plants", "crops", "flowers",
               "raised bed*", "pepper*", "lettuce"]],
     "not": _NOT_GARDEN + ["skin", "sunscreen", "sunburn", "vitamin d", "tan", "tanning", "beach", "dog", "cat",
                           "reptile*", "lizard*", "turtle*", "tortoise*", "solar", "panel*", "lawn", "grass"],
     "answers": ["Fruiting vegetables, like tomatoes, peppers, squash, cucumbers, beans and corn, need full sun: at "
                 "least 6 to 8 hours of direct light a day. Leafy greens and herbs, such as lettuce, spinach, kale, "
                 "parsley and mint, and root crops like radishes, carrots and beets manage with 3 to 4 hours. Watch "
                 "the spot for a whole day before you dig, since trees, fences and the house shade more than you'd "
                 "expect."]},
    {"id": "home.garden.poor_soil",
     "any": ["clay soil", "heavy soil", "poor soil", "sandy soil", "rocky soil", "compacted soil", "hard soil",
             "bad soil", "soil is clay", "soil is hard", "soil is sandy", "soil is rocky", "soil is poor",
             "lot of clay", "improve the soil", "improve my soil", "improve soil", "soil quality", "soil test*",
             "test my soil", "test the soil", "soil ph", "amend the soil", "amend my soil"],
     "also": [["garden", "gardens", "gardening", "vegetable*", "veggie*", "plants", "plant", "grow", "growing",
               "flowers", "yard", "backyard", "raised bed*", "beds", "tomato*"]],
     "not": _NOT_GARDEN + ["erosion", "layers of soil", "soil layers", "types of soil", "kinds of soil",
                           "what is soil", "soil made of", "formed", "lawn", "grass"],
     "answers": ["Clay and poor soils improve the same way: dig 5 to 8 cm (2 to 3 inches) of compost or well-rotted "
                 "manure into the top 20 to 30 cm (8 to 12 inches) every year, and keep the surface mulched. Don't "
                 "add sand to clay, which makes it set like concrete, and don't dig it while it's wet. A soil test "
                 "from a garden center or extension office shows the pH and nutrients, and raised beds are the quick "
                 "fix for vegetables."]},
    {"id": "home.garden.best_soil",
     "any": ["best soil", "what soil", "which soil", "kind of soil", "type of soil", "what kind of dirt",
             "soil should i use", "soil do i need", "soil to use", "soil mix", "what to fill", "fill my raised bed*",
             "fill a raised bed*", "fill the raised bed*", "fill raised bed*"],
     "also": [["garden", "gardens", "gardening", "vegetable*", "veggie*", "raised bed*", "tomato*", "plants", "flowers",
               "herbs", "planting", "grow", "growing"]],
     "not": _NOT_GARDEN + ["erosion", "types of soil are", "lawn", "grass", "pollut*"],
     "answers": ["Vegetables grow best in loose, well-drained soil rich in organic matter, with a pH of about 6.0 to "
                 "7.0. Fill raised beds with roughly 60 percent topsoil and 40 percent compost, or a bagged "
                 "raised-bed mix, and in the ground work 5 to 8 cm (2 to 3 inches) of compost into the top layer "
                 "before planting. In pots, use potting mix rather than garden soil, which packs down and drains "
                 "badly."]},
    {"id": "home.garden.raised_beds",
     "any": ["raised bed*", "raised garden bed*", "raised garden*", "planter box*", "garden box*"],
     "also": [["benefit*", "advantage*", "pros", "worth", "why", "good idea", "build", "building", "make", "making",
               "how deep", "how big", "how tall", "how high", "size", "what wood", "wood", "material*", "start",
               "starting", "set up", "how do i", "how to", "tips", "thinking", "should i use", "should i build",
               "should i get", "do i need", "recommend*"]],
     "not": ["vs", "versus", "or in ground", "in ground or", "or the ground", "or directly", "bed bug*", "hospital",
             "dog bed*", "cat bed*", "fill", "filling", "soil", "water*", "what to plant", "what should i plant",
             "what can i plant", "what to grow", "what should i grow", "vegetables are easy", "easy vegetables"],
     "answers": ["Raised beds warm up and drain faster in spring, let you start with good soil instead of clay or "
                 "rocks, keep weeds and feet out, and are easier on your back. Build them about 1.2 m (4 feet) wide "
                 "so you can reach the middle, 25 to 30 cm (10 to 12 inches) deep, and as long as you like; untreated "
                 "cedar or larch lasts ten years or more. Fill them with roughly 60 percent topsoil and 40 percent "
                 "compost."]},
    {"id": "home.garden.containers",
     "any": ["balcony", "balconies", "patio", "pots", "containers", "container garden*", "container gardening",
             "planters", "window box*", "windowsill", "rooftop", "small space", "no yard", "no garden",
             "do not have a yard", "do not have a garden"],
     "also": [["grow", "growing", "garden", "gardening", "vegetable*", "veggie*", "herbs", "herb", "tomato*",
               "plant", "plants", "planting", "lettuce", "strawberr*"]],
     "not": _NOT_GARDEN + ["pot roast", "instant pot", "crock pot", "crockpot", "pot of", "pots and pans", "cook*",
                           "recipe*", "furniture", "heater*", "potty", "marijuana", "cannabis", "repot*", "light*",
                           "decor*", "pavers", "patio door*", "build a patio", "new patio", "concrete", "kitchen",
                           "shade", "shady", "flower bed*"],
     "answers": ["Herbs like basil, mint, parsley, chives, thyme and rosemary, plus cherry tomatoes, peppers, "
                 "lettuce, spinach, radishes and strawberries, all grow well in pots on a balcony or patio. Give "
                 "them at least 4 to 6 hours of sun, use containers with drainage holes and fresh potting mix rather "
                 "than garden soil, and water whenever the top 2 to 3 cm is dry, since pots dry out fast in summer. "
                 "Keep mint in its own pot: it spreads."]},
    {"id": "home.garden.indoor_herbs",
     "any": ["herb garden*", "herbs", "herb", "basil", "mint", "parsley", "chives", "cilantro", "coriander",
             "rosemary", "thyme", "oregano"],
     "also": [["indoor*", "inside", "kitchen", "windowsill", "window sill", "window", "counter"],
              ["grow", "growing", "garden", "gardening", "start", "starting", "plant", "planting", "easiest",
               "easy", "keep alive", "keep them alive", "dying"]],
     "not": ["balcony", "patio", "outside", "outdoor*", "backyard", "yard",
             "cook*", "recipe*", "dish*", "season*", "spice*", "store", "storing", "dry", "drying", "dried",
             "fresh or dried", "tea", "chicken", "pasta", "sauce", "pair*", "go with", "flavor*", "breath",
             "mint condition", "toothpaste", "gum", "mojito*", "cocktail*", "coin*"],
     "answers": ["The easiest herbs to grow indoors are basil, mint, chives, parsley and oregano, with thyme and "
                 "rosemary close behind. Put them on your sunniest windowsill, ideally south-facing with about 6 "
                 "hours of light, or under a small LED grow light, in pots with drainage holes and potting mix. "
                 "Water when the top of the soil feels dry, and snip often from the top to keep them bushy."]},
    {"id": "home.garden.easy_vegetables",
     "any": ["vegetables", "vegetable", "veggies", "veggie", "crops"],
     "also": [["easy", "easiest", "beginner*", "first garden", "first time", "simple", "low maintenance",
               "hard to kill", "foolproof", "start with"],
              ["grow", "growing", "plant", "planting", "garden", "gardening"]],
     "not": _NOT_GARDEN + ["shade", "shady", "pots", "containers", "balcony", "patio", "winter", "pest*", "bugs",
                           "cook*", "recipe*", "eat", "eating", "kids to eat", "picky", "diet", "nutrition*",
                           "healthy", "dog*", "cat", "cats", "rabbit*", "hamster*", "guinea pig*", "parrot*",
                           "chicken*", "baby", "babies", "toddler*", "smoothie*", "soup*", "roast*", "frozen",
                           "how much sun", "water*"],
     "answers": ["The easiest vegetables for a first garden are lettuce and other salad greens, radishes, zucchini, "
                 "green beans, peas, cherry tomatoes, spinach and kale, plus herbs like basil and chives. Radishes "
                 "and lettuce are ready in about a month, and one or two zucchini plants feed a whole family. Plant "
                 "them in full sun, 6 to 8 hours a day, in soil with plenty of compost."]},
    {"id": "home.garden.shade",
     "any": ["shade", "shady", "shaded", "not much sun", "little sun", "no sun", "little sunlight",
             "not much sunlight", "north facing", "full shade", "partial shade", "part shade", "partial sun",
             "part sun", "not a lot of sun", "barely any sun", "limited sun", "limited sunlight", "dappled"]
            + [n + " hours of " + s for n in _FEW_HOURS for s in ("sun", "sunlight", "direct sun", "direct sunlight")],
     "also": [["plant", "plants", "grow", "growing", "flowers", "vegetable*", "veggie*", "garden", "gardens",
               "gardening", "backyard", "yard", "shrubs", "perennials", "ground cover"]],
     "not": _NOT_GARDEN + ["shade tree*", "plant a tree", "lamp shade*", "lampshade*", "sunglasses", "sunscreen",
                           "umbrella*", "awning*", "pergola*", "sail", "eye shadow", "shade of", "shades of",
                           "paint", "color", "colour", "lipstick", "makeup", "throw shade", "office", "camera",
                           "lawn", "grass", "patio", "porch", "deck", "hot", "heat", "cool"],
     "answers": ["Reliable shade plants are hostas, ferns, heuchera (coral bells), astilbe, bleeding hearts, "
                 "hellebores and impatiens, with hydrangeas and begonias for part shade. If you want to eat from it, "
                 "leafy greens like lettuce, spinach, kale and chard, plus herbs such as mint, parsley and chives, "
                 "manage with 3 to 4 hours of sun. Soil under trees is often dry, so add compost and water well in "
                 "the first year."]},
    {"id": "home.garden.seeds_indoors",
     "any": ["seeds", "seed", "seed starting", "start seeds", "starting seeds", "sow", "sowing", "germinat*",
             "seed tray*"],
     "also": [["indoor*", "inside", "windowsill", "grow light*", "under lights", "trays", "start", "starting",
               "how do i", "how to", "when", "germinat*", "sprout*"],
              ["vegetable*", "veggie*", "tomato*", "pepper*", "garden", "gardening", "plant", "plants", "flower*",
               "herb*", "seedling*", "grow", "growing", "start seeds", "starting seeds", "seed starting", "seeds indoors",
               "seeds inside", "sow", "sowing"]],
     "not": ["grass seed*", "lawn", "chia", "sesame", "flax*", "sunflower seeds", "pumpkin seeds", "bird seed",
             "birdseed", "seed funding", "seed round", "seeded", "seeding", "top seed", "seeds of", "pomegranate",
             "watermelon", "eat*", "snack*", "recipe*", "roast*", "toast*", "minecraft", "random seed",
             "photosynthesis", "parts of a seed", "seed dispersal", "dispers*", "how do seeds", "what is a seed",
             "seeds grow into", "school", "class", "experiment", "bean in a cup", "potting soil or"],
     "answers": ["Start most seeds 6 to 8 weeks before your last frost date, in trays or small pots of fine "
                 "seed-starting mix. Sow them about two to three times as deep as the seed is wide, keep the mix "
                 "moist and warm (a heat mat helps tomatoes and peppers sprout), and once they come up, give them "
                 "14 to 16 hours of light a day under a grow light a few centimeters above. Harden them off "
                 "outdoors for about a week before planting out."]},
    {"id": "home.garden.planning",
     "any": ["plan my garden", "planning my garden", "plan a garden", "planning a garden", "garden plan*",
             "plan the garden", "planning the garden", "plan out my garden", "plan a vegetable garden",
             "planning a vegetable garden", "plan my vegetable garden", "planning my vegetable garden",
             "garden layout", "lay out my garden", "layout for my garden", "plan for my garden"],
     "not": ["party", "wedding", "event", "birthday", "zoo", "school garden", "budget", "flower bed*", "flowerbed*"],
     "answers": ["Start planning in late winter, about 2 to 3 months before your last frost date. Pick the sunniest "
                 "spot, sketch beds you can reach across with paths between them, put tall crops like tomatoes, "
                 "corn and pole beans on the north side so they don't shade the rest, and choose five or six "
                 "vegetables you actually eat. Order seeds early, start tomatoes and peppers indoors 6 to 8 weeks "
                 "before the last frost, and plant warm crops once frost has passed."]},
    {"id": "home.garden.flower_bed",
     "any": ["flower bed*", "flowerbed*", "flower border*", "flower garden*", "perennial bed*", "perennial garden*",
             "garden border*", "cutting garden*"],
     "also": [["design*", "plan*", "layout", "lay out", "arrange*", "create", "creating", "make", "making",
               "start*", "build*", "ideas", "how do i", "how to"]],
     "not": ["water*", "weed*", "mulch*", "edging", "pest*", "bugs", "deer", "rabbit*", "raised bed*", "easy",
             "easiest", "low maintenance", "attract*", "butterfl*", "bees", "shade", "shady", "which flowers",
             "what flowers", "flowers should i", "flowers to plant", "best flowers", "flowers are", "flowers grow",
             "flowers that", "types of flowers", "kinds of flowers", "what to plant", "what should i plant",
             "what can i plant"],
     "answers": ["Pick a spot that suits what you want to grow, since most flowers need 6 hours of sun, outline the "
                 "shape with a garden hose, then clear the grass and dig in about 5 cm (2 inches) of compost. Put "
                 "the tallest plants at the back (or the middle of an island bed), medium ones in the middle and "
                 "low edging plants in front, and plant in groups of three or five of the same thing. Mix bloom "
                 "times so something flowers from spring to autumn, then mulch."]},
    {"id": "home.garden.bulbs",
     "any": ["tulip*", "daffodil*", "crocus*", "hyacinth*", "bulbs", "bulb", "allium*", "snowdrop*",
             "spring bulbs", "flower bulbs"],
     "also": [["plant", "planting", "plants", "planted", "when", "how deep", "deep", "fall", "autumn", "spring",
               "grow", "growing", "garden", "gardening"]],
     "not": ["light bulb*", "lightbulb*", "led", "leds", "watt*", "lumen*", "lamp*", "fixture*", "car", "headlight*",
             "bulb is out", "burned out", "replace the bulb", "smart bulb*", "garlic", "onion*", "amsterdam",
             "netherlands", "holland", "festival", "tulip fields", "keukenhof", "tulip mania", "tulipmania",
             "indoor*", "energy", "electric*", "bill*", "christmas", "string"],
     "answers": ["Plant tulips, daffodils, crocuses and other spring bulbs in autumn, about 6 to 8 weeks before the "
                 "ground freezes, which is usually September to November in cooler climates, once the soil has "
                 "cooled below about 15 C (60 F). Set them pointy end up, about three times as deep as the bulb is "
                 "tall (15 to 20 cm, or 6 to 8 inches, for tulips), in a sunny spot that drains well, and water them "
                 "in."]},
    {"id": "home.garden.plant_tree",
     "any": ["plant a tree", "planting a tree", "plant trees", "planting trees", "plant some trees", "new tree",
             "a tree in my yard", "a tree in our yard", "tree in my backyard", "tree in the backyard",
             "tree in my garden", "tree in the yard", "trees in my yard", "tree for my yard", "tree for my garden",
             "shade tree*", "trees for my yard", "trees for a small yard", "plant a shade tree", "tree to plant",
             "trees to plant"],
     "not": ["family tree", "christmas tree*", "tree house", "treehouse", "phone tree", "decision tree*",
             "fruit tree*", "apple tree*", "climb*", "tree nut*", "allerg*", "cut down", "remove", "removing",
             "dead tree", "stump", "lightning", "school", "arbor day", "photosynthesis", "oxygen", "carbon",
             "memorial", "in memory"],
     "answers": ["Choose a tree for its full-grown size: check the mature height and spread on the label, and plant "
                 "it at least 3 to 6 m (10 to 20 feet) from the house, power lines and pipes. Match it to your sun, "
                 "soil and climate zone, and plant in autumn or early spring. Dig the hole two to three times wider "
                 "than the root ball but no deeper, keep the root flare at soil level, mulch in a ring away from "
                 "the trunk, and water deeply every week for the first year."]},
    {"id": "home.garden.compost",
     "any": ["compost", "composting", "compost bin*", "compost pile*", "compost heap*", "composter*"],
     "also": [["start", "starting", "how do i", "how to", "how can i", "begin", "set up", "make", "making",
               "what can i put", "what goes in", "can i put", "what to put", "at home", "backyard",
               "garden", "tips", "beginner*", "food scraps", "food waste", "kitchen scraps"]],
     "not": ["vs", "versus", "fertilizer or", "or fertilizer", "or mulch", "mulch or", "compostable", "industrial",
             "city compost", "pickup", "pick up", "bag*", "smell*", "stink*", "flies",
             # specific asks answered by pybot/knowledge/hobbies/compost.py
             "eggshell*", "egg shells", "coffee", "tea bags", "tea leaves", "cardboard", "newspaper*", "paper towel*",
             "meat", "dairy", "fish", "bones", "cheese", "how long", "turn my", "turn the", "turn it", "turning",
             "aerat*", "indoor*", "inside", "apartment", "worm*", "vermicompost*", "red wigglers", "greens",
             "browns", "use finished", "use my compost", "use the compost", "use compost", "using compost",
             "finished compost", "should not", "avoid", "never put", "keep out", "ready", "tumbler*", "which bin",
             "what kind of bin", "what kind of compost bin", "rats", "mice", "pests", "bugs"],
     "answers": ["Mix 'greens' (fruit and vegetable scraps, coffee grounds, tea bags, fresh grass clippings) with "
                 "about two to three times as much 'browns' (dry leaves, shredded cardboard, newspaper, straw) in a "
                 "bin or pile in a shady spot. Keep it as damp as a wrung-out sponge and turn it every week or two; "
                 "it's ready in 2 to 6 months, when it's dark and crumbly. Leave out meat, fish, dairy, oils and pet "
                 "waste, which smell and attract pests."]},
    {"id": "home.garden.fertilizer",
     "any": ["fertiliz*", "fertilis*", "plant food", "feed my plants", "feed the plants", "feed my garden",
             "feeding my plants", "feed my vegetable*", "feed my tomato*"],
     "also": [["garden", "gardening", "vegetable*", "veggie*", "tomato*", "flowers", "raised bed*", "plants",
               "perennials", "roses", "shrubs", "pepper*"]],
     "not": _NOT_GARDEN + ["lawn", "grass", "vs", "versus", "or compost", "compost or", "organic or",
                           "or synthetic", "egg*", "ivf", "pregnan*", "fish tank", "aquarium"],
     "answers": ["Most vegetable gardens do well with compost dug in before planting, plus a balanced fertilizer, "
                 "like a 10-10-10 or an organic all-purpose mix, at planting time. Then feed heavy feeders such as "
                 "tomatoes, peppers, squash and corn every 3 to 4 weeks once they flower, at the rate on the label: "
                 "too much nitrogen gives lots of leaves and little fruit. Flowers and shrubs usually need feeding "
                 "only in spring."]},
    {"id": "home.garden.roses",
     "any": ["rose", "roses", "rosebush*", "rose bush*", "rose garden"],
     "also": [["prune", "pruning", "trim", "trimming", "cut back", "care", "take care", "look after", "grow",
               "growing", "plant", "planting", "bloom", "blooms", "blooming", "fertiliz*", "feed", "deadhead*",
               "healthy", "black spot", "aphids", "garden", "gardening"]],
     "not": ["bouquet", "valentine*", "dozen", "delivery", "deliver", "send", "buy", "vase", "cut roses",
             "fresh roses", "rose wine", "rose gold", "rose water", "rosewater", "tea", "rose quartz", "rose parade",
             "rose bowl", "rose ceremony", "bachelor*", "rose petals", "rosemary", "rose hip*", "derrick rose",
             "tattoo*", "sun rose", "price*", "rose to", "rose up", "rose by", "temperature*", "stock*", "rates"],
     "answers": ["Prune roses in late winter or early spring, as the buds begin to swell: cut out dead, damaged and "
                 "crossing canes, then shorten healthy ones by about a third, just above an outward-facing bud at "
                 "a 45-degree angle. Through the season, give them at least 6 hours of sun, water deeply at the base "
                 "rather than on the leaves once or twice a week, feed them in spring and after the first flush of "
                 "flowers, and deadhead spent blooms to keep new ones coming."]},
    {"id": "home.garden.pollinators",
     "any": ["butterfl*", "pollinator*", "bees", "bee friendly", "monarchs", "monarch butterfl*"],
     "also": [["attract", "attracts", "attracting", "bring in", "bring more", "draw in", "encourage", "invite",
               "welcome", "friendly", "support", "more", "help", "love", "loves", "like", "likes", "for bees",
               "for butterflies", "for pollinators"],
              ["garden", "gardens", "gardening", "yard", "backyard", "balcony", "patio", "plant", "plants", "flowers",
               "grow", "planting"]],
     "not": ["keep away", "get rid", "scare", "deter", "stop", "pest*", "allerg*", "sting*", "wasp*", "hornet*",
             "kill*", "in my house", "life cycle", "metamorphosis", "stroke", "swim*", "spelling bee*", "honey",
             "beekeep*", "hive*", "why are bees", "how do bees", "why do bees", "do bees", "school", "project"],
     "answers": ["Plant nectar-rich flowers in a sunny spot, in clumps of the same plant so they're easy to find: "
                 "coneflowers, black-eyed Susans, zinnias, lantana, verbena, salvia, asters, lavender and bee balm. "
                 "Add milkweed, the only plant monarch caterpillars eat, and parsley, dill or fennel for swallowtail "
                 "caterpillars, plus a shallow dish of wet sand or pebbles for drinking. Skip pesticides, and aim "
                 "for something in bloom from spring to fall."]},
    {"id": "home.garden.deer_rabbits",
     "any": ["deer", "rabbits", "rabbit", "bunnies", "squirrels", "squirrel", "groundhog*", "woodchuck*"],
     "also": [["garden", "gardening", "vegetable*", "veggie*", "plants", "flowers", "tulip*", "yard", "raised bed*", "tomato*",
               "bulbs", "lettuce", "crops", "shrubs"],
              ["keep", "stop", "deter", "get rid", "eating", "eat my", "ate my", "chewing", "digging", "dig up",
               "repel*", "protect", "out of", "away from"]],
     "not": ["pet rabbit*", "my rabbit", "my bunny", "our rabbit", "our bunny", "rabbit food", "feed my rabbit",
             "rabbit hutch", "deer tick*", "lyme", "hunting", "hunt", "reindeer", "car", "driving", "road",
             "bird feeder*", "feeder*", "attic", "roof", "chimney", "walls"],
     "answers": ["A fence is the only sure fix: about 2.4 m (8 feet) tall for deer, or 60 to 90 cm (2 to 3 feet) of "
                 "chicken wire buried 15 cm (6 inches) deep for rabbits. Short of that, repellent sprays made with "
                 "egg or garlic work if you reapply after rain and switch brands now and then, motion-activated "
                 "sprinklers scare off deer, rabbits and squirrels, and netting or wire cages protect single beds. "
                 "Most of them leave daffodils, lavender, salvia and marigolds alone."]},
    {"id": "home.garden.landscaping",
     "any": ["landscap*"],
     "also": [["yard", "front yard", "backyard", "back yard", "garden", "house", "home", "property", "lawn",
               "curb appeal", "patio"]],
     "not": ["photo*", "painting*", "paint", "draw*", "mode", "orientation", "career", "job", "architect*",
             "degree", "landscape of", "political", "business", "company", "hire", "hiring", "cost", "costs",
             "how much", "pay", "salary", "lighting", "lights", "light"],
     "answers": ["Start with a simple plan: sketch the yard, note where the sun, shade and wet spots are, and decide "
                 "what matters most, like curb appeal, privacy or low upkeep. Then define beds along the house and "
                 "paths with smooth curves, use a few evergreen shrubs for year-round structure, layer perennials "
                 "and seasonal color in front, and finish with 5 to 8 cm (2 to 3 inches) of mulch. Repeating a few "
                 "plants looks tidier than one of everything, and working in phases spreads the cost."]},
    {"id": "home.garden.mower_choice",
     "any": ["lawn mower*", "lawnmower*", "mower", "mowers"],
     "also": [["gas", "electric", "battery", "cordless", "push", "riding", "robot*", "reel", "which", "best",
               "type", "types", "kind", "kinds", "should i get", "should i buy", "buy", "buying", "choose",
               "choosing", "new", "recommend*"]],
     "not": ["fix", "repair*", "start", "starting", "will not start", "sharpen*", "blade*", "oil change",
             "how often", "how high", "height", "mow the", "when to mow"],
     "answers": ["For most yards up to about half an acre, a battery-powered electric mower is the best pick: it's "
                 "quiet, needs no gas or oil, starts with a button and needs almost no upkeep, and a 40 to 80 volt "
                 "model runs about 45 to 60 minutes per charge. Gas mowers have more power and unlimited run time "
                 "for big, thick or hilly lawns but are loud and need tune-ups, and corded electric or manual reel "
                 "mowers are the cheapest options for small lawns."]},
]
