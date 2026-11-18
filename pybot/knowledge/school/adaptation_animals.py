"""Adaptation, animal and ecosystem asks beyond the definitions (task #16).

Story-framed asks about one animal or one aspect: why a camel has a hump, what helps a cactus
live on little water, why polar bears are white, why the viceroy looks like a monarch, why
hibernation counts as behavioral, how adaptations come about, whether a wild animal can be
domesticated, why animals become endangered, what clearing land does to wildlife, what kind of
ecosystem the Everglades is. Each entry names the subject and the aspect; `not` lists keep other
senses out (camel pose and camel coats, night owls, the Pittsburgh Penguins, blending in at work).
"""

_CAMEL_NOT = ["pose", "yoga", "stretch*", "coat", "coats", "jacket*", "colour", "color", "colored", "milk",
              "toe", "cigarette*", "case", "boots", "sweater*", "trench", "leather", "beige", "tan", "suede", "shoes",
              "bag", "purse", "scarf", "outfit*", "wool"]

_ADAPT_HOW = ["how did it happen", "how does it happen", "how did that happen", "how does that happen",
              "how do they happen", "how did they happen", "how do adaptations", "how does an adaptation",
              "how do animals get", "how did animals get", "how do animals develop", "how did animals develop",
              "how do plants develop", "how did they get", "how did it get", "how do they get", "come about",
              "came about", "where do adaptations come from", "how do species", "how do living things",
              "on purpose"]

ENTRIES = [
    # ---- adaptation ----
    {"id": "school.adapt.viceroy",
     "any": ["viceroy", "viceroys", "viceroy's"],
     "also": [["butterfl*", "monarch*", "mimic*", "look like", "looks like", "look alike", "same", "copy"]],
     "answers": ["That's mimicry at work. Monarch caterpillars eat milkweed and store its toxins, so a bird that "
                 "eats a monarch gets sick and learns to avoid that orange-and-black pattern, and it skips the "
                 "look-alike viceroy too. Viceroys turn out to taste bad as well, so the two species protect each "
                 "other: predators only have to learn the warning once."],
     "ask": ""},
    {"id": "school.adapt.mimicry_why",
     "any": ["mimicry", "look like wasps", "look like a wasp", "looks like a wasp", "look like bees",
             "look like a bee", "looks like a bee", "look like a snake", "looks like a snake",
             "mimic dangerous", "mimic poisonous", "mimic venomous", "mimic other animals", "mimic another animal",
             "look like other butterflies", "look like another butterfly", "look like other insects",
             "look like other animals", "look like another animal", "look like poisonous", "look like dangerous"],
     "also": [["why", "how does", "how do", "help", "helps", "benefit*", "the point", "advantage*", "protect*",
               "work", "works", "useful", "example", "examples", "is that", "which animals", "what animals"]],
     "not": ["viceroy*", "parrot*", "speech", "talk*", "voice*", "camouflage"],
     "answers": ["Mimicry works because predators learn from experience: after one bad-tasting meal or painful "
                 "sting, they avoid anything that looks the same. A harmless copy gets that protection for free, "
                 "like hoverflies wearing a wasp's yellow and black stripes, or milk snakes with the red, black "
                 "and yellow bands of the venomous coral snake. Some hunters use it too, like the anglerfish's "
                 "wiggling lure."],
     "ask": ""},
    {"id": "school.adapt.camouflage_mimicry",
     "any": ["camouflage and mimicry", "mimicry and camouflage", "camouflage or mimicry", "mimicry or camouflage",
             "camouflage vs mimicry", "mimicry vs camouflage", "camouflage versus mimicry", "mimicry versus camouflage",
             "camouflage from mimicry", "mimicry from camouflage"],
     "answers": ["Camouflage helps an animal disappear by blending into its background, like a stick insect that "
                 "looks like a twig or a snowshoe hare that turns white for winter. Mimicry helps it pass for "
                 "something else, usually something dangerous: a harmless hoverfly wears a wasp's stripes, so "
                 "predators steer clear. One hides the animal; the other sends a false warning."],
     "ask": ""},
    {"id": "school.adapt.camouflage",
     "any": ["camouflage", "camouflaged", "camouflages", "blend in", "blends in", "blending in", "blend into",
             "blends into"],
     "also": [["animal*", "insect*", "creature*", "predator*", "prey", "fox*", "hare*", "octopus*", "chameleon*",
               "tiger*", "zebra*", "frog*", "moth*", "owl*", "lizard*", "fish", "bird*", "snake*", "leopard*",
               "stick insect*", "nature", "wildlife"],
              ["how", "why", "example*", "which", "what", "help*", "work*"]],
     "not": ["mimicry", "wear*", "outfit*", "jacket*", "pants", "print", "fashion", "style", "paint*", "makeup",
             "concealer", "hunting gear", "military", "army", "cast", "new school", "new job", "crowd", "party",
             "coworkers", "friends", "polar bear*"],
     "answers": ["Camouflage hides an animal by matching its colors, patterns or shape to its surroundings, so "
                 "predators overlook it or prey doesn't see it coming. Stick insects look like twigs, an arctic "
                 "fox is white in winter and brown in summer, a tiger's stripes break up its outline in tall "
                 "grass, and octopuses and cuttlefish can change color in under a second."],
     "ask": ""},
    {"id": "school.adapt.polar_bear_white",
     "any": ["polar bear", "polar bears", "polar bear's"],
     "also": [["white", "colour", "color", "colored", "coloured", "camouflage*", "blend in", "blend into",
               "see through", "transparent", "clear fur", "skin"]],
     "answers": ["It's an adaptation: white fur hides polar bears against snow and ice, so they can creep up on "
                 "seals. It came about by natural selection: after polar bears branched off from brown bears, the "
                 "palest ones in the Arctic hunted best and raised the most cubs, so over many generations the "
                 "whole population turned white. The hairs are actually clear and hollow, and the skin underneath "
                 "is black."],
     "ask": ""},
    {"id": "school.adapt.hibernation_behavioral",
     "any": ["hibernation", "hibernate", "hibernates", "hibernating"],
     "also": [["behavioral", "behavioural", "behavior", "behaviour", "physical", "structural"]],
     "answers": ["Hibernation counts as behavioral because it's something the animal does, not a body part it "
                 "has: it finds or digs a den, settles in and stays dormant through winter to save energy while "
                 "food is scarce. Physical adaptations are body features, like thick fur or sharp claws. The two "
                 "often work together: the fat a bear stores (physical) is what lets its long winter rest "
                 "(behavioral) work."],
     "ask": ""},
    {"id": "school.adapt.migration_behavioral",
     "any": ["migration", "migrate", "migrates", "migrating"],
     "also": [["behavioral", "behavioural", "behavior", "behaviour", "physical", "structural"],
              ["adapt*", "animal*", "bird*", "whale*", "butterfl*", "caribou", "wildebeest", "geese", "salmon"]],
     "not": ["data", "server*", "database*", "visa*", "immigra*", "cloud", "email*"],
     "answers": ["Migration is a behavioral adaptation because it's something animals do rather than a body part "
                 "they have: birds, whales, caribou and monarch butterflies travel to places with more food, milder "
                 "weather or safer breeding grounds, then return when the seasons turn. The urge and often the "
                 "route are inborn, so young birds can make their first trip without being shown the way."],
     "ask": ""},
    {"id": "school.adapt.how_happen",
     "any": ["adaptation", "adaptations", "adapt", "adapted"],
     "also": [_ADAPT_HOW, ["animal", "animals", "species", "plant", "plants", "living things", "organism*",
                           "creature*", "nature", "evolution", "natural selection", "birds", "insects", "fish"]],
     "not": ["polar bear*", "camel*", "cactus*", "cacti", "climate change", "new job", "new school", "screen*",
             "film*", "movie*", "novel*", "book*"],
     "answers": ["Adaptations come about through natural selection over many generations, not because an animal "
                 "tries to change. Individuals in a species vary a little, and the ones whose traits suit their "
                 "home best, say slightly thicker fur in a cold place, survive longer and have more young, passing "
                 "those traits on. Repeat that over thousands of years and the helpful trait becomes normal for "
                 "the whole species."],
     "ask": ""},
    {"id": "school.adapt.camel_hump",
     "any": ["camel", "camels", "camel's"],
     "also": [["hump", "humps", "hump's"]],
     "not": _CAMEL_NOT,
     "answers": ["A camel's hump is a store of fat, not water: up to about 35 kg (80 lb) of it, which the camel "
                 "burns for energy when food is scarce, and the hump shrinks and flops over as it's used up. "
                 "Camels cope with little water in other ways: they can drink around 100 liters in ten minutes, "
                 "waste almost none in their urine and dung, and let their body heat rise by day instead of "
                 "sweating."],
     "ask": "", "weight": 0.1},
    {"id": "school.adapt.camel_desert",
     "any": ["camel", "camels", "camel's"],
     "also": [["desert", "adapt*", "survive", "survives", "surviving", "survival", "body", "features", "eyelash*",
               "feet", "nostril*", "sand", "heat", "without water", "little water", "go without", "without drinking",
               "so long", "drink"]],
     "not": _CAMEL_NOT + ["hump", "humps", "ride", "riding", "rides", "trek*", "tour", "tours", "trip", "safari",
                          "wear", "book", "booking", "price", "cost", "camp", "camping"],
     "answers": ["Camels are built for the desert: the hump stores fat for energy, long double eyelashes and "
                 "nostrils that close keep out blowing sand, and wide, padded feet spread out on soft ground. "
                 "Their kidneys and gut save almost every drop of water, they can let their body heat up by about "
                 "6°C before they start to sweat, and after days without water they can drink around 100 liters "
                 "in one go."],
     "ask": "", "weight": 0.1},
    {"id": "school.adapt.cactus",
     "any": ["adaptation", "adaptations", "adapted", "adapt", "survive in the desert", "live in the desert",
             "survive in a desert", "live in a desert"],
     "also": [["cactus", "cacti", "cactuses", "cactus's", "succulent", "succulents"]],
     "not": ["dying", "dead", "rot*", "mushy", "overwater*", "yellow*", "repot*", "fertili*", "how often",
             "indoor*", "low light", "office", "apartment", "grow light*", "inside"],
     "answers": ["Cacti are built to save water: thick, fleshy stems store it, spines take the place of leaves so "
                 "less water evaporates (they also shade the plant and keep thirsty animals off), and a waxy skin "
                 "seals moisture in. Wide, shallow roots soak up rain fast, and cacti open their pores at night, "
                 "when it's cool, to take in air without losing much water."],
     "ask": ""},
    {"id": "school.adapt.penguin",
     "any": ["penguin", "penguins", "penguin's"],
     "also": [["cold", "warm", "freez*", "survive", "surviv*", "adapt*", "ice", "antarctic*", "huddle*", "feathers",
               "blubber", "swim", "swimming", "fly", "frozen"]],
     "not": ["pittsburgh", "nhl", "hockey", "game", "games", "team", "tickets", "jersey*", "movie*", "film*",
             "madagascar", "linux", "book*", "publisher", "batman", "oswald", "toy", "plush", "visit", "visiting",
             "zoo", "aquarium", "tour", "tours", "trip", "beach", "cruise", "where can i"],
     "answers": ["Penguins beat the cold with a thick layer of blubber and tightly packed, overlapping feathers "
                 "over a downy layer that traps warm air. Emperor penguins huddle by the thousands and take turns "
                 "in the warm middle, and the blood vessels in their legs hand heat back to the body so their feet "
                 "lose little. They can't fly, but stiff flippers and a torpedo shape make them fast swimmers."],
     "ask": ""},
    {"id": "school.adapt.owl",
     "any": ["owl", "owls", "owl's"],
     "also": [["adapt*", "night", "dark", "hunt", "hunts", "hunting", "hunters", "silent*", "quiet*", "head",
               "heads", "turn", "rotate", "eyes", "hear", "hearing", "see"]],
     "not": ["night owl", "night owls", "early bird*", "morning person", "duolingo", "app", "sleep*", "bedtime",
             "wake up", "stay up", "harry potter", "hedwig", "toy", "plush", "costume*"],
     "answers": ["Owls are built for hunting in the dark: huge forward-facing eyes gather light, and because those "
                 "eyes can't move in their sockets, owls can turn their heads about 270 degrees. Their ear openings "
                 "sit at slightly different heights, so they can pinpoint a mouse by sound alone, and soft, fringed "
                 "feathers let them fly almost silently."],
     "ask": ""},
    {"id": "school.adapt.chameleon",
     "any": ["chameleon", "chameleons", "chameleon's"],
     "also": [["colour", "colours", "color", "colors", "change", "changes", "adapt*", "how", "why", "eyes",
               "tongue", "camouflage*"]],
     "not": ["karma", "song", "lyrics", "culture club", "my chameleon", "our chameleon", "sick", "vet",
             "terrarium", "enclosure", "cage", "feed*", "crickets", "pet"],
     "answers": ["Chameleons change color mainly to signal mood and control body heat, not just to hide: they "
                 "adjust tiny crystals in their skin cells, which changes how light reflects, turning brighter when "
                 "excited and darker to soak up warmth. Other adaptations help too: eyes that swivel separately to "
                 "watch two directions at once, a gripping tail, and a sticky tongue that shoots out about twice "
                 "their body length."],
     "ask": ""},
    {"id": "school.adapt.giraffe",
     "any": ["giraffe", "giraffes", "giraffe's"],
     "also": [["neck", "necks", "adapt*", "tongue", "tongues", "survive"]],
     "not": ["teether", "teething", "sophie", "toy", "stuffed", "plush", "costume*"],
     "answers": ["A giraffe's long neck lets it reach leaves high in acacia trees that other grazers can't, and "
                 "males also swing their necks at each other to compete for mates. It still has only seven neck "
                 "bones, the same number as ours, each up to about 25 cm (10 in) long, and a tongue around 45 cm "
                 "(18 in) long helps it strip leaves from between the thorns."],
     "ask": ""},

    # ---- animals ----
    {"id": "school.animals.tame_wild",
     "any": ["domesticated", "domesticate", "domesticating", "domestication", "tame", "tamed", "taming"],
     "also": [["wild", "raccoon*", "fox", "foxes", "squirrel*", "wolf", "wolves", "deer", "coyote*", "possum*",
               "opossum*", "skunk*", "bear", "bears", "tiger*", "lion*", "monkey*"],
              ["can", "could", "ever", "possible", "raised by", "raise", "raising", "keep", "pet", "become"]],
     "not": ["hair", "frizz*", "curls", "anxiety", "difference between", "differ", "zebra*"],
     "answers": ["A wild animal raised by people can get used to them, but that's taming, not domestication. "
                 "Domestication changes a whole species over many generations of breeding the calmest animals, "
                 "the way wolves slowly became dogs. A hand-raised raccoon, fox or squirrel keeps its wild "
                 "instincts, often turns nippy and destructive once grown, and is illegal to keep in many places, "
                 "so a wildlife rehabilitator is the best call."],
     "ask": ""},
    {"id": "school.animals.zebra_domesticate",
     "any": ["zebra", "zebras", "zebra's", "ride zebras", "ride a zebra", "domesticate zebras", "domesticate a zebra",
             "zebras domesticated", "zebras like horses", "zebra like a horse"],
     "also": [["domesticat*", "tame", "tamed", "ride", "riding", "rideable", "saddle", "like horses", "like a horse"]],
     "answers": ["Zebras have never been domesticated because they're far more aggressive and jumpy than horses: "
                 "they kick and bite hard, panic easily and are famously good at dodging a rope. Living among "
                 "lions and hyenas made them hair-trigger survivors, and although a few were trained to pull carts "
                 "in the 1800s, nobody managed to breed them into a calm farm animal."],
     "ask": "", "weight": 0.05},
    {"id": "school.animals.dog_origin",
     "any": ["wolves became dogs", "wolves turned into dogs", "wolves become dogs", "dogs came from wolves",
             "dogs come from wolves", "dogs descended from wolves", "dogs evolve from", "dogs evolved from",
             "first domesticated", "first animal domesticated", "first animals domesticated",
             "first animal to be domesticated", "first domesticated animal", "when were dogs domesticated",
             "how were dogs domesticated", "how did dogs get domesticated", "why were dogs domesticated",
             "how did dogs become"],
     "answers": ["Dogs were the first animals people domesticated, from wolves, at least 15,000 years ago and "
                 "maybe much earlier. Bolder, less fearful wolves hung around human camps for scraps, people kept "
                 "the friendliest ones, and over many generations they grew tamer, smaller and more playful. "
                 "Sheep, goats, cattle and pigs followed about 10,000 years ago, when farming began."],
     "ask": ""},
    {"id": "school.animals.cat_origin",
     "any": ["cats domesticated", "cats get domesticated", "cats become domesticated", "domesticate cats",
             "cats became pets", "cats become pets", "cats first become",
             "cats evolve from", "cats evolved from",
             "were cats domesticated"],
     "answers": ["Cats more or less domesticated themselves about 10,000 years ago in the Near East: wildcats moved "
                 "into early farming villages to hunt the mice in grain stores, and people were glad to have them. "
                 "Ancient Egyptians later adored cats, and pet cats are still so close to their ancestor, the "
                 "African wildcat, that many can fend for themselves."],
     "ask": ""},
    {"id": "school.animals.endangered_why",
     "any": ["endangered", "extinct", "extinction", "die out", "dying out", "going extinct", "become endangered",
             "becoming endangered"],
     "also": [["why", "reason", "reasons", "cause", "causes", "what makes", "how do animals become",
               "how does an animal become", "threat", "threats", "what is causing", "main reasons"]],
     "not": ["dinosaur*", "dino", "dinos", "mammoth*", "dodo*", "asteroid", "ice age", "language*", "job", "jobs",
             "tradition*", "skill*"],
     "answers": ["The biggest reason is habitat loss: forests, grasslands and wetlands get cleared for farms, "
                 "towns and roads, leaving animals nowhere to live or feed. Poaching and overfishing, pollution, "
                 "climate change and invasive species brought in from elsewhere add to it, and animals that breed "
                 "slowly, like rhinos, elephants and orangutans, have a hard time bouncing back."],
     "ask": ""},
    {"id": "school.animals.endangered_help",
     "any": ["endangered", "extinction", "going extinct", "from going extinct", "becoming extinct"],
     "also": [["help", "save", "protect", "what can i do", "what can we do", "what can kids do", "how can i",
               "how can we", "make a difference", "do our part", "do my part"]],
     "not": ["injured", "hurt", "found a", "baby bird", "orphan*", "rehab*", "my dog", "my cat", "photograph*",
             "camera*", "career", "job", "volunteer abroad"],
     "answers": ["Families can help in everyday ways: plant native flowers for bees and butterflies, cut down on "
                 "plastic and litter that end up in rivers and oceans, choose products with sustainable palm oil "
                 "or wood, and never buy souvenirs made from ivory, turtle shell or coral. Visiting accredited zoos "
                 "and symbolically adopting an animal through a group like WWF also pays for protecting habitats."],
     "ask": ""},
    {"id": "school.animals.endangered_example",
     "any": ["endangered"],
     "also": [["tell me about one", "tell me about an", "an example", "one example", "example of", "examples of",
               "name one", "name an", "name some", "give me one", "what is one", "which animals are",
               "what animals are", "some endangered", "list of"]],
     "answers": ["The Amur leopard is one of the rarest big cats on Earth: only about 100 to 130 live in the wild, "
                 "in the snowy forests of far eastern Russia and northeast China. Poaching for its spotted fur and "
                 "logging of its forest pushed it to the brink, but reserves and anti-poaching patrols have helped "
                 "its numbers slowly climb. Mountain gorillas, black rhinos and sea turtles are endangered too."],
     "ask": ""},

    # ---- ecosystems ----
    {"id": "school.eco.everglades",
     "any": ["everglades"],
     "also": [["ecosystem*", "habitat*", "wetland*", "special", "what kind", "what type", "unique", "swamp",
               "biome"]],
     "not": ["best time", "when to visit", "tour", "tours", "airboat*", "hotel*", "itinerary", "drive", "day trip"],
     "answers": ["The Everglades is a huge subtropical wetland in southern Florida, nicknamed the River of Grass: a "
                 "shallow, slow-moving sheet of water creeps south over sawgrass marshes toward Florida Bay. It's "
                 "the only place on Earth where alligators and crocodiles live side by side, and it shelters "
                 "manatees, endangered Florida panthers and wading birds like roseate spoonbills."],
     "ask": ""},
    {"id": "school.eco.habitat_loss",
     "any": ["cut down trees", "cut down the trees", "cut down a forest", "cut down the forest", "cut down woods",
             "cut down the woods", "cut down a patch", "cutting down trees", "cutting down forests",
             "cutting down the forest", "cutting down the rainforest", "clear land", "clearing land", "clearing the land", "cleared land",
             "clearing woods", "clearing forest*", "deforestation", "bulldoz*", "habitat loss", "habitat destruction",
             "loss of habitat", "destroy* habitat*", "new development", "build a mall",
             "build houses", "cut the trees", "chopping down"],
     "also": [["animals", "animal", "wildlife", "birds", "creatures", "species", "deer", "critters"],
              ["affect*", "happen*", "impact*", "harm*", "hurt*", "where do", "where will", "what happens",
               "effect", "effects"]],
     "not": ["my yard", "my tree", "a tree in", "trim*", "prune*", "permit"],
     "answers": ["Clearing land takes away animals' shelter, nesting spots and food all at once. Birds and deer may "
                 "move to nearby patches, but those already have residents, so newcomers compete for space and many "
                 "don't make it, while slow or small animals like salamanders, turtles and nestlings often die in "
                 "place. The leftover woods become isolated islands with roads between them, so local wildlife "
                 "numbers usually drop."],
     "ask": ""},
    {"id": "school.eco.remove_species",
     "any": ["species disappear*", "animal disappear*", "species went extinct", "species goes extinct",
             "removed from an ecosystem", "remove a species", "removing a species", "one species disappear*",
             "predator is removed", "predators are removed", "without predators", "no predators",
             "remove the wolves", "wolves were removed", "wolves back", "reintroduce wolves", "reintroduced wolves",
             "wolves reintroduced", "reintroducing wolves", "wolves were reintroduced", "keystone species"],
     "also": [["ecosystem*", "food chain*", "food web*", "nature", "wolves", "yellowstone", "happen*", "affect*",
               "species"]],
     "answers": ["Removing one species can ripple through a whole ecosystem. When wolves vanished from Yellowstone, "
                 "elk overgrazed the willows and aspens along rivers, so songbirds and beavers declined too; after "
                 "wolves returned in 1995, the trees and many of those animals began to recover. Species with "
                 "outsized effects like this, such as wolves, sea otters and beavers, are called keystone species."],
     "ask": ""},
]
