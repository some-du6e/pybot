"""What each part of a plant does (roots, stem, leaves, flowers), asked as "what do roots do",
"what is the job of the stem" or "which part of a plant makes food", and how long a few
famous life cycles take (tadpole to frog, caterpillar to butterfly, a chick's egg) and how
long butterflies live.

The glossary defines photosynthesis, pollination, the parts of a plant and the frog, butterfly,
plant and chicken life cycles; how plants drink, why they need sunlight and how seeds grow
are task #137's; single stages ("what is the first stage") are task #98's."""

_PART_NOT = ["hair", "tooth", "teeth", "canal", "word", "words", "math", "square", "family", "music", "culture",
             "pipe*", "sewer", "foundation", "repot*", "root rot", "rotting", "cell*", "stem cell*", "brain stem",
             "career*", "glass", "wine", "vase", "bouquet*", "cut flowers", "arrangement*", "florist", "wedding",
             "funeral", "valentine*", "gift", "deliver*", "tea", "rake", "raking", "compost", "dog", "cat", "pet",
             "eat", "edible", "dried"]

_PLANT = ["plant", "plants", "tree", "trees", "flower", "flowers", "leaf", "leaves", "root", "roots", "stem", "stems"]

_LEAF_NOT = ["fall", "autumn", "lawn", "yard", "change color", "turn", "yellow", "brown", "spots", "dropping",
             "falling", "curling", "wilting"]

_LEAVES = ("The leaves make a plant's food. Using sunlight, the green chlorophyll inside them turns water from the "
           "roots and carbon dioxide from the air into sugar, a process called photosynthesis, and they give off "
           "oxygen as they do it. Tiny pores under each leaf also let water vapor out, which helps pull more water "
           "up from the roots.")
# "Which part makes the food?" wants the part first and nothing about water loss.
_LEAVES_FOOD = ("The leaves. They're the plant's food factories: using sunlight, the green chlorophyll inside them "
                "turns water from the roots and carbon dioxide from the air into sugar, a process called "
                "photosynthesis, and they give off oxygen as they do it.")

ENTRIES = [
    {"id": "school.plants.roots_job",
     "any": ["roots do", "root do", "job of the roots", "job of roots", "job of a root", "function of roots",
             "function of the roots", "function of a root", "purpose of roots", "purpose of the roots",
             "roots of a plant", "roots for", "role of roots", "role of the roots", "why do plants have roots",
             "what are roots", "part of a plant absorbs water", "part of the plant absorbs water",
             "part of a plant takes in water", "part of the plant takes in water", "part soaks up water",
             "part of the plant holds it in the ground", "part of a plant is underground"],
     "not": _PART_NOT + ["lawn", "pot", "pots"],
     "answers": ["Roots hold a plant firmly in the ground and soak up the water and minerals it needs from the soil, "
                 "through thousands of tiny root hairs. Many roots also store food for the plant, which is why "
                 "carrots, beets and sweet potatoes, which are all roots, are so full of energy."]},
    # "What part of the plant holds it up and gives it shape?", "What keeps a flower standing upright?"
    {"id": "school.plants.stem_support",
     "any": ["holds it up", "hold it up", "holds the plant up", "hold the plant up", "holds plants up",
             "hold plants up", "holds a plant up", "keeps it upright", "keep it upright", "keeps the plant upright",
             "keeps plants upright", "keeps it standing", "keeps the plant standing", "supports the plant",
             "support the plant", "supports a plant", "gives it shape", "gives it its shape", "give it shape",
             "gives the plant its shape", "gives a plant its shape", "gives plants their shape", "stand upright",
             "stands upright", "standing upright", "stay upright", "stays upright", "staying upright",
             "stand up straight", "stands up straight", "standing up straight"],
     "also": [["plant", "plants", "flower", "flowers", "tree", "trees", "sunflower", "sunflowers"],
              ["part", "parts", "which", "what"]],
     "not": _PART_NOT + ["stake", "stakes", "staking", "trellis", "cage", "pot", "pots", "repot*", "droop*",
                         "wilt*", "floppy", "falling over", "fall over", "leaning", "lean"],
     "answers": ["The stem does: it holds the plant up toward the light and gives it its shape, a bit like a "
                 "skeleton, with stiff cell walls and woody fibers keeping it upright. It also works like a set of "
                 "pipes, carrying water up from the roots to the leaves and sugar from the leaves to the rest of "
                 "the plant. A tree's trunk is a giant woody stem."]},
    {"id": "school.plants.stem_job",
     "any": ["stem do", "stems do", "job of the stem", "job of a stem", "function of the stem", "function of a stem",
             "function of stems", "purpose of the stem", "purpose of a stem", "stem of a plant", "role of the stem",
             "role of a stem", "why do plants have stems", "what is a stem", "part of a plant carries water",
             "part of the plant carries water", "part holds the plant up", "part of the plant holds it up"],
     "not": _PART_NOT + ["science technology", "stem subjects", "stem education", "stem jobs", "stem field*",
                         "stem toys", "stem activit*", "stem school", "stem program*", "stem class*", "cut the stem",
                         "cutting the stem", "trim"],
     "answers": ["The stem holds a plant up toward the light and works like a set of pipes: tiny tubes inside carry "
                 "water and minerals up from the roots to the leaves, and carry the sugar the leaves make to the rest "
                 "of the plant. Some stems also store food, like potatoes, and a tree trunk is really a giant woody "
                 "stem."]},
    {"id": "school.plants.leaves_job",
     "any": ["leaves do", "leaf do", "job of the leaves", "job of leaves", "job of a leaf", "function of leaves",
             "function of the leaves", "function of a leaf", "purpose of leaves", "purpose of a leaf",
             "role of leaves", "role of the leaves", "why do plants have leaves"],
     "not": _PART_NOT + _LEAF_NOT,
     "answers": [_LEAVES]},
    {"id": "school.plants.part_makes_food",
     "any": ["makes food", "make food", "makes its food", "make their food", "makes the food", "produces food",
             "produce food", "make their own food", "makes its own food", "does photosynthesis",
             "photosynthesis happen", "photosynthesis happens", "photosynthesis take place",
             "photosynthesis takes place", "where does photosynthesis"],
     "also": [["part", "parts", "which", "where"], _PLANT + ["photosynthesis"]],
     "not": _PART_NOT + _LEAF_NOT + ["plant based", "vegan", "vegetarian", "diet", "meal*", "cook*", "recipe*",
                                     "kitchen", "restaurant", "factory", "machine", "animal*", "fungi", "fungus",
                                     "mushroom*", "power plant*"],
     "answers": [_LEAVES_FOOD]},
    {"id": "school.plants.flower_job",
     "any": ["purpose of a flower", "purpose of flowers", "purpose of the flower", "flowers do", "flower do",
             "job of a flower", "job of the flower", "function of a flower", "function of flowers",
             "function of the flower", "why do plants have flowers", "why do plants make flowers",
             "why do plants grow flowers", "role of flowers", "role of the flower", "part of a plant makes seeds",
             "part of the plant makes seeds", "part of a plant attracts bees"],
     "not": _PART_NOT + ["send", "fresh", "last longer", "mother's day", "girlfriend", "wife", "how to grow",
                         "growing", "garden*", "deer", "rabbit*"],
     "answers": ["A flower's job is to make seeds. Its bright petals, scent and sweet nectar attract bees, butterflies "
                 "and birds, which carry pollen from one flower to another; once a flower is pollinated it grows "
                 "seeds, often inside a fruit, that can become new plants."]},
    {"id": "school.life.tadpole_time",
     "any": ["tadpole to turn into a frog", "tadpole to become a frog", "tadpoles to turn into frogs",
             "tadpoles to become frogs", "tadpole to grow into a frog", "tadpoles to grow into frogs",
             "tadpole turn into a frog", "tadpoles turn into frogs", "tadpole become a frog", "tadpoles become frogs",
             "tadpole into a frog", "tadpoles into frogs", "tadpole to frog", "frogspawn to hatch",
             "frog eggs to hatch", "frog eggs hatch", "tadpole to change into a frog"],
     "also": [["how long", "how many weeks", "how many days", "how many months", "how much time", "when do",
               "when will"]],
     "answers": ["It usually takes a tadpole about 12 to 16 weeks to turn into a frog, after the eggs hatch in one to "
                 "three weeks. Warm water and plenty of food speed it up, and some kinds are much slower: American "
                 "bullfrog tadpoles can take one to three years."]},
    {"id": "school.life.caterpillar_time",
     "any": ["caterpillar to turn into a butterfly", "caterpillar to become a butterfly",
             "caterpillars to turn into butterflies", "caterpillars to become butterflies",
             "caterpillar turn into a butterfly", "caterpillar become a butterfly", "caterpillar into a butterfly",
             "caterpillars into butterflies", "caterpillar to butterfly", "butterfly to come out",
             "butterfly to emerge", "in a chrysalis", "in the chrysalis", "in its chrysalis", "in a cocoon",
             "in the cocoon", "chrysalis to hatch", "chrysalis to open"],
     "also": [["how long", "how many weeks", "how many days", "how much time", "when do", "when will"]],
     "not": ["moth*", "silk*"],
     "answers": ["A caterpillar eats and grows for about two weeks, then forms a chrysalis, and the butterfly usually "
                 "comes out 10 to 14 days later, so the whole change from egg to butterfly takes about a month. Cold "
                 "weather can slow it down, and some kinds spend the whole winter inside the chrysalis."]},
    {"id": "school.life.butterfly_lifespan",
     "any": ["butterflies live", "butterfly live", "butterfly lives", "lifespan of a butterfly",
             "life span of a butterfly", "butterfly lifespan", "butterflies lifespan", "butterfly life span"],
     "also": [["how long", "how many days", "how many weeks", "how many months", "lifespan", "life span", "how old"]],
     "not": ["where", "habitat", "garden", "attract"],
     "answers": ["Most adult butterflies live only two to four weeks, and some small ones just a few days, though "
                 "the whole life cycle from egg to adult takes a month or two. A few live much longer: monarchs that "
                 "migrate to Mexico in autumn can survive eight or nine months, spending the winter resting in the "
                 "trees."]},
    {"id": "school.life.chicken_egg_hatch",
     "any": ["chicken egg to hatch", "chicken eggs to hatch", "chicken eggs hatch", "chicken egg hatch",
             "eggs to hatch", "egg to hatch", "chick to hatch", "chicks to hatch", "incubate chicken eggs",
             "incubate eggs", "hatch chicken eggs"],
     "also": [["chicken", "chickens", "hen", "hens", "chick", "chicks"],
              ["how long", "how many days", "how many weeks", "how much time", "when do", "when will"]],
     "not": ["duck*", "turtle*", "snake*", "frog*", "bird", "parrot*", "quail", "goose", "geese", "fish"],
     "answers": ["A chicken egg takes about 21 days to hatch once a hen, or an incubator, starts keeping it warm, at "
                 "about 37.5°C (99.5°F). In the last day or two the chick pecks a small hole in the shell, called "
                 "pipping, and then works its way out over several hours."]},
]
