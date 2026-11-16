"""Life science pairs: cells, genetics, the human body, plants, animals, ecosystems, food
chains, adaptation and life cycles."""

PAIRS = [
    {"id": "life.plant_animal_cell",
     "sides": [["plant cell", "plant cells", "plant", "plants"], ["animal cell", "animal cells", "animal", "animals"]],
     "also": [["cell", "cells"]],
     "answer": "Plant cells have a rigid cell wall, chloroplasts for photosynthesis and usually one "
               "big central vacuole, which gives them a boxy shape. Animal cells have only a "
               "flexible membrane, no chloroplasts and small vacuoles, so they're rounder and "
               "irregular. Both have a nucleus, cytoplasm, a cell membrane and mitochondria."},
    {"id": "life.prokaryotic_eukaryotic",
     "sides": [["prokaryotic", "prokaryote", "prokaryotes"], ["eukaryotic", "eukaryote", "eukaryotes"]],
     "answer": "Eukaryotic cells keep their DNA inside a nucleus and have membrane-bound organelles "
               "such as mitochondria; plants, animals and fungi are built from them. Prokaryotic "
               "cells, found in bacteria and archaea, have no nucleus (their DNA floats in the "
               "cytoplasm) and are much smaller and simpler."},
    {"id": "life.mitosis_meiosis",
     "sides": [["mitosis"], ["meiosis"]],
     "answer": "Mitosis makes two identical copies of a cell, each with the full set of "
               "chromosomes; it's how your body grows and repairs itself. Meiosis divides twice to "
               "make four sex cells (sperm or eggs) with half the chromosomes, each genetically "
               "different, so a baby gets a fresh mix of both parents' genes."},
    {"id": "life.dna_rna",
     "sides": [["dna"], ["rna", "mrna"]],
     "answer": "DNA is the long-term store of genetic instructions: double-stranded, kept in the "
               "nucleus, built from the sugar deoxyribose and the bases A, T, C and G. RNA is a "
               "single-stranded working copy that carries those instructions out to build "
               "proteins; it uses ribose and swaps thymine (T) for uracil (U)."},
    {"id": "life.gene_chromosome_dna",
     "sides": [["gene", "genes"], ["chromosome", "chromosomes"], ["dna"]],
     "answer": "DNA is the molecule that carries genetic instructions. A gene is one stretch of DNA "
               "holding the recipe for a particular protein or trait, and a chromosome is a long, "
               "tightly coiled strand of DNA carrying hundreds or thousands of genes. Humans have "
               "23 pairs of chromosomes and roughly 20,000 genes."},
    {"id": "life.genotype_phenotype",
     "sides": [["genotype", "genotypes"], ["phenotype", "phenotypes"]],
     "answer": "Your genotype is the set of gene versions (alleles) you carry; your phenotype is the "
               "trait that actually shows, like eye color or height. Two people can share a "
               "phenotype but not a genotype: brown eyes can come from two brown alleles or from "
               "one brown and one hidden blue. Phenotype is also shaped by environment."},
    {"id": "life.dominant_recessive",
     "sides": [["dominant"], ["recessive"]],
     "answer": "A dominant trait shows up if you inherit just one copy of its allele, while a "
               "recessive trait only appears if you get two copies, one from each parent. Brown "
               "eyes are dominant over blue, so a child with one brown and one blue allele has "
               "brown eyes but can still pass blue on to their own children."},
    {"id": "life.inherited_acquired",
     "sides": [["inherited", "inherit", "genetic", "innate"], ["acquired", "learned", "learnt"]],
     "also": [["trait", "traits", "characteristic", "characteristics"]],
     "answer": "Inherited traits are passed from parents to offspring through genes, like eye "
               "color, blood type or a dog's coat pattern. Acquired traits are picked up during a "
               "lifetime through experience or the environment, like a scar, a suntan or knowing "
               "how to ride a bike, and they aren't passed on in DNA."},
    {"id": "life.virus_bacteria",
     "sides": [["virus", "viruses", "viral"], ["bacteria", "bacterium", "bacterial", "germ", "germs"]],
     "not": ["computer", "malware", "antivirus", "laptop", "phone"],
     "answer": "Bacteria are tiny single living cells that can eat, grow and multiply on their own, "
               "and many are harmless or even helpful, like the ones in your gut. Viruses are far "
               "smaller packets of genes in a protein coat that can only multiply inside someone "
               "else's cells. Antibiotics kill bacteria but do nothing against viruses like colds "
               "and flu; vaccines and antivirals target viruses."},
    {"id": "life.vertebrate_invertebrate",
     "sides": [["vertebrate", "vertebrates"], ["invertebrate", "invertebrates"]],
     "answer": "Vertebrates have a backbone and an internal skeleton: fish, amphibians, reptiles, "
               "birds and mammals. Invertebrates have no backbone; some wear a hard outer shell "
               "like insects and crabs, others are soft like worms, snails and jellyfish. "
               "Invertebrates make up about 97% of all animal species."},
    {"id": "life.mammal_reptile",
     "sides": [["mammal", "mammals"], ["reptile", "reptiles"]],
     "answer": "Mammals are warm-blooded, have hair or fur, feed their young on milk, and most give "
               "birth to live babies. Reptiles are cold-blooded with dry, scaly skin, mostly lay "
               "leathery eggs, and bask in the sun to warm up. Dogs, bats and whales are mammals; "
               "snakes, lizards, turtles and crocodiles are reptiles."},
    {"id": "life.reptile_amphibian",
     "sides": [["reptile", "reptiles"], ["amphibian", "amphibians"]],
     "answer": "Reptiles have dry, scaly skin and lay shelled eggs on land, so they cope with dry "
               "places, like snakes, lizards and turtles. Amphibians have smooth, moist skin they "
               "can breathe through, lay soft eggs in water, and usually start life as gilled "
               "larvae, like tadpoles, before moving onto land as frogs, toads or salamanders."},
    {"id": "life.mammal_bird",
     "sides": [["mammal", "mammals"], ["bird", "birds"]],
     "answer": "Both are warm-blooded vertebrates, but birds have feathers, beaks with no teeth, "
               "hollow bones and lay hard-shelled eggs, and most can fly. Mammals have hair or fur, "
               "feed their babies milk, and almost all give birth to live young. Bats fly but are "
               "mammals; penguins can't fly but are birds."},
    {"id": "life.fish_mammal",
     "sides": [["fish", "fishes"], ["mammal", "mammals"]],
     "answer": "Fish breathe through gills, are mostly cold-blooded, usually lay eggs and have "
               "scales, and swish their tails side to side. Sea mammals like whales and dolphins "
               "breathe air through lungs, are warm-blooded, give birth to live young that drink "
               "milk, and move their tails up and down. So a whale is a mammal, not a fish."},
    {"id": "life.herbivore_carnivore_omnivore",
     "sides": [["herbivore", "herbivores", "herbivorous", "plant eater", "plant eaters"],
               ["carnivore", "carnivores", "carnivorous", "meat eater", "meat eaters"],
               ["omnivore", "omnivores", "omnivorous"]],
     "answer": "Herbivores eat only plants, like cows, rabbits and deer; carnivores eat mainly other "
               "animals, like lions, sharks and owls; omnivores eat both, like bears, raccoons, "
               "pigs and most people. Teeth give it away: flat grinding molars for plants, sharp "
               "pointed teeth for meat, and a mix of both in omnivores."},
    {"id": "life.predator_prey",
     "sides": [["predator", "predators"], ["prey"]],
     "answer": "Predators are the hunters and prey are the hunted. When a fox catches a rabbit, the "
               "fox is the predator and the rabbit its prey. Lots of animals play both roles: a frog "
               "snaps up insects but gets swallowed by snakes and herons. Predators tend to have "
               "forward-facing eyes for judging distance; prey often have eyes on the sides of the "
               "head to spot danger."},
    {"id": "life.producer_consumer_decomposer",
     "sides": [["producer", "producers"], ["consumer", "consumers"], ["decomposer", "decomposers"]],
     "not": ["economics", "economy", "goods", "market", "markets", "music", "film", "record", "price", "prices"],
     "answer": "Producers make their own food from sunlight, mainly plants and algae. Consumers get "
               "energy by eating other living things: herbivores eat producers, and carnivores eat "
               "other consumers. Decomposers, like bacteria, fungi and earthworms, break down dead "
               "plants and animals and return their nutrients to the soil."},
    {"id": "life.food_chain_web",
     "sides": [["food chain", "food chains"], ["food web", "food webs"]],
     "answer": "A food chain is a single path of who eats whom, like grass to rabbit to fox. A food "
               "web links many food chains in one ecosystem, showing that most animals eat, and are "
               "eaten by, several species. Webs are more realistic: remove one species and you can "
               "trace everything else it affects."},
    {"id": "life.habitat_ecosystem_niche",
     "sides": [["habitat", "habitats"], ["ecosystem", "ecosystems"], ["niche", "niches"],
               ["biome", "biomes"]],
     "answer": "A habitat is the home of a particular species, the place that gives it food, water "
               "and shelter, like a pond for a frog. An ecosystem is the whole community of living "
               "things in an area plus the non-living parts they rely on, like the pond's water, "
               "mud and sunlight. A niche is the role a species plays there, and a biome is a huge "
               "region with a shared climate, like a desert or rainforest."},
    {"id": "life.biotic_abiotic",
     "sides": [["biotic"], ["abiotic"]],
     "answer": "Biotic factors are the living parts of an ecosystem, like plants, animals, fungi and "
               "bacteria, while abiotic factors are the non-living parts, like sunlight, water, "
               "temperature, soil and air. They depend on each other: a forest's trees (biotic) "
               "need rain and sunlight (abiotic) to grow."},
    {"id": "life.photosynthesis_respiration",
     "sides": [["photosynthesis"], ["respiration", "cellular respiration"]],
     "answer": "Photosynthesis uses sunlight to turn carbon dioxide and water into glucose and "
               "oxygen, storing energy; only plants, algae and some bacteria can do it. Cellular "
               "respiration runs the other way, breaking glucose down with oxygen to release "
               "energy, carbon dioxide and water, and it happens in nearly every living cell, "
               "plants included."},
    {"id": "life.respiration_breathing",
     "sides": [["respiration", "cellular respiration"], ["breathing", "breathe"]],
     "answer": "Breathing is moving air in and out of your lungs. Respiration is the chemical process "
               "inside your cells that uses the oxygen you breathe in to release energy from food, "
               "giving off carbon dioxide that you then breathe out. Breathing delivers the oxygen; "
               "respiration is what actually uses it."},
    {"id": "life.aerobic_anaerobic_respiration",
     "sides": [["aerobic"], ["anaerobic"]],
     "also": [["respiration", "bacteria", "cells", "cell", "fermentation"]],
     "answer": "Aerobic respiration uses oxygen to break glucose down completely into carbon dioxide "
               "and water, releasing lots of energy. Anaerobic respiration works without oxygen and "
               "releases much less: in your muscles during a hard sprint it makes lactic acid, and "
               "in yeast it makes alcohol and carbon dioxide, which is how bread rises."},
    {"id": "life.artery_vein_capillary",
     "sides": [["artery", "arteries"], ["vein", "veins"], ["capillary", "capillaries"]],
     "answer": "Arteries carry blood away from the heart under high pressure, so they have thick, "
               "muscular walls. Veins bring blood back to the heart, with thinner walls and valves "
               "that stop it flowing backward. Capillaries are the tiny vessels in between, where "
               "oxygen and nutrients pass into the body's cells."},
    {"id": "life.red_white_blood_cells",
     "sides": [["red blood cell", "red blood cells", "red cell", "red cells", "red", "rbc"],
               ["white blood cell", "white blood cells", "white cell", "white cells", "white", "wbc"]],
     "also": [["blood"]],
     "answer": "Red blood cells carry oxygen from your lungs to the rest of your body using "
               "hemoglobin, an iron-rich protein that makes blood red, and they're by far the most "
               "common. White blood cells are part of the immune system and fight infections by "
               "attacking germs. Platelets, a third type, help blood clot."},
    {"id": "life.tendon_ligament",
     "sides": [["tendon", "tendons"], ["ligament", "ligaments"]],
     "answer": "Tendons connect muscles to bones, so when a muscle contracts it pulls on the bone and "
               "moves it; the Achilles tendon at your heel is the biggest. Ligaments connect bone to "
               "bone and hold joints steady, like the ACL in the knee. Both are tough connective "
               "tissue with a poor blood supply, so they heal slowly."},
    {"id": "life.voluntary_involuntary",
     "sides": [["voluntary"], ["involuntary"]],
     "also": [["muscle", "muscles", "movement", "movements", "action", "actions"]],
     "answer": "Voluntary muscles are the ones you control on purpose, like the skeletal muscles in "
               "your arms and legs. Involuntary muscles work automatically without you thinking "
               "about them, like the smooth muscle in your stomach and blood vessels and the "
               "cardiac muscle of your heart."},
    {"id": "life.small_large_intestine",
     "sides": [["small intestine", "small intestines", "small"],
               ["large intestine", "large intestines", "large", "colon"]],
     "also": [["intestine", "intestines", "bowel", "bowels", "colon", "gut"]],
     "answer": "The small intestine is the long, narrow part, about 6 meters, where most digestion "
               "happens and nutrients are absorbed into the blood. The large intestine is shorter, "
               "about 1.5 meters, but wider; it soaks up water and salts from what's left and forms "
               "the waste into stool."},
    {"id": "life.pollination_fertilization",
     "sides": [["pollination", "pollinate", "pollinated"], ["fertilization", "fertilisation", "fertilize", "fertilized"]],
     "answer": "Pollination is moving pollen from a flower's male part (the anther) to the female "
               "part (the stigma), usually by wind, bees or other animals. Fertilization comes "
               "after, when a sperm cell from the pollen joins the egg inside the ovule, which then "
               "grows into a seed."},
    {"id": "life.monocot_dicot",
     "sides": [["monocot", "monocots", "monocotyledon", "monocotyledons"], ["dicot", "dicots", "dicotyledon", "dicotyledons"]],
     "answer": "Monocots sprout with one seed leaf, have leaves with parallel veins and flower parts "
               "in threes, like grasses, corn, lilies and palms. Dicots sprout with two seed leaves, "
               "have net-like leaf veins and flower parts in fours or fives, like roses, beans, oaks "
               "and sunflowers."},
    {"id": "life.deciduous_evergreen",
     "sides": [["deciduous"], ["evergreen", "evergreens", "coniferous", "conifer", "conifers"]],
     "answer": "Deciduous trees drop all their leaves every autumn and grow new ones in spring, like "
               "maples, oaks and birches. Evergreens keep leaves all year, shedding a few at a time, "
               "like pines, spruces and holly. Many evergreens are conifers, with needles and cones "
               "instead of flowers."},
    {"id": "life.annual_perennial",
     "sides": [["annual", "annuals"], ["perennial", "perennials"], ["biennial", "biennials"]],
     "answer": "Annuals live out their whole life in one growing season, so you replant them every "
               "year, like marigolds, petunias and most vegetables, but they bloom long and bright. "
               "Perennials come back year after year from the same roots, like peonies, lavender "
               "and hostas, though many flower for a shorter spell. Biennials take two years, like "
               "foxgloves and parsley."},
    {"id": "life.fruit_vegetable",
     "sides": [["fruit", "fruits"], ["vegetable", "vegetables", "veggie", "veggies", "veg"]],
     "not": ["eat", "eating", "servings", "serving", "juice", "smoothie", "smoothies", "diet",
             "healthier", "healthy", "kids", "frozen", "fresh", "fly", "flies"],
     "answer": "Botanically, a fruit is the part of a plant that grows from the flower and holds the "
               "seeds, so tomatoes, cucumbers, peppers and pumpkins are all fruits. Vegetables are "
               "the other edible parts: roots like carrots, leaves like lettuce, stems like celery. "
               "Cooks go by taste instead, calling sweet ones fruit and savory ones vegetables."},
    {"id": "life.herb_spice",
     "sides": [["herb", "herbs"], ["spice", "spices"]],
     "answer": "Herbs are the leaves of plants, used fresh or dried, like basil, parsley, mint and "
               "oregano. Spices come from other parts, such as seeds, bark, roots or berries, like "
               "cumin, cinnamon, ginger and black pepper, and they're usually dried and stronger. "
               "Coriander is both: the leaves (cilantro) are an herb and the seeds are a spice."},
    {"id": "life.complete_incomplete_metamorphosis",
     "sides": [["complete"], ["incomplete"]],
     "also": [["metamorphosis"]],
     "answer": "Complete metamorphosis has four stages, egg, larva, pupa and adult, and the young "
               "look nothing like the adults, as when a caterpillar becomes a butterfly. Incomplete "
               "metamorphosis has three, egg, nymph and adult, and the nymphs look like small "
               "wingless adults that molt as they grow, like grasshoppers and dragonflies."},
    {"id": "animals.butterfly_moth",
     "sides": [["butterfly", "butterflies"], ["moth", "moths"]],
     "answer": "Butterflies usually fly by day, have slim bodies and thin antennae with little clubs "
               "on the ends, and rest with their wings folded upright. Moths mostly fly at night, "
               "have plumper, furry bodies and feathery or tapered antennae, and rest with their "
               "wings spread flat or tented. Moth caterpillars spin silk cocoons; butterflies form "
               "a bare chrysalis."},
    {"id": "animals.frog_toad",
     "sides": [["frog", "frogs"], ["toad", "toads"]],
     "answer": "Frogs have smooth, moist skin and long back legs for big leaps, and they usually "
               "stay near water. Toads have dry, bumpy skin and shorter legs for hopping or "
               "walking, so they can live in drier spots like gardens; they also have glands "
               "behind their eyes that ooze a bitter poison. Scientifically, toads are a kind of "
               "frog."},
    {"id": "animals.alligator_crocodile",
     "sides": [["alligator", "alligators", "gator", "gators"], ["crocodile", "crocodiles", "croc", "crocs"]],
     "answer": "The quickest tell is the snout: alligators have a wide, U-shaped snout, crocodiles a "
               "narrower, V-shaped one. When a crocodile closes its mouth, its lower teeth still "
               "show; an alligator's mostly hide. Alligators prefer fresh water and live mainly in "
               "the US and China, while crocodiles handle salt water and live in the tropics "
               "worldwide."},
    {"id": "animals.turtle_tortoise",
     "sides": [["turtle", "turtles"], ["tortoise", "tortoises"], ["terrapin", "terrapins"]],
     "answer": "Tortoises live only on land and have heavy, dome-shaped shells and stumpy, "
               "elephant-like legs. Most turtles spend much of their lives in water, with flatter, "
               "streamlined shells and webbed feet or flippers. Terrapins live in fresh or brackish "
               "water and bask on land. All tortoises are turtles, but not all turtles are "
               "tortoises."},
    {"id": "animals.rabbit_hare",
     "sides": [["rabbit", "rabbits", "bunny", "bunnies"], ["hare", "hares"]],
     "answer": "Hares are bigger, with longer ears and powerful back legs for outrunning predators, "
               "and they live in shallow nests above ground. Rabbits are smaller and live in "
               "underground burrows. Baby hares are born furry with their eyes open and can hop "
               "within hours, while baby rabbits are born hairless and blind."},
    {"id": "animals.shark_dolphin",
     "sides": [["shark", "sharks"], ["dolphin", "dolphins", "porpoise", "porpoises"]],
     "answer": "Sharks are fish: they breathe through gills, have skeletons of cartilage and swish "
               "their tails side to side. Dolphins are mammals: they breathe air through a "
               "blowhole, are warm-blooded, nurse their babies with milk, have bony skeletons and "
               "beat their tails up and down."},
    {"id": "animals.bee_wasp",
     "sides": [["bee", "bees", "honeybee", "honeybees", "bumblebee", "bumblebees"], ["wasp", "wasps", "hornet", "hornets", "yellow jacket", "yellow jackets"]],
     "answer": "Bees are fuzzy and stout, feed on nectar and pollen, and are vital pollinators; a "
               "honeybee usually stings only once because its barbed stinger stays in your skin. "
               "Wasps are smooth and slim with a pinched waist, hunt other insects, love sugary "
               "picnic food, and can sting again and again, so they tend to be more aggressive."},
    {"id": "animals.insect_spider",
     "sides": [["insect", "insects", "bug", "bugs"], ["spider", "spiders", "arachnid", "arachnids"]],
     "answer": "Insects have six legs, three body parts (head, thorax and abdomen), antennae, and "
               "often wings. Spiders are arachnids, not insects: they have eight legs, two body "
               "parts, no antennae and no wings, and most spin silk. Ticks, mites and scorpions "
               "are arachnids too."},
    {"id": "animals.cheetah_leopard_jaguar",
     "sides": [["cheetah", "cheetahs"], ["leopard", "leopards"], ["jaguar", "jaguars"]],
     "not": ["car", "cars"],
     "answer": "Cheetahs have solid round spots, a slim, long-legged build and black 'tear lines' "
               "from their eyes; they're the fastest land animal, up to about 110 km/h (70 mph). "
               "Leopards have rosette-shaped spots, a stockier body and are strong climbers that "
               "haul prey into trees. Jaguars live in the Americas, are the heaviest of the three "
               "and have rosettes with spots inside."},
    {"id": "animals.lion_tiger",
     "sides": [["lion", "lions"], ["tiger", "tigers"]],
     "answer": "Lions are the social big cats, living in prides on African grasslands, with tawny "
               "coats and manes on the males. Tigers are bigger, live alone in Asian forests and "
               "grasslands, have striped coats, and unlike most cats love swimming. A tiger usually "
               "outweighs a lion by 50 kg or more."},
    {"id": "animals.monkey_ape",
     "sides": [["monkey", "monkeys"], ["ape", "apes"]],
     "answer": "The quickest tell is the tail: most monkeys have one, apes don't. Apes, meaning "
               "gorillas, chimpanzees, bonobos, orangutans and gibbons, are also generally bigger "
               "with larger brains and can swing arm over arm through trees. Monkeys, like baboons "
               "and capuchins, usually run along branches on all fours."},
    {"id": "animals.seal_sea_lion",
     "sides": [["seal", "seals"], ["sea lion", "sea lions"]],
     "answer": "Sea lions have small external ear flaps and big front flippers they use to 'walk' "
               "on land, and they're loud, barking animals. Seals have just ear holes and short "
               "flippers, so they wriggle along on their bellies out of the water. The performers "
               "in aquarium shows are usually sea lions."},
    {"id": "animals.wolf_dog",
     "sides": [["wolf", "wolves"], ["dog", "dogs"]],
     "answer": "Dogs descend from wolves and are still closely related, but thousands of years "
               "living with people changed them: dogs are generally smaller, with shorter snouts, "
               "floppier ears and far more variety in size and coat. Wolves are wild pack hunters "
               "that avoid humans, while dogs are bred to read and bond with people."},
    {"id": "animals.horse_pony",
     "sides": [["horse", "horses"], ["pony", "ponies"]],
     "answer": "A pony isn't a baby horse (that's a foal) but a small type of horse, under 14.2 hands "
               "(about 147 cm) at the shoulder. Ponies also tend to have thicker manes, tails and "
               "coats, shorter legs and wider bodies, and a reputation for being hardy and clever."},
    {"id": "animals.donkey_mule",
     "sides": [["donkey", "donkeys"], ["mule", "mules"]],
     "answer": "A mule is the offspring of a male donkey and a female horse, so it gets a horse's "
               "size and strength with a donkey's long ears, sure feet and stamina, and it's "
               "almost always unable to breed. A donkey is its own species: smaller, famously "
               "cautious and very hardy."},
    {"id": "animals.octopus_squid",
     "sides": [["octopus", "octopuses", "octopi"], ["squid", "squids", "cuttlefish"]],
     "answer": "Octopuses have eight arms and a soft, rounded body with no inner shell, and they "
               "mostly live alone on the seabed, hiding in dens. Squid have eight arms plus two "
               "longer feeding tentacles, a torpedo-shaped body with fins and a stiff inner 'pen', "
               "and they swim in open water, often in groups."},
    {"id": "animals.crow_raven",
     "sides": [["crow", "crows"], ["raven", "ravens"]],
     "answer": "Ravens are noticeably bigger than crows, with shaggy throat feathers, heavier beaks "
               "and wedge-shaped tails, and they give a deep, croaking call. Crows have fan-shaped "
               "tails, a classic 'caw', and are more common in towns. Ravens usually travel in "
               "pairs, crows in bigger groups."},
    {"id": "animals.domestic_wild",
     "sides": [["domesticated", "domestic", "tame", "tamed", "pet", "pets", "farm animals"],
               ["wild", "wildlife", "wild animals", "untamed"]],
     "also": [["animal", "animals", "pet", "pets", "species", "cat", "cats", "dog", "dogs", "creatures"]],
     "answer": "Domesticated animals have been bred by people over thousands of years to live and work "
               "with us, so their bodies and behavior changed, like dogs from wolves, cows, sheep and "
               "chickens. Wild animals live on their own in nature without human care, like lions, "
               "deer and eagles; even a wild animal raised by people stays wild by instinct, which "
               "is why tame isn't the same as domesticated."},
    {"id": "animals.hibernation_migration",
     "sides": [["hibernation", "hibernate", "hibernating"], ["migration", "migrate", "migrating"]],
     "answer": "Hibernation means staying put and dropping into a deep, sleep-like state through "
               "winter, with slowed heartbeat and breathing, like bats, groundhogs and dormice. "
               "Migration means traveling somewhere warmer or with more food and returning later, "
               "like geese, monarch butterflies and humpback whales. Both help animals survive a "
               "harsh season."},
    {"id": "animals.instinct_learned",
     "sides": [["instinct", "instincts", "instinctive", "innate", "inborn", "inherited behavior"],
               ["learned", "learnt", "learned behavior", "learned behaviors"]],
     "also": [["behavior", "behaviors", "behaviour", "behaviours", "instinct", "instincts"]],
     "answer": "Instincts are behaviors an animal is born able to do without being taught, like a "
               "spider spinning a web, a baby turtle heading for the sea, or a newborn suckling. "
               "Learned behaviors come from experience or teaching, like a dog learning to sit or "
               "young chimps watching adults use sticks to fish for termites."},
    {"id": "animals.structural_behavioral_adaptation",
     "sides": [["structural", "physical"], ["behavioral", "behavioural"]],
     "also": [["adaptation", "adaptations"]],
     "answer": "Structural (physical) adaptations are body features that help an animal survive, "
               "like a polar bear's thick fur or a duck's webbed feet. Behavioral adaptations are "
               "things the animal does, like birds flying south for winter, bears hibernating or "
               "wolves hunting in packs."},
    {"id": "animals.endangered_extinct",
     "sides": [["endangered"], ["extinct"], ["threatened", "vulnerable"]],
     "answer": "An endangered species still exists but is at serious risk of dying out, like tigers "
               "and mountain gorillas. An extinct species is gone for good, with no living members, "
               "like the dodo or the dinosaurs. Threatened or vulnerable species are a step below "
               "endangered: declining and likely to become endangered without protection."},
    {"id": "life.natural_artificial_selection",
     "sides": [["natural selection", "natural"], ["artificial selection", "artificial", "selective breeding"]],
     "also": [["selection", "breeding"]],
     "answer": "In natural selection the environment decides which individuals survive and "
               "breed, so helpful traits spread over generations, like dark moths thriving on "
               "sooty trees. In artificial selection people pick which plants or animals breed for "
               "traits they want, which is how we got dog breeds from wolves and corn from a wild "
               "grass."},
    {"id": "animals.warm_cold_blooded",
     "sides": [["warm blooded", "endotherm", "endotherms", "endothermic"],
               ["cold blooded", "ectotherm", "ectotherms", "ectothermic"]],
     "answer": "Warm-blooded animals, mammals and birds, make their own body heat and keep a steady "
               "temperature in any weather, but they need lots of food to do it. Cold-blooded "
               "animals, like reptiles, amphibians and most fish, take their heat from their "
               "surroundings, so they bask in the sun and slow down in the cold, but they can go a "
               "long time between meals."},
    {"id": "animals.mimicry_camouflage",
     "sides": [["mimicry", "mimic", "mimics", "mimicking"], ["camouflage", "camouflaged", "camouflaging"]],
     "answer": "Camouflage helps an animal blend into its surroundings so it isn't noticed at all, "
               "like a stick insect on a twig or an arctic hare turning white in winter. Mimicry "
               "means looking like another animal or object to fool others: harmless hoverflies "
               "copy the stripes of stinging wasps, and the viceroy butterfly resembles the "
               "bad-tasting monarch."},
    {"id": "plants.xylem_phloem",
     "sides": [["xylem"], ["phloem"]],
     "answer": "Both are a plant's transport tubes. Xylem carries water and dissolved minerals up "
               "from the roots to the leaves, only upward, and its cells are dead and woody. Phloem "
               "carries the sugars made in the leaves to wherever the plant needs them, up or down, "
               "including roots and fruits, through living cells. A memory trick: phloem moves "
               "food."},
    {"id": "plants.stamen_pistil",
     "sides": [["stamen", "stamens", "anther", "anthers"], ["pistil", "pistils", "carpel", "carpels", "stigma"]],
     "answer": "The stamen is a flower's male part: a thin filament topped by an anther that makes "
               "pollen. The pistil (or carpel) is the female part in the center: a sticky stigma "
               "that catches pollen, a style below it, and an ovary holding ovules that become "
               "seeds after fertilization. Many flowers have both."},
    {"id": "plants.seed_spore",
     "sides": [["seed", "seeds"], ["spore", "spores"]],
     "answer": "A seed is made by flowering plants and conifers after fertilization; it holds a tiny "
               "embryo plant plus a food store inside a protective coat, like a bean or acorn. A "
               "spore is a single cell, far smaller, made by ferns, mosses and fungi, with no embryo "
               "or food supply, so most land in the wrong place and never grow."},
    {"id": "body.muscle_types",
     "sides": [["skeletal", "skeletal muscle", "skeletal muscles"], ["smooth", "smooth muscle", "smooth muscles"],
               ["cardiac", "cardiac muscle", "heart muscle"]],
     "also": [["muscle", "muscles", "muscular"]],
     "answer": "Skeletal muscle is attached to bones and moves your body on command, like your biceps "
               "and leg muscles; it's striped and tires out. Smooth muscle lines organs like the "
               "stomach, intestines and blood vessels and works automatically. Cardiac muscle is "
               "found only in the heart: it's involuntary too and contracts nonstop without tiring."},
    {"id": "body.esophagus_trachea",
     "sides": [["esophagus", "oesophagus", "food pipe", "gullet"], ["trachea", "windpipe", "wind pipe"]],
     "answer": "The esophagus (food pipe) carries food and drink from your throat down to your "
               "stomach. The trachea (windpipe) carries air down to your lungs and sits in front of "
               "the esophagus. When you swallow, a little flap called the epiglottis covers the "
               "trachea so food goes the right way; 'going down the wrong pipe' is when it doesn't."},
    {"id": "body.antibody_antigen",
     "sides": [["antibody", "antibodies"], ["antigen", "antigens"]],
     "answer": "An antigen is a marker on a germ or foreign substance that the immune system "
               "recognizes as an intruder, like a protein on a virus's surface. An antibody is the "
               "Y-shaped protein your body makes in response, which locks onto that specific "
               "antigen and flags the invader for destruction. Vaccines work by showing your body "
               "the antigen safely."},
    {"id": "health.vaccine_antibiotic",
     "sides": [["vaccine", "vaccines", "vaccination", "vaccinations", "immunization"], ["antibiotic", "antibiotics"]],
     "answer": "A vaccine prevents disease before you catch it, by training your immune system to "
               "recognize a germ, and it works against both viruses (like flu or measles) and some "
               "bacteria. An antibiotic treats an infection you already have, and only bacterial "
               "ones, like strep throat; it does nothing against colds or flu."},
    {"id": "ecology.consumer_levels",
     "sides": [["primary consumer", "primary consumers", "primary"], ["secondary consumer", "secondary consumers",
                                                                       "secondary"],
               ["tertiary consumer", "tertiary consumers", "tertiary"], ["apex predator", "apex predators"]],
     "also": [["consumer", "consumers", "food chain", "food web", "predator", "predators"]],
     "answer": "Primary consumers eat producers (plants or algae), so they're herbivores like "
               "rabbits, caterpillars and zooplankton. Secondary consumers eat primary consumers, "
               "like a snake eating a mouse. Tertiary consumers eat secondary consumers, like a hawk "
               "eating the snake. The animal at the very top that nothing hunts is the apex "
               "predator."},
    {"id": "ecology.terrestrial_aquatic",
     "sides": [["terrestrial", "land", "land based"], ["aquatic", "water", "marine", "freshwater"]],
     "also": [["ecosystem", "ecosystems", "habitat", "habitats", "biome", "biomes", "animals", "plants"]],
     "not": ["aquarium", "tank", "fish tank"],
     "answer": "Terrestrial ecosystems are on land, like forests, grasslands, deserts and tundra, "
               "shaped mainly by temperature and rainfall. Aquatic ecosystems are in water: "
               "freshwater ones like lakes, rivers and wetlands, and marine ones like oceans, coral "
               "reefs and estuaries, shaped by depth, light, salt and currents."},
    {"id": "ecology.tundra_taiga",
     "sides": [["tundra"], ["taiga", "boreal forest", "boreal"]],
     "answer": "The tundra is the treeless far north (and high mountains): frozen subsoil called "
               "permafrost stops trees from rooting, so only mosses, lichens, grasses and small "
               "shrubs grow. Just south of it lies the taiga, or boreal forest, the world's largest "
               "land biome, packed with conifers like spruce, pine and fir, with long, snowy winters."},
    {"id": "ecology.rainforest_desert",
     "sides": [["rainforest", "rainforests", "rain forest", "jungle"], ["desert", "deserts"], ["savanna", "savannah",
                                                                                              "grassland", "grasslands"]],
     "answer": "Tropical rainforests get over 2,000 mm (80 inches) of rain a year and stay warm and "
               "humid, so they're packed with life: more than half of all land species. Deserts get "
               "under 250 mm (10 inches), so plants and animals there are built to save water, like "
               "cacti and camels. Savannas sit in between: grassland with scattered trees and a long "
               "dry season."},
    {"id": "genetics.selective_breeding_engineering",
     "sides": [["selective breeding", "artificial selection", "breeding"], ["genetic engineering", "genetic modification",
                                                                             "gmo", "gmos", "gene editing", "crispr"]],
     "answer": "Selective breeding picks parents with traits you want and breeds them over many "
               "generations, which is how we got dog breeds and modern corn; it only reshuffles "
               "genes the species already has. Genetic engineering changes DNA directly in a lab, "
               "and can add a gene from another species, like pest-resistant Bt corn, in a single "
               "generation."},
    {"id": "genetics.clone_twin",
     "sides": [["clone", "clones", "cloning"], ["identical twin", "identical twins", "twin", "twins"]],
     "answer": "Identical twins form naturally when one fertilized egg splits in two, so they share "
               "their DNA and are born together. A clone is made in a lab from one individual's DNA, "
               "like Dolly the sheep, so it's genetically identical to its 'parent' but born later, "
               "a bit like a twin delayed by years. Neither is a perfect copy: environment shapes "
               "both."},
    {"id": "body.inhale_exhale",
     "sides": [["inhale", "inhaling", "inhalation", "breathing in"], ["exhale", "exhaling", "exhalation", "breathing out"]],
     "answer": "When you inhale, your diaphragm tightens and moves down and your ribs lift, making "
               "your chest bigger so air rushes into the lungs, bringing in oxygen. When you exhale, "
               "the diaphragm relaxes back up and the chest gets smaller, pushing out air with extra "
               "carbon dioxide. Quiet exhaling needs no effort at all."},
]
