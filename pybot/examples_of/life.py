"""Examples for life science concepts: adaptations, relationships, food chains, animal groups."""

EXAMPLES = [
    {"id": "life.adaptation.plant", "any": ["plant adaptation*", "adaptation in plants", "adaptations in plants",
                                            "adaptation of a plant", "adaptations of plants", "plant adapt*"],
     "examples": [
         ("cactus", "The cactus is a classic example: its thick, waxy stem stores water, and its spines are leaves "
                    "shrunk down so they lose almost no water in the desert heat."),
         ("venus flytrap", "The Venus flytrap is another: it grows in poor soil, so it traps and digests insects "
                           "to get the nutrients it's missing."),
         ("deciduous trees", "deciduous trees dropping their leaves to save water in winter")]},
    {"id": "life.adaptation.behavioral", "any": ["behavioral adaptation*", "behavioural adaptation*",
                                                 "behavior adaptation*", "behaviour adaptation*"],
     "examples": [
         ("hibernation", "Hibernation is a good example: bears and groundhogs sleep through the winter, living on "
                         "stored fat when food is scarce."),
         ("migration", "Migration is another: many birds fly thousands of miles south each fall to find food and "
                       "warmth."),
         ("playing dead", "an opossum playing dead to fool a predator")]},
    {"id": "life.adaptation.physical", "any": ["physical adaptation*", "structural adaptation*", "animal adaptation*",
                                               "adaptation", "adaptations"],
     "not": ["plant", "plants", "behavioral", "behavioural", "behavior", "behaviour", "movie*", "film*", "book*",
             "novel*", "stage", "musical"],
     "examples": [
         ("a giraffe's long neck", "A giraffe's long neck is a classic example: it lets giraffes reach leaves high "
                                   "in the trees that other animals can't."),
         ("a polar bear's fur", "A polar bear's thick fur and layer of fat are another: they keep it warm in "
                                "freezing Arctic water."),
         ("a duck's webbed feet", "a duck's webbed feet for paddling"),
         ("a camel's hump", "a camel's hump, which stores fat for long trips without food")]},
    {"id": "life.camouflage", "any": ["camouflage", "camouflaged"],
     "examples": [
         ("chameleon", "The chameleon is a famous example: it can change its skin color to blend in with leaves "
                       "and branches."),
         ("stick insect", "The stick insect is another: it looks so much like a twig that birds fly right past it."),
         ("arctic fox", "the arctic fox, whose white winter coat matches the snow")]},
    {"id": "life.mimicry", "any": ["mimicry", "mimic", "mimics"],
     "examples": [
         ("viceroy butterfly", "The viceroy butterfly is a classic example: its orange and black wings look like "
                               "the bad-tasting monarch's, so birds leave it alone too."),
         ("hoverfly", "The hoverfly is another: it's harmless, but its yellow and black stripes make it look like "
                      "a wasp."),
         ("king snake", "the harmless king snake copying the venomous coral snake's colors")]},
    {"id": "life.mutualism", "any": ["mutualism", "symbiosis", "symbiotic", "mutualistic"],
     "examples": [
         ("clownfish", "Clownfish and sea anemones are a classic example: the anemone's stinging tentacles "
                       "protect the clownfish, and the clownfish cleans the anemone and chases off fish that eat it."),
         ("bees and flowers", "Bees and flowers are another: bees get nectar, and flowers get their pollen carried "
                              "to other flowers."),
         ("oxpeckers", "oxpecker birds eating ticks off rhinos")]},
    {"id": "life.commensalism", "any": ["commensalism"],
     "examples": [
         ("barnacles on whales", "Barnacles on a whale are a good example: they get a free ride to food-rich "
                                 "water, and the whale is barely affected."),
         ("remoras", "Remora fish riding on sharks and eating their scraps are another.")]},
    {"id": "life.parasitism", "any": ["parasitism", "parasite", "parasites", "parasitic"],
     "examples": [
         ("ticks", "A tick on a dog is a good example: the tick feeds on the dog's blood, and the dog gets nothing "
                   "but itching and maybe a disease."),
         ("mistletoe", "Mistletoe is a plant parasite: it grows on trees and takes their water and nutrients."),
         ("tapeworms", "tapeworms")]},
    {"id": "life.food_chain", "any": ["food chain*", "food web*"],
     "examples": [
         ("grass", "A simple example is grass, rabbit, fox: the grass makes food from sunlight, the rabbit eats "
                   "the grass, and the fox eats the rabbit."),
         ("the ocean", "In the ocean, tiny algae are eaten by small fish, which are eaten by bigger fish like tuna, "
                       "which sharks eat.")]},
    {"id": "life.producer", "any": ["producer", "producers"],
     "not": ["music", "film", "movie*", "record*", "tv", "show*", "song*", "album*", "executive"],
     "examples": [
         ("plants", "Green plants are the classic example: they make their own food from sunlight, water and air "
                    "through photosynthesis."),
         ("algae", "Algae are producers too, feeding most life in the oceans."), ("trees", "trees")]},
    {"id": "life.consumer", "any": ["consumer", "consumers"],
     "not": ["goods", "buy", "shop*", "rights", "product*", "market*"],
     "examples": [
         ("a rabbit", "A rabbit is a good example: it can't make its own food, so it eats plants."),
         ("a lion", "A lion is a consumer too, one that eats other animals.")]},
    {"id": "life.decomposer", "any": ["decomposer", "decomposers"],
     "examples": [
         ("mushrooms", "Mushrooms and other fungi are a classic example: they break down dead logs and leaves and "
                       "return the nutrients to the soil."),
         ("earthworms", "Earthworms are another, and so are many bacteria."), ("bacteria", "bacteria")]},
    {"id": "life.herbivore", "any": ["herbivore", "herbivores"],
     "examples": [
         ("a cow", "A cow is a good example: it eats only plants, mostly grass."),
         ("a deer", "Deer, rabbits and elephants are herbivores too."), ("an elephant", "an elephant")]},
    {"id": "life.carnivore", "any": ["carnivore", "carnivores"],
     "examples": [
         ("a lion", "A lion is a classic example: it eats meat, hunting animals like zebras and antelope."),
         ("a shark", "Sharks, eagles and wolves are carnivores too."), ("a wolf", "a wolf")]},
    {"id": "life.omnivore", "any": ["omnivore", "omnivores"],
     "examples": [
         ("a bear", "A bear is a good example: it eats berries, roots and nuts as well as fish and small animals."),
         ("humans", "Humans are omnivores too, and so are raccoons."), ("a raccoon", "a raccoon")]},
    {"id": "life.predator", "any": ["predator", "predators", "predator and prey", "prey"],
     "examples": [
         ("a lion and a zebra", "A lion and a zebra are a classic example: the lion is the predator that hunts, "
                                "and the zebra is its prey."),
         ("an owl and a mouse", "An owl and a mouse are another.")]},
    {"id": "life.mammal", "any": ["mammal", "mammals"],
     "examples": [
         ("a dog", "A dog is an everyday example: mammals have hair or fur, breathe air and feed their babies "
                   "milk."),
         ("a whale", "A whale is a mammal too, even though it lives in the ocean, and so is a bat, which flies."),
         ("a bat", "a bat")]},
    {"id": "life.reptile", "any": ["reptile", "reptiles"],
     "examples": [
         ("a snake", "A snake is a good example: reptiles are cold-blooded, have dry scales and most lay eggs."),
         ("a turtle", "Turtles, lizards and crocodiles are reptiles too."), ("a crocodile", "a crocodile")]},
    {"id": "life.amphibian", "any": ["amphibian", "amphibians"],
     "examples": [
         ("a frog", "A frog is the classic example: it starts life in water as a tadpole with gills, then grows "
                    "lungs and legs to live on land."),
         ("a salamander", "Salamanders and toads are amphibians too."), ("a toad", "a toad")]},
    {"id": "life.insect", "any": ["insect", "insects"],
     "examples": [
         ("an ant", "An ant is a good example: like every insect, it has six legs and a body in three parts, head, "
                    "thorax and abdomen."),
         ("a butterfly", "Butterflies, bees and beetles are insects too; spiders, with eight legs, are not."),
         ("a bee", "a bee")]},
    {"id": "life.invertebrate", "any": ["invertebrate", "invertebrates"],
     "examples": [
         ("a jellyfish", "A jellyfish is a good example: it has no backbone at all, just a soft body."),
         ("an octopus", "An octopus is another, and so are worms, snails and every insect."), ("a worm", "a worm")]},
    {"id": "life.vertebrate", "any": ["vertebrate", "vertebrates"],
     "examples": [
         ("a fish", "A fish is a good example: vertebrates have a backbone, and fish were the first."),
         ("a bird", "Birds, frogs, snakes and people are vertebrates too.")]},
    {"id": "life.metamorphosis", "any": ["metamorphosis"],
     "examples": [
         ("a butterfly", "A butterfly is the classic example: it hatches from an egg as a caterpillar, wraps "
                         "itself in a chrysalis, and comes out with wings."),
         ("a frog", "A frog is another: a tadpole with gills and a tail slowly grows legs and lungs.")]},
    {"id": "life.inherited", "any": ["inherited trait*", "genetic trait*", "trait", "traits", "inherit*"],
     "not": ["personality", "character*", "leader*", "positive", "negative", "good", "bad", "money", "house", "will"],
     "examples": [
         ("eye color", "Eye color is a classic example: you get it from genes passed down by your parents."),
         ("dimples", "Dimples, freckles and natural hair color are inherited traits too."),
         ("freckles", "freckles")]},
    {"id": "life.learned", "any": ["learned behavior*", "learned behaviour*", "learned trait*"],
     "examples": [
         ("riding a bike", "Riding a bike is a good example: nobody is born knowing how, you learn it by practice."),
         ("a dog sitting", "A dog sitting on command is another, since someone had to teach it.")]},
    {"id": "life.instinct", "any": ["instinct", "instincts", "instinctive", "innate behavior*"],
     "examples": [
         ("a spider's web", "A spider spinning a web is a classic example: it knows how without ever being taught."),
         ("baby turtles", "Baby sea turtles heading straight for the ocean after hatching is another.")]},
    {"id": "life.ecosystem", "any": ["ecosystem", "ecosystems", "biome", "biomes", "habitat", "habitats"],
     "not": ["apple", "tech*", "app", "apps", "business*", "startup*", "software", "digital", "gut"],
     "examples": [
         ("a coral reef", "A coral reef is a great example: corals, fish, sea turtles and algae all depend on each "
                          "other in warm, shallow water."),
         ("a rainforest", "A rainforest is another, home to more kinds of plants and animals than any other land "
                          "habitat."),
         ("a pond", "a pond"), ("a desert", "a desert")]},
    {"id": "life.natural_resource", "any": ["natural resource*"],
     "examples": [
         ("water", "Water is the most important example: we drink it, grow food with it and make power from it."),
         ("trees", "Trees are another, giving us wood, paper and clean air."), ("soil", "soil"),
         ("oil", "oil")]},
    {"id": "life.pollution", "any": ["pollution", "pollutant*"],
     "examples": [
         ("car exhaust", "Car exhaust is a common example: burning gasoline puts smog-forming gases and carbon "
                         "dioxide into the air."),
         ("plastic in the ocean", "Plastic trash washing into the ocean is another, where it harms turtles and "
                                  "seabirds.")]},
]
