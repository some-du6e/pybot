"""Life science asks a definition can't answer (task #12): how plants feed, drink, breathe and
grow, why leaves change color, what lives in each habitat and how it survives there, why
ecosystems matter, and food chain asks (the top, the bottom, examples by habitat, where the
energy comes from, what the arrows mean, what happens when a link is removed).

Definitions ("what is photosynthesis", "what is a consumer") are glossary terms; differences
("food chain vs food web", "biotic vs abiotic") are compare pairs. Houseplant care (drooping,
yellow leaves, watering) is in everyday_nature.py, fall foliage timing in everyday_life.py."""

_PLANT = ["plant", "plants", "tree", "trees", "flower", "flowers", "leaf", "leaves", "seedling", "seedlings",
          "grass", "crops", "vegetables", "weeds"]
# Other senses of "plant" and the care asks other entries own.
_PLANT_NOT = ["power plant*", "plant based", "manufacturing plant*", "chemical plant*", "nuclear plant*",
              "treatment plant*", "processing plant*", "plant manager*", "factory", "factories", "houseplant*",
              "indoor plant*", "my plant", "my plants", "plant food", "fertiliz*", "repot*"]
_CHAIN = ["food chain", "food chains", "food web", "food webs", "energy pyramid", "trophic"]
_CHAIN_NOT = ["restaurant*", "fast food", "chain store*", "supply chain*", "franchise*", "grocery", "menu",
              "diet", "nutrition", "healthy eating", "meal*", "food pyramid", "power plant*"]
# Plants that make food and swap gases (not crops or vegetables, which are also things people eat).
_GREEN = ["plant", "plants", "tree", "trees", "leaf", "leaves", "seedling", "seedlings", "algae", "photosynthesis"]
_IMPORTANT = ["important", "importance", "matter", "matters", "why do we need", "why we need", "need them",
              "benefit", "benefits", "good for the environment", "good for the planet", "good for the earth",
              "good for us", "good for people", "good for the air", "help the environment", "helps the environment", "help us",
              "useful", "valuable", "value", "why should we care", "why should i care", "so special",
              "what would happen without", "what if there were no", "world without", "earth without",
              "do for us", "do for the planet", "do for the environment", "help the planet", "helps the planet",
              "help the earth", "helps the earth", "help animals", "help wildlife", "help people"]
# What lives there, asked as a question: a bare "live" is "I live near the river".
_LIVES = ["what lives", "what live", "who lives", "anything live", "animal", "animals", "plants", "creature",
          "creatures", "wildlife", "found in", "found there", "organisms", "species", "living things",
          "inhabit*", "home to", "call home", "what grows", "grow there", "grows there", "plant life",
          "animal life", "sea life", "marine life", "life in"]
_SURVIVE = ["survive", "survives", "surviving", "survival", "adapt", "adapts", "adapted", "adaptation*",
            "cope", "stay alive", "withstand", "how do animals live", "how do plants live", "how can animals live",
            "how can plants live", "how do they live", "how can anything live", "how does anything live"]
# Other facets of a habitat (threats, pollution, climate) belong to other entries.
_HABITAT_NOT = ["movie", "film", "book", "game", "song", "pollution", "polluted", "pollute*", "plastic*",
                "oil spill*", "trash", "garbage", "litter*", "climate", "global warming", "warming", "acid*",
                "threat*", "endangered", "protect*", "save", "saving", "dying", "extinct*", "destroy*",
                "deforestation", "cut down", "camping", "camp", "hike", "hiking", "trip", "vacation", "holiday",
                "visit*", "travel*", "tour*", "move to", "moving to", "moved to", "relocat*", "dangerous",
                "safe", "safety"]
_GONE = ["removed", "remove", "removing", "disappear", "disappears", "disappeared", "taken away", "take away",
         "taken out", "die out", "dies out", "died out", "extinct", "were gone", "is gone", "went missing",
         "vanish*", "wiped out", "killed off"]


def _habitat(key, names, lives, survive, chain, extra_not=()):
    """Three cells for one habitat: what lives there, how life survives there, a food chain."""
    not_ = _HABITAT_NOT + list(extra_not)
    out = [{"id": "school.habitat.%s_life" % key, "any": names, "also": [_LIVES], "not": not_ + _SURVIVE,
            "answers": [lives], "ask": "", "weight": 0.02}]
    if survive:
        out.append({"id": "school.habitat.%s_survive" % key, "any": names,
                    "also": [_SURVIVE],
                    "not": not_ + ["food chain*", "food web*"], "answers": [survive], "ask": "", "weight": 0.08})
    out.append({"id": "school.food_chain.%s" % key, "any": names, "also": [_CHAIN + ["chain", "eats what",
                                                                                   "who eats who",
                                                                                   "who eats whom"]],
                "not": not_ + _CHAIN_NOT, "answers": [chain], "ask": "", "weight": 0.1})
    return out


_HABITATS = (
    _habitat("desert", ["desert", "deserts"],
             "Deserts are home to tough, water-saving life: plants like cacti, Joshua trees, creosote bushes and "
             "desert wildflowers, and animals such as camels, fennec foxes, jackrabbits, kangaroo rats, "
             "scorpions, rattlesnakes, lizards and roadrunners. Many animals hide in burrows by day and come out "
             "at night when it's cooler.",
             "Desert life is all about saving water and dodging heat. Cacti store water in thick stems and have "
             "spines instead of leaves, and other plants send roots very deep or wide. Animals rest in burrows "
             "by day and come out at night; kangaroo rats get nearly all their water from seeds, camels can go a "
             "week or more without drinking, and fennec foxes lose heat through their huge ears.",
             "A desert food chain: cactus and desert grasses → grasshoppers or kangaroo rats → scorpions or "
             "rattlesnakes → hawks or coyotes. The plants are the producers, and because water is scarce, desert "
             "chains are short, with few animals at each level.",
             ["food desert*", "desert island*", "dessert*", "deserted", "desert safari*", "desert trip*"]),
    _habitat("tundra", ["tundra", "arctic tundra", "the arctic", "arctic"],
             "The tundra is too cold and windy for trees, so its plants are low mosses, lichens, grasses and "
             "small shrubs. Animals include caribou (reindeer), musk oxen, Arctic foxes, Arctic hares, lemmings, "
             "snowy owls, wolves and, near the coast, polar bears, while many birds fly in only for the short "
             "summer.",
             "Tundra animals are built for the cold: thick fur or feathers (musk oxen, snowy owls), layers of "
             "fat, and small ears and short legs that lose less heat. Arctic foxes and hares turn white in "
             "winter for camouflage, many birds and caribou migrate, and plants grow low and close together, out "
             "of the wind, during the short summer.",
             "On the Arctic tundra: grasses and lichens → lemmings → Arctic foxes or snowy owls, and lichens → "
             "caribou → wolves. In the Arctic Ocean: algae → zooplankton → Arctic cod → ringed seals → polar "
             "bears.",
             ["arctic monkeys", "arctic cat", "arctic circle trip*", "cruise*"]),
    _habitat("rainforest", ["rainforest", "rainforests", "rain forest", "rain forests", "jungle", "jungles"],
             "Rainforests hold about half of all land species: jaguars, sloths, monkeys, toucans, parrots, "
             "poison dart frogs, anacondas and millions of insects, plus giant trees, vines, orchids and "
             "bromeliads. Most of the life is up in the canopy, where the sunlight is.",
             "Rainforest life adapts to crowding and shade more than to weather: plants climb as vines or grow "
             "on branches to reach the light, leaves have pointed drip tips to shed the constant rain, and "
             "animals live high in the canopy, like sloths and monkeys with strong gripping limbs, or hide with "
             "camouflage and warning colors, like poison dart frogs.",
             "A rainforest food chain: leaves → caterpillars → tree frogs → snakes → harpy eagles, or fruit and "
             "leaves → monkeys and sloths → jaguars or harpy eagles. The towering trees are the producers, and "
             "fungi and termites quickly recycle anything that falls to the floor.",
             ["jungle gym*", "concrete jungle", "jungle book", "jungle juice", "amazon prime", "amazon order*"]),
    _habitat("ocean", ["ocean", "oceans", "the sea", "sea", "seas", "marine"],
             "The ocean holds everything from tiny plankton to the blue whale: fish, sharks, rays, octopuses, "
             "jellyfish, sea turtles, seals, dolphins and whales, plus seaweed, kelp forests and coral reefs. "
             "Most life crowds the sunlit top 200 m, but strange glowing fish and giant squid live in the dark "
             "deep sea.",
             "",
             "A simple ocean food chain: phytoplankton → krill → small fish like herring → seals → great white "
             "sharks or orcas. Phytoplankton, tiny floating algae, are the producers, using sunlight near the "
             "surface, and some giants skip steps: blue whales eat krill directly.",
             ["sea salt", "sea level*", "seasick*", "cruise*", "beach*", "swim*", "surf*", "sea food", "seafood",
              "ocean view", "marine corps", "marines", "ocean spray"]),
    _habitat("forest", ["forest", "forests", "woodland", "woodlands", "the woods", "deciduous forest*",
                        "temperate forest*", "boreal forest*", "taiga"],
             "A temperate forest is home to trees like oaks, maples and pines, ferns, mosses and mushrooms, and "
             "animals such as deer, bears, foxes, squirrels, owls, woodpeckers, salamanders and countless "
             "insects and worms in the leaf litter.",
             "Forest animals adapt to the seasons: squirrels and jays bury nuts for winter, bears and "
             "chipmunks hibernate, many birds migrate, and deer grow thicker winter coats. Trees drop their "
             "leaves in autumn to save water and energy, and evergreens have waxy needles that survive the cold.",
             "A forest food chain: oak leaves and acorns → caterpillars and mice → songbirds or snakes → owls or "
             "hawks. The trees are the producers, and fungi, worms and beetles break down fallen leaves and logs, "
             "returning their nutrients to the soil.",
             ["forest bathing", "forest green", "rainforest*", "rain forest*", "forest gump", "forrest*"]),
    _habitat("grassland", ["grassland", "grasslands", "savanna", "savannas", "savannah", "savannahs",
                           "prairie", "prairies"],
             "Grasslands are home to grazers and the animals that hunt them: on the African savanna zebras, "
             "wildebeest, gazelles, giraffes and elephants, with lions, cheetahs and hyenas; on North American "
             "prairies bison, pronghorn, prairie dogs, coyotes and hawks. Grasses and wildflowers cover the "
             "ground, with few trees.",
             "Grassland life copes with open space, drought and fire: grasses grow from the base, so they bounce "
             "back after grazing or a fire, and their deep roots survive dry spells. Animals run fast (cheetahs, "
             "pronghorn), live in big herds for safety, or dig burrows to escape heat and predators, like "
             "prairie dogs.",
             "A savanna food chain: grass → zebra → lion, with vultures and hyenas cleaning up what's left. On a "
             "prairie: grass → grasshopper → meadowlark → hawk. Grass is the producer in both.",
             []),
    _habitat("pond", ["pond", "ponds", "freshwater", "lake", "lakes", "river", "rivers", "stream", "streams"],
             "Ponds, lakes and rivers are home to algae, duckweed, water lilies and reeds; insects like dragonfly "
             "nymphs and water striders; snails, frogs, tadpoles, newts and fish such as perch and trout; and "
             "visitors like ducks, herons, otters and turtles. Bacteria in the mud break down anything that dies.",
             "",
             "A pond food chain: algae → water fleas or mosquito larvae → small fish or tadpoles → frogs → herons "
             "or snakes. Algae and water plants are the producers, and bacteria in the mud are the decomposers.",
             ["fishing", "fish pond*", "koi", "pond pump*", "pond liner*", "swim*", "cruise*", "river cruise*",
              "boat*", "kayak*", "rafting"]),
)

_FOOD_CHAINS = [
    {"id": "school.food_chain.top",
     "any": ["top of the food chain", "top of a food chain", "top of food chain", "top of the food web",
             "top of a food web", "top of the food pyramid", "top of the energy pyramid", "highest in the food chain",
             "end of a food chain", "end of the food chain", "last in a food chain", "last link",
             "at the top", "top predator", "top predators", "top consumer", "top consumers"],
     "also": [_CHAIN + ["predator", "predators", "apex"]],
     "not": _CHAIN_NOT + ["human", "humans", "people", "we", "apex predator"],
     "answers": ["At the top of a food chain is an apex predator, an animal that nothing else hunts: lions on "
                 "the savanna, wolves and bears in northern forests, orcas and great white sharks in the ocean, "
                 "and eagles over many mountains and rivers. It's usually a carnivore, and there are far fewer "
                 "of them than of the animals below."],
     "ask": ""},
    {"id": "school.food_chain.bottom",
     "any": ["bottom of the food chain", "bottom of a food chain", "bottom of food chain", "bottom of the food web",
             "beginning of a food chain", "beginning of the food chain", "start of a food chain",
             "start of the food chain", "first in a food chain", "first link", "base of the food chain",
             "base of a food chain", "at the bottom", "first level"],
     "also": [_CHAIN],
     "not": _CHAIN_NOT + ["why"],
     "answers": ["Producers are at the bottom of every food chain: green plants on land, and algae and tiny "
                 "phytoplankton in water. They make their own food from sunlight, and every animal above them "
                 "depends on that energy, either by eating plants or by eating animals that did."],
     "ask": ""},
    {"id": "school.food_chain.why_start_plants",
     "any": ["why"],
     "also": [["start", "starts", "begin", "begins", "start with", "begin with", "first"], _CHAIN],
     "not": _CHAIN_NOT,
     "answers": ["Because plants and algae are producers, the only living things that make their own food: "
                 "they capture sunlight by photosynthesis and store its energy in sugar. Animals can't do that, "
                 "so every food chain has to begin with something that makes food from scratch, and every link "
                 "after it is an eater."],
     "ask": ""},
    {"id": "school.food_chain.example",
     "any": ["example", "examples", "give me a food chain", "show me a food chain", "simple food chain",
             "make a food chain", "draw a food chain", "write a food chain", "food chain for"],
     "also": [_CHAIN],
     "not": _CHAIN_NOT + ["producer*", "consumer*", "decomposer*", "herbivore*", "carnivore*", "omnivore*",
                          "predator*", "prey", "scavenger*"],
     "answers": ["Here's a simple one: grass → grasshopper → frog → snake → hawk. The grass is the producer, "
                 "making food from sunlight; the grasshopper is the primary consumer, the frog the secondary, "
                 "the snake the tertiary and the hawk the top predator. In the ocean it might be phytoplankton "
                 "→ krill → fish → seal → shark."],
     "ask": "", "weight": -0.04},
    {"id": "school.food_chain.energy_source",
     "any": ["energy"],
     "also": [_CHAIN + ["producer", "producers"],
              ["come from", "comes from", "start", "starts", "source", "begin", "begins", "where does",
               "originally", "originate*", "first"]],
     "not": _CHAIN_NOT + ["energy drink*", "solar panel*", "electricity"],
     "answers": ["Almost all the energy in a food chain starts with the Sun. Plants and algae capture "
                 "sunlight and store its energy in sugar by photosynthesis; the animals that eat them take in "
                 "that energy, and it passes up the chain, with most of it used up or lost as heat at each "
                 "step. A few deep-sea chains run on chemicals from hot vents instead."],
     "ask": ""},
    {"id": "school.food_chain.energy_transfer",
     "any": ["10 percent", "ten percent", "how much energy", "energy is lost", "energy lost", "lose energy",
             "loses energy", "energy is passed", "energy passed", "energy pass", "energy passes",
             "energy transfer*", "energy flow*", "energy move*", "energy goes", "energy go",
             "percent of the energy", "percent of energy", "why are there fewer", "so few predators",
             "fewer predators", "why are food chains short", "why are food chains so short", "10 rule",
             "ten percent rule", "10 percent rule", "energy get passed", "energy gets passed", "so little energy",
             "little energy", "energy at each level", "each level"],
     "also": [_CHAIN + ["predator", "predators", "prey", "herbivore*", "carnivore*"]],
     "not": _CHAIN_NOT + ["electricity", "solar panel*", "my energy", "low energy", "energy drink*"],
     "answers": ["Only about 10% of the energy at one level passes to the next. The other 90% is used for "
                 "moving, growing and keeping warm, or lost as heat and waste. That's why food chains rarely "
                 "have more than four or five links, and why there are far fewer hawks than mice, and fewer "
                 "mice than plants."],
     "ask": "", "weight": 0.06},
    {"id": "school.food_chain.removed",
     "any": _GONE,
     "also": [_CHAIN + ["ecosystem", "ecosystems", "producer", "producers", "primary consumer*",
                        "secondary consumer*", "predator", "predators", "prey", "one animal", "one species",
                        "a species", "an animal", "keystone"]],
     "not": _CHAIN_NOT + ["dinosaur*", "my pet", "my dog", "my cat", "music", "film", "movie", "record*", "show"],
     "answers": ["Everything in a food web is linked, so a lost link ripples out. Remove the producers and the "
                 "chain collapses: plant-eaters starve, then the animals that eat them. Remove a predator and "
                 "its prey booms, overeats its own food, then crashes; when wolves vanished from Yellowstone, elk "
                 "stripped the riverbanks bare until wolves returned in 1995."],
     "ask": ""},
    {"id": "school.food_chain.arrows",
     "any": ["arrow", "arrows"],
     "also": [_CHAIN],
     "not": _CHAIN_NOT,
     "answers": ["The arrows show which way the energy flows, from the thing being eaten to the thing that "
                 "eats it. So grass → rabbit → fox means the rabbit eats the grass and the fox eats the rabbit: "
                 "each arrow points to the eater."],
     "ask": ""},
    {"id": "school.food_chain.humans",
     "any": ["humans", "human", "human beings", "people", "are we", "where do we", "where are we", "we fit"],
     "also": [_CHAIN + ["apex predator*", "top predator*"]],
     "not": _CHAIN_NOT + ["what is a food chain"],
     "answers": ["Mostly, yes. Humans are often put at the top because almost nothing hunts us and we eat "
                 "plants and animals from every level. But scientists who score diets place the average person "
                 "near the middle, about level with pigs or anchovies, because most of what people eat is "
                 "plants."],
     "ask": "", "weight": 0.04},
    {"id": "school.food_chain.decomposers_matter",
     "any": ["decomposer", "decomposers"],
     "also": [_IMPORTANT + ["role", "roles", "play", "job", "jobs", "why", "what would happen", "need"]],
     "not": _CHAIN_NOT + ["examples", "example"],
     "answers": ["Decomposers are nature's recyclers. Fungi, bacteria and worms break down dead plants, animals "
                 "and waste, returning nitrogen, phosphorus and other nutrients to the soil, where plants take "
                 "them up again. Without them, dead things would pile up and plants would run out of the "
                 "nutrients that feed every food chain."],
     "ask": "", "weight": 0.06},
    {"id": "school.food_chain.producer_examples",
     "any": ["producer", "producers"],
     "also": [["example", "examples", "some", "list", "name", "types", "kinds", "which"],
              _CHAIN + ["ecosystem", "ecosystems", "plants", "algae", "photosynthesis", "biology", "science",
                        "nature"]],
     "not": _CHAIN_NOT + ["music", "movie*", "film*", "record*", "tv", "show", "consumer*", "decomposer*",
                          "country", "countries", "largest", "biggest", "top", "world", "coffee", "oil", "wine"],
     "answers": ["Producers are living things that make their own food from sunlight: on land, grasses, trees, "
                 "flowers, crops like wheat and corn, and mosses; in water, algae, seaweed and tiny "
                 "phytoplankton, which make about half the oxygen on Earth. A few bacteria at deep-sea vents "
                 "make food from chemicals instead."],
     "ask": "", "weight": 0.06},
    {"id": "school.food_chain.three_roles",
     "any": ["producers consumers and decomposers", "producers consumers decomposers",
             "producer consumer and decomposer", "producers and consumers and decomposers",
             "consumers producers and decomposers", "producers decomposers and consumers",
             "producers and consumers", "consumers and producers", "producer and consumer",
             "consumer and producer"],
     "not": _CHAIN_NOT + ["difference", "differences", "differ", "compare", "versus", "vs", "economics",
                          "economy", "market*", "business*", "price*", "goods", "services", "trade", "supply",
                          "demand"],
     "answers": ["Producers make their own food from sunlight, like plants and algae. Consumers get energy by "
                 "eating other living things: herbivores such as rabbits eat plants, and carnivores such as "
                 "foxes eat animals. Decomposers, like fungi, bacteria and worms, break down dead things and "
                 "return their nutrients to the soil."],
     "ask": ""},
    {"id": "school.food_chain.chain_web_link",
     "any": ["food chain", "food chains"],
     "also": [["food web", "food webs"], ["related", "relate", "connected", "connect", "linked", "link",
                                          "fit together", "make up", "part of"]],
     "not": _CHAIN_NOT,
     "answers": ["A food web is many food chains joined together. One chain follows a single path, like grass "
                 "→ rabbit → fox, but in a real ecosystem rabbits are also eaten by hawks and foxes also eat "
                 "mice and berries, so the chains cross and link up into a web."],
     "ask": ""},
]

_ECOSYSTEMS = [
    {"id": "school.eco.why_important",
     "any": ["ecosystem", "ecosystems", "biodiversity"],
     "also": [_IMPORTANT],
     "not": ["nature walk*", "human nature", "coral*", "wetland*", "rainforest*", "bee", "bees", "pollinat*",
             "decomposer*", "tree", "trees", "forest*", "ocean*", "plankton", "insect*"],
     "answers": ["Ecosystems keep us alive: plants and ocean plankton make the oxygen we breathe, wetlands and "
                 "soils clean our water, insects pollinate about a third of our food crops, and healthy "
                 "ecosystems give us food, wood and medicines and soften floods and storms. Every species leans "
                 "on others, so damage to one part spreads."],
     "ask": "", "weight": -0.04},
    {"id": "school.eco.balance",
     "any": ["balance", "balanced", "in balance", "stay stable", "stable", "regulate", "keep in check",
             "self regulat*"],
     "also": [["ecosystem", "ecosystems", "food web", "food webs", "balance of nature", "nature s balance",
               "predators and prey", "predator and prey"]],
     "not": ["work life", "life balance", "diet", "hormone*", "ph balance", "bank", "account", "aquarium*",
             "fish tank*", "tank", "terrarium*"],
     "answers": ["Ecosystems balance themselves through feedback. When prey is plentiful, predators eat well "
                 "and multiply; more predators thin out the prey, so predators then go hungry and decline, and "
                 "the prey recovers. Decomposers keep recycling nutrients, and having many different species "
                 "means no single loss breaks the whole system."],
     "ask": ""},
    {"id": "school.eco.human_impact",
     "any": ["humans", "human", "people", "human activity", "human activities", "mankind", "we"],
     "also": [["affect", "affects", "affecting", "impact", "impacts", "harm", "harming", "damage", "damaging",
               "destroy", "destroying", "change", "changing", "hurt", "hurting", "threaten*", "effect",
               "effects", "influence"],
              ["ecosystem", "ecosystems", "habitat", "habitats", "nature", "wildlife", "biodiversity"]],
     "not": ["human body", "human nature", "climate", "global warming"],
     "answers": ["People change ecosystems mostly by clearing land for farms, roads and cities, which destroys "
                 "habitats, and also through pollution, overfishing and hunting, spreading invasive species and "
                 "warming the climate. People help them too, by protecting parks and wetlands, replanting "
                 "forests, cleaning up rivers and bringing back lost species like wolves and beavers."],
     "ask": ""},
    {"id": "school.eco.largest",
     "any": ["largest ecosystem", "biggest ecosystem", "largest biome", "biggest biome", "largest habitat",
             "biggest habitat"],
     "answers": ["The ocean is the largest ecosystem on Earth: it covers about 71% of the surface and, counting "
                 "its depth, holds almost all the living space on the planet. On land, the biggest biome is the "
                 "taiga, the cold evergreen forest that circles the far north across Canada, Scandinavia and "
                 "Russia."],
     "ask": ""},
    {"id": "school.eco.parts",
     "any": ["living parts", "nonliving parts", "non living parts", "living and nonliving",
             "living and non living", "living things in an ecosystem", "parts of an ecosystem",
             "parts of ecosystems", "parts of the ecosystem", "components of an ecosystem",
             "components of ecosystems", "biotic factors", "abiotic factors", "biotic factor", "abiotic factor",
             "made up of", "what makes up"],
     "also": [["ecosystem", "ecosystems", "biotic", "abiotic"]],
     "not": ["difference", "differences", "versus", "vs", "compare"],
     "answers": ["An ecosystem has living parts, called biotic factors, which are its plants, animals, fungi "
                 "and bacteria, and non-living parts, called abiotic factors, like sunlight, water, air, soil, "
                 "rocks and temperature. In a pond, the frogs, fish and algae are biotic; the water, mud and "
                 "sunlight are abiotic."],
     "ask": ""},
    {"id": "school.eco.how_many",
     "any": ["how many"],
     "also": [["biome", "biomes", "ecosystem", "ecosystems", "types of ecosystem*", "kinds of ecosystem*"]],
     "not": ["animals", "species", "people", "plants live", "how many animals"],
     "answers": ["Scientists usually count about five to eight major biomes, the big types of ecosystem: "
                 "tundra, taiga, temperate forest, tropical rainforest, grassland and savanna, and desert on "
                 "land, plus freshwater and marine ones in water. The exact number depends on how finely they "
                 "split them; smaller ecosystems, like a single pond, are countless."],
     "ask": ""},
    {"id": "school.eco.coral_reefs_matter",
     "any": ["coral reef", "coral reefs", "reefs", "coral"],
     "also": [_IMPORTANT],
     "not": ["aquarium", "tank", "color", "colour", "paint", "lipstick"],
     "answers": ["Coral reefs cover less than 1% of the ocean floor but shelter about a quarter of all ocean "
                 "species, from clownfish and sea turtles to sharks. They also protect coasts by breaking up "
                 "storm waves, feed and employ hundreds of millions of people through fishing and tourism, and "
                 "are a source of new medicines."],
     "ask": "", "weight": 0.06},
    {"id": "school.eco.rainforest_matter",
     "any": ["rainforest", "rainforests", "rain forest", "rain forests", "the amazon", "amazon rainforest",
             "amazon jungle", "amazon river"],
     "also": [_IMPORTANT],
     "not": ["amazon prime", "amazon order*", "amazon account", "amazon package*", "shopping", "deliver*"],
     "answers": ["Rainforests hold about half of all land plant and animal species, store huge amounts of "
                 "carbon that would otherwise warm the planet, and pump out water vapor that makes rain far "
                 "beyond their edges. Foods like chocolate, coffee and bananas, and many medicines, first came "
                 "from rainforest plants."],
     "ask": "", "weight": 0.06},
    {"id": "school.eco.trees_help",
     "any": ["tree", "trees", "forest", "forests"],
     "also": [_IMPORTANT + ["help the air", "clean the air", "help fight climate change", "help climate",
                            "help with climate change", "help the climate"]],
     "not": ["family tree*", "christmas tree*", "decision tree*", "my tree", "plant a tree", "planting",
             "rainforest*", "rain forest*", "cut down", "fall*", "climb*"],
     "answers": ["Trees take in carbon dioxide and store the carbon in their wood, give off oxygen, cool streets "
                 "with shade and evaporating water, and filter dust from the air. Their roots hold soil in place "
                 "and soak up rain, which cuts flooding, and a single old oak can be home to hundreds of species "
                 "of insects, birds and fungi."],
     "ask": "", "weight": 0.02},
    {"id": "school.eco.photosynthesis_matter",
     "any": ["photosynthesis"],
     "also": [_IMPORTANT],
     "not": ["respiration", "difference", "versus", "vs"],
     "answers": ["Photosynthesis feeds almost all life on Earth. Plants and algae use it to turn sunlight, water "
                 "and carbon dioxide into sugar, which is the food at the base of nearly every food chain, and it "
                 "releases the oxygen we breathe. It also pulls carbon dioxide out of the air, which helps keep "
                 "the climate in check."],
     "ask": "", "weight": 0.06},
    {"id": "school.eco.pollination_matter",
     "any": ["pollination", "pollinators", "pollinator", "pollinate"],
     "also": [_IMPORTANT],
     "not": ["garden", "my yard", "attract"],
     "answers": ["Without pollination, most flowering plants couldn't make seeds or fruit. About three-quarters "
                 "of the world's food crops, like apples, almonds, berries, squash and coffee, depend at least "
                 "partly on pollinators such as bees, butterflies, birds and bats, so they help feed both wildlife "
                 "and us."],
     "ask": "", "weight": 0.06},
]

_PLANTS = [
    {"id": "school.plants.how_make_food",
     "any": ["make their food", "make their own food", "make its food", "make its own food", "make food",
             "makes food", "get their food", "get its food", "get their energy", "get its energy",
             "plants eat", "plant eat", "plants feed", "feed themselves", "produce food", "produce their food",
             "photosynthesis work", "photosynthesis works", "does photosynthesis work", "process of photosynthesis",
             "steps of photosynthesis", "how photosynthesis"],
     "also": [_GREEN],
     "not": _PLANT_NOT + ["part", "parts", "which", "where", "animal*", "eat plants", "fungi", "fungus",
                          "mushroom*", "diet", "vegan", "vegetarian", "cook*", "recipe*", "meal*", "eating",
                          "foods", "i eat", "my energy"],
     "answers": ["Plants make their own food by photosynthesis. Their leaves take in sunlight, carbon dioxide "
                 "from the air and water from the roots, and the green chlorophyll inside them uses the light's "
                 "energy to turn the water and carbon dioxide into sugar. Oxygen is given off as a by-product."],
     "ask": "", "weight": 0.06},
    {"id": "school.plants.oxygen",
     "any": ["oxygen", "give off", "gives off", "gas do plants", "gases do plants", "gas does a plant",
             "gas plants", "breathe out", "produce oxygen", "make oxygen", "release oxygen", "releases oxygen",
             "what gas", "which gas", "what gases", "which gases"],
     "also": [_GREEN],
     "not": _PLANT_NOT + ["breathe", "breathing", "respiration", "pollen", "allerg*", "seeds", "smell*",
                          "scent*", "carbon dioxide", "at night", "bedroom", "air purif*"],
     "answers": ["Plants give off oxygen. In photosynthesis their leaves take in carbon dioxide and water and use "
                 "sunlight to make sugar, releasing oxygen through tiny pores called stomata. That's where most of "
                 "the oxygen in the air comes from, along with tiny algae in the ocean."],
     "ask": ""},
    {"id": "school.plants.breathe",
     "any": ["breathe", "breathes", "breathing", "respire", "respiration", "carbon dioxide at night",
             "give off carbon dioxide", "release carbon dioxide", "produce carbon dioxide",
             "breathe out carbon dioxide", "gives off carbon dioxide", "releases carbon dioxide"],
     "also": [["plant", "plants", "tree", "trees", "leaf", "leaves"]],
     "not": _PLANT_NOT + ["photosynthesis and respiration", "difference", "versus", "vs", "sleep", "sleeping",
                          "bedroom", "help me", "help you", "breathe better", "breathe easier", "air purif*",
                          "allerg*", "asthma", "cleaner air", "clean the air"],
     "answers": ["In a way. Plants have no lungs, but they swap gases through tiny pores called stomata, mostly "
                 "under their leaves. In daylight they take in carbon dioxide and give off oxygen for "
                 "photosynthesis, and day and night they also use a little oxygen to burn sugar for energy, "
                 "called respiration. By day they make far more oxygen than they use."],
     "ask": "", "weight": 0.04},
    {"id": "school.plants.get_water",
     "any": ["get water", "get their water", "get its water", "take in water", "takes in water", "absorb water",
             "absorbs water", "plants drink", "plant drink", "trees drink", "do plants drink", "roots drink",
             "drink water", "water travel*", "water move*", "water get to",
             "move water", "carry water", "water go", "water goes", "suck up water", "soak up water",
             "water up", "pull water", "water get from", "from the roots to the leaves", "roots to the leaves",
             "water reach the leaves", "water reaches the leaves", "water get up"],
     "also": [["plant", "plants", "tree", "trees", "flower", "flowers", "roots", "stem", "stems"]],
     "not": _PLANT_NOT + ["how often", "how much water", "overwater*", "should i water", "watering", "milk",
                          "tea", "coffee", "juice", "smoothie*", "alcohol"],
     "answers": ["Plants drink through their roots: tiny root hairs near the tips soak up water from the soil. "
                 "The water then travels up thin tubes in the stem, called xylem, to the leaves. It's pulled up "
                 "as water evaporates from pores in the leaves, a bit like sipping through a straw."],
     "ask": "", "weight": 0.04},
    {"id": "school.plants.need_water",
     "any": ["need water", "needs water", "need so much water", "need to be watered", "water important",
             "without water"],
     "also": [["plant", "plants", "tree", "trees", "flower", "flowers", "seed", "seeds"]],
     "not": _PLANT_NOT + ["how often", "how much", "desert", "cactus", "cacti", "survive"],
     "answers": ["Water does several jobs for a plant: it's one of the raw materials for photosynthesis, it "
                 "carries nutrients from the soil up to the leaves, and it fills the cells so stems and leaves "
                 "stay firm. Without enough water a plant wilts and can't make food."],
     "ask": "", "weight": 0.04},
    {"id": "school.plants.why_wilt",
     "any": ["why do plants wilt", "why do flowers wilt", "why does a plant wilt", "why do plants droop",
             "what makes plants wilt", "what makes a plant wilt", "what causes wilting", "what causes plants to wilt",
             "why do leaves wilt", "plants wilt", "flowers wilt", "plant wilt"],
     "not": _PLANT_NOT + ["chamberlain"],
     "answers": ["A plant wilts when it loses water faster than its roots can take it up: its cells lose "
                 "pressure, so stems and leaves go limp. Dry soil, hot sun and wind are the usual causes, but "
                 "soggy soil that rots the roots can do it too. Watering dry soil usually perks it up within "
                 "hours."],
     "ask": "", "weight": 0.2},
    {"id": "school.plants.seed_needs",
     "any": ["seed", "seeds"],
     "also": [["need", "needs", "require", "requires", "what does it take", "conditions"],
              ["sprout", "sprouts", "sprouting", "germinate", "germinates", "germination", "grow", "grows",
               "start growing", "begin growing"]],
     "not": _PLANT_NOT + ["how long", "how many days", "how many weeks", "grass seed*", "lawn"],
     "answers": ["A seed needs three things to sprout: water, warmth and air. Water makes it swell and split "
                 "its coat, warmth wakes it up, and oxygen lets it burn its stored food for energy. Most seeds "
                 "don't need light or soil to germinate, but once the seedling is up it needs sunlight to make "
                 "its own food."],
     "ask": "", "weight": 0.04},
    {"id": "school.plants.seed_to_plant",
     "any": ["seed grow into", "seeds grow into", "seed grows into", "seed become", "seeds become",
             "seed becomes", "seed turn into", "seeds turn into", "seed turns into", "seed develop*",
             "seeds develop*", "grow from a seed", "grows from a seed", "grow from seeds", "seed to a plant",
             "seed to plant", "seed to seedling", "how do seeds grow", "how does a seed grow", "how seeds grow",
             "how a seed grows", "how do seeds sprout", "how does a seed sprout", "how do seeds germinate",
             "how does a seed germinate"],
     "not": _PLANT_NOT + ["tree", "trees", "how long", "how many days", "how fast", "need", "needs",
                          "grass seed*", "lawn"],
     "answers": ["First the seed soaks up water and swells until its coat splits. A root pushes down to anchor "
                 "it and drink, then a shoot grows up toward the light, living on food stored in the seed. Once "
                 "its first leaves open, the seedling makes its own food by photosynthesis and keeps growing "
                 "until it can flower and make seeds of its own."],
     "ask": ""},
    {"id": "school.plants.inside_seed",
     "any": ["inside a seed", "inside of a seed", "inside seeds", "inside the seed", "parts of a seed",
             "parts of the seed", "parts of seeds", "seed made of", "seeds made of", "what is in a seed",
             "seed contain*", "seeds contain"],
     "not": _PLANT_NOT + ["eat", "eating", "nutrition", "healthy", "protein", "chia", "flax*"],
     "answers": ["A seed holds a tiny baby plant, the embryo, with the beginnings of a root and a shoot. Around "
                 "it is a food store (the cotyledons, or seed leaves) to feed it until it can make its own, and "
                 "a tough seed coat that protects it until conditions are right to sprout."],
     "ask": ""},
    {"id": "school.plants.leaves_change_color",
     "any": ["leaves change", "leaves turn", "leaves changing", "leaves turning", "leaf color", "leaf colour",
             "leaves go", "leaves become", "fall foliage", "autumn leaves", "fall leaves", "autumn colors",
             "autumn colours", "fall colors", "fall colours", "leaves red", "leaves orange", "leaves actually",
             "leaves really", "leaves suddenly", "leaves start to", "leaves begin to"],
     "also": [["why", "what makes", "what causes", "how do", "how does", "reason", "cause"],
              ["fall", "autumn", "color", "colour", "colors", "colours", "red", "orange", "season", "seasons",
               "every year", "winter", "foliage"]],
     "not": ["my plant*", "my houseplant*", "houseplant*", "tomato*", "brown spots", "my tree", "my lawn", "pothos",
             "monstera", "fiddle leaf", "overwater*", "nitrogen"],
     "answers": ["In autumn the days get shorter and cooler, so trees stop making chlorophyll, the green pigment "
                 "in their leaves. As the green fades, yellow and orange pigments that were there all along show "
                 "through, and some trees, like maples, make new red ones. Then the tree seals off each leaf and "
                 "lets it drop to save water over winter."],
     "ask": "", "weight": 0.06},
    {"id": "school.plants.toward_light",
     "any": ["toward the light", "towards the light", "toward light", "towards light", "toward the sun",
             "towards the sun", "phototropism", "lean toward*", "bend toward*", "face the sun", "follow the sun",
             "grow toward*", "grow towards", "lean towards", "bend towards"],
     "also": [["plant", "plants", "sunflower", "sunflowers", "stem", "stems", "seedling", "seedlings", "flower",
               "flowers", "phototropism"]],
     "not": _PLANT_NOT,
     "answers": ["Plants bend toward light because of a growth hormone called auxin. It collects on the shady "
                 "side of the stem and makes the cells there grow longer, so the stem curves toward the light. "
                 "This is called phototropism, and it helps the leaves catch as much sunlight as possible for "
                 "photosynthesis."],
     "ask": "", "weight": 0.06},
    {"id": "school.plants.without_soil",
     "any": ["without soil", "no soil", "without any soil", "in just water", "in water only", "only water",
             "in water alone", "hydroponic", "hydroponics", "hydroponically"],
     "also": [["plant", "plants", "grow plants", "grow vegetables", "grow food", "grow herbs", "vegetables",
               "flowers", "lettuce", "herbs", "seeds", "tomatoes"]],
     "not": _PLANT_NOT + ["cutting*", "propagat*", "drink", "drinking", "diet", "fast", "fasting"],
     "answers": ["Yes. Plants need water, nutrients, light and air, not soil itself, so they can grow in water "
                 "with nutrients mixed in (hydroponics), in gravel or clay pebbles, or with roots misted in the "
                 "air. Soil just holds the roots up and supplies water and minerals, which is why lettuce and "
                 "herbs are often grown hydroponically."],
     "ask": ""},
    {"id": "school.plants.reproduce",
     "any": ["reproduce", "reproduces", "reproduction", "make new plants", "make baby plants", "make more plants",
             "have babies", "have offspring", "multiply", "spread themselves"],
     "also": [["plant", "plants", "flowers", "flowering", "trees", "ferns", "moss", "mosses"]],
     "not": _PLANT_NOT + ["animal*", "cell*"],
     "answers": ["Most plants reproduce with seeds: a flower is pollinated, the fertilized flower makes seeds "
                 "inside a fruit, and the seeds spread and grow into new plants. Ferns and mosses use spores "
                 "instead, and many plants also copy themselves without seeds, from runners (strawberries), "
                 "bulbs (onions), tubers (potatoes) or cuttings."],
     "ask": "", "weight": 0.04},
    {"id": "school.plants.carnivorous",
     "any": ["eat insects", "eat bugs", "eats insects", "eats bugs", "eat flies", "catch insects", "catch bugs",
             "catches insects", "carnivorous plant", "carnivorous plants", "meat eating plant*", "insect eating",
             "bug eating", "plants eat meat", "plants that eat", "plant that eats", "plants eat animals"],
     "also": [["plant", "plants", "flower", "flowers"]],
     "not": _PLANT_NOT + ["garden pest*", "get rid of", "repel*", "spray*"],
     "answers": ["Yes, carnivorous plants catch insects. The Venus flytrap snaps its leaves shut, pitcher plants "
                 "drown bugs in a slippery cup of liquid, sundews trap them on sticky hairs, and bladderworts "
                 "suck them in underwater. They grow in poor, boggy soil and get the nitrogen they lack by "
                 "digesting their prey."],
     "ask": "", "weight": 0.06},
    {"id": "school.plants.defenses",
     "any": ["thorns", "thorn", "spines", "prickles", "protect themselves", "defend themselves", "protect itself",
             "defend itself", "defenses", "defences", "defense", "defence", "keep animals away",
             "stop animals eating"],
     "also": [["plant", "plants", "rose", "roses", "cactus", "cacti", "tree", "trees", "flower", "flowers",
               "bush", "bushes"]],
     "not": _PLANT_NOT + ["crown of thorns", "remove", "prune*", "cut", "pet*", "dog*", "cat", "cats",
                          "safe for", "toxic to"],
     "answers": ["Plants can't run away, so they defend themselves in other ways: thorns, spines and prickles "
                 "(roses, cacti) stop animals from eating them, stinging hairs (nettles) hurt, and many leaves "
                 "are tough, waxy or full of bitter or poisonous chemicals. Some even give off a smell when "
                 "chewed that calls in the predators of the insects eating them."],
     "ask": "", "weight": 0.04},
    {"id": "school.plants.cactus_survive",
     "any": ["cactus", "cacti", "cactuses", "desert plants", "plants in the desert", "plants in deserts"],
     "also": [["survive", "survives", "live", "adapt*", "without water", "store water", "stores water",
               "desert", "deserts", "so long", "spines", "spikes", "need little water"]],
     "not": _PLANT_NOT + ["my cactus", "my cacti", "how often", "watering", "water it", "repot*", "pot",
                          "indoor", "how long", "how old", "lifespan"],
     "answers": ["Cacti are built to save water. They store it in thick, spongy stems, have spines instead of "
                 "leaves so they lose very little to evaporation, and a waxy skin seals it in. Their wide, "
                 "shallow roots soak up rain fast, and many open their pores only at night when it's cooler."],
     "ask": "", "weight": 0.12},
    {"id": "school.plants.flowers_colors",
     "any": ["why are flowers", "why do flowers", "why flowers", "why are petals", "what makes flowers",
             "how do flowers attract", "flowers attract", "attract bees", "attract pollinators", "attract insects",
             "flowers have bright colors", "flowers have bright colours", "flowers so colorful",
             "flowers so colourful", "flowers smell", "flowers make nectar", "flowers have nectar"],
     "also": [["flower", "flowers", "petal", "petals", "blossom*"],
              ["color", "colors", "colour", "colours", "colorful", "colourful", "bright", "smell", "smells",
               "scent", "scents", "nectar", "attract", "attracts", "pretty", "beautiful"]],
     "not": _PLANT_NOT + ["bouquet*", "wedding", "send", "deliver*", "buy", "arrangement*", "dye*", "meaning",
                          "symbol*", "mean", "garden*", "best", "which", "recommend*"],
     "answers": ["Bright colors, along with scent and sweet nectar, advertise the flower to pollinators. Bees "
                 "see blue, purple and yellow best (plus ultraviolet patterns we can't see), butterflies like "
                 "red and orange, and hummingbirds go for red. Each visitor carries pollen to the next flower, "
                 "so the plant can make seeds."],
     "ask": "", "weight": 0.06},
    {"id": "school.plants.petals",
     "any": ["petals do", "petal do", "petals for", "job of the petals", "job of petals", "job of a petal",
             "function of petals", "function of the petals", "purpose of petals", "purpose of the petals",
             "role of petals", "role of the petals", "why do flowers have petals", "what are petals",
             "petals used for", "why are petals", "why do petals", "petals of a flower", "petals of the flower",
             "petals on a flower", "petals of flowers"],
     "not": _PLANT_NOT + ["rose petals for", "wedding", "bath", "confetti", "with rose petals", "do with",
                          "dry*", "edible", "pressed"],
     "answers": ["Petals are there to attract pollinators. Their bright colors, patterns and scent draw in bees, "
                 "butterflies and other animals, which pick up pollen while they feed on nectar and carry it to "
                 "the next flower. Once the flower is pollinated, the petals usually wither and drop."],
     "ask": "", "weight": 0.04},
    {"id": "school.plants.sleep",
     "any": ["plants sleep", "plant sleep", "trees sleep", "flowers sleep", "plants rest", "flowers close",
             "flowers close at night", "leaves fold", "fold their leaves", "plants at night", "plants do at night"],
     "not": _PLANT_NOT + ["bedroom", "in my room", "sleep better", "help me sleep"],
     "answers": ["Not the way animals do, but many plants follow a day-night rhythm. At night photosynthesis "
                 "stops, and some plants fold their leaves or close their flowers, like tulips, daisies and "
                 "prayer plants. They keep respiring and growing in the dark, and an internal clock gets them "
                 "ready to open again before dawn."],
     "ask": "", "weight": 0.06},
    {"id": "school.plants.feel_pain",
     "any": ["plants feel", "plant feel", "plants have feelings", "plants hurt", "trees feel", "plants scream",
             "plants feel pain", "plants can feel", "plants sense", "plants have a brain", "plants think"],
     "not": _PLANT_NOT,
     "answers": ["Not the way we do. Plants have no brain or nerves, so they can't feel pain, but they do sense "
                 "touch, light, gravity and damage and react to it: a chewed leaf can release chemicals that make "
                 "the plant taste bitter or warn neighboring plants. Scientists call it sensing, not feeling."],
     "ask": "", "weight": 0.06},
    {"id": "school.plants.trees_tall",
     "any": ["trees grow so tall", "trees grow tall", "tree grow tall", "trees get so tall", "trees get tall",
             "tree get so tall", "trees grow taller", "trees so tall", "how tall can trees", "how tall do trees", "how tall can a tree", "how tall does a tree"],
     "not": _PLANT_NOT + ["how fast", "how long", "how many years", "plant a tree", "my tree"],
     "answers": ["Trees grow taller by adding new cells at the tips of their branches every year, and wider by "
                 "adding a ring of new wood under the bark. Wood is stiffened by a tough material called lignin, "
                 "so the trunk can hold them up, and height lets them beat neighbors to the sunlight. The "
                 "tallest, coast redwoods, reach about 115 m (380 ft)."],
     "ask": "", "weight": 0.04},
    {"id": "school.plants.why_important",
     "any": ["plant", "plants"],
     "also": [_IMPORTANT],
     "not": _PLANT_NOT + ["photosynthesis", "pollinat*", "water", "sunlight", "soil", "garden*", "eat more",
                          "diet", "protein", "home", "house", "bedroom", "office", "room", "desk", "eat",
                          "eating", "foods", "vegan", "vegetarian"],
     "answers": ["Almost all life depends on plants. They make the oxygen we breathe, they're the base of nearly "
                 "every food chain, and they give us food, wood, cotton and many medicines. Their roots hold soil "
                 "in place and help clean water, and they soak up carbon dioxide, which slows climate change."],
     "ask": "", "weight": -0.04},
]

# Photosynthesis after a context sentence names it ("I'm learning about photosynthesis. Where does it
# happen?"); "what is photosynthesis" is a glossary term, "which part makes food" plants_basics.py.
_PS_NOT = ["respiration", "difference", "versus", "vs"]
_PHOTOSYNTHESIS = [
    {"id": "school.photosynthesis.where",
     "any": ["photosynthesis"],
     "also": [["where", "which part", "what part", "take place", "takes place", "occur", "occurs"]],
     "not": _PS_NOT + ["night", "dark"],
     "answers": ["Photosynthesis happens mainly in the leaves, inside tiny green structures called "
                 "chloroplasts that are packed with chlorophyll. Leaves are flat and wide to catch sunlight, and "
                 "tiny pores on their undersides let carbon dioxide in and oxygen out."],
     "ask": ""},
    {"id": "school.photosynthesis.needs",
     "any": ["photosynthesis"],
     "also": [["need", "needs", "needed", "ingredients", "require", "requires", "required", "what goes in",
               "inputs", "raw materials", "what do plants use", "what does it use", "reactants"]],
     "not": _PS_NOT,
     "answers": ["Photosynthesis needs sunlight for energy, water, which the roots draw up from the soil, and "
                 "carbon dioxide, which comes in from the air through tiny pores in the leaves. Chlorophyll, the "
                 "green pigment in the leaves, captures the light, and the plant turns the water and carbon "
                 "dioxide into sugar and oxygen."],
     "ask": "", "weight": 0.04},
    {"id": "school.photosynthesis.products",
     "any": ["photosynthesis"],
     "also": [["produce", "produces", "products", "product", "outputs", "output", "what comes out", "end result",
               "result of", "what does it make", "what does photosynthesis make", "creates", "what is made",
               "give off", "gives off", "release", "releases", "by product", "byproduct"]],
     "not": _PS_NOT,
     "answers": ["Photosynthesis makes two things: glucose, a sugar the plant uses for energy and to build its "
                 "stems, leaves and roots, and oxygen, which it releases into the air. Plants store extra sugar as "
                 "starch, which is why potatoes, rice and wheat are full of it."],
     "ask": "", "weight": 0.04},
    {"id": "school.photosynthesis.equation",
     "any": ["photosynthesis", "equation for photosynthesis", "formula for photosynthesis", "photosynthesis equation",
             "photosynthesis formula", "equation of photosynthesis", "formula of photosynthesis"],
     "also": [["equation", "formula", "chemical reaction", "word equation"]],
     "not": _PS_NOT,
     "answers": ["The word equation is: carbon dioxide + water → glucose + oxygen, powered by light energy. In "
                 "symbols it's 6CO2 + 6H2O → C6H12O6 + 6O2, and the chlorophyll in the leaves captures the light "
                 "that drives it."],
     "ask": "", "weight": 0.06},
    {"id": "school.photosynthesis.night",
     "any": ["photosynthesis"],
     "also": [["night", "dark", "darkness", "without light", "without sunlight", "no sunlight", "no light",
               "cloudy", "artificial light", "lamp", "lamps"]],
     "not": _PS_NOT,
     "answers": ["No, photosynthesis needs light, so it stops at night. In the dark, plants keep respiring: they "
                 "use some of the sugar they made in the day for energy and give off a little carbon dioxide. "
                 "Bright lamps can stand in for the Sun, which is how greenhouses grow plants in winter."],
     "ask": "", "weight": 0.06},
]

_SOIL_ANY = ["soil", "soils", "dirt", "topsoil"]
_SOIL_NOT = ["potting soil", "potting mix", "my garden", "my lawn", "my yard", "for my plant*", "ph", "test",
             "buy", "best soil", "soiled", "soil pollution", "polluted", "pollution", "laundry", "stain*",
             "dirt bike*", "dirt cheap", "pay dirt", "dirt road*", "dirty"]
_SOIL = [
    {"id": "school.soil.made_of",
     "any": _SOIL_ANY,
     "also": [["made of", "made up of", "composed of", "consist of", "consists of", "contain", "contains",
               "ingredients", "what is in", "what is inside", "layers", "components"]],
     "not": _SOIL_NOT,
     "answers": ["Soil is a mix of tiny bits of broken-down rock (sand, silt and clay), humus from rotted plants "
                 "and animals, water and air, all teeming with life: a single handful holds billions of "
                 "bacteria plus fungi, insects and worms. It's layered, with dark, rich topsoil on top and "
                 "rockier subsoil and bedrock below."],
     "ask": ""},
    {"id": "school.soil.formed",
     "any": _SOIL_ANY,
     "also": [["formed", "form", "forms", "made", "created", "how is soil", "where does soil come from",
               "come from", "comes from", "how long does it take"]],
     "not": _SOIL_NOT + ["made of", "made up of"],
     "answers": ["Soil forms very slowly as rock is broken down by rain, frost, roots and wind into tiny grains, "
                 "while dead plants and animals rot into humus that mixes in. Worms, insects and microbes stir and "
                 "enrich it, and making just 2 to 3 cm (an inch) of topsoil can take hundreds of years."],
     "ask": ""},
    {"id": "school.soil.important",
     "any": _SOIL_ANY,
     "also": [_IMPORTANT],
     "not": _SOIL_NOT,
     "answers": ["Almost all our food grows in soil: it anchors plant roots and feeds them water and nutrients. "
                 "Soil also filters rainwater on its way to rivers and wells, stores more carbon than all the "
                 "world's plants, and is home to about a quarter of all species, from bacteria to earthworms."],
     "ask": "", "weight": 0.04},
]

ENTRIES = ([e for group in _HABITATS for e in group] + _FOOD_CHAINS + _ECOSYSTEMS + _PLANTS + _PHOTOSYNTHESIS
           + _SOIL)
