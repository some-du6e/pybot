"""Life science terms: cells and genetics, plants, animal groups, ecosystems and food chains,
adaptation and behavior, and life cycles."""

_ECO = ["food", "chain", "chains", "web", "ecosystem", "ecosystems", "energy", "plants", "plant", "animals", "nature",
        "ecology", "consumer", "consumers", "producer", "producers", "decomposer", "decomposers", "science", "biology",
        "sun", "sunlight", "organisms", "school"]
_ECO_COMMUNITY = ["ecosystem", "ecosystems", "ecology", "species", "organisms", "habitat", "populations", "biology",
                  "animals", "plants", "nature"]

TERMS = [
    # cells and genetics
    {"term": "cell", "sense": ["biology", "living", "body", "organism", "organisms", "life", "plant", "animal",
                               "membrane", "nucleus", "science", "smallest", "tissue", "cells", "unit"],
     "def": "A cell is the smallest living unit of life, the building block every plant, animal and person is made "
            "of. Each has a thin membrane around it, and most have a nucleus holding their DNA; your body contains "
            "around 30 trillion of them."},
    {"term": "nucleus", "aka": ["cell nucleus", "nuclei"], "no_plural": True,
     "def": "The nucleus is the control center of a cell. It holds the cell's DNA, the instructions for how it grows, "
            "works and divides, inside a membrane of its own; plant and animal cells have one, but bacteria don't."},
    {"term": "organism",
     "def": "An organism is any single living thing, such as a plant, an animal, a fungus or a bacterium. Some, like "
            "bacteria, are just one cell, while a person is made of trillions working together."},
    {"term": "tissue", "sense": ["cells", "body", "organ", "organs", "biology", "muscle", "science", "plant"],
     "def": "In biology, a tissue is a group of similar cells working together to do one job. Muscle tissue moves your "
            "body and nerve tissue carries signals, and different tissues combine to form organs like the heart."},
    {"term": "organ", "sense": ["body", "heart", "lungs", "organs", "tissue", "tissues", "biology", "human",
                                "liver", "skin", "science", "brain", "system"],
     "def": "An organ is a part of the body made of different tissues working together to do a specific job. The "
            "heart pumps blood, the lungs take in oxygen and the brain controls everything; the skin is the largest "
            "organ of all."},
    {"term": "dna", "aka": ["deoxyribonucleic acid"],
     "def": "DNA (deoxyribonucleic acid) is the molecule inside nearly every cell that carries the instructions for how "
            "a living thing grows and works. It's shaped like a twisted ladder called a double helix, and you get "
            "half of yours from each parent, which is why you share traits with them."},
    {"term": "gene",
     "def": "A gene is a short section of DNA that carries the instructions for one trait or protein, such as eye "
            "color or blood type. Humans have about 20,000 genes, and you inherit one copy of each from each parent."},
    {"term": "chromosome",
     "def": "A chromosome is a tightly coiled bundle of DNA inside a cell's nucleus. Humans have 46, in 23 pairs, with "
            "one of each pair coming from each parent; the X and Y chromosomes decide biological sex."},
    {"term": "heredity", "aka": ["inheritance", "genetic inheritance"],
     "def": "Heredity is how traits get handed down from parents to offspring through genes. It explains why kids "
            "often have a parent's eye color, hair texture or height, and why kittens resemble their mother."},
    {"term": "genetics",
     "def": "Genetics is the science of genes and heredity, how traits pass from parents to offspring and why living "
            "things vary. Gregor Mendel founded it in the 1860s by studying how pea plants passed on traits like "
            "flower color."},
    {"term": "trait",
     "def": "A trait is a characteristic of a living thing, like eye color, height or a flower's petal color. "
            "Inherited traits are passed down through genes, while learned traits, like riding a bike, come from "
            "experience."},
    {"term": "inherited trait", "aka": ["inherited traits", "genetic trait"],
     "def": "An inherited trait is a characteristic passed from parents to offspring through genes, such as eye color, "
            "freckles, dimples or a dog's coat color. It's different from a learned behavior, like speaking a "
            "language."},
    {"term": "dominant trait", "aka": ["dominant gene", "dominant allele"],
     "def": "A dominant trait shows up whenever an organism has at least one copy of the gene for it. Brown eyes are "
            "usually dominant over blue, so a child with one brown-eye gene and one blue-eye gene will typically have "
            "brown eyes."},
    {"term": "recessive trait", "aka": ["recessive gene", "recessive allele"],
     "def": "A recessive trait only shows up when an organism inherits two copies of the gene for it, one from each "
            "parent. Blue eyes and red hair are classic examples, which is why two brown-eyed parents can sometimes "
            "have a blue-eyed child."},
    {"term": "mutation",
     "def": "A mutation is a change in a living thing's DNA. Most are harmless, some cause disease, and a few turn out "
            "helpful and spread through a species over generations, which is part of how evolution works."},
    {"term": "evolution",
     "def": "Evolution is the way living things change over many generations as helpful inherited traits become more "
            "common. Charles Darwin explained it through natural selection, and it's why whales, bats and humans all "
            "share a distant mammal ancestor."},
    {"term": "natural selection",
     "def": "Natural selection is the process where living things with traits that suit their environment survive and "
            "have more young, so those traits become more common. Moths with darker wings, for example, spread in "
            "sooty industrial cities where birds couldn't spot them easily."},
    {"term": "species",
     "def": "A species is a group of living things that are alike and can breed together to have young that can also "
            "breed. Lions are one species and tigers another; scientists have named about 1.5 million animal species "
            "so far."},
    {"term": "bacteria", "aka": ["bacterium"], "no_plural": True,
     "def": "Bacteria are tiny single-celled organisms, far too small to see without a microscope, that live almost "
            "everywhere, including inside you. Most are harmless or helpful, like the ones that digest food in your "
            "gut, but some cause illnesses like strep throat."},
    {"term": "virus",
     "sense": ["sick", "illness", "disease", "cold", "flu", "infection", "germs", "body", "cells", "health",
               "biology", "vaccine", "spread", "science", "doctor"],
     "def": "A virus is a tiny germ, much smaller than bacteria, that can only multiply by getting inside a living "
            "cell and hijacking it. Colds, flu and chickenpox are caused by viruses, and antibiotics don't work on "
            "them."},
    {"term": "fungus", "aka": ["fungi"], "no_plural": True,
     "def": "A fungus is a living thing, neither plant nor animal, that gets food by breaking down other material. "
            "Mushrooms, mold and yeast are fungi; they're key decomposers, and yeast makes bread rise."},
    {"term": "microscope",
     "def": "A microscope is an instrument that uses lenses to magnify tiny things, like cells or bacteria, so you can "
            "see them. A school light microscope magnifies up to about 400 to 1,000 times."},
    # plants
    {"term": "photosynthesis",
     "def": "Photosynthesis is how plants make their own food. Using the green pigment chlorophyll in their leaves, "
            "they capture sunlight and turn water and carbon dioxide into sugar for energy, releasing oxygen as a "
            "by-product, the oxygen we breathe."},
    {"term": "chlorophyll",
     "def": "Chlorophyll is the green pigment in plants that captures sunlight for photosynthesis. It's why leaves are "
            "green; in autumn it breaks down, revealing the yellow and orange pigments underneath."},
    {"term": "plant cell",
     "def": "A plant cell is the basic unit of a plant. Like animal cells it has a nucleus and membrane, but it also "
            "has a stiff cell wall, chloroplasts for photosynthesis and a large vacuole that stores water."},
    {"term": "root", "aka": ["roots"], "no_plural": True,
     "sense": ["plant", "plants", "tree", "trees", "soil", "water", "grow", "parts", "flower", "seed", "stem"],
     "def": "Roots are the part of a plant that grows underground. They anchor the plant in the soil and soak up water "
            "and nutrients; carrots and beets are roots we eat."},
    {"term": "stem", "sense": ["plant", "plants", "flower", "flowers", "leaves", "roots", "parts", "tree", "water"],
     "def": "The stem is the part of a plant that holds it up and carries water and nutrients from the roots to the "
            "leaves and flowers, and food made in the leaves back down. A tree trunk is a giant woody stem."},
    {"term": "leaf", "aka": ["leaves"], "no_plural": True,
     "sense": ["plant", "plants", "tree", "trees", "photosynthesis", "green", "parts", "sunlight", "food"],
     "def": "A leaf is the part of a plant that makes food through photosynthesis. Its flat, green surface catches "
            "sunlight, and tiny pores on the underside let carbon dioxide in and oxygen and water vapor out."},
    {"term": "parts of a plant", "aka": ["plant parts", "parts of plants", "main parts of a plant",
                                         "parts of the plant"],
     "def": "The main parts of a plant are the roots (anchor it and soak up water), the stem (holds it up and carries "
            "water), the leaves (make food by photosynthesis), and the flowers, which make seeds that grow into new "
            "plants."},
    {"term": "flower", "sense": ["plant", "plants", "parts", "pollen", "pollination", "seeds", "seed", "petals",
                                 "science", "biology", "bees"],
     "def": "A flower is the part of a plant that makes seeds. Its bright petals and scent attract bees, butterflies "
            "and birds, which carry pollen from flower to flower so seeds can form."},
    {"term": "seed",
     "def": "A seed is a tiny package that can grow into a new plant. It holds a baby plant (the embryo) and a store "
            "of food inside a protective coat, and it sprouts when it gets water, warmth and air."},
    {"term": "germination",
     "def": "Germination is when a seed starts to grow into a new plant. Given water, warmth and air, the seed swells, "
            "splits its coat and sends a root down and a shoot up toward the light."},
    {"term": "pollination",
     "def": "Pollination is when pollen moves from the male part of a flower (the stamen) to the female part (the "
            "pistil), so the plant can make seeds. Bees, butterflies, birds, bats and the wind are the main "
            "pollinators."},
    {"term": "pollen",
     "def": "Pollen is the fine, powdery dust made by the male parts of flowers. When it reaches another flower of the "
            "same kind, it fertilizes it so seeds can grow; it's also what triggers hay fever in spring."},
    {"term": "pollinator",
     "def": "A pollinator is an animal that carries pollen from flower to flower as it feeds, helping plants make "
            "seeds and fruit. Bees are the most important, along with butterflies, moths, hummingbirds and bats."},
    {"term": "stamen",
     "def": "The stamen is the male part of a flower. It has a thin stalk (the filament) topped by the anther, which "
            "makes pollen."},
    {"term": "pistil",
     "def": "The pistil is the female part of a flower, in its center. It has a sticky top (the stigma) that catches "
            "pollen, a stalk (the style) and an ovary at the bottom where seeds form."},
    {"term": "nectar",
     "def": "Nectar is the sweet, sugary liquid flowers make to attract pollinators like bees, butterflies and "
            "hummingbirds. Bees turn it into honey."},
    {"term": "deciduous", "aka": ["deciduous tree", "deciduous trees", "deciduous plant"], "no_plural": True,
     "def": "Deciduous trees, like oaks, maples and birches, lose their leaves every autumn and grow new ones in "
            "spring. Dropping their leaves helps them save water and survive the cold winter."},
    {"term": "evergreen", "aka": ["evergreen tree", "evergreen trees", "evergreens"], "no_plural": True,
     "def": "An evergreen is a plant that keeps its green leaves all year round, like pine, spruce, fir and holly. "
            "Many have needle-like leaves with a waxy coating that helps them survive winter."},
    {"term": "conifer", "aka": ["coniferous tree", "coniferous"],
     "def": "A conifer is a tree that makes its seeds in cones, like pine, spruce, fir and cedar. Most are evergreens "
            "with needle-shaped leaves."},
    {"term": "perennial", "aka": ["perennial plant"],
     "def": "A perennial is a plant that lives for more than two years and comes back every season, like tulips, "
            "lavender and most trees. Annuals, by contrast, grow, flower and die in a single year."},
    {"term": "annual plant", "aka": ["annual", "annuals"],
     "sense": ["plant", "plants", "flower", "flowers", "garden", "gardening", "perennial", "perennials", "seed"],
     "def": "An annual is a plant that completes its whole life cycle, from seed to flower to seed, in one growing "
            "season and then dies, like sunflowers, marigolds and most vegetables."},
    {"term": "spore",
     "def": "A spore is a tiny cell that some living things, such as ferns, mosses, mushrooms and molds, use to "
            "reproduce instead of seeds. Spores are carried by wind or water and grow into new organisms."},
    # animal groups
    {"term": "vertebrate",
     "def": "A vertebrate is an animal with a backbone. There are five main groups: mammals, birds, reptiles, "
            "amphibians and fish, from tiny frogs to blue whales."},
    {"term": "invertebrate",
     "def": "An invertebrate is an animal without a backbone. About 97% of all animal species are invertebrates, "
            "including insects, spiders, worms, snails, jellyfish and octopuses."},
    {"term": "mammal",
     "def": "A mammal is a warm-blooded animal with a backbone that has hair or fur and feeds its babies milk. Dogs, "
            "whales, bats and humans are mammals, and most give birth to live young."},
    {"term": "reptile",
     "def": "A reptile is a cold-blooded animal with a backbone and dry, scaly skin, and most lay eggs on land. "
            "Snakes, lizards, turtles and crocodiles are reptiles, and they bask in the sun to warm up."},
    {"term": "amphibian",
     "def": "An amphibian is a cold-blooded animal that usually starts life in water breathing with gills and then "
            "lives on land with lungs as an adult. Frogs, toads, salamanders and newts are amphibians, and most have "
            "moist skin they can breathe through."},
    {"term": "bird", "sense": ["animal", "animals", "feathers", "group", "groups", "vertebrate", "science", "beak",
                               "classify", "class", "mammal", "reptile"],
     "def": "A bird is a warm-blooded animal with feathers, wings, a beak and a backbone that lays hard-shelled eggs. "
            "Most can fly, but some, like penguins and ostriches, can't."},
    {"term": "insect",
     "def": "An insect is a small invertebrate with six legs and a body in three parts: head, thorax and abdomen. Most "
            "have antennae and wings; ants, bees, beetles and butterflies are insects, and spiders are not."},
    {"term": "arachnid",
     "def": "An arachnid is an invertebrate with eight legs and a body in two parts, like spiders, scorpions, ticks "
            "and mites. Unlike insects, they have no antennae or wings."},
    {"term": "crustacean",
     "def": "A crustacean is an invertebrate with a hard outer shell, jointed legs and two pairs of antennae, and most "
            "live in water. Crabs, lobsters, shrimp and barnacles are crustaceans, and so are land-dwelling "
            "woodlice."},
    {"term": "marsupial",
     "def": "A marsupial is a mammal whose babies are born tiny and keep growing in a pouch on their mother's belly. "
            "Kangaroos, koalas, wombats and opossums are marsupials."},
    {"term": "primate",
     "def": "A primate is a mammal with grasping hands, forward-facing eyes and a large brain. Monkeys, apes such as "
            "chimpanzees and gorillas, lemurs and humans are all primates."},
    {"term": "rodent",
     "def": "A rodent is a mammal with front teeth that never stop growing, so it gnaws to keep them short. Mice, "
            "rats, squirrels, hamsters and beavers are rodents, the largest group of mammals."},
    {"term": "cold blooded", "aka": ["cold-blooded", "cold blooded animal", "cold blooded animals", "ectotherm"],
     "def": "Cold-blooded animals, like reptiles, amphibians and most fish, can't make their own body heat, so their "
            "temperature follows their surroundings. That's why lizards bask in the sun to warm up and slow down in "
            "the cold."},
    {"term": "warm blooded", "aka": ["warm-blooded", "warm blooded animal", "warm blooded animals", "endotherm"],
     "def": "Warm-blooded animals, mainly mammals and birds, make their own body heat and keep a steady temperature "
            "whatever the weather. Fur, feathers, fat and shivering help them stay warm."},
    {"term": "herbivore",
     "def": "A herbivore is an animal that eats only plants. Cows, deer, rabbits, elephants and giraffes are "
            "herbivores, and many have flat teeth for grinding leaves and grass."},
    {"term": "carnivore",
     "def": "A carnivore is an animal that eats mainly other animals. Lions, wolves, sharks, eagles and snakes are "
            "carnivores, and many have sharp teeth or claws for catching prey."},
    {"term": "omnivore",
     "def": "An omnivore is an animal that eats both plants and animals. Bears, raccoons, pigs, chickens and most "
            "humans are omnivores."},
    {"term": "predator",
     "def": "A predator is a hunter: an animal that catches and kills other animals for food. Lions chasing zebras, "
            "owls swooping on mice and sharks after fish are predators, and they keep prey populations in balance."},
    {"term": "prey",
     "def": "Prey is an animal that is hunted and eaten by another animal. Rabbits are prey for foxes and hawks, and "
            "many prey animals rely on speed, camouflage or living in herds to stay safe."},
    {"term": "scavenger",
     "def": "A scavenger is an animal that feeds on dead animals or leftovers instead of hunting. Vultures, hyenas, "
            "crows and crabs are scavengers, and they help clean up ecosystems."},
    # ecosystems and food chains
    {"term": "ecosystem",
     "def": "An ecosystem is a community of living things, like plants, animals and microbes, interacting with each "
            "other and their non-living surroundings, such as water, soil, air and sunlight. A pond, a forest and a "
            "coral reef are all ecosystems."},
    {"term": "types of ecosystems", "aka": ["kinds of ecosystems", "main types of ecosystems", "ecosystem types"],
     "def": "Ecosystems fall into two big groups: land ecosystems, such as forests, grasslands, deserts and tundra, "
            "and water ecosystems, such as oceans, coral reefs, rivers, lakes and wetlands."},
    {"term": "habitat",
     "def": "A habitat is the natural home where a plant or animal lives and finds the food, water and shelter it "
            "needs. A polar bear's habitat is the Arctic sea ice, and a cactus's habitat is the desert."},
    {"term": "biome",
     "def": "A biome is a large region of Earth with a particular climate and the plants and animals suited to it. "
            "Major biomes include tropical rainforest, desert, grassland, tundra, taiga and temperate forest."},
    {"term": "niche", "sense": ["ecosystem", "ecology", "species", "habitat", "animal", "animals", "role", "organism",
                                "biology", "science", "nature"],
     "def": "In ecology, a niche is an organism's role in its ecosystem: what it eats, what eats it, and how it uses "
            "its habitat. Woodpeckers, for example, fill the niche of eating insects that live inside tree bark."},
    {"term": "biodiversity",
     "def": "Biodiversity is the variety of all life in a place: the different plants, animals, fungi and microbes and "
            "the ecosystems they form. Rainforests and coral reefs have some of the highest biodiversity on Earth, "
            "and high biodiversity makes ecosystems more resilient."},
    {"term": "food chain",
     "def": "A food chain shows how energy passes from one living thing to the next as each eats the one before. It "
            "starts with a producer like grass, which is eaten by a consumer like a grasshopper, which is eaten by a "
            "frog, which is eaten by a snake or hawk."},
    {"term": "food web",
     "def": "A food web is a network of connected food chains in an ecosystem, showing how most animals eat, and are "
            "eaten by, several different things. In a forest, a mouse might eat seeds and insects and be eaten by "
            "owls, foxes or snakes."},
    {"term": "producer", "sense": _ECO,
     "def": "In a food chain, a producer is a living thing that makes its own food, usually through photosynthesis. "
            "Plants, algae and some bacteria are producers, and every food chain starts with one, because they turn "
            "sunlight into energy other organisms can eat."},
    {"term": "consumer", "sense": _ECO,
     "def": "In a food chain, a consumer is a living thing that gets energy by eating other organisms. Primary "
            "consumers eat plants (like rabbits), secondary consumers eat those animals (like foxes), and tertiary "
            "consumers sit at the top."},
    {"term": "primary consumer",
     "def": "A primary consumer is an animal that eats producers, which means plants or algae. Rabbits, deer, "
            "grasshoppers and caterpillars are primary consumers, and they're usually herbivores."},
    {"term": "secondary consumer",
     "def": "A secondary consumer is an animal that eats primary consumers, the plant-eaters. A frog eating a "
            "grasshopper or a snake eating a mouse is a secondary consumer."},
    {"term": "tertiary consumer",
     "def": "A tertiary consumer is an animal near the top of a food chain that eats secondary consumers. A hawk that "
            "eats snakes, or an orca that eats seals, is a tertiary consumer."},
    {"term": "decomposer",
     "def": "A decomposer is an organism that breaks down dead plants and animals and returns their nutrients to the "
            "soil. Fungi like mushrooms, bacteria and earthworms are decomposers, nature's recycling crew."},
    {"term": "energy pyramid", "aka": ["food pyramid in ecology", "ecological pyramid", "trophic levels",
                                       "trophic level"],
     "def": "An energy pyramid shows how energy shrinks at each step of a food chain. Producers form the wide base, "
            "and only about 10% of the energy passes up to each level above, which is why there are far fewer top "
            "predators than plants."},
    {"term": "apex predator", "aka": ["top predator"],
     "def": "An apex predator is an animal at the very top of its food chain that has no natural predators of its "
            "own. Lions, orcas, great white sharks and bald eagles are apex predators."},
    {"term": "population", "sense": ["species", "ecosystem", "ecology", "animals", "organisms", "habitat",
                                     "biology", "community"],
     "def": "In ecology, a population is all the members of one species living in the same area, like all the deer in "
            "a forest. Several populations living together make up a community."},
    {"term": "community", "sense": _ECO_COMMUNITY,
     "def": "In ecology, a community is all the different populations of living things sharing one area and "
            "interacting, like the trees, birds, insects and fungi of a forest."},
    {"term": "symbiosis",
     "def": "Symbiosis is a close, long-term relationship between two different species. It can help both "
            "(mutualism, like bees and flowers), help one without affecting the other (commensalism), or help one "
            "and harm the other (parasitism)."},
    {"term": "mutualism",
     "def": "Mutualism is a relationship between two species where both benefit. Bees get nectar while pollinating "
            "flowers, and clownfish get shelter in sea anemones while chasing away the anemone's predators."},
    {"term": "commensalism",
     "def": "Commensalism is a relationship between two species where one benefits and the other is neither helped "
            "nor harmed. Barnacles hitching a ride on a whale and birds nesting in a tree are examples."},
    {"term": "parasitism",
     "def": "Parasitism is a relationship where one organism, the parasite, lives on or in another, the host, and "
            "benefits while harming it. Ticks on a dog and tapeworms in an intestine are examples."},
    {"term": "parasite",
     "def": "A parasite is an organism that lives on or inside another living thing (its host) and feeds off it, "
            "usually harming it. Fleas, ticks, lice and tapeworms are common parasites."},
    {"term": "keystone species",
     "def": "A keystone species is one that its ecosystem depends on so heavily that removing it would change the "
            "whole system. Sea otters are a classic example: they eat sea urchins, which would otherwise destroy kelp "
            "forests."},
    {"term": "invasive species",
     "def": "An invasive species is a plant or animal brought into a new area where it spreads quickly and harms the "
            "native wildlife, because nothing there keeps it in check. Cane toads in Australia and zebra mussels in "
            "the Great Lakes are examples."},
    {"term": "endangered species", "aka": ["endangered animal", "endangered animals"],
     "def": "An endangered species is a plant or animal at serious risk of dying out, usually because of habitat loss, "
            "hunting, pollution or climate change. Tigers, mountain gorillas and sea turtles are endangered, and laws "
            "and protected areas help them recover."},
    {"term": "extinction", "aka": ["extinct"],
     "def": "Extinction is when a species dies out completely and no living members remain anywhere. Dinosaurs went "
            "extinct about 66 million years ago, and the dodo disappeared in the 1600s after people arrived on its "
            "island."},
    {"term": "rainforest", "aka": ["rain forest", "tropical rainforest"],
     "def": "A rainforest is a dense, warm forest that gets heavy rain all year, often over 2 meters annually. Tropical "
            "rainforests like the Amazon cover only about 6% of Earth's land but are home to about half of its plant "
            "and animal species."},
    {"term": "tundra",
     "def": "Tundra is a cold, treeless biome found in the Arctic and on high mountains, where the ground below the "
            "surface stays frozen all year (permafrost). Only low plants like mosses and lichens grow there, and "
            "animals include caribou, arctic foxes and snowy owls."},
    {"term": "savanna", "aka": ["savannah"],
     "def": "A savanna is a warm grassland with scattered trees and a long dry season. Africa's savannas are home to "
            "lions, elephants, zebras and giraffes."},
    {"term": "grassland",
     "def": "A grassland is a large open area covered mostly in grasses, with few trees, because there's too little "
            "rain for a forest. The North American prairies, Africa's savannas and Argentina's pampas are grasslands."},
    {"term": "wetland",
     "def": "A wetland is land that's soaked with water for much of the year, like a marsh, swamp or bog. Wetlands "
            "filter pollution, soak up floodwater and shelter many birds, fish and frogs."},
    {"term": "coral reef",
     "def": "A coral reef is an underwater structure built over centuries by tiny animals called coral polyps, which "
            "make hard limestone skeletons. Reefs cover less than 1% of the ocean floor but shelter about a quarter "
            "of all sea life; the Great Barrier Reef in Australia is the largest."},
    {"term": "coral",
     "def": "Coral is made of tiny animals called polyps, relatives of jellyfish, that live in colonies and build hard "
            "skeletons out of limestone. Over time those skeletons pile up into coral reefs."},
    {"term": "plankton",
     "def": "Plankton are tiny plants (phytoplankton) and animals (zooplankton) that drift in oceans and lakes. They're "
            "the base of most ocean food chains, and phytoplankton produce a large share of Earth's oxygen."},
    {"term": "algae",
     "def": "Algae are simple plant-like organisms that live in water and make food by photosynthesis, from "
            "single-celled specks to giant seaweeds like kelp. They're producers at the base of water food chains."},
    # adaptation and behavior
    {"term": "adaptation",
     "def": "An adaptation is a body feature or behavior that helps a living thing survive in its environment. A "
            "camel's hump stores fat for long desert treks, a duck's webbed feet help it swim, and birds migrating "
            "south for winter is a behavioral adaptation."},
    {"term": "physical adaptation", "aka": ["structural adaptation", "body adaptation"],
     "def": "A physical (or structural) adaptation is a body part or feature that helps an animal or plant survive. "
            "A polar bear's thick fur and fat, a giraffe's long neck for reaching leaves and a cactus's spines are "
            "physical adaptations."},
    {"term": "behavioral adaptation", "aka": ["behavioural adaptation"],
     "def": "A behavioral adaptation is something an animal does, rather than a body feature, that helps it survive. "
            "Bears hibernating, birds migrating, wolves hunting in packs and possums playing dead are behavioral "
            "adaptations."},
    {"term": "camouflage",
     "def": "Camouflage is coloring or patterns that help an animal blend into its surroundings so predators or prey "
            "don't notice it. A chameleon changes color, a snowshoe hare turns white in winter, and a stick insect "
            "looks just like a twig."},
    {"term": "mimicry",
     "def": "Mimicry is when one living thing evolves to look, sound or act like another to protect itself or trick "
            "others. The harmless viceroy butterfly looks like the bad-tasting monarch, so birds avoid it, and some "
            "hoverflies look like stinging wasps."},
    {"term": "hibernation",
     "def": "Hibernation is a deep, sleep-like state some animals enter to survive winter when food is scarce. Their "
            "heart rate, breathing and body temperature drop way down to save energy; bats, hedgehogs and ground "
            "squirrels hibernate, and bears go into a lighter version."},
    {"term": "migration",
     "sense": ["animal", "animals", "bird", "birds", "season", "seasons", "winter", "south", "north", "whales",
               "butterflies", "monarch", "wildebeest", "nature", "travel", "fly", "geese", "fish"],
     "def": "Migration is when animals travel long distances, usually with the seasons, to find food, warmth or a "
            "place to breed. Arctic terns fly from the Arctic to Antarctica and back each year, and monarch "
            "butterflies travel thousands of kilometers to Mexico."},
    {"term": "instinct",
     "def": "An instinct is a behavior an animal is born knowing how to do, without being taught. Spiders spinning "
            "webs, baby sea turtles heading for the ocean and birds building nests are instincts."},
    {"term": "nocturnal", "aka": ["nocturnal animal", "nocturnal animals"], "no_plural": True,
     "def": "Nocturnal animals are active at night and sleep during the day. Owls, bats, raccoons and hedgehogs are "
            "nocturnal, and many have big eyes or sharp hearing to find food in the dark."},
    {"term": "diurnal", "aka": ["diurnal animal", "diurnal animals"], "no_plural": True,
     "def": "Diurnal animals are active during the day and sleep at night, like most birds, butterflies, squirrels "
            "and people."},
    # life cycles
    {"term": "life cycle",
     "def": "A life cycle is the series of stages a living thing goes through from the start of its life to producing "
            "young of its own. A frog goes from egg to tadpole to froglet to adult frog, and a plant goes from seed "
            "to sprout to flowering plant that makes new seeds."},
    {"term": "metamorphosis",
     "def": "Metamorphosis is a big change in body shape as some animals grow up. A caterpillar turns into a butterfly "
            "inside a chrysalis, and a tadpole grows legs, loses its tail and becomes a frog."},
    {"term": "complete metamorphosis",
     "def": "Complete metamorphosis has four stages: egg, larva, pupa and adult, with the young looking nothing like "
            "the adult. Butterflies, beetles, bees and flies develop this way."},
    {"term": "incomplete metamorphosis",
     "def": "Incomplete metamorphosis has three stages: egg, nymph and adult. The nymph looks like a small, wingless "
            "adult and molts as it grows; grasshoppers, crickets and dragonflies develop this way."},
    {"term": "larva", "aka": ["larvae"], "no_plural": True,
     "def": "A larva is the young, worm-like stage of an insect that goes through complete metamorphosis. A "
            "caterpillar is a butterfly larva and a maggot is a fly larva; larvae spend most of their time eating "
            "and growing."},
    {"term": "pupa", "aka": ["pupae"], "no_plural": True,
     "def": "A pupa is the resting stage between larva and adult in insects like butterflies and beetles. Inside a "
            "protective case, the insect's body is completely rebuilt into its adult form."},
    {"term": "chrysalis",
     "def": "A chrysalis is the hard case a caterpillar forms around itself when it becomes a pupa. Inside, over about "
            "one to two weeks, its body transforms into a butterfly."},
    {"term": "cocoon",
     "def": "A cocoon is a silky case that moth caterpillars spin around themselves before changing into adults. "
            "Butterflies form a hard chrysalis instead, and silkworm cocoons are the source of silk."},
    {"term": "tadpole",
     "def": "A tadpole is a baby frog or toad. It hatches from an egg in water, breathes with gills and swims with a "
            "tail, then slowly grows legs and lungs and loses its tail as it becomes a frog."},
    {"term": "nymph", "sense": ["insect", "insects", "metamorphosis", "grasshopper", "dragonfly", "stage", "stages",
                                "life", "cycle", "molt"],
     "def": "A nymph is the young stage of insects like grasshoppers and dragonflies that go through incomplete "
            "metamorphosis. It looks like a small adult without wings and molts several times as it grows."},
    {"term": "molting", "aka": ["moulting", "molt", "moult", "shedding skin"],
     "def": "Molting is when an animal sheds its outer layer, such as skin, feathers, fur or a hard shell, so it can "
            "grow or replace worn parts. Snakes shed their skin, crabs grow a new shell and birds replace feathers."},
    {"term": "frog life cycle", "aka": ["life cycle of a frog", "life cycle of frogs", "frog's life cycle"],
     "def": "A frog's life cycle has four main stages: eggs (frogspawn) laid in water, tadpoles that swim and breathe "
            "with gills, froglets that grow legs and lose their tails, and adult frogs that live on land and water."},
    {"term": "butterfly life cycle", "aka": ["life cycle of a butterfly", "life cycle of butterflies"],
     "def": "A butterfly's life cycle has four stages: an egg laid on a leaf, a caterpillar (larva) that eats and "
            "grows, a pupa inside a chrysalis where it transforms, and finally the adult butterfly."},

    {"term": "seed dispersal", "aka": ["dispersal of seeds", "dispersal"],
     "def": "Seed dispersal is how plants spread their seeds away from the parent plant so new plants have room to "
            "grow. Seeds travel by wind (dandelion fluff, maple helicopters), water (coconuts), animals (burrs that "
            "stick to fur, berries eaten and pooped out) or by bursting from pods."},
    {"term": "muscular system", "aka": ["muscle system"],
     "def": "The muscular system is all of your body's more than 600 muscles. Skeletal muscles pull on bones to move "
            "you, smooth muscles move food and blood through organs, and cardiac muscle keeps your heart beating; "
            "muscles also hold your posture and make heat."},
    {"term": "cell membrane", "aka": ["plasma membrane"],
     "def": "The cell membrane is the thin, flexible outer layer that surrounds every cell, controlling what goes in "
            "and out, like a security gate letting in nutrients and water and letting out waste."},
    {"term": "cell wall",
     "def": "A cell wall is a stiff outer layer outside the membrane of plant cells (and fungi and bacteria) that gives "
            "them shape and support. Animal cells don't have one."},
    {"term": "chloroplast", "aka": ["chloroplasts"],
     "def": "A chloroplast is the tiny green part inside plant cells where photosynthesis happens. It's packed with "
            "chlorophyll, which captures sunlight to make sugar."},
    {"term": "mitochondria", "aka": ["mitochondrion"], "no_plural": True,
     "def": "Mitochondria are the powerhouses of the cell: tiny structures that turn food and oxygen into energy the "
            "cell can use. Busy cells like muscle cells have thousands of them."},
    {"term": "respiration", "aka": ["cellular respiration"],
     "sense": ["cell", "cells", "energy", "oxygen", "glucose", "plants", "biology", "science", "breathing",
               "cellular", "body"],
     "def": "Respiration is how living cells release energy from food: they combine sugar (glucose) with oxygen and "
            "give off carbon dioxide and water. It happens in the mitochondria of nearly every living thing, day and "
            "night."},
    {"term": "classification", "aka": ["classifying living things", "taxonomy"],
     "sense": ["animals", "living", "things", "species", "biology", "kingdom", "kingdoms", "organisms", "science",
               "plants"],
     "def": "Classification is how scientists sort living things into groups by shared features, from broad to narrow: "
            "kingdom, phylum, class, order, family, genus and species. A memory trick is \"King Philip Came Over For "
            "Good Soup.\""},
    {"term": "food chain energy", "aka": ["energy flow", "energy transfer in a food chain", "energy in an ecosystem",
                                         "energy in ecosystems", "energy in a food chain", "energy in a food web",
                                         "ecosystem energy", "energy flow in an ecosystem", "energy in the ecosystem"],
     "def": "Energy flows through a food chain from the Sun to producers like plants, then to the animals that eat "
            "them. Only about 10% passes on at each step, because the rest is used for living or lost as heat."},

    {"term": "adaptation", "sense": ["plant", "plants", "cactus", "cacti", "leaves", "roots", "flower", "flowers",
                                     "trees", "seeds"],
     "def": "A plant adaptation is a feature that helps a plant survive where it lives. Cacti store water in thick "
            "stems and have spines instead of leaves to lose less water, desert plants grow long roots to reach "
            "groundwater, and rainforest leaves have pointed drip tips to shed heavy rain."},
    {"term": "plant adaptations", "aka": ["plant adaptation", "adaptations of plants", "adaptations in plants"],
     "no_plural": True,
     "def": "Plant adaptations are features that help plants survive in their environment. Cacti store water and have "
            "spines instead of leaves, water lilies have floating leaves with pores on top, and some plants, like "
            "the Venus flytrap, catch insects for extra nutrients in poor soil."},
]
