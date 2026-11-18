"""Genetics and life-cycle asks beyond the definitions (task #16).

Story-framed asks ("My kid asked...", "My neighbor breeds dogs...") about one aspect of a topic:
inbreeding, why identical twins differ, nature and nurture, chromosomes, where DNA is, Punnett
squares, how long a chrysalis lasts, what happens to a tadpole's body, complete and incomplete
metamorphosis. Triggers name the subject and the aspect, so the definitions in the glossary and
the topic fallbacks keep the plain "what is X" asks.
"""

_INBREEDING = ("Related animals share many of the same genes, including faulty recessive ones that stay hidden "
               "while an animal carries only one copy. When two relatives mate, their young are much more likely "
               "to get two copies of a bad gene, which shows up as problems like hip and heart disease, weak "
               "immune systems and smaller litters. Mating unrelated animals keeps the gene pool varied and the "
               "offspring healthier.")

_BREEDING_ACTS = ["breed", "breeding", "bred", "mate", "mating", "mated", "inbreed*", "reproduce", "reproducing",
                  "have babies together", "have puppies together", "have kittens together"]

ENTRIES = [
    # ---- genetics ----
    {"id": "school.genetics.inbreeding",
     "any": ["inbreeding", "inbred", "inbreed", "inbreeds", "line breeding", "linebreeding"],
     "answers": [_INBREEDING],
     "ask": ""},
    {"id": "school.genetics.inbreeding_related",
     "any": ["closely related", "close relatives", "related animals", "related dogs", "related cats",
             "brother and sister", "father and daughter", "mother and son", "littermates"],
     "also": [_BREEDING_ACTS],
     "answers": [_INBREEDING],
     "ask": ""},
    {"id": "school.genetics.twins_differ",
     "any": ["twin", "twins", "twin's", "twin sister", "twin brother"],
     "also": [["same genes", "same dna", "same genetic*", "share genes", "share dna", "genes", "genetic",
               "genetically", "dna"],
              ["personalit*", "different", "differently", "differ", "differs", "unlike", "outgoing", "shy",
               "not the same", "opposite", "behave*", "interests", "tastes", "how come"]],
     "not": ["run in", "chance of having", "chances of having", "odds of having", "fraternal"],
     "answers": ["Identical twins share almost all of their DNA, but genes set tendencies, not a fixed script. "
                 "Different friends, experiences and choices, and even small chance differences before birth, "
                 "shape each twin, and which genes are switched on can drift apart over the years. Twin studies "
                 "suggest genes account for roughly 40 to 50 percent of personality differences; the rest comes "
                 "from life."],
     "ask": ""},
    {"id": "school.genetics.twins_same_dna",
     "any": ["identical twin", "identical twins"],
     "also": [["same dna", "same genes", "identical dna", "same fingerprints", "same fingerprint",
               "dna the same", "genes the same"]],
     "not": ["personalit*", "outgoing", "shy", "behave*", "run in", "chance of having", "chances of having"],
     "answers": ["Identical twins start with the same DNA, because they come from one fertilized egg that split in "
                 "two, though a few tiny copying errors build up as they grow. They still have different "
                 "fingerprints, which form from pressure and movement in the womb, and some genes switch on "
                 "differently over time, so no two twins are perfectly alike."],
     "ask": ""},
    {"id": "school.genetics.twin_types",
     "any": ["identical and fraternal", "fraternal and identical", "identical or fraternal", "fraternal or identical",
             "identical vs fraternal", "fraternal vs identical", "identical versus fraternal", "fraternal twin",
             "fraternal twins", "how do identical twins happen", "how are identical twins", "how do twins happen",
             "how are twins made", "how do you get twins", "what causes twins", "what makes twins"],
     "not": ["run in", "chance of having", "chances of having", "odds of having", "likely to have"],
     "answers": ["Identical twins come from one fertilized egg that splits in two early on, so they share nearly all "
                 "their DNA and are always the same sex. Fraternal twins come from two separate eggs fertilized at "
                 "the same time, so they are no more alike than ordinary siblings, sharing about half their DNA, "
                 "and can be a boy and a girl. About one set of twins in three is identical."],
     "ask": ""},
    {"id": "school.genetics.nature_nurture",
     "any": ["nature and nurture", "nature or nurture", "nature versus nurture", "nature vs nurture",
             "nature v nurture", "genes and environment", "genes or environment", "genes versus environment",
             "genes vs environment", "genetics and environment", "genetics or environment",
             "genetics versus environment", "genetics vs environment", "genetic or environmental",
             "environment or genes", "environment and genes", "environment or genetics", "environment and genetics",
             "heredity and environment", "heredity or environment", "genes or upbringing", "upbringing or genes",
             "genes and upbringing"],
     "answers": ["Genes are the instructions you inherit from your parents, and environment is everything else: "
                 "food, home, friends, school and the things that happen to you. A few traits are set almost "
                 "entirely by genes, like eye color and blood type. Most, like height, weight, skills and "
                 "personality, come from both: your genes set a range, and how you live decides where in that "
                 "range you land."],
     "ask": ""},
    {"id": "school.genetics.learned_inherited",
     "any": ["learned trait", "learned traits", "acquired trait", "acquired traits", "inherited trait",
             "inherited traits", "inherited and learned", "inherited or learned", "learned or inherited",
             "learned and inherited", "inherited vs learned", "inherited versus learned", "inherit a skill",
             "inherit skills", "inherit an accent", "accent genetic", "accents genetic", "inherit a scar",
             "pass on a scar", "pass down a skill", "pass on skills"],
     "answers": ["Inherited traits come from the genes your parents pass on, like eye color, freckles, dimples and "
                 "blood type. Learned (or acquired) traits come from experience: speaking a language, riding a "
                 "bike, an accent, muscles from training or a scar. Learned traits aren't passed on through genes, "
                 "so the children of two pianists still have to learn to play, though they may inherit a good "
                 "ear."],
     "ask": ""},
    {"id": "school.genetics.chromosomes",
     "any": ["chromosome", "chromosomes"],
     "not": ["boy or a girl", "boy or girl", "girl or boy", "girl or a boy", "sex of"],
     "answers": ["Chromosomes are tightly coiled bundles of DNA inside the nucleus of your cells, each holding "
                 "hundreds to thousands of genes. Humans have 46, in 23 pairs: one chromosome of each pair comes "
                 "from your mother and one from your father. The 23rd pair sets sex, XX for a girl and XY for a "
                 "boy, and an extra copy of chromosome 21 causes Down syndrome."],
     "ask": ""},
    {"id": "school.genetics.boy_or_girl",
     "any": ["boy or a girl", "boy or girl", "girl or boy", "girl or a boy", "sex of a baby", "sex of the baby",
             "baby's sex", "xx and xy", "x and y chromosome*", "y chromosome", "x chromosome"],
     "also": [["chromosome*", "gene", "genes", "genetic*", "decided by", "who decides", "what decides",
               "what makes it", "what makes a baby", "x and y", "xx", "xy", "sperm"]],
     "not": ["ultrasound", "scan", "find out", "gender reveal", "names", "name", "test", "tell if", "tell whether"],
     "answers": ["A baby's sex is set by one pair of chromosomes: XX makes a girl and XY makes a boy. Every egg "
                 "from the mother carries an X, while each sperm from the father carries either an X or a Y, so "
                 "the father's sperm decides it, with roughly even odds every time. That's why some families "
                 "have several boys or girls in a row by pure chance."],
     "ask": ""},
    {"id": "school.genetics.dna_shape",
     "any": ["double helix", "dna look like", "dna looks like", "shape of dna", "dna shape", "dna shaped",
             "dna made of", "dna made out of", "dna is made", "makes up dna", "dna structure", "structure of dna",
             "bases in dna", "dna bases", "letters in dna", "dna letters", "dna code", "code in dna",
             "how does dna work", "how dna works", "what does dna do", "what dna does"],
     "answers": ["DNA is shaped like a twisted ladder, called a double helix. Each rung is a pair of chemical "
                 "bases, A with T and C with G, and the order of those four letters along the ladder spells out "
                 "your genes the way letters spell words. Your cells read that code to build proteins, the parts "
                 "and tools that make your body work."],
     "ask": ""},
    {"id": "school.genetics.dna_discovered",
     "any": ["discovered dna", "discover dna", "discovery of dna", "dna discovered", "dna was discovered",
             "found out about dna", "watson and crick", "rosalind franklin", "first discovered dna",
             "invented dna", "figured out dna"],
     "answers": ["DNA was first found in 1869 by the Swiss chemist Friedrich Miescher, who pulled it out of white "
                 "blood cells. Its double-helix shape was worked out in 1953 by James Watson and Francis Crick, "
                 "using X-ray images made by Rosalind Franklin, and that showed how DNA copies itself and passes "
                 "traits from parents to children."],
     "ask": ""},
    {"id": "school.genetics.dna_where",
     "any": ["where is dna", "where is our dna", "where is your dna", "where is the dna", "where dna is",
             "dna located", "dna kept", "dna stored", "dna in our body", "dna in your body", "dna in the body",
             "dna in every cell", "dna in our cells", "dna in your cells", "every cell have dna",
             "every cell has dna", "all cells have dna", "cells have dna", "where in the body"],
     "also": [["dna", "genes", "chromosome*"]],
     "answers": ["DNA sits in the nucleus of almost every cell in your body, coiled into 46 chromosomes, so a skin "
                 "cell carries the same full set of instructions as a brain cell; each just reads different "
                 "parts. Red blood cells are the main exception, since they lose their nucleus as they mature. "
                 "The cell's tiny power plants, the mitochondria, keep a little DNA of their own, inherited only "
                 "from your mother."],
     "ask": ""},
    {"id": "school.genetics.dna_length",
     "any": ["how long is dna", "how long is your dna", "how long is our dna", "how long is the dna",
             "dna stretched", "dna unwound", "dna uncoiled", "unravel* dna", "dna unravel*", "length of dna",
             "dna stretch", "dna be if", "long is dna"],
     "answers": ["The DNA in a single human cell would stretch about 2 meters (6 feet) if you uncoiled it, yet it "
                 "packs into a nucleus far too small to see. Laid end to end, the DNA in all your body's cells "
                 "would reach from Earth to the Sun and back dozens of times."],
     "ask": ""},
    {"id": "school.genetics.dna_shared",
     "any": ["share with chimp*", "share with banana*", "share with a banana", "share with a chimp*",
             "dna with chimp*", "dna with banana*", "dna as chimp*", "dna as banana*", "dna as a chimp*",
             "dna as a banana", "dna in common", "percent of our dna", "percent of dna", "percentage of dna",
             "percent of our genes", "share dna with", "share our dna", "dna do we share", "dna do humans share",
             "dna do people share", "genes do we share", "genes with chimp*", "genes with banana*",
             "same dna as a", "same dna as chimp*", "dna as monkeys", "dna with monkeys", "dna with apes"],
     "answers": ["Any two people share about 99.9 percent of their DNA; that last tiny slice is what makes each of "
                 "us unique. Humans and chimpanzees match about 98.8 percent, and roughly 60 percent of our genes "
                 "have a recognizable counterpart in bananas, because all living things run their cells with the "
                 "same basic machinery."],
     "ask": ""},
    {"id": "school.genetics.punnett",
     "any": ["punnett", "punnet square", "punnet squares", "punnett square", "punnett squares"],
     "answers": ["A Punnett square is a small grid that shows every gene combination a child could get from two "
                 "parents. Write one parent's two alleles across the top and the other's down the side, then "
                 "fill each box with one letter from each. Two brown-eyed parents who both carry blue (Bb) give "
                 "BB, Bb, Bb and bb: a 3 in 4 chance of brown eyes and a 1 in 4 chance of blue for each child."],
     "ask": ""},
    {"id": "school.genetics.mendel",
     "any": ["mendel", "mendel's", "father of genetics", "pea plant", "pea plants", "pea experiment*"],
     "not": ["grow", "growing", "plant my", "garden*", "water*", "soil", "trellis"],
     "answers": ["Gregor Mendel was an Austrian monk known as the father of genetics. In the 1850s and 1860s he "
                 "bred thousands of pea plants and found that traits like flower color and pea shape follow "
                 "simple rules: each parent passes on one 'factor', what we now call a gene, and a dominant one "
                 "hides a recessive one. His work was ignored until 1900, years after he died."],
     "ask": ""},
    {"id": "school.genetics.selective_breeding",
     "any": ["selective breeding", "selectively bred", "selectively breed", "artificial selection",
             "so many dog breeds", "so many breeds of dogs", "so many different dog breeds", "dog breeds come from",
             "how were dog breeds", "how did dog breeds", "where do dog breeds come from", "breeds created",
             "breeds made", "breeds come from"],
     "answers": ["Selective breeding is when people pick parents with the traits they want, like speed, size, a "
                 "thick coat or a calm temper, and breed them generation after generation until the trait is "
                 "common. Every dog breed came from wolves this way, and it also turned one wild mustard plant "
                 "into broccoli, cabbage, kale and cauliflower, and a scrawny wild grass into corn."],
     "ask": ""},
    {"id": "school.genetics.disorders",
     "any": ["genetic disorder*", "genetic disease*", "genetic condition*", "inherited disease*",
             "inherited disorder*", "inherited condition*", "hereditary disease*", "hereditary condition*"],
     "not": ["my doctor", "diagnosed", "what can i do", "treatment", "treat", "manage", "cure", "my son has",
             "my daughter has", "i have", "medication*"],
     "answers": ["A genetic disorder comes from a change in a gene or a chromosome. Some are recessive, so a child "
                 "gets them only by inheriting the faulty gene from both parents, like cystic fibrosis and sickle "
                 "cell disease; some need just one copy, like Huntington's disease; and some, like Down syndrome, "
                 "come from an extra chromosome. Carriers often feel fine, which is why genetic testing helps "
                 "families plan."],
     "ask": ""},
    {"id": "school.genetics.mutation",
     "any": ["mutation", "mutations", "mutate", "mutated", "genetic change", "genetic changes"],
     "also": [["good", "bad", "harmful", "helpful", "always", "cause", "causes", "how do", "why do", "what happens",
               "happen", "example", "examples", "dna", "gene", "genes", "evolution"]],
     "not": ["virus*", "covid", "coronavirus", "flu", "x men", "ninja turtle*", "pokemon", "bacteria", "superbug*"],
     "answers": ["A mutation is a change in the DNA code, usually a copying slip when a cell divides or damage from "
                 "things like UV light or smoke. Most do nothing noticeable, some cause problems such as certain "
                 "cancers or inherited diseases, and a few help: one that lets adults digest milk spread through "
                 "many populations. Mutations are the raw material evolution works with."],
     "ask": ""},

    # ---- life cycles ----
    {"id": "school.life.chrysalis_length",
     "any": ["chrysalis", "chrysalises", "chrysalides", "pupa", "pupae", "pupal", "cocoon", "cocoons"],
     "also": [["how long", "how many days", "how many weeks", "how much time", "how soon", "how quickly",
               "when will", "last", "lasts"]],
     "not": ["moth", "moths", "silk*"],
     "answers": ["For many butterflies, monarchs included, the chrysalis stage lasts about 8 to 15 days, closer to a "
                 "week in warm weather and longer when it's cool. About a day before the butterfly comes out, the "
                 "case turns clear and you can see the folded wings inside. Some kinds stay in the chrysalis all "
                 "winter and emerge in spring, so one that forms in autumn may just be waiting."],
     "ask": ""},
    {"id": "school.life.tadpole_changes",
     "any": ["tadpole*", "pollywog*", "polliwog*"],
     "also": [["turn into", "turns into", "turning into", "become", "becomes", "change", "changes", "changing",
               "what happens", "grow into", "grows into", "develop", "develops", "transform*", "metamorphos*",
               "body", "bodies", "legs", "tail", "tails", "gills", "lungs"]],
     "not": ["eat", "eats", "feed*", "food"],
     "answers": ["A tadpole grows its back legs first, then its front legs, while its tail shrinks as the body "
                 "absorbs it for energy. Inside, its gills give way to lungs so it can breathe air, its mouth "
                 "widens, and its long plant-eating gut shortens for a diet of insects. This change, called "
                 "metamorphosis, takes roughly 6 to 16 weeks for most frogs and ends with a tiny froglet hopping "
                 "onto land."],
     "ask": ""},
    {"id": "school.life.complete_incomplete",
     "any": ["complete metamorphosis", "incomplete metamorphosis", "complete and incomplete",
             "incomplete and complete", "gradual metamorphosis", "simple metamorphosis", "complete or incomplete",
             "incomplete or complete"],
     "answers": ["In complete metamorphosis an insect goes through four stages, egg, larva, pupa and adult, and the "
                 "young look nothing like their parents: butterflies, moths, beetles, bees, ants and flies grow "
                 "this way. In incomplete metamorphosis there are three, egg, nymph and adult; the nymph looks like "
                 "a small wingless adult and molts as it grows, as in grasshoppers, crickets, dragonflies and "
                 "cockroaches."],
     "ask": ""},
    {"id": "school.life.nymph",
     "any": ["nymph", "nymphs", "nymph stage"],
     "also": [["insect*", "grasshopper*", "cricket*", "dragonfl*", "cockroach*", "cicada*", "bug", "bugs",
               "metamorphosis", "life cycle", "life cycles", "stage", "stages", "larva", "larvae"]],
     "not": ["fishing", "trout", "lure*", "fly pattern*", "myth*", "greek", "goddess*", "fairy", "fairies"],
     "answers": ["A nymph is the young stage of insects with incomplete metamorphosis, like grasshoppers, crickets, "
                 "dragonflies and cockroaches. It hatches from the egg looking like a small adult without wings, "
                 "eats the same kind of food, and molts its hard outer skin several times as it grows, getting "
                 "its wings with the last molt. There's no pupa stage in between."],
     "ask": ""},
    {"id": "school.life.why_metamorphosis",
     "any": ["metamorphosis", "metamorphose", "metamorphoses"],
     "also": [["why", "purpose", "the point", "benefit*", "advantage*", "help them", "helps them", "reason"]],
     "not": ["kafka", "novel", "book", "ovid"],
     "answers": ["Metamorphosis lets the young and the adults live completely different lives, so they don't "
                 "compete for the same food or space. A caterpillar is an eating machine that chews leaves and "
                 "grows fast, while the butterfly sips nectar, flies off to find a mate and lays eggs in new "
                 "places. Tadpoles likewise graze algae in the water, while adult frogs hunt insects on land."],
     "ask": ""},
    {"id": "school.life.weather_plants",
     "any": ["weather", "temperature", "temperatures", "cold", "colder", "heat", "heat wave*", "frost", "frosts",
             "climate", "sunlight", "sunshine", "drought", "dry spell*", "rainfall"],
     "also": [["life cycle", "life cycles", "lifecycle"],
              ["plant", "plants", "plant's", "tomato*", "flower*", "crop*", "seed*", "tree", "trees",
               "vegetable*", "garden*"]],
     "answers": ["Yes, weather sets the pace of a plant's life cycle. Cool temperatures slow growth and delay "
                 "flowering, too little sun means less energy for making fruit, and dry spells or heat waves "
                 "stress plants; tomatoes, for instance, drop their flowers when days top about 32°C (90°F) or "
                 "nights fall below about 13°C (55°F). A cold, cloudy or scorching summer usually means a later, "
                 "smaller harvest."],
     "ask": ""},
    {"id": "school.life.human_cycle",
     "any": ["human life cycle", "life cycle of a human", "life cycle of humans", "life cycle of a person",
             "life cycle of people", "stages of human life", "human life stages", "life stages of a human",
             "stages of a human", "humans have a life cycle", "people have a life cycle", "our life cycle",
             "life cycle of a baby", "human have a life cycle"],
     "answers": ["The human life cycle starts as a fertilized egg that grows for about nine months before birth, "
                 "then runs through infancy, childhood, adolescence (puberty, roughly ages 10 to 18) and adulthood, "
                 "when people can have children of their own, and finally old age. Unlike frogs or butterflies, "
                 "humans don't change form completely; we keep the same body plan and simply grow and mature."],
     "ask": ""},
    {"id": "school.life.all_living",
     "any": ["every living thing", "all living things", "all animals", "every animal", "all plants", "every plant",
             "all organisms", "every organism", "everything alive", "all creatures"],
     "also": [["life cycle", "life cycles", "lifecycle"]],
     "answers": ["Yes, every living thing has a life cycle: it begins life, grows, reproduces and eventually dies, "
                 "and its offspring start the cycle again. What differs is the stages and the timing. A mayfly "
                 "lives about a day as an adult, some weeds go from seed to seed in a few weeks, and a "
                 "bristlecone pine can live nearly 5,000 years."],
     "ask": ""},
    {"id": "school.life.frog_many_eggs",
     "any": ["so many eggs", "lots of eggs", "how many eggs", "thousands of eggs", "many eggs", "hundreds of eggs"],
     "also": [["frog", "frogs", "frog's", "toad", "toads", "frogspawn"]],
     "not": ["chicken*", "hen", "hens", "duck*", "recipe*", "cook*", "bake*", "breakfast", "omelet*", "quail"],
     "answers": ["A common frog lays around 1,000 to 2,000 eggs at a time and a bullfrog up to 20,000, because "
                 "almost all of them get eaten: fish, newts, birds, dragonfly larvae and even other tadpoles feast "
                 "on the eggs and tadpoles. Often only a handful in every thousand grow into adult frogs, so "
                 "laying huge numbers is how frogs make sure a few survive."],
     "ask": ""},
]
