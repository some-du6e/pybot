"""Everyday asks the sets file under plants, animals, food chains, ecosystems and adaptation:
watering and repotting houseplants, yellow or drooping leaves, low-light plants, a baby bird on
the ground, spiders and snakes at home, bees, raccoons and squirrels, what owls, sharks and whales
eat, aphid predators, terrariums, wetlands, rainforests, coral reefs and high altitude (task #267).
Answer first, two to four sentences."""

_PETS = ["dog", "dogs", "dog's", "puppy", "puppies", "cat", "cats", "cat's", "kitten", "kittens", "pet", "pets"]

ENTRIES = [
    # ---- plants ----
    {"id": "school.plants.watering",
     "any": ["water my plants", "water plants", "watering plants", "water my houseplants", "water houseplants",
             "water my plant", "water a plant", "water indoor plants", "watering my plants", "water my succulents",
             "water succulents", "water my houseplant"],
     "also": [["how often", "how much", "when should", "how many times", "how do i know when", "how frequently"]],
     "not": ["vacation", "away", "garden", "lawn", "grass", "tomato*", "vegetable*", "outdoor", "seeds",
             "seedlings", "trees"],
     "answers": ["Water when the top 2 to 5 cm (an inch or two) of soil feels dry rather than on a fixed schedule: for "
                 "most houseplants that's about once a week, less in winter, while succulents and cacti need water "
                 "only every two to four weeks. Water slowly until it runs out of the drainage hole, then empty the "
                 "saucer. More houseplants die from too much water than too little."],
     "ask": ""},
    {"id": "school.plants.repot",
     "any": ["repot", "repotting", "re-pot", "re pot", "transplant my plant", "bigger pot", "outgrown its pot",
             "root bound", "rootbound", "move my plant to a new pot", "new pot"],
     "not": ["cooking", "soup", "stew", "pot roast", "weed"],
     "answers": ["Pick a pot just 2 to 5 cm (1 to 2 inches) wider than the old one, with a drainage hole. Water the "
                 "plant a day before, tip it out while supporting the base of the stems, loosen any circling roots "
                 "with your fingers, and set it at the same depth in fresh potting mix, filling the sides and pressing "
                 "gently. Water well and keep it out of strong sun for a week while it settles; spring is the best "
                 "time."],
     "ask": ""},
    {"id": "school.plants.drooping",
     "any": ["drooping", "droopy", "wilting", "wilted", "wilt", "droop", "droops"],
     "also": [["plant", "plants", "houseplant", "houseplants", "leaves", "flowers", "basil", "peace lily",
               "seedlings", "pothos", "fern"]],
     "not": _PETS + ["eyelid*", "face", "skin", "breasts", "ears", "tail", "lettuce", "salad", "spinach", "cut flowers",
                     "bouquet", "vase"],
     "answers": ["Check the soil first: bone dry means it's thirsty, so water thoroughly and it should perk up within "
                 "hours, but soggy soil means overwatering and possibly root rot, so let it dry out and make sure the "
                 "pot drains. Drooping can also come from strong sun or heat, a cold draft, or a recent move or "
                 "repotting. Brown, mushy roots mean rot: trim them and repot in fresh, dry mix."]},
    {"id": "school.plants.yellow_leaves",
     "any": ["leaves turning yellow", "leaves are turning yellow", "leaves turn yellow", "yellow leaves",
             "leaves going yellow", "leaves yellowing", "leaves are yellow", "yellowing leaves", "leaves turned yellow"],
     "not": ["fall", "autumn", "tree", "trees", "lawn", "grass", "tomato*", "cucumber*", "squash", "pepper*",
             "zucchini", "potato*", "lemon tree"],
     "answers": ["The most common cause is overwatering: soggy soil starves the roots of air, so let the top few "
                 "centimeters dry before watering again and check that the pot drains. A few old leaves at the bottom "
                 "yellowing is normal, but yellowing all over can mean too little light or too few nutrients, fixed by "
                 "a brighter spot and a balanced liquid fertilizer monthly in spring and summer. Crispy yellow edges "
                 "usually mean it's too dry."]},
    {"id": "school.plants.low_light",
     "any": ["low light", "low-light", "little light", "not much light", "no sunlight", "no natural light",
             "without sunlight", "dark room", "dark corner", "shady room", "no windows", "dark apartment",
             "without much light"],
     "also": [["plant", "plants", "houseplant", "houseplants"]],
     "not": ["reading", "photo*", "garden", "vegetable*", "outdoor", "yard", "lawn", "grass", "tree*", "tomato*"],
     "answers": ["Good low-light houseplants are the snake plant, ZZ plant, pothos, peace lily, cast iron plant, "
                 "Chinese evergreen and heartleaf philodendron. Even these need some light, so keep them within a few "
                 "meters of a window, and in a room with no windows use an LED grow light for 8 to 12 hours a day. "
                 "Plants in low light need less water, so let the soil dry more between drinks."],
     "ask": ""},
    # ---- animals around the house ----
    {"id": "school.animals.baby_bird",
     "any": ["baby bird", "baby birds", "fledgling", "fledglings", "nestling", "nestlings", "bird fell out",
             "fell out of its nest", "fell out of the nest", "bird on the ground", "birds on the ground"],
     "also": [["found", "what should", "what do", "help", "save", "pick up", "feed", "touch", "ground", "nest"]],
     "not": ["pet bird", "parrot", "budgie", "cockatiel", "chicken", "chickens", "duckling*", "chick", "chicks"],
     "answers": ["If it has feathers and hops around, it's likely a fledgling learning to fly with its parents nearby, "
                 "so leave it alone and keep pets inside. If it's bald or fuzzy and can't hop, it's a nestling: put "
                 "it back in the nest if you can see it (touching it won't make the parents reject it), or in a small "
                 "basket hung close by. Call a wildlife rehabilitator if it's hurt or cold or the parents don't return "
                 "within a couple of hours, and don't give it food or water."],
     "ask": ""},
    {"id": "school.animals.house_spider",
     "any": ["spider", "spiders"],
     "also": [["house", "home", "room", "bedroom", "basement", "bathroom", "inside", "kitchen", "garage", "bed",
               "apartment"],
              ["dangerous", "poisonous", "venomous", "bite", "bites", "harmful", "safe", "kill", "get rid",
               "worried", "scared", "afraid", "should i", "what do i do", "what should i do"]],
     "not": _PETS + ["pet spider", "tarantula", "spider plant", "spider mite*", "spider vein*", "spider man",
                     "spiderman", "spider-man", "web design", "costume", "halloween"],
     "answers": ["Almost certainly not: nearly all house spiders are harmless to people, and they help by eating "
                 "flies, mosquitoes and other bugs. In North America the only ones to be careful of are black widows "
                 "(shiny black with a red hourglass underneath) and brown recluses (brown with a violin shape on the "
                 "back), which hide in clutter and rarely bite. To move one out, trap it under a glass, slide paper "
                 "underneath and let it go outside."],
     "ask": ""},
    {"id": "school.animals.snake_yard",
     "any": ["snake", "snakes"],
     "also": [["yard", "garden", "backyard", "house", "home", "garage", "porch", "driveway", "lawn", "saw a",
               "found a", "shed", "basement", "pool"]],
     "not": ["pet snake", "my snake", "snake plant", "snake plants", "terrarium", "tank", "ball python",
             "corn snake", "feed", "feeding", "snake game", "snake bite", "bitten", "snakes and ladders"],
     "answers": ["Keep your distance, about two meters (six feet), and let it move on: snakes bite only when cornered "
                 "or handled, and most garden snakes are harmless and eat mice and slugs. Keep kids and pets away and "
                 "take a photo from afar to identify it; if it may be venomous or it's inside the house, call animal "
                 "control or a wildlife removal service rather than catching it. Clearing woodpiles, tall grass and "
                 "rodent food makes your yard less inviting."],
     "ask": ""},
    {"id": "school.animals.bees_matter",
     "any": ["bees", "honeybees", "honey bees", "bumblebees", "bumble bees", "pollinators", "bee"],
     "also": [["important", "matter", "why do we need", "why should we", "die", "dying", "died", "disappear*",
               "decline", "declining", "save", "help", "extinct"]],
     "not": ["sting", "stung", "allergic", "get rid", "nest", "hive in my", "swarm", "spelling bee", "honey"],
     "answers": ["Bees pollinate plants: as they gather nectar and pollen, they carry pollen from flower to flower so "
                 "plants can make seeds and fruit. About a third of the food we eat, including apples, almonds, "
                 "berries, squash and coffee, depends on pollinators, mostly bees, and so do many wild plants that "
                 "other animals rely on. Planting flowers, skipping pesticides and leaving some wild corners helps "
                 "them."],
     "ask": ""},
    {"id": "school.animals.raccoons",
     "any": ["raccoon", "raccoons"],
     "also": [["trash", "garbage", "bins", "bin", "cans", "can", "keep out", "get rid", "stop", "keep away",
               "keep them out"]],
     "answers": ["Use bins with tight, locking lids or strap them shut with a bungee cord, and keep them in a garage or "
                 "shed or tied to a post so they can't be tipped. Put the trash out the morning of pickup instead of "
                 "the night before, rinse food containers, and add a splash of ammonia or some cayenne to the bag, "
                 "since raccoons hate the smell. Bring pet food in at night too."],
     "ask": ""},
    {"id": "school.animals.squirrels_garden",
     "any": ["squirrel", "squirrels", "chipmunk", "chipmunks"],
     "also": [["garden", "digging", "dig", "bulbs", "plants", "pots", "planters", "tomatoes", "vegetables",
               "flower bed*", "lawn", "yard"],
              ["stop", "keep", "away", "get rid", "deter", "protect", "prevent", "how"]],
     "not": ["bird feeder*", "attic", "roof", "chimney", "pet squirrel", "walls"],
     "answers": ["Lay chicken wire or hardware cloth over beds and pots just under the soil, or plant bulbs in wire "
                 "cages, so squirrels can't dig, and cover new plantings with mesh until they're established. "
                 "Sprinkle cayenne pepper or blood meal on the soil, which they dislike, and try a motion-activated "
                 "sprinkler for stubborn ones. Clearing fallen nuts and spilled seed gives them less reason to "
                 "visit."],
     "ask": ""},
    {"id": "school.animals.wild_sick",
     "any": ["wild animal", "wild animals", "wildlife"],
     "also": [["sick", "injured", "hurt", "rabies", "rabid", "ill", "acting strange", "acting weird", "acting odd"]],
     "not": _PETS,
     "answers": ["Warning signs are an animal that's unusually tame or aggressive, staggering, circling or weak, out in "
                 "daylight when it's normally nocturnal (like a raccoon or skunk), or with discharge from its eyes or "
                 "nose. Keep people and pets away, don't touch or feed it, and call animal control or a wildlife "
                 "rehabilitator. If someone is bitten or scratched, wash the wound with soap and water for 15 minutes "
                 "and see a doctor, since rabies is a risk."],
     "ask": ""},
    {"id": "school.animals.safari",
     "any": ["safari", "safaris"],
     "also": [["animals", "see", "spot", "wildlife", "big five", "what will", "expect"]],
     "not": ["browser", "apple", "iphone", "mac"],
     "answers": ["On a safari in East or southern Africa you can expect zebras, giraffes, elephants, wildebeest, many "
                 "kinds of antelope, hippos, warthogs and baboons, and with luck lions, leopards, cheetahs, buffalo "
                 "and rhinos; the \"Big Five\" are lions, leopards, elephants, buffalo and rhinos. Early mornings and "
                 "late afternoons are best, when animals are most active, and the dry season gathers them around "
                 "water."],
     "ask": ""},
    # ---- food chains ----
    {"id": "school.food.owls",
     "any": ["owl", "owls"],
     "also": [["eat", "eats", "food", "hunt", "hunts", "prey", "diet", "farmers", "farm", "mice", "rodents"]],
     "not": ["pet owl", "night owl"],
     "answers": ["Owls mostly eat small mammals like mice, voles, rats and shrews, plus birds, frogs and insects, and "
                 "fishing owls catch fish. They swallow small prey whole and later cough up pellets of fur and bones. "
                 "A family of barn owls can eat thousands of rodents a year, which is why farmers put up owl boxes to "
                 "keep mice and rats down."],
     "ask": ""},
    {"id": "school.food.yard_rodents",
     "any": ["mice", "mouse", "rats", "rat", "rodents", "voles", "gophers", "moles"],
     "also": [["yard", "garden", "backyard", "shed", "lawn", "outside"],
              ["why", "so many", "keep", "get rid", "stop", "attract*", "keep coming"]],
     "not": ["pet mouse", "pet rat", "computer mouse", "my mouse", "hamster", "attic", "kitchen", "walls",
             "in my house", "in the house", "car"],
     "answers": ["Rodents come for food and shelter: bird seed, fallen fruit, pet food, compost, woodpiles and tall "
                 "grass all attract them, and a mild winter or a nearby field adds more. Tidy up spilled seed, use a "
                 "rodent-proof compost bin, store firewood off the ground and keep the grass short. Owls, hawks, "
                 "foxes and snakes are their natural predators, and an owl box can help."],
     "ask": ""},
    {"id": "school.food.mosquito_eaters",
     "any": ["eats mosquitoes", "eat mosquitoes", "eating mosquitoes", "mosquito predators", "predators of mosquitoes",
             "eats mosquitos", "eat mosquitos", "eat mosquito larvae", "eats mosquito larvae"],
     "answers": ["Lots of animals do: dragonflies and damselflies, and their underwater young, are champion mosquito "
                 "hunters, bats and swallows catch them at dusk, and fish like guppies and mosquitofish, frogs, "
                 "tadpoles and spiders eat the larvae or the adults. They help but rarely control mosquitoes alone, so "
                 "emptying standing water around your yard every week matters most."],
     "ask": ""},
    {"id": "school.food.sharks",
     "any": ["sharks eat", "shark eat", "do sharks eat", "sharks feed on", "shark diet", "sharks diet",
             "great white sharks eat", "whale sharks eat"],
     "answers": ["Most sharks eat fish, squid, crabs and other sea creatures, and big ones like great whites also hunt "
                 "seals and sea lions. The largest, whale sharks and basking sharks, are gentle filter feeders that "
                 "eat plankton and tiny fish. Sharks don't hunt people; the rare bites usually happen when a shark "
                 "mistakes a swimmer or surfer for prey."],
     "ask": ""},
    {"id": "school.food.whales",
     "any": ["whales eat", "whale eat", "do whales eat", "whales feed on", "blue whales eat", "blue whale eat",
             "humpback whales eat", "humpbacks eat", "killer whales eat", "orcas eat", "whale diet"],
     "answers": ["It depends on the whale: baleen whales, like blue and humpback whales, gulp huge mouthfuls of water "
                 "and strain out krill (tiny shrimp-like animals) and small fish through comb-like plates, and a blue "
                 "whale can eat about 4 tonnes of krill a day. Toothed whales, like sperm whales and dolphins, hunt "
                 "squid and fish, and orcas also eat seals and even other whales."],
     "ask": ""},
    {"id": "school.food.aphid_predators",
     "any": ["aphids", "aphid", "greenfly", "blackfly"],
     "also": [["eat", "eats", "predator*", "natural", "naturally", "get rid", "kill", "control", "what eats",
               "ladybug*", "ladybird*", "organic"]],
     "answers": ["Ladybugs and their larvae are aphid-eating machines, along with lacewing and hoverfly larvae, tiny "
                 "parasitic wasps and small birds like sparrows. Bring them in with flowers like yarrow, dill and "
                 "alyssum, and skip broad pesticides, which kill the helpers too. Meanwhile, knock aphids off with a "
                 "strong spray of water or wipe them away with soapy water."],
     "ask": ""},
    {"id": "school.food.garden_spiders",
     "any": ["spider", "spiders"],
     "also": [["garden", "yard", "plants", "vegetable*", "flower*", "backyard"],
              ["good", "helpful", "beneficial", "should i", "keep", "kill", "bad", "useful"]],
     "not": ["spider mite*", "spider plant", "house", "inside", "bedroom", "dangerous", "poisonous", "venomous"],
     "answers": ["Yes, spiders are some of the best pest control a garden has: they eat aphids, flies, caterpillars, "
                 "mosquitoes and beetles, and almost all garden spiders are harmless to people. Leave their webs where "
                 "you can, add mulch and some taller plants for them to hide in, and avoid pesticides that kill them "
                 "along with the pests."],
     "ask": ""},
    # ---- ecosystems ----
    {"id": "school.eco.terrarium",
     "any": ["terrarium", "terrariums"],
     "also": [["build", "make", "making", "start", "set up", "how", "diy", "create", "plants"]],
     "not": ["reptile", "lizard", "snake", "gecko", "frog", "turtle", "spider", "tarantula", "crab"],
     "answers": ["Use a clear glass jar or container and layer 2 to 3 cm of pebbles for drainage, a thin layer of "
                 "activated charcoal to keep it fresh, and a few centimeters of potting soil. Add small plants that "
                 "like humidity, such as ferns, moss and fittonia (or succulents in an open container with sandy "
                 "soil), water lightly and keep it in bright, indirect light. A closed terrarium recycles its own "
                 "water and may need misting only every few weeks."],
     "ask": ""},
    {"id": "school.eco.local_wildlife",
     "any": ["protect the wildlife", "protect wildlife", "protect local wildlife", "help wildlife", "help local wildlife",
             "help the wildlife", "wildlife where i live", "wildlife in my area", "wildlife friendly",
             "wildlife-friendly", "help animals in my area", "protect animals in my area"],
     "not": ["sick", "injured", "hurt", "rabies"],
     "answers": ["Plant native flowers, shrubs and trees, which feed local insects and birds, and leave a wild corner "
                 "with leaves, logs and longer grass for shelter. Skip pesticides, keep cats indoors, put out a "
                 "shallow dish of water, and make windows visible to birds with decals. Join a local cleanup or a "
                 "citizen-science count like the Great Backyard Bird Count, and drive slowly near woods at dusk."]},
    {"id": "school.eco.wetlands",
     "any": ["wetland", "wetlands", "marsh", "marshes", "swamp", "swamps", "bog", "bogs"],
     "also": [["important", "why", "matter", "benefits", "good for", "protect", "value"]],
     "answers": ["Wetlands work like giant sponges and filters: they soak up floodwater and release it slowly, clean "
                 "pollution out of water before it reaches rivers and lakes, and store huge amounts of carbon in "
                 "their soil. They're also nurseries for fish, frogs and birds, and many endangered species depend on "
                 "them. More than a third of the world's wetlands have been lost since 1970, which is why protecting "
                 "the rest matters."],
     "ask": ""},
    {"id": "school.eco.rainforest",
     "any": ["rainforest", "rainforests", "rain forest", "rain forests", "jungle", "jungles"],
     "also": [["like", "what is a", "describe", "climate", "weather", "layers"]],
     "not": ["deforestation", "cutting", "save", "protect", "destroy*", "why are", "animals live", "book", "movie",
             "music", "gym"],
     "answers": ["A tropical rainforest is hot, around 25 to 30 °C (77 to 86 °F) all year, and very wet, with rain most "
                 "days and 2 to 4 meters of it a year. It grows in layers: tall trees poke above a thick, leafy "
                 "canopy that blocks most sunlight, with a shady understory and a dim, damp forest floor below. "
                 "Rainforests cover about 6% of Earth's land but hold more than half of its plant and animal "
                 "species."],
     "ask": ""},
    {"id": "school.eco.coral_reefs",
     "any": ["coral reef", "coral reefs", "coral", "corals"],
     "also": [["dying", "die", "dead", "bleaching", "bleach", "threat*", "danger", "endangered", "save", "protect",
               "why", "disappear*"]],
     "not": ["color", "colour", "paint", "lipstick", "aquarium", "tank"],
     "answers": ["Mostly because the oceans are warming: when water stays even 1 °C above normal for weeks, corals "
                 "expel the colorful algae that live in them and feed them, turning white (bleaching), and if the heat "
                 "lasts they starve. Ocean acidification from extra carbon dioxide, polluted runoff, overfishing and "
                 "damage from anchors and careless divers add to it. Cutting emissions matters most, while reef-safe "
                 "sunscreen and not touching coral help locally."],
     "ask": ""},
    # ---- adaptation ----
    {"id": "school.adapt.altitude",
     "any": ["high altitude", "altitude sickness", "adjust to altitude", "adjust to high altitude", "acclimatize",
             "acclimate", "acclimatise", "thin air", "elevation sickness", "high elevation", "altitude"],
     "also": [["how long", "adjust", "adjusting", "get used", "prevent", "avoid", "tips", "deal with", "symptoms",
               "what should"]],
     "not": _PETS + ["baking", "bake", "recipe", "cook", "cooking", "boil", "plane", "flight", "cabin"],
     "answers": ["Most people adjust to moderate altitude, around 2,500 to 3,000 m (8,000 to 10,000 feet), within two "
                 "to four days, and more fully over a week or two as the body makes more red blood cells. Go up "
                 "gradually if you can, take it easy the first couple of days, drink plenty of water and skip "
                 "alcohol. Headache, nausea and poor sleep are common mild signs; if they get worse, the cure is to go "
                 "down, and ask a doctor about acetazolamide before a big climb."],
     "ask": ""},
]
