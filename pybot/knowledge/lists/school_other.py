"""School: living things, the human body, maths, language and social studies."""

LISTS = [
    # ---- living things
    {"id": "life.plant_parts",
     "any": ["part*", "structure*"],
     "also": [["plant", "plants", "tree", "trees"]],
     "not": ["power plant*", "flower*"],
     "answers": ["The main parts of a plant are the roots (anchor it and soak up water and minerals), the stem "
                 "(holds it up and carries water and food), the leaves (make food by photosynthesis), the "
                 "flowers (for reproduction), and the fruits and seeds that grow new plants."]},
    {"id": "life.flower_parts",
     "any": ["part*", "structure*"],
     "also": [["flower", "flowers"]],
     "answers": ["The main parts of a flower are the petals (attract pollinators), the sepals (protect the bud), "
                 "the stamen (the male part, with the anther that makes pollen on a filament) and the pistil "
                 "(the female part: stigma, style and ovary, where seeds form)."]},
    {"id": "life.cell_parts",
     "any": ["part*", "organelle*", "structure*"],
     "also": [["cell", "cells"]],
     "not": ["phone*", "battery", "batteries", "solar"],
     "answers": ["The main parts of an animal cell are the cell membrane (controls what goes in and out), the "
                 "nucleus (holds the DNA), cytoplasm, mitochondria (release energy), ribosomes (make proteins), "
                 "the endoplasmic reticulum and the Golgi apparatus. Plant cells also have a cell wall, "
                 "chloroplasts and a large vacuole."]},
    {"id": "life.vertebrate_groups",
     "any": ["vertebrate*", "animal group*", "groups of animals", "animal classes", "classes of animals",
             "animal classification*", "classification of animals", "types of animals", "kinds of animals",
             "animal kingdom", "categories of animals"],
     "not": ["invertebrate*", "pet*", "farm", "zoo", "desert*", "ocean*", "sea", "rainforest*", "arctic", "polar",
             "nocturnal", "endangered"],
     "answers": ["The five main groups of vertebrates are mammals (fur or hair, feed their young milk), birds "
                 "(feathers, lay eggs), reptiles (dry scales), amphibians (moist skin, live in water and on "
                 "land) and fish (gills and fins). Invertebrates, animals without a backbone like insects, "
                 "spiders, worms and jellyfish, make up about 97% of all species."]},
    {"id": "life.invertebrates",
     "any": ["invertebrate*"],
     "answers": ["Examples of invertebrates are insects (bees, ants, butterflies), spiders and scorpions, crabs "
                 "and lobsters, worms, snails and slugs, octopuses and squid, jellyfish, starfish and sponges. "
                 "They have no backbone, and they make up about 97% of all animal species."]},
    {"id": "life.mammals",
     "any": ["mammal*"],
     "not": ["marine mammal*", "ocean*", "sea"],
     "answers": ["Examples of mammals are humans, dogs, cats, horses, cows, elephants, lions, bats (the only "
                 "flying mammals), whales and dolphins (which live in water) and platypuses (which lay eggs). "
                 "Mammals have hair or fur, breathe air and feed their young milk."]},
    {"id": "life.marine_mammals",
     "any": ["marine mammal*", "mammal*"],
     "also": [["ocean*", "sea", "marine", "water"]],
     "answers": ["Marine mammals include whales (like blue whales and humpbacks), dolphins and porpoises, seals, "
                 "sea lions, walruses, manatees and dugongs, sea otters and polar bears. They breathe air, so "
                 "they surface regularly, and they feed their young milk."]},
    {"id": "life.reptiles",
     "any": ["reptile*"],
     "not": ["pet*", "own", "keep"],
     "answers": ["Examples of reptiles are snakes, lizards like iguanas and geckos, turtles and tortoises, "
                 "crocodiles and alligators, and the tuatara of New Zealand. Reptiles have dry, scaly skin, "
                 "breathe air and most lay eggs."]},
    {"id": "life.amphibians",
     "any": ["amphibian*"],
     "answers": ["Examples of amphibians are frogs, toads, salamanders, newts and caecilians (legless, worm-like "
                 "amphibians). Most start life in water breathing with gills, then grow lungs and live partly "
                 "on land, and they have moist skin."]},
    {"id": "life.insects",
     "any": ["insect*", "bugs"],
     "not": ["bite*", "repell*", "spray*", "bed bug*", "garden pest*"],
     "answers": ["Examples of insects are ants, bees, butterflies, moths, beetles, flies, mosquitoes, "
                 "grasshoppers, dragonflies and ladybugs. Every insect has six legs and three body parts: head, "
                 "thorax and abdomen. Spiders aren't insects, since they have eight legs."]},
    {"id": "life.birds",
     "any": ["bird*"],
     "also": [["flightless", "can not fly", "do not fly", "example*", "kinds of", "types of", "migrat*"]],
     "not": ["pet*", "watch*", "feeder*"],
     "answers": ["Birds range from songbirds like robins and sparrows to birds of prey like eagles and owls, "
                 "waterbirds like ducks and pelicans, and flightless birds like ostriches, emus, kiwis and "
                 "penguins. All birds have feathers and lay eggs, and the ostrich is the largest."]},
    {"id": "life.herbivores",
     "any": ["herbivore*", "plant eater*", "animals that eat plants"],
     "answers": ["Herbivores are plant eaters like cows, deer, rabbits, horses, elephants, giraffes, koalas, "
                 "pandas (mostly bamboo) and caterpillars. Many have flat teeth for grinding plants."]},
    {"id": "life.carnivores",
     "any": ["carnivore*", "meat eater*", "predator*", "animals that eat meat"],
     "answers": ["Carnivores are meat eaters like lions, tigers, wolves, sharks, eagles, owls, snakes and polar "
                 "bears. They usually have sharp teeth or beaks and claws for catching and eating prey."]},
    {"id": "life.omnivores",
     "any": ["omnivore*", "animals that eat both", "animals that eat plants and meat"],
     "answers": ["Omnivores eat both plants and animals: humans, bears, raccoons, pigs, chickens, chimpanzees, "
                 "crows, foxes and skunks. Being able to eat many foods helps them live almost anywhere."]},
    {"id": "life.nocturnal",
     "any": ["nocturnal*", "animals that come out at night", "night animal*"],
     "answers": ["Nocturnal animals include owls, bats, raccoons, hedgehogs, opossums, foxes, moths, fireflies, "
                 "kiwis and aye-ayes. Many have big eyes, sharp hearing or a great sense of smell for finding "
                 "food in the dark."]},
    {"id": "life.adaptations",
     "any": ["adaptation*"],
     "answers": ["Examples of animal adaptations: camels store fat in their humps and can close their nostrils "
                 "against sand, polar bears have thick fur and blubber, giraffes' long necks reach high leaves, "
                 "chameleons change color for camouflage, ducks have webbed feet, and many animals hibernate or "
                 "migrate to survive winter."]},
    {"id": "life.butterfly_life_cycle",
     "any": ["life cycle*", "stage*", "phase*"],
     "also": [["butterfl*", "moth*", "caterpillar*", "metamorphosis"]],
     "answers": ["A butterfly has four life stages: egg, larva (caterpillar), pupa (chrysalis) and adult. This "
                 "complete change is called metamorphosis, and the whole cycle often takes about a month."]},
    {"id": "life.frog_life_cycle",
     "any": ["life cycle*", "stage*", "phase*"],
     "also": [["frog*", "toad*", "tadpole*"]],
     "answers": ["A frog's life cycle has four stages: egg (frogspawn laid in water), tadpole (breathes with "
                 "gills and has a tail), froglet (grows legs and lungs, tail shrinks) and adult frog, which can "
                 "live on land and in water."]},
    {"id": "life.plant_life_cycle",
     "any": ["life cycle*", "stage*", "phase*"],
     "also": [["plant*", "seed*", "flower*", "tree*"]],
     "not": ["power plant*"],
     "answers": ["A flowering plant's life cycle goes seed, germination (the seed sprouts), seedling, adult "
                 "plant, flowering and pollination, then fruit and seeds that are spread by wind, water or "
                 "animals to start again."]},
    {"id": "life.human_life_cycle",
     "any": ["life cycle*", "stage* of life", "stage*", "life stage*"],
     "also": [["human*", "people", "person"]],
     "answers": ["The main stages of the human life cycle are infancy (birth to about 2), childhood, adolescence "
                 "(the teen years and puberty), adulthood and older age. Each stage brings big changes in the "
                 "body, the brain and what people can do."]},
    {"id": "life.food_chain",
     "any": ["level*", "part*", "role*", "component*", "trophic level*", "example*", "stage*", "link*"],
     "also": [["food chain*", "food web*"]],
     "answers": ["A food chain has producers (plants and algae that make food from sunlight), primary consumers "
                 "(herbivores like rabbits), secondary and tertiary consumers (carnivores like snakes and "
                 "hawks), and decomposers (fungi and bacteria) that recycle nutrients. Example: grass, "
                 "grasshopper, frog, snake, hawk."]},
    {"id": "life.decomposers",
     "any": ["decomposer*"],
     "answers": ["Examples of decomposers are bacteria, fungi like mushrooms and molds, earthworms, millipedes, "
                 "woodlice and some beetles. They break down dead plants and animals and return nutrients to the "
                 "soil for new plants to use."]},
    {"id": "life.pollinators",
     "any": ["pollinator*"],
     "answers": ["Pollinators include bees (the most important), butterflies, moths, hummingbirds, bats, beetles "
                 "and flies, and even the wind for plants like grasses. They carry pollen between flowers so "
                 "plants can make seeds and fruit."]},
    {"id": "life.traits",
     "any": ["trait*", "characteristic*"],
     "also": [["inherit*", "genetic*", "gene*", "parents", "heredit*", "dna"]],
     "answers": ["Examples of inherited traits are eye color, hair color and texture, height, dimples, freckles, "
                 "blood type, earlobe shape and whether you can roll your tongue. Learned behaviors, like "
                 "speaking a language or riding a bike, are not inherited."]},
    # ---- human body
    {"id": "body.systems",
     "any": ["body system*", "system* of the body", "systems of the human body", "organ system*", "systems"],
     "also": [["body", "human", "organ*"]],
     "answers": ["The main body systems are the circulatory (heart and blood), respiratory (lungs), digestive, "
                 "nervous (brain and nerves), skeletal, muscular, immune, endocrine (hormones), urinary, "
                 "integumentary (skin) and reproductive systems. They work together, like the lungs and heart "
                 "delivering oxygen to the muscles."]},
    {"id": "body.organs",
     "any": ["organ*", "major organ*", "main organ*", "vital organ*"],
     "also": [["body", "human", "major", "main", "vital"]],
     "not": ["system*", "digest*", "music", "church", "donat*"],
     "answers": ["The main organs of the body are the brain, heart, lungs, liver, stomach, intestines, kidneys, "
                 "pancreas and skin, which is the largest organ. The heart, brain, lungs, liver and kidneys are "
                 "the vital organs we can't live without."]},
    {"id": "body.digestive",
     "any": ["organ*", "part*", "step*", "stage*"],
     "also": [["digest*"]],
     "answers": ["The digestive system runs from the mouth through the esophagus, stomach, small intestine (where "
                 "most nutrients are absorbed) and large intestine to the rectum. The liver, gallbladder and "
                 "pancreas help by making bile and digestive juices."]},
    {"id": "body.bones",
     "any": ["bone", "bones", "main bones", "major bones"],
     "also": [["body", "human", "skeleton", "main", "major", "names"]],
     "not": ["dog*", "broth", "soup"],
     "answers": ["Major bones of the body are the skull, spine (vertebrae), ribs, sternum, collarbone, shoulder "
                 "blade, humerus, radius and ulna in the arm, the pelvis, the femur (the longest bone), and the "
                 "tibia and fibula in the lower leg. Adults have 206 bones."]},
    {"id": "body.muscle_types",
     "any": ["muscle*"],
     "also": [["types", "kinds", "three", "3", "different"]],
     "not": ["exercise*", "workout*", "gain", "build*"],
     "answers": ["There are three types of muscle: skeletal muscle (attached to bones, moves your body when you "
                 "choose), smooth muscle (in organs like the stomach and blood vessels, works automatically) and "
                 "cardiac muscle, found only in the heart."]},
    {"id": "body.senses",
     "any": ["five senses", "5 senses", "senses", "human senses"],
     "answers": ["The five senses are sight (eyes), hearing (ears), smell (nose), taste (tongue) and touch "
                 "(skin). Scientists also count others, like balance and the sense of where your body parts are "
                 "(proprioception)."]},
    {"id": "body.teeth",
     "any": ["teeth", "tooth"],
     "also": [["types", "kinds", "different", "names"]],
     "answers": ["Humans have four types of teeth: incisors (front teeth for cutting), canines (pointed, for "
                 "tearing), premolars and molars (flat, for grinding). Adults usually have 32 teeth, including "
                 "four wisdom teeth, and children have 20 baby teeth."]},
    {"id": "body.food_groups",
     "any": ["food group*", "groups of food", "food categor*"],
     "answers": ["The five food groups are fruits, vegetables, grains (bread, rice, pasta, oats), protein foods "
                 "(meat, fish, eggs, beans and nuts) and dairy (milk, cheese, yogurt) or fortified alternatives. "
                 "A balanced plate is about half fruits and vegetables."]},
    {"id": "body.nutrients",
     "any": ["essential nutrient*", "nutrients", "macronutrient*", "types of nutrient*", "six nutrients",
             "main nutrients"],
     "not": ["food*", "dense", "rich", "plant*", "soil", "dog*", "cat*"],
     "answers": ["The six essential nutrients are carbohydrates (energy), proteins (growth and repair), fats "
                 "(stored energy and vitamins), vitamins, minerals and water. The first three are macronutrients "
                 "your body needs in large amounts."]},
    {"id": "body.blood_types",
     "any": ["blood type*", "blood group*"],
     "answers": ["The main blood types are A, B, AB and O, each either Rh-positive or Rh-negative, which gives "
                 "eight types such as A+ and O-. O-negative is the universal donor, and AB-positive can receive "
                 "any type."]},
    {"id": "body.germs",
     "any": ["germ", "germs", "microbe*", "pathogen*", "microorganism*"],
     "answers": ["The four main types of germs are bacteria (like those causing strep throat), viruses (colds, "
                 "flu, COVID-19), fungi (athlete's foot) and protozoa or parasites (like the one causing "
                 "malaria). Washing your hands with soap is the best everyday defense."]},
    {"id": "body.healthy_teeth",
     "any": ["ways to keep teeth healthy", "dental habit*", "healthy teeth", "dental care"],
     "answers": ["To keep teeth healthy, brush twice a day for two minutes with fluoride toothpaste, floss "
                 "daily, cut back on sugary snacks and drinks, drink water after meals, replace your toothbrush "
                 "every three months and see a dentist every six months."]},
    # ---- maths
    {"id": "math.shapes",
     "any": ["shape", "shapes", "2d shape*", "basic shape*", "geometric shape*", "flat shape*"],
     "not": ["3d", "solid*", "three dimensional", "get in shape", "stay in shape", "body shape*", "face shape*",
             "pasta"],
     "answers": ["Basic 2D shapes are the circle, triangle, square, rectangle, oval, pentagon (5 sides), "
                 "hexagon (6 sides) and octagon (8 sides). Common 3D shapes are the cube, sphere, cylinder, "
                 "cone, pyramid and rectangular prism."]},
    {"id": "math.3d_shapes",
     "any": ["shape*", "solid*", "solid shape*"],
     "also": [["3d", "three dimensional", "solid", "solids"]],
     "answers": ["Common 3D shapes are the cube (6 square faces), cuboid or rectangular prism, sphere (like a "
                 "ball), cylinder (like a can), cone (like an ice cream cone), square-based pyramid and "
                 "triangular prism."]},
    {"id": "math.triangles",
     "any": ["triangle*"],
     "answers": ["By sides, triangles are equilateral (all three sides equal), isosceles (two equal) or scalene "
                 "(none equal). By angles, they are acute (all angles under 90 degrees), right (one 90-degree "
                 "angle) or obtuse (one angle over 90). The angles always add up to 180 degrees."]},
    {"id": "math.angles",
     "any": ["angle", "angles", "types of angle*"],
     "answers": ["The main types of angles are acute (less than 90 degrees), right (exactly 90), obtuse "
                 "(between 90 and 180), straight (exactly 180) and reflex (more than 180). A full turn is 360 "
                 "degrees."]},
    {"id": "math.quadrilaterals",
     "any": ["quadrilateral*", "four sided shape*", "4 sided shape*"],
     "answers": ["The main quadrilaterals are the square (4 equal sides and right angles), rectangle, rhombus "
                 "(4 equal sides, slanted), parallelogram, trapezoid (one pair of parallel sides) and kite. "
                 "Every quadrilateral's angles add up to 360 degrees."]},
    {"id": "math.number_types",
     "any": ["types of number*", "kinds of number*", "number system*", "sets of number*", "number type*"],
     "answers": ["The main types of numbers are natural numbers (1, 2, 3...), whole numbers (0, 1, 2...), "
                 "integers (including negatives), rational numbers (fractions and decimals that end or repeat), "
                 "irrational numbers like pi and the square root of 2, and real numbers, which include them "
                 "all."]},
    {"id": "math.primes",
     "any": ["prime number*", "primes"],
     "answers": ["The prime numbers under 50 are 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 and 47. A "
                 "prime has exactly two factors, 1 and itself, and 2 is the only even prime."]},
    {"id": "math.units",
     "any": ["unit*"],
     "also": [["measur*", "metric", "length", "weight", "mass", "volume", "distance", "imperial"]],
     "answers": ["Metric units measure length in millimeters, centimeters, meters and kilometers, mass in grams "
                 "and kilograms, and volume in milliliters and liters. US customary units are inches, feet, "
                 "yards and miles; ounces and pounds; and cups, pints, quarts and gallons."]},
    {"id": "math.measuring_tools",
     "any": ["measuring tool*", "tools for measuring", "measurement tool*", "tools used to measure",
             "measuring instrument*", "tools"],
     "also": [["measur*"]],
     "answers": ["Common measuring tools are a ruler or tape measure (length), a scale or balance (weight), "
                 "measuring cups and a graduated cylinder (volume), a thermometer (temperature), a protractor "
                 "(angles), and a clock or stopwatch (time)."]},
    {"id": "math.operations",
     "any": ["operation*"],
     "also": [["math*", "maths", "basic", "arithmetic", "four"]],
     "answers": ["The four basic math operations are addition (+), subtraction (-), multiplication (x) and "
                 "division (/). The order of operations, remembered as PEMDAS or BODMAS, says to do brackets, "
                 "then exponents, then multiplication and division, then addition and subtraction."]},
    # ---- language
    {"id": "lang.parts_of_speech",
     "any": ["parts of speech", "part of speech", "word class*", "types of word*", "kinds of word*",
             "word type*"],
     "answers": ["The eight main parts of speech are nouns (people, places, things), pronouns (he, they), verbs "
                 "(actions), adjectives (describe nouns), adverbs (describe verbs, like quickly), prepositions "
                 "(in, on, under), conjunctions (and, but, because) and interjections (wow!)."]},
    {"id": "lang.sentence_types",
     "any": ["sentence*", "types of sentence*", "kinds of sentence*"],
     "also": [["type*", "kind*", "four", "4", "different"]],
     "answers": ["There are four types of sentences: declarative (a statement, ending in a period), interrogative "
                 "(a question), imperative (a command, like 'Close the door.') and exclamatory (strong feeling, "
                 "ending in an exclamation mark)."]},
    {"id": "lang.punctuation",
     "any": ["punctuation*"],
     "answers": ["The main punctuation marks are the period (full stop), comma, question mark, exclamation "
                 "mark, apostrophe, quotation marks, colon, semicolon, hyphen, dash and parentheses. Commas and "
                 "periods do most of the work in everyday writing."]},
    {"id": "lang.figures_of_speech",
     "any": ["figure* of speech", "figurative language", "literary device*", "poetic device*",
             "literary technique*", "rhetorical device*"],
     "answers": ["Common figures of speech are simile ('as brave as a lion'), metaphor ('time is money'), "
                 "personification ('the wind whispered'), hyperbole ('I've told you a million times'), "
                 "alliteration ('Peter Piper picked'), onomatopoeia ('buzz', 'bang') and idioms ('break a "
                 "leg')."]},
    {"id": "lang.nouns",
     "any": ["noun*"],
     "also": [["type*", "kind*", "example*", "different"]],
     "not": ["pronoun*"],
     "answers": ["The main types of nouns are common nouns (dog, city), proper nouns (London, Maria), concrete "
                 "nouns you can touch (table), abstract nouns (love, courage), collective nouns (a flock of "
                 "birds), and countable and uncountable nouns (apples versus water)."]},
    {"id": "lang.pronouns",
     "any": ["pronoun*"],
     "answers": ["The main pronouns are personal pronouns (I, you, he, she, it, we, they), object pronouns (me, "
                 "him, her, us, them), possessive pronouns (mine, yours, hers, ours, theirs), reflexive pronouns "
                 "(myself, yourself) and demonstrative pronouns (this, that, these, those)."]},
    {"id": "lang.verbs",
     "any": ["verb*"],
     "also": [["type*", "kind*", "example*", "tense*"]],
     "not": ["adverb*"],
     "answers": ["The main types of verbs are action verbs (run, eat, write), linking verbs that connect a "
                 "subject to a description (is, seem, become), and helping or auxiliary verbs (have, will, can). "
                 "Verbs also change tense: past, present and future."]},
    {"id": "lang.vowels",
     "any": ["vowel*"],
     "answers": ["The vowels in English are A, E, I, O and U, and sometimes Y (as in 'gym' or 'happy'). All the "
                 "other letters are consonants, and every syllable needs a vowel sound."]},
    {"id": "lang.poem_types",
     "any": ["poem*", "poetry"],
     "also": [["type*", "kind*", "form*", "style*", "different"]],
     "answers": ["Popular types of poems are the haiku (three lines of 5, 7 and 5 syllables), sonnet (14 "
                 "lines), limerick (a funny five-line rhyme), free verse (no set rhyme or rhythm), acrostic, "
                 "ballad, ode and epic. Haiku and acrostic poems are great to try first."]},
    {"id": "lang.world_languages",
     "any": ["language*"],
     "also": [["spoken", "most common", "world", "most popular", "widely"]],
     "not": ["programming", "coding", "code", "body language", "sign language", "love language*"],
     "answers": ["The most spoken languages in the world are English, Mandarin Chinese, Hindi, Spanish, French, "
                 "Arabic, Bengali, Portuguese, Russian and Urdu. Mandarin has the most native speakers, while "
                 "English has the most speakers overall."]},
    {"id": "lang.communication_types",
     "any": ["communication*", "ways to communicate", "ways of communicating", "forms of communication"],
     "also": [["type*", "kind*", "form*", "method*", "ways", "different"]],
     "not": ["communication style*", "styles"],
     "answers": ["The main types of communication are verbal (spoken words), nonverbal (body language, facial "
                 "expressions, gestures and tone), written (letters, emails, texts) and visual (pictures, "
                 "charts and signs). Listening well is just as important as speaking."]},
    {"id": "lang.literary_elements",
     "any": ["literary element*", "elements of a story", "story element*", "parts of a story", "elements of fiction"],
     "answers": ["The main elements of a story are characters, setting (where and when), plot (the events: "
                 "beginning, rising action, climax, falling action and resolution), conflict, point of view "
                 "and theme, the big idea or lesson."]},
    # ---- social studies and history
    {"id": "civics.branches",
     "any": ["branch*"],
     "also": [["government"]],
     "answers": ["The US government has three branches: the legislative branch (Congress, which makes laws), the "
                 "executive branch (the President, who carries out laws) and the judicial branch (the Supreme "
                 "Court and other courts, which interpret laws). Checks and balances keep any one branch from "
                 "becoming too powerful."]},
    {"id": "civics.city_council",
     "any": ["responsibilit*", "duties", "role*", "job*", "what does", "powers"],
     "also": [["city council*", "council*", "local government", "mayor*", "town council*"]],
     "answers": ["A city council typically passes local laws (ordinances), approves the city budget and taxes, "
                 "makes zoning and land-use decisions, oversees services like police, fire, parks, roads, water "
                 "and trash collection, and represents residents' concerns. Most councils hold public meetings "
                 "where anyone can speak."]},
    {"id": "civics.community_services",
     "any": ["community service*", "services", "resources", "programs"],
     "also": [["community", "local", "area", "neighborhood", "city", "town", "public"]],
     "not": ["streaming", "delivery", "taxi*", "shipping", "car*", "pet*", "dog*", "cloud", "carpool*"],
     "answers": ["Common community services include public libraries, food banks and pantries, community and "
                 "recreation centers, senior centers, youth programs, health clinics, job centers, shelters and "
                 "public transportation. Your city's website, or calling 211 in the US and Canada, is a quick "
                 "way to find them."]},
    {"id": "civics.rights",
     "any": ["right*", "freedom*"],
     "also": [["citizen*", "constitution*", "bill of rights", "basic", "human rights", "amendment*"]],
     "not": ["right now", "right one", "all right", "right side", "right time"],
     "answers": ["Key rights in the US Bill of Rights include freedom of speech, religion, the press and "
                 "peaceful assembly, the right to a fair and speedy trial, protection from unreasonable searches, "
                 "and protection from cruel and unusual punishment. Voting is a key right of citizens too."]},
    {"id": "civics.community_helpers",
     "any": ["community helper*", "community worker*", "people who help", "helpers"],
     "answers": ["Community helpers include firefighters, police officers, doctors and nurses, teachers, mail "
                 "carriers, librarians, garbage and recycling collectors, bus drivers, farmers and paramedics. "
                 "Each one keeps the community safe, healthy or running smoothly."]},
    {"id": "hist.ancient_civilizations",
     "any": ["ancient civilization*", "civilization*", "ancient culture*", "early civilization*"],
     "answers": ["Major ancient civilizations include Mesopotamia (Sumer and Babylon, where writing began), "
                 "Ancient Egypt, the Indus Valley, Ancient China, Ancient Greece, the Roman Empire, the Maya, the "
                 "Aztecs and the Inca."]},
    {"id": "hist.inventions",
     "any": ["invention*", "inventions that changed the world"],
     "answers": ["The printing press is often named the most important: Gutenberg's machine (around 1440) made books "
                 "cheap and spread knowledge fast. Other world-changing inventions are the wheel, the compass, the "
                 "steam engine, electric light, vaccines, the telephone, the airplane, the computer and the "
                 "internet."]},
    {"id": "hist.inventors",
     "any": ["inventor*", "famous scientist*", "scientists"],
     "answers": ["Famous inventors and scientists include Thomas Edison (light bulb, phonograph), Alexander "
                 "Graham Bell (telephone), the Wright brothers (airplane), Nikola Tesla (AC electricity), Marie "
                 "Curie (radioactivity), Isaac Newton (gravity), Albert Einstein (relativity) and Johannes "
                 "Gutenberg (printing press)."]},
    {"id": "hist.explorers",
     "any": ["explorer*"],
     "not": ["internet explorer", "file explorer", "space explorer*"],
     "answers": ["Famous explorers include Marco Polo, Christopher Columbus, Vasco da Gama, Ferdinand Magellan "
                 "(whose crew first sailed around the world), Lewis and Clark, Roald Amundsen (first to the South "
                 "Pole), Ernest Shackleton and Neil Armstrong, the first person on the Moon."]},
    {"id": "hist.us_presidents",
     "any": ["president*"],
     "also": [["famous", "important", "great", "best", "american", "us", "united states"]],
     "not": ["club*", "company", "student*", "class*"],
     "answers": ["Some of the most famous US presidents are George Washington (the first), Thomas Jefferson "
                 "(author of the Declaration of Independence), Abraham Lincoln (led the country through the "
                 "Civil War and ended slavery), Theodore Roosevelt, Franklin D. Roosevelt and John F. Kennedy."]},
    {"id": "culture.religions",
     "any": ["religion*", "faiths", "belief system*"],
     "answers": ["The largest world religions are Christianity, Islam, Hinduism and Buddhism, followed by "
                 "Sikhism, Judaism, and Chinese folk religions, Taoism and Shinto. Christianity and Islam "
                 "together are followed by more than half the world's people."]},
    {"id": "culture.japan",
     "any": ["thing* to know", "thing* i should know", "custom*", "etiquette", "culture", "tradition*",
             "rules"],
     "also": [["japan*", "tokyo", "kyoto"]],
     "answers": ["A few key things about Japanese culture: bow when you greet people, take your shoes off "
                 "indoors (homes, temples, some restaurants), don't tip, keep quiet on trains, don't eat while "
                 "walking, and never stand chopsticks upright in rice. Learning a few phrases like 'arigatou "
                 "gozaimasu' goes a long way."]},
    {"id": "hist.women_scientists",
     "any": ["scientist*", "inventor*", "mathematician*", "women in science", "astronaut*", "engineer*"],
     "also": [["female", "women", "woman", "girls", "lady", "ladies"]],
     "answers": ["Famous women in science include Marie Curie (radioactivity, two Nobel Prizes), Rosalind Franklin "
                 "(the structure of DNA), Ada Lovelace (the first computer program), Katherine Johnson (NASA "
                 "orbit math), Jane Goodall (chimpanzees), Rachel Carson (environmental science), Grace Hopper "
                 "(programming) and Jennifer Doudna (CRISPR gene editing)."]},
    {"id": "sci.kids_experiments",
     "any": ["science experiment*", "experiment*", "science project*", "science activit*", "stem activit*"],
     "not": ["animal*", "lab rat*"],
     "answers": ["Fun science experiments for kids are the baking soda and vinegar volcano, Mentos in soda, "
                 "growing salt or sugar crystals, a homemade lava lamp with oil, water and a fizzy tablet, oobleck "
                 "(cornstarch and water), invisible ink with lemon juice, and making a rainbow with a glass of "
                 "water in sunlight."]},
    {"id": "lang.spanish_phrases",
     "any": ["phrase*", "words", "expression*", "greeting*", "things to say", "basic*"],
     "also": [["spanish"]],
     "answers": ["Handy Spanish phrases are hola (hello), buenos dias (good morning), por favor (please), gracias "
                 "(thank you), de nada (you're welcome), como estas? (how are you?), donde esta el bano? (where "
                 "is the bathroom?), cuanto cuesta? (how much is it?) and no entiendo (I don't understand)."]},
    {"id": "lang.french_phrases",
     "any": ["phrase*", "words", "expression*", "greeting*", "things to say", "basic*"],
     "also": [["french"]],
     "answers": ["Useful French phrases are bonjour (hello), bonsoir (good evening), s'il vous plait (please), "
                 "merci (thank you), excusez-moi (excuse me), parlez-vous anglais? (do you speak English?), ou sont "
                 "les toilettes? (where is the bathroom?), l'addition, s'il vous plait (the check, please) and au "
                 "revoir (goodbye)."]},
    {"id": "lang.italian_phrases",
     "any": ["phrase*", "words", "expression*", "greeting*", "things to say", "basic*"],
     "also": [["italian"]],
     "answers": ["Useful Italian phrases are ciao (hi or bye), buongiorno (good morning), per favore (please), "
                 "grazie (thank you), prego (you're welcome), scusi (excuse me), quanto costa? (how much is it?), "
                 "dov'e il bagno? (where is the bathroom?) and il conto, per favore (the check, please)."]},
    {"id": "lang.japanese_phrases",
     "any": ["phrase*", "words", "expression*", "greeting*", "things to say", "basic*"],
     "also": [["japanese"]],
     "answers": ["Useful Japanese phrases are konnichiwa (hello), arigatou gozaimasu (thank you very much), "
                 "sumimasen (excuse me or sorry), onegaishimasu (please), hai and iie (yes and no), eigo wa "
                 "hanasemasu ka? (do you speak English?), ikura desu ka? (how much is it?) and toire wa doko desu "
                 "ka? (where is the toilet?)."]},
    {"id": "lang.german_phrases",
     "any": ["phrase*", "words", "expression*", "greeting*", "things to say", "basic*"],
     "also": [["german"]],
     "answers": ["Useful German phrases are hallo (hello), guten Morgen (good morning), bitte (please, and "
                 "you're welcome), danke (thank you), entschuldigung (excuse me), sprechen Sie Englisch? (do you "
                 "speak English?), wie viel kostet das? (how much is it?), wo ist die Toilette? (where is the "
                 "toilet?) and tschuss (bye)."]},
]
