"""Records of living things: animals of every group, dog and cat breeds, trees, flowers, fruit.

Format: pybot/knowledge/records/__init__.py. Left to other files: the most popular fruit and
foods (food), animal lifespans by species (school.animals.lifespan)."""

NOUNS = {
    "animal": ("animals", "creature", "creatures", "beast", "beasts", "animal species", "living creature",
               "living creatures"),
    "land animal": ("land animals", "land mammal", "land mammals", "land creature", "land creatures",
                    "animal on land"),
    "sea animal": ("sea animals", "ocean animal", "ocean animals", "marine animal", "marine animals",
                   "sea creature", "sea creatures", "ocean creature", "ocean creatures", "water animal",
                   "water animals", "marine mammal", "marine mammals", "sea mammal", "sea mammals",
                   "animal in the ocean", "animal in the sea"),
    "mammal": ("mammals",),
    "bird": ("birds",),
    "flying bird": ("flying birds", "bird that can fly", "birds that can fly", "bird that flies",
                    "bird of flight", "bird wingspan", "wingspan", "wingspan of any bird"),
    "fish": ("fishes",),
    "shark": ("sharks", "shark species"),
    "whale": ("whales",),
    "reptile": ("reptiles", "crocodile", "crocodiles", "croc", "crocs", "alligator", "alligators", "lizard",
                "lizards"),
    "tortoise": ("tortoises", "turtle", "turtles", "sea turtle", "sea turtles"),
    "snake": ("snakes", "serpent", "serpents"),
    "dinosaur": ("dinosaurs", "dino", "dinos"),
    "meat eating dinosaur": ("meat eating dinosaurs", "carnivorous dinosaur", "carnivorous dinosaurs",
                             "carnivore dinosaur", "predatory dinosaur", "predator dinosaur",
                             "meat eater dinosaur", "dinosaur predator"),
    "cat": ("cats", "wild cat", "wild cats", "wildcat", "big cat", "big cats", "cat species", "feline",
            "felines"),
    "cat breed": ("cat breeds", "house cat", "house cats", "domestic cat", "domestic cats", "pet cat",
                  "pet cats", "breed of cat", "breeds of cat"),
    "dog breed": ("dog breeds", "dog", "dogs", "breed of dog", "breeds of dog", "breed of dogs", "pet dog",
                  "pet dogs", "puppy", "puppies"),
    "insect": ("insects", "bug", "bugs"),
    "spider": ("spiders", "arachnid", "arachnids", "tarantula", "tarantulas"),
    "tree": ("trees",),
    "flower": ("flowers", "bloom", "blossom"),
    "fruit": ("fruits",),
    "egg": ("eggs", "bird egg", "bird eggs", "egg laid", "egg of any bird"),
    "predator": ("predators", "carnivore", "carnivores", "meat eater", "meat eaters", "apex predator",
                 "apex predators", "hunter", "hunters"),
    "land predator": ("land predators", "land carnivore", "land carnivores", "predator on land",
                      "carnivore on land"),
    "living thing": ("living things", "organism", "organisms", "life form", "life forms",
                     "living organism", "living organisms", "thing alive", "things alive"),
}

COUNTED = {
    "legs": ("leg",),
}

_BLUE_WHALE = ("The blue whale is the biggest animal that has ever lived, larger than any dinosaur: it "
               "can grow to about 30 meters (100 feet) long and weigh 150 tonnes or more. Its heart alone "
               "weighs about 180 kg (400 pounds).")
_CHEETAH = ("The cheetah is the fastest land animal, sprinting at up to about 100 to 110 km/h (60 to 70 "
            "mph) and going from a standstill to 100 km/h in about 3 seconds. It can only keep that speed "
            "up for about 30 seconds.")
_GIRAFFE = ("The giraffe is the tallest animal, growing up to about 5.5 meters (18 feet), with a neck "
            "nearly 2 meters (6 feet) long. Even so, its neck has only seven bones, the same number as "
            "ours.")
_SLOTH = ("The three-toed sloth is usually called the slowest mammal, creeping along at about 0.25 km/h "
          "(0.15 mph) and often moving only about 40 meters (130 feet) a day. Garden snails and sea stars "
          "are slower still.")
_CHIMP = ("Chimpanzees and bonobos, our closest relatives, are usually ranked the smartest animals after "
          "humans: they use tools, solve puzzles and can learn hundreds of symbols. Dolphins, elephants, "
          "crows and octopuses are remarkably clever too.")
_SPERM_WHALE = ("The sperm whale is the loudest animal: its clicks reach about 230 decibels underwater and "
                "travel for many kilometers. On land, howler monkeys can be heard about 5 km (3 miles) "
                "away, and the white bellbird of the Amazon is the loudest bird.")
_GREENLAND = ("The Greenland shark is the longest-living animal with a backbone, thought to live about 270 "
              "to 500 years. A quahog clam named Ming reached 507 years, and on land, giant tortoises can "
              "pass 150: Jonathan, a tortoise on St Helena, is over 190.")
_MOSQUITO = ("The mosquito is the deadliest animal in the world: the diseases it spreads, like malaria, "
             "dengue and yellow fever, kill more people than any other animal, with malaria alone causing "
             "about 600,000 deaths a year.")
_DUNG = ("For its size, the dung beetle is the strongest animal: one species can pull over 1,000 times its "
         "own body weight, like a person dragging six full double-decker buses. In raw power, the elephant "
         "wins, lifting logs of several hundred kilograms with its trunk.")
_PEREGRINE = ("The peregrine falcon is the fastest bird, and the fastest animal of all: it dives on other "
              "birds at more than 320 km/h (200 mph), folding its wings back like a dart.")
_WHALE_SHARK = ("The whale shark is the biggest fish in the world, growing up to about 18 meters (60 feet) "
                "long, though most are around 12 meters (40 feet). Despite its size, it's a gentle filter "
                "feeder that eats plankton and small fish.")
_SAILFISH = ("The sailfish is usually named the fastest fish in the ocean, with bursts of speed often quoted "
             "at about 110 km/h (68 mph), and its relatives the marlins and swordfish are nearly as quick. "
             "It folds its huge sail-like fin down to swim faster.")
_TORTOISE_OLD = ("The oldest known animal alive today is probably Jonathan, a giant tortoise on the island of "
                 "St Helena, hatched around 1832, so he's over 190. The oldest animal ever measured was a "
                 "quahog clam named Ming, about 507 years old.")
_BOWHEAD = ("The bowhead whale is the longest-living mammal, with some thought to live more than 200 years; "
            "whalers have found old harpoon tips from the 1800s in living bowheads. Among fish, the "
            "Greenland shark lives even longer, perhaps 400 years.")

RECORDS = [
    # ---- animals overall ----
    {"id": "animals.biggest", "dims": ("big", "heavy", "long"), "noun": ("animal", "sea animal", "whale"),
     "where": ("", "earth", "sea"), "holder": ("blue whale",), "text": _BLUE_WHALE},
    {"id": "animals.tallest", "dims": ("tall",), "noun": ("animal", "mammal", "land animal"),
     "where": ("", "earth", "land"), "holder": ("giraffe",), "text": _GIRAFFE},
    {"id": "animals.fastest", "dims": ("fast",), "noun": "animal", "where": ("", "earth", "air"),
     "holder": ("peregrine falcon", "peregrine"),
     "text": "The peregrine falcon is the fastest animal, diving through the air at more than 320 km/h "
             "(200 mph) to catch other birds. On land, the cheetah is fastest, sprinting at up to about "
             "110 km/h (70 mph) in short bursts."},
    {"id": "animals.fastest_land", "dims": ("fast",), "noun": ("land animal", "mammal", "cat"),
     "where": ("", "earth", "land"), "holder": ("cheetah",), "text": _CHEETAH},
    {"id": "animals.slowest", "dims": ("slow",), "noun": ("animal", "mammal", "land animal"),
     "where": ("", "earth", "land"), "holder": ("sloth",), "text": _SLOTH},
    {"id": "animals.smallest", "dims": ("small",), "noun": "animal", "where": ("", "earth", "land"),
     "text": "The very smallest animals are microscopic, like some mites and tiny wasps, but the smallest "
             "animals with a backbone are frogs about 7 mm (a quarter inch) long, such as Paedophryne "
             "amauensis of Papua New Guinea. The bee hummingbird is the smallest bird."},
    {"id": "animals.strongest", "dims": ("strong",), "noun": ("animal", "insect"), "where": ("", "earth", "land"),
     "holder": ("dung beetle",), "text": _DUNG},
    {"id": "animals.loudest", "dims": ("loud",), "noun": ("animal", "mammal", "sea animal", "whale"),
     "where": ("", "earth", "sea"), "holder": ("sperm whale",), "text": _SPERM_WHALE},
    {"id": "animals.smartest", "dims": ("smart",), "noun": ("animal", "mammal", "land animal"),
     "where": ("", "earth", "land"), "holder": ("chimpanzee", "chimp", "bonobo"), "text": _CHIMP},
    {"id": "animals.deadliest", "dims": ("deadly",), "noun": ("animal", "insect"), "where": ("", "earth", "land"),
     "holder": ("mosquito",), "text": _MOSQUITO},
    {"id": "animals.venomous", "dims": ("venomous",), "noun": ("animal", "sea animal"),
     "where": ("", "earth", "sea"), "holder": ("box jellyfish",),
     "text": "The box jellyfish is usually named the most venomous animal: venom from its long tentacles "
             "can kill a person within minutes. It lives in warm coastal waters off northern Australia and "
             "Southeast Asia, where swimmers wear stinger suits."},
    {"id": "animals.poisonous", "dims": ("poisonous",), "noun": "animal", "holder": ("golden poison frog",),
     "text": "The golden poison frog of Colombia is usually named the most poisonous animal: one tiny frog "
             "carries enough toxin in its skin to kill about ten people. Indigenous hunters once tipped "
             "their blow darts with it."},
    {"id": "animals.longest_living", "dims": ("longlived",), "noun": ("animal", "fish", "shark", "sea animal"),
     "where": ("", "earth", "sea"), "holder": ("greenland shark",), "text": _GREENLAND},
    {"id": "animals.oldest", "dims": ("old",), "noun": ("animal", "land animal", "tortoise", "reptile"),
     "where": ("", "earth", "land"), "holder": ("jonathan",), "text": _TORTOISE_OLD},
    {"id": "animals.rarest", "dims": ("rare",), "noun": ("animal", "mammal", "sea animal"),
     "where": ("", "earth", "sea"), "holder": ("vaquita",),
     "text": "The vaquita, a small porpoise found only in Mexico's Gulf of California, is the rarest marine "
             "mammal, with fewer than a dozen left, because they drown in illegal fishing nets. On land, "
             "the Javan rhino and the Amur leopard are among the rarest."},
    {"id": "animals.most_legs", "dims": ("most legs",), "noun": ("animal", "insect", "living thing"),
     "holder": ("millipede",),
     "text": "A millipede called Eumillipes persephone, found deep underground in Western Australia in 2021, "
             "has the most legs of any animal: up to 1,306. It was the first millipede found with more "
             "than 1,000 legs."},

    {"id": "animals.deadliest_africa", "dims": ("deadly",), "noun": ("animal", "land animal"), "where": ("africa",),
     "holder": ("hippo", "hippopotamus"),
     "text": "The hippopotamus is usually called Africa's most dangerous large animal, killing an estimated "
             "500 people a year: it's fiercely territorial and can charge at about 30 km/h (19 mph) on land. "
             "The mosquito, which spreads malaria, kills far more."},
    {"id": "animals.predator_biggest", "dims": ("big", "heavy"), "noun": "predator", "where": ("", "earth", "sea"),
     "holder": ("sperm whale",),
     "text": "The sperm whale is the largest predator on Earth, with males up to about 16 meters (52 feet) "
             "long, diving more than 1 km deep to hunt giant squid. On land, the biggest carnivores are the "
             "polar bear and the Kodiak brown bear, with males up to about 700 kg (1,500 pounds)."},
    {"id": "animals.land_predator_biggest", "dims": ("big", "heavy", "tall"), "noun": "land predator",
     "holder": ("polar bear",),
     "text": "The polar bear is the largest land predator, with big males weighing up to about 700 kg (1,500 "
             "pounds) and standing about 3 meters (10 feet) tall on their hind legs; Alaska's Kodiak brown "
             "bears are about as big."},
    {"id": "animals.smartest_sea", "dims": ("smart",), "noun": "sea animal", "where": ("", "earth", "sea"),
     "holder": ("dolphin", "dolphins"),
     "text": "Dolphins are usually ranked the smartest animals in the sea: they recognize themselves in "
             "mirrors, use sea sponges as tools and call each other with signature whistles that work like "
             "names. Octopuses are the cleverest invertebrates."},

    # ---- land and sea ----
    {"id": "animals.biggest_land", "dims": ("big", "heavy"), "noun": ("land animal", "animal"),
     "where": ("", "earth", "land", "africa"), "holder": ("elephant",),
     "text": "The African bush elephant is the largest land animal: big males stand up to about 4 meters "
             "(13 feet) tall at the shoulder and weigh around 6 tonnes (13,000 pounds). The tallest land "
             "animal is the giraffe."},
    {"id": "animals.fastest_sea", "dims": ("fast",), "noun": ("sea animal", "fish"), "where": ("", "earth", "sea"),
     "holder": ("sailfish",), "text": _SAILFISH},
    {"id": "animals.mammal_biggest", "dims": ("big", "heavy"), "noun": "mammal", "where": ("", "earth", "sea"),
     "holder": ("blue whale",),
     "text": "The blue whale is the largest mammal and the largest animal that has ever lived, up to about "
             "30 meters (100 feet) long and 150 tonnes or more. On land, the biggest mammal is the African "
             "bush elephant."},
    {"id": "animals.mammal_smallest", "dims": ("small",), "noun": "mammal", "holder": ("bumblebee bat", "etruscan shrew"),
     "text": "The bumblebee bat of Thailand and Myanmar is the smallest mammal by length, about 3 cm (1.2 "
             "inches) long and 2 grams. The Etruscan shrew is a close rival and the lightest, at about "
             "1.8 grams."},
    {"id": "animals.mammal_longest_living", "dims": ("longlived", "old"), "noun": ("mammal", "whale"),
     "where": ("", "earth", "sea"), "holder": ("bowhead",), "text": _BOWHEAD},

    # ---- birds ----
    {"id": "animals.bird_biggest", "dims": ("big", "heavy", "tall"), "noun": "bird", "holder": ("ostrich",),
     "text": "The ostrich is the biggest bird in the world, standing up to about 2.7 meters (9 feet) tall "
             "and weighing up to 145 kg (320 pounds). It can't fly, but it runs at about 70 km/h (43 mph) "
             "and lays the largest eggs of any living bird."},
    {"id": "animals.bird_fastest", "dims": ("fast",), "noun": ("bird", "flying bird"), "where": ("", "earth", "air"),
     "holder": ("peregrine falcon", "peregrine"), "text": _PEREGRINE},
    {"id": "animals.bird_common", "dims": ("common",), "noun": "bird", "holder": ("chicken",),
     "text": "The chicken is by far the most common bird, with more than 20 billion alive at any time, nearly "
             "three for every person. Among wild birds, a 2021 study ranked the house sparrow, the European "
             "starling and the ring-billed gull at more than a billion each."},
    {"id": "animals.bird_smallest", "dims": ("small",), "noun": "bird", "holder": ("bee hummingbird",),
     "text": "The bee hummingbird of Cuba is the smallest bird in the world, only about 5 to 6 cm (2 inches) "
             "long and under 2 grams, lighter than a penny. Its eggs are about the size of a coffee bean."},
    {"id": "animals.bird_highest", "dims": ("high",), "noun": ("bird", "flying bird", "animal"), "where": ("", "air"),
     "holder": ("ruppell's vulture", "rüppell's vulture", "ruppells vulture"),
     "text": "Rüppell's vulture is the highest-flying bird on record: one hit a plane over Ivory Coast at "
             "11,300 meters (37,000 feet) in 1973. Bar-headed geese cross the Himalayas at over 7,000 "
             "meters (23,000 feet)."},
    {"id": "animals.bird_loudest", "dims": ("loud",), "noun": "bird", "holder": ("white bellbird", "bellbird"),
     "text": "The white bellbird of the Amazon is the loudest bird ever recorded: males call at about 125 "
             "decibels, as loud as a thunderclap, right into the faces of the females they're courting."},
    {"id": "animals.bird_smartest", "dims": ("smart",), "noun": "bird", "holder": ("crow", "raven", "parrot"),
     "text": "Crows, ravens and parrots are the smartest birds: New Caledonian crows make hooked tools from "
             "twigs, ravens plan ahead, and African grey parrots can learn hundreds of words."},
    {"id": "animals.bird_longest_living", "dims": ("longlived", "old"), "noun": "bird",
     "holder": ("albatross", "wisdom"),
     "text": "Wisdom, a Laysan albatross, is the oldest known wild bird, still raising chicks in her 70s on "
             "Midway Atoll. In captivity, big parrots like macaws and cockatoos can live 60 to 80 years."},
    {"id": "animals.flying_bird_biggest", "dims": ("big", "heavy", "long", "wide"), "noun": "flying bird",
     "holder": ("wandering albatross", "albatross"),
     "text": "The wandering albatross has the biggest wingspan of any living bird, up to about 3.5 meters "
             "(11 feet), and can glide for hours without flapping. The heaviest birds that can fly, like "
             "the kori bustard, weigh about 18 kg (40 pounds)."},
    {"id": "animals.egg_biggest", "dims": ("big", "heavy"), "noun": "egg", "holder": ("ostrich",),
     "text": "The ostrich lays the biggest egg of any living bird, about 15 cm (6 inches) long and 1.4 kg "
             "(3 pounds), as much as about two dozen chicken eggs. Its shell is strong enough for an adult "
             "to stand on."},
    {"id": "animals.egg_smallest", "dims": ("small",), "noun": "egg", "holder": ("bee hummingbird", "hummingbird"),
     "text": "The bee hummingbird lays the smallest bird eggs, about the size of a coffee bean and weighing "
             "around half a gram, two at a time in a nest the size of a thimble."},

    # ---- fish, sharks, whales ----
    {"id": "animals.fish_biggest", "dims": ("big", "heavy", "long"), "noun": ("fish", "shark"),
     "where": ("", "earth", "sea"), "holder": ("whale shark",), "text": _WHALE_SHARK},
    {"id": "animals.fish_venomous", "dims": ("venomous", "poisonous", "deadly"), "noun": "fish",
     "where": ("", "earth", "sea"), "holder": ("stonefish",),
     "text": "The reef stonefish is the most venomous fish: it looks like a rock on the sea floor, and the "
             "spines on its back inject venom that is extremely painful and can kill a person who steps "
             "on it."},
    {"id": "animals.shark_fastest", "dims": ("fast",), "noun": "shark", "where": ("", "earth", "sea"),
     "holder": ("mako",),
     "text": "The shortfin mako is the fastest shark, reaching bursts of about 70 km/h (45 mph), and it can "
             "leap several meters out of the water."},
    {"id": "animals.shark_deadly", "dims": ("deadly", "strong"), "noun": "shark", "where": ("", "earth", "sea"),
     "holder": ("great white",),
     "text": "The great white shark is behind the most recorded attacks on people, followed by tiger and bull "
             "sharks, but attacks are rare: worldwide, sharks kill fewer than ten people in a typical year."},
    {"id": "animals.shark_smallest", "dims": ("small",), "noun": "shark", "where": ("", "earth", "sea"),
     "holder": ("dwarf lanternshark", "lanternshark"),
     "text": "The dwarf lanternshark is the smallest shark, only about 20 cm (8 inches) long, small enough "
             "to hold in your hand, and its belly glows to hide it from predators below."},
    {"id": "animals.whale_smallest", "dims": ("small",), "noun": "whale", "where": ("", "earth", "sea"),
     "holder": ("dwarf sperm whale",),
     "text": "The dwarf sperm whale is the smallest whale, about 2.7 meters (9 feet) long, not much bigger "
             "than a dolphin, and when frightened it squirts a cloud of reddish ink."},

    # ---- reptiles and dinosaurs ----
    {"id": "animals.reptile_biggest", "dims": ("big", "heavy", "long"), "noun": "reptile",
     "holder": ("saltwater crocodile",),
     "text": "The saltwater crocodile is the largest living reptile: big males can grow over 6 meters (20 "
             "feet) long and weigh more than 1,000 kg (2,200 pounds). It lives in the rivers and coasts of "
             "northern Australia, India and Southeast Asia."},
    {"id": "animals.tortoise_biggest", "dims": ("big", "heavy"), "noun": "tortoise", "holder": ("leatherback",),
     "text": "The leatherback sea turtle is the largest turtle, up to about 2 meters (7 feet) long and 900 kg "
             "(2,000 pounds), and it dives deeper than 1,000 meters chasing jellyfish. The biggest land "
             "tortoises, from the Galápagos and Aldabra, weigh up to about 400 kg."},
    {"id": "animals.tortoise_old", "dims": ("old", "longlived"), "noun": ("tortoise", "reptile"),
     "holder": ("jonathan",),
     "text": "Tortoises live longest of all land animals: Jonathan, a Seychelles giant tortoise on the "
             "island of St Helena, hatched around 1832 and is over 190 years old, the oldest known living "
             "land animal."},
    {"id": "animals.snake_biggest", "dims": ("big", "heavy"), "noun": "snake",
     "holder": ("green anaconda", "anaconda"),
     "text": "The green anaconda of South America is the heaviest snake, topping 90 kg (200 pounds), while "
             "the reticulated python of Southeast Asia is the longest, growing more than 6 meters (20 feet)."},
    {"id": "animals.snake_longest", "dims": ("long",), "noun": "snake", "holder": ("reticulated python", "python"),
     "text": "The reticulated python of Southeast Asia is the longest snake in the world, often more than 6 "
             "meters (20 feet) long, with the longest measured at over 7 meters (23 feet). The green "
             "anaconda is shorter but heavier."},
    {"id": "animals.snake_venomous", "dims": ("venomous", "poisonous"), "noun": "snake",
     "holder": ("inland taipan", "taipan"),
     "text": "The inland taipan of central Australia has the most toxic venom of any snake: one bite holds "
             "enough to kill dozens of people. It's shy and lives far from towns, so bites are very rare."},
    {"id": "animals.snake_deadly", "dims": ("deadly",), "noun": "snake",
     "holder": ("saw scaled viper", "saw-scaled viper"),
     "text": "The saw-scaled viper is thought to kill more people than any other snake, because it lives "
             "near farms across Africa and Asia and bites easily. The inland taipan has the most toxic "
             "venom, but it rarely meets people."},
    {"id": "animals.snake_smallest", "dims": ("small",), "noun": "snake", "holder": ("barbados threadsnake", "threadsnake"),
     "text": "The Barbados threadsnake is the smallest known snake, only about 10 cm (4 inches) long and as "
             "thin as a spaghetti noodle, small enough to curl up on a coin."},
    {"id": "animals.snake_fastest", "dims": ("fast",), "noun": "snake", "holder": ("black mamba", "mamba"),
     "text": "The black mamba of Africa is the fastest snake, moving at about 16 to 20 km/h (10 to 12 mph) "
             "in short bursts, and it's also one of the most venomous."},
    {"id": "animals.dinosaur_biggest", "dims": ("big", "heavy", "long", "tall"), "noun": "dinosaur",
     "holder": ("argentinosaurus", "titanosaur"),
     "text": "The biggest known dinosaurs were long-necked plant-eaters called titanosaurs, like "
             "Argentinosaurus, about 35 meters (115 feet) long and up to 70 tonnes or more. The largest "
             "meat-eaters, Spinosaurus and Tyrannosaurus rex, were about 12 to 15 meters long."},
    {"id": "animals.meat_dinosaur_biggest", "dims": ("big", "heavy", "long", "strong"), "noun": "meat eating dinosaur",
     "holder": ("spinosaurus", "tyrannosaurus", "t rex"),
     "text": "Spinosaurus was the longest meat-eating dinosaur, about 14 meters (46 feet), while "
             "Tyrannosaurus rex was heavier, up to about 8 tonnes, with the strongest bite of any land "
             "animal ever."},

    # ---- cats and dogs ----
    {"id": "animals.cat_biggest", "dims": ("big", "heavy"), "noun": "cat",
     "holder": ("tiger", "siberian tiger", "amur tiger"),
     "text": "The tiger is the biggest cat, and Siberian (Amur) tigers are the largest of all: males can "
             "reach about 3.3 meters (11 feet) long including the tail and weigh up to about 300 kg (660 "
             "pounds). Lions are a close second."},
    {"id": "animals.cat_smallest", "dims": ("small",), "noun": "cat", "holder": ("rusty spotted cat",),
     "text": "The rusty-spotted cat of India and Sri Lanka is the smallest wild cat, weighing only about 1 "
             "to 1.6 kg (2 to 3.5 pounds), smaller than most house cats."},
    {"id": "animals.cat_breed_biggest", "dims": ("big", "heavy", "long"), "noun": "cat breed",
     "holder": ("maine coon",),
     "text": "The Maine Coon is the largest domestic cat breed, with males often weighing 6 to 8 kg (13 to "
             "18 pounds) and some reaching about 1 meter (40 inches) from nose to tail. It's known as a "
             "gentle giant."},
    {"id": "animals.cat_breed_smallest", "dims": ("small",), "noun": "cat breed", "holder": ("singapura",),
     "text": "The Singapura is usually called the smallest cat breed, weighing about 2 to 3.5 kg (4 to 8 "
             "pounds) as an adult, with big eyes and a short ticked coat."},
    {"id": "animals.dog_biggest", "dims": ("big", "heavy"), "noun": "dog breed",
     "holder": ("mastiff", "english mastiff"),
     "text": "The English Mastiff is the heaviest dog breed, often 70 to 100 kg (150 to 220 pounds), while "
             "the Great Dane and the Irish Wolfhound are the tallest, often over 80 cm (32 inches) at the "
             "shoulder."},
    {"id": "animals.dog_tallest", "dims": ("tall", "high"), "noun": "dog breed",
     "holder": ("great dane", "irish wolfhound"),
     "text": "The Great Dane and the Irish Wolfhound are the tallest dog breeds, often over 80 cm (32 "
             "inches) at the shoulder; the tallest dog on record, a Great Dane named Zeus, stood 1.12 "
             "meters (44 inches)."},
    {"id": "animals.dog_smallest", "dims": ("small",), "noun": "dog breed", "holder": ("chihuahua",),
     "text": "The Chihuahua is the smallest dog breed, usually weighing just 1.5 to 3 kg (3 to 6 pounds) "
             "and standing about 15 to 23 cm (6 to 9 inches) tall, with a big personality for its size."},
    {"id": "animals.dog_fastest", "dims": ("fast",), "noun": "dog breed", "holder": ("greyhound",),
     "text": "The greyhound is the fastest dog breed, reaching about 70 km/h (45 mph) in a sprint, thanks "
             "to its long legs, deep chest and flexible spine. Salukis and whippets are close behind."},
    {"id": "animals.dog_smartest", "dims": ("smart",), "noun": "dog breed", "holder": ("border collie",),
     "text": "The Border Collie is usually ranked the smartest dog breed, followed by the Poodle and the "
             "German Shepherd: they learn a new command in very few repetitions and love having a job."},
    {"id": "animals.dog_popular", "dims": ("popular",), "noun": "dog breed",
     "holder": ("french bulldog", "labrador"),
     "text": "In the US the French Bulldog has been the most popular breed since 2022, ending the Labrador "
             "Retriever's 31-year run at the top, and Labradors and Golden Retrievers are still favorites "
             "around the world."},
    {"id": "animals.dog_longest_living", "dims": ("longlived", "old"), "noun": "dog breed",
     "holder": ("chihuahua",),
     "text": "Small dog breeds live longest: Chihuahuas, Toy Poodles and Dachshunds often reach 15 to 18 "
             "years. The oldest dog on record, an Australian cattle dog named Bluey, lived to 29."},

    # ---- insects and spiders ----
    {"id": "animals.insect_biggest", "dims": ("big", "heavy"), "noun": "insect",
     "holder": ("goliath beetle", "giant weta"),
     "text": "The heaviest insects are giant beetles like Africa's Goliath beetle and New Zealand's giant "
             "weta, which can weigh about 70 grams (2.5 ounces). The longest is a Chinese stick insect "
             "over 60 cm (2 feet) long with its legs stretched out."},
    {"id": "animals.insect_longest", "dims": ("long",), "noun": "insect", "holder": ("stick insect",),
     "text": "The longest insect is a giant stick insect from southern China, measuring about 64 cm (25 "
             "inches) with its legs stretched out, longer than your arm from elbow to fingertip."},
    {"id": "animals.insect_smallest", "dims": ("small",), "noun": "insect", "holder": ("fairyfly",),
     "text": "Fairyflies, tiny wasps that lay their eggs inside other insects' eggs, are the smallest "
             "insects: some are only about 0.14 mm long, smaller than some single-celled creatures."},
    {"id": "animals.spider_biggest", "dims": ("big", "heavy"), "noun": "spider",
     "holder": ("goliath birdeater",),
     "text": "The Goliath birdeater, a tarantula from South American rainforests, is the biggest spider by "
             "weight, up to about 175 grams (6 ounces), with legs spanning about 30 cm (12 inches). The "
             "giant huntsman spider of Laos has a slightly wider legspan."},
    {"id": "animals.spider_deadly", "dims": ("deadly", "venomous", "poisonous"), "noun": "spider",
     "holder": ("funnel web", "wandering spider"),
     "text": "The Sydney funnel-web spider and the Brazilian wandering spider are usually named the most "
             "dangerous spiders, with venom that can kill a person, though antivenoms mean deaths are now "
             "very rare."},

    # ---- plants and other living things ----
    {"id": "plants.tree_tallest", "dims": ("tall", "high"), "noun": ("tree", "living thing"),
     "holder": ("hyperion", "redwood"),
     "text": "The tallest tree is Hyperion, a coast redwood in California's Redwood National Park, about 116 "
             "meters (380 feet) tall, higher than a 30-story building. Its exact location is kept secret to "
             "protect it."},
    {"id": "plants.tree_oldest", "dims": ("old", "longlived"), "noun": ("tree", "living thing"),
     "holder": ("methuselah", "bristlecone"),
     "text": "The oldest known single tree is Methuselah, a Great Basin bristlecone pine in California's "
             "White Mountains, more than 4,800 years old: it was already growing when the Great Pyramid "
             "was built. Clonal colonies like Pando, an aspen grove in Utah, are even older."},
    {"id": "plants.tree_biggest", "dims": ("big", "heavy"), "noun": "tree",
     "holder": ("general sherman", "giant sequoia", "sequoia"),
     "text": "General Sherman, a giant sequoia in California's Sequoia National Park, is the biggest tree in "
             "the world by volume, about 84 meters (275 feet) tall with about 1,490 cubic meters (52,500 "
             "cubic feet) of wood. It's over 2,000 years old."},
    {"id": "plants.living_thing_biggest", "dims": ("big", "heavy"), "noun": "living thing",
     "holder": ("honey fungus", "fungus"),
     "text": "The largest living thing is a honey fungus in Oregon's Blue Mountains, which spreads "
             "underground over about 9.6 square km (3.7 square miles) and may be thousands of years old. "
             "The biggest single tree is General Sherman, and the biggest animal is the blue whale."},
    {"id": "plants.flower_biggest", "dims": ("big", "heavy"), "noun": "flower", "holder": ("rafflesia",),
     "text": "Rafflesia arnoldii, a rainforest plant of Sumatra and Borneo, has the largest single flower, "
             "up to about 1 meter (3 feet) across and 11 kg (24 pounds). It smells like rotting meat to "
             "attract flies. The titan arum's flower spike is taller, about 3 meters (10 feet)."},
    {"id": "plants.flower_smallest", "dims": ("small",), "noun": "flower", "holder": ("watermeal", "wolffia"),
     "text": "Watermeal, a floating pond plant also called Wolffia, is the smallest flowering plant: the "
             "whole plant is less than a millimeter across, and its flower is smaller still."},
    {"id": "plants.flower_popular", "dims": ("popular", "famous"), "noun": "flower", "holder": ("rose",),
     "text": "The rose is usually named the world's most popular flower, the top choice for Valentine's "
             "Day, weddings and gardens, with thousands of varieties in nearly every color."},
    {"id": "plants.fruit_biggest", "dims": ("big", "heavy"), "noun": "fruit", "holder": ("jackfruit",),
     "text": "The jackfruit is the largest fruit that grows on trees, often 10 to 25 kg and sometimes over "
             "40 kg (90 pounds). Pumpkins, which are fruits too, grow bigger still: the record is over "
             "1,200 kg (2,700 pounds)."},
]
