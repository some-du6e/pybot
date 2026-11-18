"""Other aspects of the plants and nutrition school topics (task #797).

Plants: what roots do, how dandelion, maple and coconut seeds travel, burrs on a dog, why fruit has
seeds, how long seeds keep, whether plants need darkness, how often to water a given houseplant, and
yellowing houseplant leaves. Nutrition: the Mediterranean and DASH diets, why people in Japan live so
long, and whole fruit versus juice. Answer first, one everyday detail, two to four sentences.
"""

_PETS = ["dog", "dogs", "dog's", "puppy", "puppies", "puppy's", "cat", "cats", "cat's", "kitten", "kittens",
         "pet", "pets"]

_HOUSEPLANTS = ["houseplant", "houseplants", "house plant", "house plants", "indoor plant", "indoor plants",
                "potted plant", "potted plants", "snake plant", "snake plants", "pothos", "succulent", "succulents",
                "cactus", "cacti", "zz plant", "peace lily", "peace lilies", "monstera", "fiddle leaf fig",
                "spider plant", "spider plants", "orchid", "orchids", "fern", "ferns", "aloe", "aloe vera",
                "jade plant", "rubber plant", "philodendron", "calathea", "money tree", "bonsai", "african violet",
                "african violets", "dracaena", "peperomia", "hoya", "anthurium", "parlor palm", "areca palm",
                "chinese evergreen", "string of pearls", "air plant", "air plants"]

_PLANT = _HOUSEPLANTS + ["plant", "plants", "seedling", "seedlings", "herbs", "basil", "tomato plant",
                         "tomato plants", "flowers", "garden"]

# How often to water, by the plant the ask names (first match wins, so longer names come first).
_WATERING = [
    (("snake plant", "snake plants", "sansevieria"),
     "Water a snake plant only when its soil has dried out completely, usually every 2 to 3 weeks in spring and "
     "summer and about once a month in winter. Soak it until water runs out of the drainage hole, then let it "
     "dry; root rot from overwatering kills far more snake plants than drought does."),
    (("zz plant", "zz plants"),
     "Water a ZZ plant only when the soil is fully dry, every 2 to 3 weeks, or even less in low light. Its "
     "potato-like rhizomes store water, so it handles a missed month far better than soggy soil."),
    (("peace lily", "peace lilies"),
     "Water a peace lily about once a week, when the top inch of soil feels dry. It droops dramatically when it's "
     "thirsty and perks up within hours of a drink, so it tells you when it needs one; yellow leaves and wet soil "
     "mean you're overdoing it."),
    (("fiddle leaf fig", "fiddle leaf figs", "fiddle leaf"),
     "Water a fiddle leaf fig every 7 to 10 days, when the top 2 inches of soil are dry, soaking it until water "
     "drains out the bottom and emptying the saucer. Brown spots on the leaves usually mean too much water, and it "
     "sulks if you move it around."),
    (("monstera", "monsteras"),
     "Water a monstera every 1 to 2 weeks, when the top 2 inches of soil are dry, and less often in winter. Water "
     "until it drains out the bottom, then empty the saucer so the roots never sit in water."),
    (("spider plant", "spider plants"),
     "Water a spider plant about once a week, when the top inch of soil is dry, keeping it lightly moist in summer "
     "and a bit drier in winter. Brown tips often come from the fluoride in tap water, so rainwater or filtered "
     "water helps."),
    (("orchid", "orchids"),
     "Water a moth orchid about once a week, when the bark mix is dry and the roots look silvery: run water through "
     "the pot for a minute, then let it drain completely. Never leave it standing in water, which rots the roots."),
    (("pothos", "philodendron", "philodendrons"),
     "Water it when the top inch or two of soil is dry, about every 1 to 2 weeks. Drooping leaves mean it's thirsty "
     "and it perks up within hours of a drink, while yellow leaves and soggy soil mean too much."),
    (("succulent", "succulents", "cactus", "cacti", "aloe", "aloe vera", "jade plant", "jade plants", "jade",
      "string of pearls"),
     "Water succulents and cacti thoroughly, then not again until the soil is completely dry, about every 2 to 3 "
     "weeks in summer and once a month or less in winter. A pot with a drainage hole and gritty cactus mix matter "
     "as much as the schedule, since sitting in wet soil rots them fast."),
    (("fern", "ferns"),
     "Keep a fern's soil lightly moist but never soggy, which usually means watering once or twice a week, and give "
     "it humidity with a pebble tray or a spot in the bathroom; crispy brown fronds mean the air or soil is too "
     "dry."),
    (("calathea", "calatheas"),
     "Keep a calathea's soil evenly moist, watering when the top inch is dry, usually about once a week. It's fussy "
     "about tap water, so filtered or rainwater keeps the leaf edges from browning."),
    (("rubber plant", "rubber plants", "money tree", "money trees", "dracaena", "dracaenas"),
     "Water it every 1 to 2 weeks, when the top 2 inches of soil are dry, and cut back in winter. Water until it "
     "drains out the bottom and empty the saucer, since soggy roots are the usual reason these plants drop leaves."),
]

_WATER_DEFAULT = ("Most houseplants want water when the top inch or two of soil is dry, so push a finger into the pot "
                  "to check rather than watering on a fixed schedule. Water until it runs out of the drainage hole, "
                  "empty the saucer, and water less in winter, since overwatering kills more houseplants than "
                  "anything else.")


def _water(turn, ctx):
    p = turn.padded
    for names, answer in _WATERING:
        if any((" " + n + " ") in p for n in names):
            return answer
    return _WATER_DEFAULT


def _burrs(turn, ctx):
    words = set(turn.text.split())
    base = ("Yep, that's exactly their job. Each burr is a seed case bristling with little barbs that snag on "
            "passing fur, feathers or socks, so animals haul the seeds off and shed them somewhere new, far from the "
            "parent plant. Burdock and cocklebur are common ones, and burdock's grip gave a Swiss engineer the idea "
            "for Velcro.")
    if not words.isdisjoint(_PETS):
        return base + (" To get them out, tease each one loose with your fingers and a wide-toothed comb, a dab of "
                       "coconut oil or conditioner helps, and check between the toes and around the ears.")
    return base


def _fruit_seeds(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("strawberry", "strawberries")) and not words.isdisjoint(("outside", "on the outside",
                                                                                      "surface", "skin")):
        return ("Those little specks on a strawberry are its real fruits, called achenes, and each one holds a "
                "single seed; the red flesh is a swollen part of the flower's base. Having them on the outside works "
                "the same way as seeds inside other fruit: birds and animals eat the sweet berry and spread the "
                "seeds in their droppings.")
    return ("Fruit is how a plant spreads its seeds. The sweet, colorful flesh tempts animals, birds and people to "
            "eat it, and the seeds pass through their gut or get dropped far from the parent plant, where they can "
            "sprout without competing with it for light and water. That's also why fruit stays green, sour and "
            "hard to spot until the seeds inside are ready.")


def _long_life(turn, ctx):
    words = set(turn.text.split())
    if not words.isdisjoint(("blue zone", "blue zones", "sardinia", "ikaria", "nicoya", "loma linda")) \
            or " blue zone" in turn.padded:
        return ("The five Blue Zones, Okinawa in Japan, Sardinia in Italy, Ikaria in Greece, Nicoya in Costa Rica "
                "and Loma Linda in California, share a few habits rather than a secret food: mostly plant-based meals "
                "heavy on beans, gentle movement all day, strong family and social ties, a sense of purpose, and "
                "eating until about 80% full.")
    return ("Diet and daily habits do most of it. Traditional Japanese meals lean on fish, rice, vegetables, soy foods "
            "like tofu and miso, seaweed and green tea, in small portions with little red meat or sugar, so obesity "
            "rates are among the lowest in the world. People walk a lot as part of daily life, universal health care "
            "catches problems early, and in Okinawa there's even a saying, hara hachi bu, about stopping at 80% full.")


ENTRIES = [
    {"id": "school.plants.roots_job",
     "any": ["roots", "root"],
     "also": [["plant", "plants", "tree", "trees", "flower", "flowers", "grass", "seedling", "seedlings", "weeds",
               "vegetables", "carrot", "carrots"],
              ["what do", "what does", "what are", "why do", "why does", "job", "jobs", "purpose", "for",
               "function", "role", "do for", "need", "use", "used for", "important", "how do"]],
     "not": ["root beer", "root canal", "square root", "cube root", "root cause", "root for", "rooting for",
             "root vegetables", "rooting hormone", "root rot", "root bound", "rootbound", "pot bound", "repot",
             "repotting", "cutting", "cuttings", "propagate", "propagating", "family roots", "my roots",
             "our roots", "roots music", "grass roots", "grassroots", "hair", "dye", "tooth", "teeth", "invasive",
             "foundation", "pipe", "pipes", "sewer", "drain", "drains", "kill", "killing", "remove", "removing",
             "stump", "stumps", "dig", "digging", "sidewalk", "patio", "transplant", "transplanting", "exposed"],
     "weight": 0.05,
     "answers": ["Roots do two big jobs. They grip the soil so the plant stays upright in wind and rain, and their "
                 "fine root hairs drink in water and dissolved nutrients, which travel up the stem to the leaves. "
                 "Carrots, beets and radishes are roots that also work as the plant's pantry, packed with the sugar "
                 "and starch it saves for later."]},
    {"id": "school.plants.dandelion_seeds",
     "any": ["dandelion", "dandelions", "dandelion seed", "dandelion seeds", "dandelion fluff", "dandelion puff",
             "dandelion puffs", "dandelion clock"],
     "also": [["seed", "seeds", "fluff", "fluffy", "puff", "fly", "float", "floats", "travel", "travels",
               "wind", "blow", "blowing", "parachute", "parachutes", "wish", "wishes", "far", "white"]],
     "not": ["eat", "eating", "edible", "tea", "salad", "kill", "killing", "get rid", "remove", "weed killer",
             "lawn", "pull", "stop", "prevent", "yard", "rabbit", "tortoise"],
     "weight": 0.1,
     "answers": ["Each dandelion seed hangs under a tiny parachute of about 100 fine bristles called a pappus. Air "
                 "flowing through the bristles forms a steady swirl just above it, which keeps the seed aloft far "
                 "longer than its weight suggests, so a breeze can carry it hundreds of meters and an updraft for "
                 "miles. One fluffy head holds around 150 seeds, which is why dandelions turn up everywhere."]},
    {"id": "school.plants.maple_seeds",
     "any": ["helicopter", "helicopters", "whirlybird", "whirlybirds", "spin", "spins", "spinning", "twirl",
             "twirls", "twirling", "whirl", "whirling", "samara", "samaras", "wing", "wings"],
     "also": [["maple seed", "maple seeds", "sycamore seed", "sycamore seeds", "samara", "samaras", "seed", "seeds",
               "maple", "maples", "sycamore", "ash tree", "ash trees"]],
     "not": ["toy", "toys", "fidget", "bike", "spin class", "spinning class", "dryer", "washing machine", "laundry",
             "salad spinner", "chicken", "wings recipe", "buffalo", "syrup"],
     "weight": 0.1,
     "answers": ["Maple seeds, called samaras, have one papery wing with the heavy seed at the end, so as one falls "
                 "the wing tilts and the whole thing spins like a helicopter rotor. Spinning makes lift that slows "
                 "the fall, which gives the wind more time to carry the seed away from its parent tree, where it "
                 "won't have to compete for light and water."]},
    {"id": "school.plants.coconut_islands",
     "any": ["coconut", "coconuts", "coconut palm", "coconut palms", "palm tree", "palm trees"],
     "also": [["island", "islands", "float", "floats", "floating", "ocean", "oceans", "sea", "seas", "spread",
               "spreads", "travel", "travels", "traveled", "drift", "drifts", "drifted", "end up", "ended up",
               "get to", "got to", "beaches", "currents", "tropical islands"],
              ["how", "why", "how come", "how did", "how do", "can"]],
     "not": ["oil", "milk", "coconut water", "recipe", "recipes", "cook", "cooking", "bake", "baking", "curry",
             "allergy", "allergic", "eat", "drink", "hotel", "resort", "vacation", "trip", "honeymoon", "visit",
             "open a coconut", "crack", "cocktail", "rum"],
     "weight": 0.1,
     "answers": ["Coconuts float. The thick, fibrous husk is full of air and the hard shell keeps the seed inside "
                 "alive in seawater for months, so ocean currents can carry one thousands of kilometers before it "
                 "washes up and sprouts on a beach. People spread them even more widely, since sailors carried "
                 "coconuts as food and planted them across the tropics."]},
    {"id": "school.plants.burrs",
     "any": ["burr", "burrs", "bur", "burs", "cocklebur", "cockleburs", "burdock", "sticker burs", "sticker burrs",
             "sandbur", "sandburs", "foxtail", "foxtails", "hitchhiker seeds", "hitchhiking seeds", "sticky seeds",
             "prickly seeds", "seeds stuck", "stick tights", "beggar ticks", "cleavers", "goosegrass"],
     "also": [["seed", "seeds", "fur", "coat", "sock", "socks", "dog", "dogs", "cat", "cats", "clothes", "pants",
               "plant", "plants", "walk", "hike", "hiking", "stuck", "stick", "sticky", "prickly", "velcro",
               "covered", "hitch a ride", "hitchhike", "hitchhiking", "ride"]],
     "not": ["grinder", "grind", "grinding", "coffee", "espresso", "beans", "metal", "drill", "deburr", "file",
             "foxtail palm", "burr puzzle"],
     "weight": 0.15,
     "answers": [_burrs]},
    {"id": "school.plants.why_fruit_seeds",
     "any": ["seeds", "seed", "pits", "pit"],
     "also": [["fruit", "fruits", "apple", "apples", "watermelon", "watermelons", "berries", "berry", "strawberry",
               "strawberries", "tomato", "tomatoes", "cherry", "cherries", "peach", "peaches", "avocado",
               "avocados", "mango", "mangoes", "orange", "oranges", "grapes", "pumpkin", "pumpkins"],
              ["why", "how come", "what for", "what is the point", "purpose", "reason"]],
     "not": ["seedless", "plant them", "plant it", "grow", "growing", "germinate", "how to plant", "can i plant",
             "dog", "dogs", "cat", "cats", "swallow", "swallowed", "toxic", "poison", "poisonous", "cyanide",
             "eat the seeds", "safe to eat", "remove", "how to", "spit", "garden", "seed starting", "pit bull"],
     "weight": 0.1,
     "answers": [_fruit_seeds]},
    {"id": "school.plants.seed_lifespan",
     "any": ["how long"],
     "also": [["seed", "seeds", "seed packet", "seed packets"],
              ["last", "lasts", "survive", "stay alive", "stay good", "keep", "kept", "good for", "viable",
               "stay viable", "old", "store", "stored", "storage", "expire", "expired", "dormant",
               "before you plant", "before planting", "shelf life"]],
     "not": ["sprout", "sprouting", "germinate", "germination", "take to grow", "to grow", "come up", "soak",
             "dog", "dogs", "bird", "birds", "chia", "flax", "sesame", "eat", "eating", "snack", "roasted",
             "cooked", "pumpkin seeds", "sunflower seeds"],
     "weight": 0.1,
     "answers": ["Most vegetable and flower seeds stay good for 2 to 5 years if you keep them cool, dark and dry, "
                 "ideally in a sealed jar in the fridge. Onions, parsnips and parsley fade after a year or two, while "
                 "tomatoes and cucumbers can last 5 years or more. Some seeds wait far longer: a date palm seed "
                 "about 2,000 years old was sprouted in Israel in 2005."]},
    {"id": "school.plants.need_darkness",
     "any": ["darkness", "dark period", "at night", "night time", "nighttime", "lights off", "light off",
             "light on all night", "lights on all night", "light on 24", "lights on 24", "24 hours of light",
             "all night", "constant light", "nonstop light", "round the clock", "turn off the grow light",
             "turn off the light", "turn the light off", "turn the lights off"],
     "also": [_PLANT,
              ["need", "needs", "do plants", "should", "rest", "sleep", "break", "bad", "okay", "ok",
               "too much light", "how many hours", "turn off", "leave"]],
     "not": ["dark room", "dark closet", "dark corner", "no light", "without light", "no window", "no windows",
             "windowless", "basement", "closet", "power plant", "plant based", "water", "watering", "cold",
             "frost", "freeze", "outside", "outdoors", "aquarium", "fish"],
     "weight": 0.1,
     "answers": ["Most plants do need a dark stretch each day. They keep working at night, using the sugar they made "
                 "in daylight to grow and repair, and many flowering plants measure the length of the night to know "
                 "when to bloom. Under grow lights, about 12 to 16 hours of light and 8 or more hours of darkness "
                 "suits most houseplants and seedlings; light around the clock stresses them."]},
    {"id": "school.plants.houseplant_watering",
     "any": ["how often should i water", "how often do i water", "how often to water", "how often should you water",
             "how often do you water", "how often do i need to water", "how often should i be watering",
             "how much should i water", "how much water does", "how much water do", "when should i water",
             "when do i water", "when to water", "watering schedule", "how do i water", "how to water",
             "how often does a", "how often do"],
     "also": [_HOUSEPLANTS],
     "not": ["garden", "lawn", "grass", "vegetable", "vegetables", "tomato", "tomatoes", "seeds", "seedling",
             "seedlings", "outdoor", "outdoors", "yard", "dog", "dogs", "cat", "cats", "fish", "repot",
             "repotting", "fertilize", "fertilizer", "feed", "mist", "dust", "vacation", "away"],
     "weight": 0.1,
     "answers": [_water]},
    {"id": "school.plants.yellow_leaves",
     "any": ["yellow", "yellowing", "turning yellow", "going yellow", "turn yellow", "yellow leaves"],
     "also": [["leaf", "leaves"], _HOUSEPLANTS + ["plant", "plants", "pot", "potted", "plant's", "lily's",
                                                   "monstera's", "fern's", "orchid's", "pothos's", "fig's",
                                                   "succulent's", "cactus's", "philodendron's"]],
     "not": ["fall", "autumn", "tree", "trees", "lawn", "grass", "tomato", "tomatoes", "cucumber", "cucumbers",
             "squash", "zucchini", "pepper", "peppers", "garden", "dog", "dogs", "cat", "cats", "paint",
             "painting", "maple", "color", "colors", "why do leaves", "flag", "ribbon"],
     "weight": 0.1,
     "answers": ["Overwatering is the most common cause: soggy soil starves the roots of air, so the lower leaves "
                 "turn yellow and go soft. Let the top inch or two of soil dry before you water again, and make sure "
                 "the pot has a drainage hole. If the soil is bone dry and the leaves are crispy too, it's thirst, "
                 "pale yellowing all over can mean too little light or hungry soil, and an old bottom leaf yellowing "
                 "now and then is just normal aging."]},
    {"id": "school.nutrition.mediterranean_diet",
     "any": ["mediterranean diet", "mediterranean way of eating", "mediterranean style diet", "mediterranean eating",
             "mediterranean meal plan", "eat mediterranean", "eating mediterranean", "mediterranean style eating"],
     "not": ["restaurant", "restaurants", "recipe", "recipes", "cook", "cooking", "dinner party", "trip", "travel",
             "vacation", "cruise", "meal prep", "shopping list", "grocery list"],
     "weight": 0.1,
     "answers": ["It's built around vegetables, fruit, beans and lentils, whole grains, nuts and lots of olive oil, "
                 "with fish a couple of times a week, some yogurt and cheese, and very little red meat, processed "
                 "food or sweets. Doctors like it for the heart because all that fiber and unsaturated fat lowers "
                 "LDL cholesterol and blood pressure, and in Spain's large PREDIMED trial people eating this way had "
                 "about 30% fewer heart attacks and strokes."]},
    {"id": "school.nutrition.dash_diet",
     "any": ["dash diet", "dash eating plan", "dash plan"],
     "weight": 0.1,
     "answers": ["DASH, short for Dietary Approaches to Stop Hypertension, is an eating plan built to lower blood "
                 "pressure: plenty of vegetables, fruit, whole grains, beans, nuts and low-fat dairy, some fish and "
                 "poultry, and less salt, red meat, sugary drinks and sweets. It aims for under 2,300 mg of sodium a "
                 "day, ideally 1,500, and in studies it lowered blood pressure within about two weeks."]},
    {"id": "school.nutrition.long_life",
     "any": ["live so long", "live longer", "living longer", "long lives", "long life", "longevity",
             "life expectancy", "live the longest", "live to 100", "lived so long", "centenarians",
             "oldest people", "live so much longer", "living so long", "living to 100"],
     "also": [["japan", "japanese", "okinawa", "okinawan", "okinawans", "blue zone", "blue zones", "sardinia",
               "ikaria", "nicoya", "loma linda"]],
     "not": _PETS,
     "weight": 0.1,
     "answers": [_long_life]},
    {"id": "school.nutrition.fruit_vs_juice",
     "any": ["juice"],
     "also": [["whole fruit", "an orange", "eat an orange", "eating an orange", "the whole orange", "eat the fruit",
               "eating the fruit", "eating fruit", "eat fruit", "real fruit", "fresh fruit", "the fruit itself",
               "whole apple", "an apple", "eat oranges", "eating oranges", "whole oranges"],
              ["better", "healthier", "or", "vs", "versus", "instead", "same", "as good", "as healthy", "count"]],
     "not": _PETS + ["baby", "babies", "toddler", "juicer", "juicing machine", "recipe", "cleanse", "detox"],
     "weight": 0.05,
     "answers": ["Eating the whole fruit is better. It keeps its fiber, which slows how fast the sugar reaches your "
                 "blood and keeps you full, while one glass of orange juice holds the sugar of two or three oranges "
                 "with almost none of the fiber. Juice still gives you vitamin C and potassium, so a small glass, "
                 "about 150 ml, is fine, but whole fruit is the healthier everyday choice."]},
]
