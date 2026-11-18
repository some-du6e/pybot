"""Second round of life-science asks (task #16): how genes pass down, dominant-trait examples,
traits that skip a generation, height and red hair in any wording, waterproof duck feathers,
how animals get through winter, which animals hibernate, playing dead, how fast evolution
works, Darwin, bird beaks, wild animals as pets, horse domestication, how a species gets
listed as endangered, what happens if sharks vanish, why frogs start life in water and
annual versus perennial plants. Each entry names the subject and the aspect asked.
"""

_PLANT_WORDS = ["plant", "plants", "flower", "flowers", "vegetable*", "crop*", "weed", "weeds", "petunia*",
                "marigold*", "sunflower*", "tomato*", "seed", "seeds"]

ENTRIES = [
    # ---- genetics ----
    {"id": "school.genetics.how_passed",
     "any": ["passed down", "passed on", "pass on", "pass down", "passed from", "get passed", "inherit", "inherited",
             "come from our parents", "come from your parents", "get from our parents", "get from your parents"],
     "also": [["gene", "genes", "trait", "traits", "dna", "chromosome*", "characteristics"],
              ["how", "how do", "how are", "how does", "explain", "work"]],
     "not": ["money", "house", "property", "estate", "will", "jewelry", "heirloom*", "recipe*", "tradition*",
             "business", "disease*", "disorder*", "cancer"],
     "answers": ["You get half your genes from each parent. Every egg and sperm carries one chromosome from each "
                 "of the parent's 23 pairs, picked at random, so when they join the baby has a full set of 46, "
                 "half from mom and half from dad. That random shuffle is why brothers and sisters share about half "
                 "their DNA yet can look quite different."],
     "ask": ""},
    {"id": "school.genetics.dominant_examples",
     "any": ["dominant trait", "dominant traits", "dominant gene", "dominant genes", "recessive trait",
             "recessive traits", "recessive gene", "recessive genes", "dominant characteristic*"],
     "also": [["example", "examples", "such as", "like what", "which traits", "what traits", "list", "some"]],
     "answers": ["Classic examples of dominant traits are brown eyes, dark hair, dimples, freckles and a widow's "
                 "peak, while blue eyes, red hair and attached earlobes are the usual recessive examples. Real "
                 "traits are often shaped by several genes, so these are simplified, but they show the rule: one "
                 "copy of a dominant allele is enough to show, while a recessive trait needs two."],
     "ask": ""},
    {"id": "school.genetics.skip_generation",
     "any": ["skip a generation", "skips a generation", "skipped a generation", "skipping a generation",
             "skip generations", "skips generations", "from my grandparents", "from my grandma", "from my grandpa",
             "from my grandmother", "from my grandfather", "like my grandma", "like my grandpa"],
     "also": [["trait*", "gene", "genes", "genetic*", "inherit*", "eyes", "hair", "red hair", "dimples", "freckles",
               "twins", "recessive", "dna"]],
     "not": ["recipe*", "money", "house", "jewelry", "ring", "furniture", "quilt*", "business"],
     "answers": ["A trait can seem to skip a generation when it's recessive. A parent can carry one hidden copy "
                 "from a grandparent without showing it, and if the other parent carries one too, a child can get "
                 "both and show the trait again: that's how grandpa's red hair or blue eyes reappear in a "
                 "grandchild."],
     "ask": ""},
    {"id": "school.genetics.height_any",
     "any": ["height", "how tall", "tall", "taller", "short", "shorter"],
     "also": [["genetic", "genetics", "genes", "gene", "inherit*", "hereditary", "dna"]],
     "not": ["short term", "short story", "shorts", "short hair", "short of", "short on", "dress*", "jeans",
             "short explanation", "short answer", "in short", "short summary", "short version", "short description",
             "short list", "short time", "short period", "tall order"],
     "answers": ["Height is mostly genetic: about 80 percent of the differences between people come from genes, "
                 "handed down from hundreds of gene variants, which is why tall parents tend to have tall kids. "
                 "The rest depends on childhood nutrition, sleep and health; that's why average heights rose by "
                 "about 10 cm (4 in) in many countries over the last century as diets improved."],
     "ask": ""},
    {"id": "school.genetics.red_hair_any",
     "any": ["red hair", "red haired", "redhead", "redheads", "ginger hair", "red heads"],
     "also": [["recessive", "dominant", "genetic*", "genes", "gene", "inherit*", "dna", "rare", "skip*",
               "how do", "why do", "both parents", "neither"]],
     "not": ["dye", "dyed", "dyeing", "colour my", "color my", "henna", "shampoo", "makeup", "outfit*", "wear"],
     "answers": ["Red hair is recessive: it comes mainly from variants of a gene called MC1R, and a child "
                 "needs a copy from both parents to be a redhead. Two parents with brown hair who each carry one "
                 "copy have about a 1 in 4 chance with each child. Only about 1 to 2 percent of people worldwide "
                 "have red hair, but in Scotland and Ireland it's around 10 percent."],
     "ask": ""},

    # ---- adaptation ----
    {"id": "school.adapt.duck_waterproof",
     "any": ["duck", "ducks", "duck's", "geese", "goose", "swan", "swans", "water bird*", "waterbird*"],
     "also": [["wet", "waterproof", "dry", "feathers", "oil", "oily", "soaked"]],
     "not": ["cook*", "roast*", "recipe*", "breast", "confit", "fat", "crispy", "skin", "down jacket*", "pillow*",
             "duvet*", "comforter*", "jacket*", "coat*", "rubber duck*", "my duck", "pet"],
     "answers": ["Ducks stay dry because their feathers are waterproof. A gland near the tail makes oil that the "
                 "duck spreads over its feathers when it preens, and the tightly hooked feather barbs shed water "
                 "like a raincoat, while fluffy down underneath traps warm air. That's where the saying 'like water "
                 "off a duck's back' comes from."],
     "ask": ""},
    {"id": "school.adapt.winter_survival",
     "any": ["prepare for winter", "get ready for winter", "survive winter", "survive the winter",
             "survive in winter", "cope with winter", "deal with winter", "through the winter", "through winter",
             "in the winter", "during winter", "during the winter", "when it gets cold"],
     "also": [["animals", "wildlife", "creatures", "wild birds", "insects", "bears", "squirrels", "frogs", "bees"],
              ["how", "what", "where", "why"]],
     "not": ["my dog", "my cat", "pet", "pets", "dog", "dogs", "cat", "cats", "chicken*", "horse*", "garden", "car",
             "house", "plants"],
     "answers": ["Animals get through winter in three main ways. Some migrate to warmer places with food, like "
                 "geese and monarch butterflies. Some hibernate or go dormant, like bats, ground squirrels, "
                 "hedgehogs and frogs. The rest tough it out: they grow thicker fur or feathers, store food ahead "
                 "of time, as squirrels bury nuts and beavers stack branches underwater, and huddle together for "
                 "warmth."],
     "ask": ""},
    {"id": "school.adapt.which_hibernate",
     "any": ["hibernate", "hibernates", "hibernating", "hibernation", "hibernators"],
     "also": [["which animals", "what animals", "animals that", "which animal", "what animal", "examples",
               "do bears", "bears really", "really hibernate", "true hibernat*", "name some"]],
     "answers": ["True hibernators include groundhogs, ground squirrels, hedgehogs, dormice, chipmunks and many "
                 "bats: their body temperature can drop close to freezing and their heartbeat slows to a few beats "
                 "a minute. Bears are lighter sleepers whose temperature falls only a few degrees, though they can "
                 "go months without eating, and frogs, turtles and snakes go into a similar winter state called "
                 "brumation."],
     "ask": ""},
    {"id": "school.adapt.play_dead",
     "any": ["play dead", "playing dead", "plays dead", "pretend to be dead", "pretending to be dead",
             "pretends to be dead", "fake their death", "fake death", "faking death", "thanatosis"],
     "also": [["animal*", "possum*", "opossum*", "snake*", "beetle*", "insect*", "spider*", "creature*", "bird*",
               "frog*", "why", "how"]],
     "not": ["teach", "trick*", "my dog", "train*", "command*", "game", "movie*", "film*"],
     "answers": ["Playing dead works because many predators prefer live prey and lose interest in something that "
                 "seems dead or rotten. Opossums go limp, drool and give off a foul smell, hognose snakes roll onto "
                 "their backs with their tongues hanging out, and some beetles and spiders freeze stiff. It's an "
                 "instinct, not a choice, so it counts as a behavioral adaptation."],
     "ask": ""},
    {"id": "school.adapt.evolution_speed",
     "any": ["evolution", "evolve", "evolved", "evolving", "evolves"],
     "also": [["how long", "millions of years", "how fast", "quickly", "slowly", "see it", "happening now",
               "still happening", "still evolving", "still evolve", "take so long", "takes so long"]],
     "not": ["pokemon", "music", "fashion", "phone*", "technology", "tech", "language*", "game*", "career",
             "business", "brand", "style", "art", "my skills", "relationship*"],
     "answers": ["Big changes, like whales evolving from land animals, take millions of years, but evolution can "
                 "be fast in creatures that breed quickly. Bacteria evolve resistance to antibiotics within a few "
                 "years, England's peppered moths turned mostly dark within decades of factory soot, and the beaks "
                 "of Galápagos finches measurably changed after a single drought. It's still happening all "
                 "around us."],
     "ask": ""},
    {"id": "school.adapt.darwin",
     "any": ["charles darwin", "darwin", "darwin's"],
     "also": [["who", "what did", "theory", "evolution", "natural selection", "finches", "galapagos", "beagle",
               "discover*", "famous", "known for"]],
     "not": ["australia", "northern territory", "flight*", "hotel*", "visit*", "trip", "weather", "beach*",
             "award*", "city"],
     "answers": ["Charles Darwin was an English naturalist who explained how living things evolve. On a five-year "
                 "voyage aboard HMS Beagle in the 1830s, including the Galápagos Islands, he collected finches, "
                 "tortoises and fossils, and in his 1859 book On the Origin of Species he argued that natural "
                 "selection, helpful traits surviving and spreading over generations, slowly changes species."],
     "ask": ""},
    {"id": "school.adapt.bird_beaks",
     "any": ["beak", "beaks"],
     "also": [["different", "shape", "shapes", "shaped", "adapt*", "why", "finch*", "food", "eat"]],
     "not": ["my parrot", "my bird", "my budgie", "trim*", "overgrown", "bleeding", "cracked", "pet"],
     "answers": ["A bird's beak is shaped by what it eats: short, thick beaks crack seeds, like a cardinal's; long, "
                 "thin ones probe flowers for nectar, like a hummingbird's; hooked beaks tear meat, as on eagles and "
                 "owls; and wide, flat bills strain food from water, like a duck's. Darwin noticed the same pattern "
                 "in Galápagos finches, whose beaks matched the food on each island."],
     "ask": ""},

    # ---- animals ----
    {"id": "school.animals.wild_as_pet",
     "any": ["wild rabbit*", "wild bunny", "wild bunnies", "wild bird*", "wild animal", "wild animals", "baby wild",
             "wild squirrel*", "wild duck*", "wild turtle*", "wild frog*", "wild raccoon*", "wild hedgehog*",
             "wild fox", "wild baby"],
     "also": [["as a pet", "as pets", "as a house pet", "keep it as", "keep one as", "keep them as", "into a pet",
               "make a pet", "make a good pet", "make good pets", "have one as"]],
     "answers": ["Wild animals rarely do well as pets: they stay fearful and stressed around people, need food, "
                 "space and care that are hard to copy at home, and can carry parasites and diseases; wild rabbits "
                 "can even die of fright. In most places it's illegal to keep one without a permit, so if you find "
                 "a baby that seems orphaned, call a local wildlife rehabilitator."],
     "ask": ""},
    {"id": "school.animals.horse_domesticated",
     "any": ["horses domesticated", "domesticate horses", "domesticated horses", "horses always domesticated",
             "first rode horses", "first tamed horses", "first ride horses", "horses tamed", "tame horses",
             "horses become domesticated", "horses first domesticated", "horses were domesticated"],
     "not": ["ride a horse", "lessons", "my horse"],
     "answers": ["Horses were first domesticated about 5,500 years ago on the grasslands of Central Asia, and the "
                 "horses we ride today mostly descend from a line bred on the steppes near the Volga and Don "
                 "rivers around 4,200 years ago. Before that, people hunted wild horses for meat, and riding "
                 "horses soon changed travel, farming and war."],
     "ask": ""},
    {"id": "school.animals.endangered_listing",
     "any": ["red list", "iucn", "decide if an animal is endangered", "decide if a species is endangered",
             "decide whether an animal is endangered", "decide whether a species is endangered",
             "decide an animal is endangered", "officially endangered", "listed as endangered", "endangered list",
             "endangered species list",
             "classified as endangered", "considered endangered", "endangered status", "critically endangered",
             "vulnerable species"],
     "also": [["endangered", "threatened", "vulnerable", "species", "animal", "animals", "red list", "iucn"]],
     "answers": ["Scientists with the IUCN, the International Union for Conservation of Nature, rank species on its "
                 "Red List by how many animals are left, how fast numbers are falling and how small their range "
                 "is. Categories run from Least Concern through Vulnerable, Endangered and Critically Endangered to "
                 "Extinct; a species counts as Endangered if, for example, its numbers fell by half or more over "
                 "ten years or fewer than 2,500 adults remain."],
     "ask": ""},
    {"id": "school.eco.sharks_gone",
     "any": ["sharks disappeared", "sharks disappear", "sharks went extinct", "sharks go extinct",
             "sharks died out", "no more sharks", "without sharks", "sharks were gone", "all the sharks",
             "sharks vanished", "sharks vanish", "lose sharks", "losing sharks"],
     "not": ["movie*", "film*", "tank", "my fish", "aquarium"],
     "answers": ["Ocean food webs would wobble badly. As top predators, sharks keep numbers of rays, seals and "
                 "mid-sized fish in check and pick off sick animals; when sharks were overfished off the US East "
                 "Coast, cownose rays boomed and ate so many scallops that a century-old scallop fishery collapsed. "
                 "Without sharks, grazers can also strip seagrass beds and coral reefs."],
     "ask": ""},
    {"id": "school.life.frogs_in_water",
     "any": ["frog", "frogs", "toad", "toads", "amphibian", "amphibians"],
     "also": [["in water", "in the water", "near water", "need water", "in ponds", "in a pond", "start life",
               "start their life", "start their lives", "lay their eggs", "lay eggs", "begin life"],
              ["why", "how come", "where"]],
     "not": ["pet", "my frog", "tank", "terrarium", "aquarium"],
     "answers": ["Frogs start life in water because their eggs have no shell, only a soft jelly coat that would "
                 "dry out in air, and the tadpoles that hatch breathe through gills like fish. Most frogs lay their "
                 "eggs in ponds, ditches or puddles, and only after metamorphosis, once lungs and legs grow, can the "
                 "young frogs move onto land, though they still need damp places to keep their skin moist."],
     "ask": ""},
    {"id": "school.life.annual_perennial",
     "any": ["annual", "annuals", "perennial", "perennials", "biennial", "biennials", "die after one year",
             "die after a year", "die every year", "die each year", "only live one year", "only live for one year",
             "only last one year", "come back every year", "come back each year", "come back next year",
             "die after one season", "die after a season"],
     "also": [_PLANT_WORDS],
     "not": ["annual leave", "annual review", "annual fee", "annual pass", "annual report", "annual salary",
             "annual income", "annual percentage", "annual sale", "annual event", "plant sale", "flower show",
             "festival", "fair"],
     "answers": ["Annual plants, like marigolds, sunflowers, beans, zinnias and many weeds, finish their "
                 "whole life cycle, seed to flower to seed, in one growing season, then die and leave seeds for the "
                 "next year. Perennials like tulips, lavender, rhubarb and trees live for years, regrowing from "
                 "roots or bulbs each spring, and biennials such as carrots and foxgloves take two years."],
     "ask": ""},
]
