"""Life cycles of animals, plants, fungi and stars, one stage at a time. Format in __init__.py."""


def _s(name, aka, label, a, text):
    return {"name": name, "aka": tuple(aka), "label": label, "a": a, "text": text}


_INSECT_ADULT = ("adult", "adults", "imago")

SEQUENCES = [
    # ---- amphibians ----
    {"id": "frog",
     "names": ("frog", "frogs", "toad", "toads", "bullfrog", "bullfrogs", "amphibian", "amphibians"),
     "implied": ("tadpole", "tadpoles", "froglet", "froglets", "frogspawn", "frog spawn", "polliwog", "polliwogs"),
     "of": "a frog's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs", "frogspawn", "frog spawn", "spawn"], "the egg", "an egg",
            "Frogs lay clumps of jelly-coated eggs, called frogspawn, in ponds and other still water, and in one to "
            "three weeks each egg hatches into a tadpole."),
         _s("tadpole", ["tadpole", "tadpoles", "polliwog", "larva", "larvae"], "the tadpole", "a tadpole",
            "A tadpole lives underwater, breathes through gills and swims with its long tail while it feeds on algae "
            "and grows."),
         _s("froglet", ["froglet", "froglets", "tadpole with legs"], "the froglet", "a froglet",
            "The tadpole grows back legs and then front legs, its lungs develop and its tail shrinks away, so the "
            "young froglet can start leaving the water."),
         _s("adult frog", ["adult", "adults", "adult frog", "frog", "grown frog"], "the adult frog", "an adult frog",
            "An adult frog breathes with lungs and through its skin, lives on land and in water, and comes back to "
            "the water to lay eggs, starting the cycle again."),
     ]},
    # ---- insects ----
    {"id": "butterfly",
     "names": ("butterfly", "butterflies", "monarch", "monarchs", "monarch butterfly", "monarch butterflies"),
     "implied": ("caterpillar", "caterpillars", "chrysalis", "chrysalises", "chrysalides"),
     "of": "a butterfly's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "A female butterfly lays tiny eggs on the leaves of a plant her caterpillars can eat, like milkweed for "
            "monarchs, and they hatch in a few days."),
         _s("larva", ["larva", "larvae", "caterpillar", "caterpillars"], "the larva, or caterpillar",
            "a caterpillar",
            "The caterpillar eats leaves almost nonstop and grows fast, shedding its skin several times over about "
            "two weeks."),
         _s("pupa", ["pupa", "pupae", "chrysalis", "chrysalises", "cocoon"], "the pupa, or chrysalis",
            "a pupa, or chrysalis",
            "The caterpillar hangs from a twig and forms a hard case called a chrysalis, and inside it its body is "
            "rebuilt into a butterfly over one to two weeks."),
         _s("adult butterfly", _INSECT_ADULT + ("butterfly", "adult butterfly"), "the adult butterfly",
            "an adult butterfly",
            "The butterfly climbs out of the chrysalis, pumps blood into its wings, drinks nectar from flowers and "
            "lays eggs, starting the cycle again."),
     ]},
    {"id": "moth",
     "names": ("moth", "moths", "silkworm", "silkworms", "silk moth", "silk moths"),
     "of": "a moth's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "A female moth lays her eggs on or near a plant the caterpillars will eat, and they hatch in about one to "
            "two weeks."),
         _s("larva", ["larva", "larvae", "caterpillar", "caterpillars", "silkworm", "silkworms"],
            "the larva, or caterpillar", "a caterpillar",
            "The caterpillar spends its days eating and growing, molting several times as it gets bigger."),
         _s("pupa", ["pupa", "pupae", "cocoon", "cocoons"], "the pupa", "a pupa",
            "Many moth caterpillars spin a silk cocoon around themselves, and inside it they turn into a pupa while "
            "their body is rebuilt; silkworm cocoons are where silk comes from."),
         _s("adult moth", _INSECT_ADULT + ("moth", "adult moth"), "the adult moth", "an adult moth",
            "The moth breaks out of its cocoon, dries its wings and flies off to find a mate, mostly at night, and "
            "the females lay eggs to start the cycle again."),
     ]},
    {"id": "insect",
     "names": ("insect", "insects"),
     "implied": ("larva", "larvae", "pupa", "pupae"),
     "of": "an insect's life cycle", "cycle": True,
     "summary": "Most insects, like butterflies, beetles, bees and flies, have four stages: egg, larva, pupa and "
                "adult, called complete metamorphosis. Others, like grasshoppers, crickets and dragonflies, have "
                "three: egg, nymph and adult, where the nymph looks like a small adult without wings.",
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "Most insects start as eggs that the female lays where the young will find food, like on a leaf, in "
            "soil or in water, and the eggs hatch into larvae, or into nymphs in insects like grasshoppers."),
         _s("larva", ["larva", "larvae", "grub", "grubs", "maggot", "maggots", "caterpillar", "caterpillars"],
            "the larva", "a larva",
            "The larva, like a caterpillar, grub or maggot, looks nothing like its parents and spends its time eating "
            "and growing, shedding its skin as it gets bigger."),
         _s("pupa", ["pupa", "pupae", "cocoon", "cocoons", "chrysalis"], "the pupa", "a pupa",
            "The larva rests inside a case, a cocoon or chrysalis, while its body is rebuilt into the adult form. "
            "Insects like grasshoppers skip this stage."),
         _s("adult", _INSECT_ADULT + ("adult insect",), "the adult", "an adult insect",
            "The adult insect comes out with six legs and usually wings, finds a mate and lays eggs, starting the "
            "cycle again."),
     ]},
    {"id": "ladybug",
     "names": ("ladybug", "ladybugs", "ladybird", "ladybirds", "lady beetle", "lady beetles"),
     "of": "a ladybug's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "Ladybugs lay clusters of tiny yellow eggs on leaves near aphids, so their young have food as soon as "
            "they hatch, usually within a week."),
         _s("larva", ["larva", "larvae"], "the larva", "a larva",
            "The larva looks like a tiny spiky alligator, nothing like a ladybug, and eats hundreds of aphids over "
            "two to four weeks as it grows."),
         _s("pupa", ["pupa", "pupae"], "the pupa", "a pupa",
            "The larva glues itself to a leaf and becomes a pupa, and about a week later the adult ladybug comes "
            "out."),
         _s("adult ladybug", _INSECT_ADULT + ("ladybug", "ladybird", "adult ladybug"), "the adult ladybug",
            "an adult ladybug",
            "The new ladybug starts out soft and pale, then its shell hardens and its color and spots appear; adults "
            "eat aphids and lay eggs, starting the cycle again."),
     ]},
    {"id": "beetle",
     "names": ("beetle", "beetles", "mealworm", "mealworms", "darkling beetle", "darkling beetles"),
     "implied": ("mealworm", "mealworms"),
     "of": "a beetle's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "A female beetle lays her eggs in soil, wood, leaves or food, depending on the species, and they hatch "
            "in one to a few weeks."),
         _s("larva", ["larva", "larvae", "grub", "grubs", "mealworm", "mealworms"], "the larva, or grub",
            "a larva, or grub",
            "The larva, often called a grub (a mealworm is one), eats and grows, molting many times; for some "
            "beetles this stage lasts months or even years."),
         _s("pupa", ["pupa", "pupae"], "the pupa", "a pupa",
            "The larva stops eating and becomes a pale, still pupa while its body is rebuilt into a beetle."),
         _s("adult beetle", _INSECT_ADULT + ("beetle", "adult beetle"), "the adult beetle", "an adult beetle",
            "The adult beetle comes out with hard wing covers, finds a mate and lays eggs, starting the cycle "
            "again."),
     ]},
    {"id": "bee",
     "names": ("bee", "bees", "honeybee", "honeybees", "honey bee", "honey bees", "bumblebee", "bumblebees",
               "bumble bee", "bumble bees"),
     "of": "a bee's life cycle", "cycle": True, "strict": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "The queen lays a single egg in each wax cell of the honeycomb, and it hatches in about three days."),
         _s("larva", ["larva", "larvae", "grub", "grubs"], "the larva", "a larva",
            "The larva is a small white grub that worker bees feed, first with royal jelly and then with pollen and "
            "honey, for about six days."),
         _s("pupa", ["pupa", "pupae", "cocoon"], "the pupa", "a pupa",
            "The workers cap the cell with wax, and inside it the larva spins a cocoon and becomes a pupa, growing "
            "legs, wings and eyes."),
         _s("adult bee", _INSECT_ADULT + ("bee", "adult bee"), "the adult bee", "an adult bee",
            "The adult bee chews its way out of the cell, about 21 days after the egg was laid for a worker bee, and "
            "gets straight to work in the hive."),
     ]},
    {"id": "ant",
     "names": ("ant", "ants"),
     "of": "an ant's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "The queen ant lays tiny eggs, and worker ants carry them around the nest and keep them clean."),
         _s("larva", ["larva", "larvae"], "the larva", "a larva",
            "Legless, worm-like larvae hatch, and the workers feed them while they grow and shed their skin."),
         _s("pupa", ["pupa", "pupae", "cocoon"], "the pupa", "a pupa",
            "The larva becomes a pupa, often inside a silk cocoon, and slowly takes on an adult ant's shape."),
         _s("adult ant", _INSECT_ADULT + ("ant", "adult ant"), "the adult ant", "an adult ant",
            "The adult ant comes out and joins the colony; most are female workers that find food and care for the "
            "nest, while new queens fly off to start colonies of their own."),
     ]},
    {"id": "mosquito",
     "names": ("mosquito", "mosquitoes", "mosquitos"),
     "implied": ("wriggler", "wrigglers", "tumbler", "tumblers"),
     "of": "a mosquito's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "Female mosquitoes lay their eggs on or near still water, like a pond, a puddle or a bucket of "
            "rainwater, and they hatch in a few days."),
         _s("larva", ["larva", "larvae", "wriggler", "wrigglers"], "the larva, or wriggler", "a larva",
            "The larva, called a wriggler, lives in the water, eats tiny bits of plant matter and microbes, and "
            "breathes through a tube at the surface."),
         _s("pupa", ["pupa", "pupae", "tumbler", "tumblers"], "the pupa, or tumbler", "a pupa",
            "The pupa, called a tumbler, still lives in the water but doesn't eat, and turns into an adult in about "
            "two days."),
         _s("adult mosquito", _INSECT_ADULT + ("mosquito", "adult mosquito"), "the adult mosquito",
            "an adult mosquito",
            "The adult mosquito flies off, and only the females bite, because they need blood to make eggs. In warm "
            "weather the whole cycle takes about one to two weeks."),
     ]},
    {"id": "fly",
     "names": ("housefly", "houseflies", "house fly", "house flies", "fruit fly", "fruit flies", "blowfly",
               "blowflies", "flies"),
     "implied": ("maggot", "maggots"),
     "of": "a fly's life cycle", "cycle": True, "strict": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "A female housefly lays batches of tiny white eggs on rotting food, garbage or manure, and they hatch in "
            "about a day."),
         _s("larva", ["larva", "larvae", "maggot", "maggots"], "the larva, or maggot", "a maggot",
            "The larva, a pale, legless maggot, eats and grows for about a week."),
         _s("pupa", ["pupa", "pupae"], "the pupa", "a pupa",
            "The maggot crawls to a dry, dark spot and its skin hardens into a brown case, where it turns into a "
            "pupa."),
         _s("adult fly", _INSECT_ADULT + ("fly", "adult fly"), "the adult fly", "an adult fly",
            "The adult fly comes out after a few days and can lay eggs of its own within a few more, so in warm "
            "weather the whole cycle takes only about one to two weeks."),
     ]},
    {"id": "grasshopper",
     "names": ("grasshopper", "grasshoppers", "locust", "locusts"),
     "of": "a grasshopper's life cycle", "cycle": True,
     "summary": "A grasshopper's life cycle has three stages: egg, nymph and adult. It's called incomplete "
                "metamorphosis because there's no pupa: the nymph looks like a small adult without wings and molts "
                "about five times as it grows.",
     "stages": [
         _s("egg", ["egg", "eggs", "egg pod", "egg pods"], "the egg", "an egg",
            "Female grasshoppers lay pods of eggs in the soil in late summer or fall, and the eggs wait there "
            "through the winter and hatch in spring."),
         _s("nymph", ["nymph", "nymphs"], "the nymph", "a nymph",
            "The nymph looks like a small adult without wings. It eats plants and molts about five times over five "
            "or six weeks, getting bigger each time."),
         _s("adult grasshopper", _INSECT_ADULT + ("grasshopper", "adult grasshopper"), "the adult grasshopper",
            "an adult grasshopper",
            "After its last molt the grasshopper is an adult with full wings, able to fly, mate and lay eggs, "
            "starting the cycle again."),
     ]},
    {"id": "dragonfly",
     "names": ("dragonfly", "dragonflies", "damselfly", "damselflies"),
     "of": "a dragonfly's life cycle", "cycle": True,
     "summary": "A dragonfly's life cycle has three stages: egg, nymph and adult. The nymph lives underwater, "
                "sometimes for years, then climbs out, sheds its skin and flies off as a winged adult.",
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "Dragonflies lay their eggs in or near water, often on or inside water plants."),
         _s("nymph", ["nymph", "nymphs", "naiad", "naiads", "larva", "larvae"], "the nymph", "a nymph",
            "The nymph lives underwater, breathing with gills and catching small animals like tadpoles and insect "
            "larvae; it can stay a nymph for months or even several years."),
         _s("adult dragonfly", _INSECT_ADULT + ("dragonfly", "adult dragonfly"), "the adult dragonfly",
            "an adult dragonfly",
            "The grown nymph climbs up a plant stem out of the water, splits its skin and comes out as a winged "
            "adult, which usually lives a few weeks to a couple of months."),
     ]},
    {"id": "cockroach",
     "names": ("cockroach", "cockroaches", "roach", "roaches"),
     "of": "a cockroach's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs", "egg case", "ootheca"], "the egg", "an egg",
            "A female cockroach lays her eggs inside a hard, purse-shaped case called an ootheca, which can hold "
            "dozens of eggs."),
         _s("nymph", ["nymph", "nymphs"], "the nymph", "a nymph",
            "The nymphs that hatch look like small, wingless adults and molt several times as they grow."),
         _s("adult cockroach", _INSECT_ADULT + ("cockroach", "adult cockroach"), "the adult cockroach",
            "an adult cockroach",
            "After its last molt it's an adult with wings, and it can live for about a year, laying many egg cases."),
     ]},
    # ---- other invertebrates ----
    {"id": "spider",
     "names": ("spider", "spiders", "tarantula", "tarantulas"),
     "implied": ("spiderling", "spiderlings"),
     "of": "a spider's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs", "egg sac", "egg sacs"], "the egg", "an egg",
            "A female spider wraps her eggs in a silk egg sac, which can hold from a few to hundreds of eggs, and "
            "often guards it."),
         _s("spiderling", ["spiderling", "spiderlings", "baby spider", "baby spiders"], "the spiderling",
            "a spiderling",
            "The spiderlings hatch, molt once inside the sac, then come out, and many float away on silk threads, "
            "which is called ballooning."),
         _s("adult spider", ("adult", "adults", "spider", "adult spider"), "the adult spider", "an adult spider",
            "A spiderling molts several times as it grows, and once it's an adult it can mate and lay eggs of its "
            "own."),
     ]},
    {"id": "jellyfish",
     "names": ("jellyfish", "jellyfishes", "jelly fish"),
     "implied": ("polyp", "polyps", "medusa", "medusae", "ephyra", "ephyrae", "planula"),
     "of": "a jellyfish's life cycle", "cycle": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "Adult jellyfish release eggs and sperm into the water, and a fertilized egg develops into a tiny "
            "larva."),
         _s("planula", ["planula", "larva", "larvae"], "the planula, a larva", "a planula",
            "The planula is a tiny larva covered in hairs that swims for a few days, then sticks to a rock or the "
            "seabed."),
         _s("polyp", ["polyp", "polyps"], "the polyp", "a polyp",
            "The polyp looks like a small sea anemone fixed in place, catching food with its tentacles, and it can "
            "clone itself to make more polyps."),
         _s("ephyra", ["ephyra", "ephyrae"], "the ephyra", "an ephyra",
            "The polyp grows a stack of discs that break off one by one as ephyrae, tiny baby jellyfish that swim "
            "away."),
         _s("medusa", ["medusa", "medusae", "adult", "adults", "adult jellyfish"], "the medusa, the adult jellyfish",
            "an adult jellyfish",
            "The ephyra grows into the bell-shaped medusa, the jellyfish we know, which drifts with its tentacles "
            "and releases eggs and sperm, starting the cycle again."),
     ]},
    # ---- birds ----
    {"id": "chicken",
     "names": ("chicken", "chickens", "hen", "hens", "rooster", "roosters"),
     "of": "a chicken's life cycle", "cycle": True, "verb": "grows into", "strict": True,
     "stages": [
         _s("egg", ["egg", "eggs", "embryo", "embryos"], "the egg", "an egg",
            "A hen lays an egg, and if it's fertilized and kept warm, by the hen sitting on it or in an incubator, a "
            "chick grows inside for about 21 days."),
         _s("chick", ["chick", "chicks", "hatchling", "hatchlings", "baby chicken", "baby chickens"], "the chick",
            "a chick",
            "The chick pecks its way out of the shell, covered in soft, fluffy down, and can walk and peck for food "
            "within hours."),
         _s("young chicken", ["pullet", "pullets", "cockerel", "cockerels", "young chicken", "young chickens",
                              "juvenile", "juveniles", "teenager"],
            "the young chicken", "a young chicken",
            "Over the next weeks the chick grows real feathers and becomes a young chicken, called a pullet if it's "
            "female or a cockerel if it's male."),
         _s("adult chicken", ["adult", "adults", "hen", "rooster", "adult chicken"], "the adult hen or rooster",
            "an adult hen or rooster",
            "At about five or six months old it's fully grown, and hens start laying eggs, which begins the cycle "
            "again."),
     ]},
    {"id": "duck",
     "names": ("duck", "ducks"),
     "implied": ("duckling", "ducklings"),
     "of": "a duck's life cycle", "cycle": True, "verb": "grows into", "strict": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "A mother duck lays about 8 to 12 eggs in a nest near water and sits on them for about four weeks."),
         _s("duckling", ["duckling", "ducklings", "hatchling", "hatchlings"], "the duckling", "a duckling",
            "The ducklings hatch covered in fluffy down and follow their mother to the water within a day, where "
            "they can already swim and find food."),
         _s("juvenile", ["juvenile", "juveniles", "young duck", "young ducks"], "the juvenile duck",
            "a juvenile duck",
            "Over about two months the young duck grows its adult feathers and learns to fly."),
         _s("adult duck", ["adult", "adults", "duck", "adult duck"], "the adult duck", "an adult duck",
            "By its first spring the duck is an adult that can find a mate and lay eggs, starting the cycle again."),
     ]},
    {"id": "bird",
     "names": ("bird", "birds", "robin", "robins", "sparrow", "sparrows", "eagle", "eagles", "owl", "owls",
               "pigeon", "pigeons", "songbird", "songbirds"),
     "implied": ("fledgling", "fledglings", "nestling", "nestlings"),
     "of": "a bird's life cycle", "cycle": True, "verb": "grows into", "strict": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "Birds lay hard-shelled eggs, usually in a nest, and a parent sits on them to keep them warm until they "
            "hatch, which takes about two weeks for a robin."),
         _s("hatchling", ["hatchling", "hatchlings", "chick", "chicks", "baby bird", "baby birds"],
            "the hatchling", "a hatchling",
            "A newly hatched chick is often blind and nearly featherless, and depends on its parents for food and "
            "warmth."),
         _s("nestling", ["nestling", "nestlings"], "the nestling", "a nestling",
            "The nestling stays in the nest, growing feathers and getting stronger while its parents bring it food."),
         _s("fledgling", ["fledgling", "fledglings"], "the fledgling", "a fledgling",
            "The fledgling has most of its feathers and leaves the nest to learn to fly, while its parents keep "
            "feeding it for a while."),
         _s("adult bird", ["adult", "adults", "adult bird"], "the adult bird", "an adult bird",
            "The adult bird can fly, find its own food and build a nest, and it lays eggs, starting the cycle again."),
     ]},
    # ---- reptiles ----
    {"id": "sea turtle",
     "names": ("sea turtle", "sea turtles", "loggerhead", "loggerheads", "leatherback", "leatherbacks",
               "green turtle", "green turtles"),
     "of": "a sea turtle's life cycle", "cycle": True, "verb": "grows into",
     "stages": [
         _s("egg", ["egg", "eggs", "nest", "nests"], "the egg", "an egg",
            "A female sea turtle crawls onto a sandy beach at night, digs a nest and lays about 100 eggs, which "
            "incubate in the warm sand for about two months."),
         _s("hatchling", ["hatchling", "hatchlings", "baby turtle", "baby turtles", "baby sea turtle",
                          "baby sea turtles"],
            "the hatchling", "a hatchling",
            "The hatchlings dig out of the nest together, usually at night, and scramble down the beach to the sea."),
         _s("juvenile", ["juvenile", "juveniles", "young turtle", "young turtles"], "the juvenile",
            "a juvenile",
            "Young sea turtles spend years drifting and feeding in the open ocean, then move closer to coasts as "
            "they grow."),
         _s("adult sea turtle", ["adult", "adults", "adult turtle", "adult sea turtle"], "the adult sea turtle",
            "an adult sea turtle",
            "Sea turtles take about 10 to 50 years to mature, depending on the species, and females return to the "
            "beach where they hatched to lay eggs, starting the cycle again."),
     ]},
    {"id": "reptile",
     "names": ("reptile", "reptiles", "turtle", "turtles", "tortoise", "tortoises", "snake", "snakes", "lizard",
               "lizards", "gecko", "geckos", "iguana", "iguanas", "crocodile", "crocodiles", "alligator",
               "alligators"),
     "of": "a reptile's life cycle", "cycle": True, "verb": "grows into", "strict": True,
     "stages": [
         _s("egg", ["egg", "eggs"], "the egg", "an egg",
            "Most reptiles lay leathery or hard-shelled eggs on land, often buried in sand, soil or rotting leaves "
            "where the warmth incubates them, though some snakes and lizards give birth to live young."),
         _s("hatchling", ["hatchling", "hatchlings", "baby", "babies"], "the hatchling", "a hatchling",
            "The hatchling breaks out of its shell with a small egg tooth and can look after itself from the start, "
            "since most reptile parents don't raise their young."),
         _s("juvenile", ["juvenile", "juveniles"], "the juvenile", "a juvenile",
            "The juvenile grows steadily, and snakes and lizards shed their skin many times as they get bigger."),
         _s("adult", ["adult", "adults"], "the adult", "an adult reptile",
            "Once it's an adult, after a few years or many depending on the species, it can mate and lay eggs, "
            "starting the cycle again."),
     ]},
    # ---- fish ----
    {"id": "salmon",
     "names": ("salmon", "salmons"),
     "implied": ("alevin", "alevins", "smolt", "smolts", "parr"),
     "of": "a salmon's life cycle", "cycle": True, "verb": "grows into", "strict": True,
     "summary": "A salmon's life cycle has six main stages: egg, alevin, fry, parr, smolt and adult. It hatches in "
                "a freshwater stream, swims out to the ocean to grow, and returns to the same stream to spawn.",
     "stages": [
         _s("egg", ["egg", "eggs", "redd"], "the egg", "an egg",
            "A female salmon digs a nest called a redd in the gravel of a cold stream and lays thousands of eggs "
            "there, which hatch after a few months."),
         _s("alevin", ["alevin", "alevins"], "the alevin", "an alevin",
            "The alevin is a tiny hatchling that stays hidden in the gravel, living off the yolk sac attached to its "
            "belly."),
         _s("fry", ["fry"], "the fry", "a fry",
            "Once the yolk is used up, the fry swim up out of the gravel and start catching tiny insects and "
            "plankton."),
         _s("parr", ["parr"], "the parr", "a parr",
            "The parr grows in the stream for one to three years, with dark stripes along its sides that help it "
            "hide."),
         _s("smolt", ["smolt", "smolts"], "the smolt", "a smolt",
            "The smolt turns silvery, its body adjusts to salt water, and it swims downstream to the ocean."),
         _s("adult salmon", ["adult", "adults", "spawner", "spawners", "adult salmon"], "the adult salmon",
            "an adult salmon",
            "Adult salmon feed and grow in the ocean for one to several years, then swim back up the very stream "
            "where they hatched to spawn, and most Pacific salmon die soon after."),
     ]},
    {"id": "fish",
     "names": ("fish", "fishes", "goldfish", "trout"),
     "of": "a fish's life cycle", "cycle": True, "verb": "grows into", "strict": True,
     "stages": [
         _s("egg", ["egg", "eggs", "spawn", "roe"], "the egg", "an egg",
            "Most fish lay lots of small eggs in the water, sometimes thousands at once, often on plants, rocks or "
            "gravel."),
         _s("larva", ["larva", "larvae"], "the larva", "a larva",
            "The larva hatches with a yolk sac attached to its belly and lives off it for its first days."),
         _s("fry", ["fry"], "the fry", "a fry",
            "When the yolk is used up, the tiny fish, called fry, start feeding on plankton and hiding from "
            "predators."),
         _s("juvenile", ["juvenile", "juveniles", "fingerling", "fingerlings"], "the juvenile", "a juvenile",
            "The juvenile looks like a small version of the adult and keeps growing until it can breed."),
         _s("adult fish", ["adult", "adults", "adult fish"], "the adult fish", "an adult fish",
            "The adult fish spawns, releasing eggs and sperm into the water, which starts the cycle again."),
     ]},
    # ---- mammals ----
    {"id": "human",
     "names": ("human", "humans", "human being", "human beings", "person", "people"),
     "implied": ("infancy", "adolescence", "adulthood", "old age"),
     "of": "the human life cycle", "strict": True, "verb": "grows into",
     "stages": [
         _s("infancy", ["infancy", "infant", "infants", "baby", "babies", "birth"], "infancy", "an infant",
            "Infancy runs from birth to about age 2, when a baby learns to crawl, walk and say its first words; "
            "before that, a baby grows inside its mother for about nine months."),
         _s("childhood", ["childhood", "child", "children", "kid", "kids", "toddler", "toddlers"], "childhood",
            "a child",
            "Childhood, from about 2 to 12, is when children grow steadily, learn to read and write, and build "
            "friendships and skills."),
         _s("adolescence", ["adolescence", "adolescent", "adolescents", "teen", "teens", "teenager", "teenagers",
                            "teenage years", "puberty"],
            "adolescence", "a teenager",
            "Adolescence covers the teen years, when puberty brings a growth spurt and the body matures, and teens "
            "grow more independent."),
         _s("adulthood", ["adulthood", "adult", "adults"], "adulthood", "an adult",
            "Adulthood starts around 18 to 20, when the body is fully grown, and it's when most people work, build "
            "relationships and may raise children."),
         _s("old age", ["old age", "elderly", "senior", "seniors", "late adulthood", "older adult",
                        "older adults"],
            "old age, or late adulthood", "an older adult",
            "Old age, or late adulthood, starts around 65, when the body slowly ages, with grayer hair and less "
            "strength, and many people retire."),
     ]},
    {"id": "kangaroo",
     "names": ("kangaroo", "kangaroos", "wallaby", "wallabies", "marsupial", "marsupials"),
     "implied": ("joey", "joeys"),
     "of": "a kangaroo's life cycle", "cycle": True, "verb": "grows into",
     "stages": [
         _s("birth", ["birth", "newborn", "newborns", "baby", "babies"], "birth", "a newborn",
            "A kangaroo is born after only about a month, as a tiny, hairless baby about the size of a jellybean, "
            "and crawls up its mother's fur into her pouch."),
         _s("joey", ["joey", "joeys", "pouch"], "the joey in the pouch", "a joey",
            "The joey stays in the pouch drinking milk for about six months, then starts peeking out and hopping "
            "out for short trips."),
         _s("young at foot", ["young at foot", "young kangaroo", "young kangaroos", "juvenile", "juveniles"],
            "the young-at-foot", "a young kangaroo",
            "At about 8 to 10 months it leaves the pouch for good but stays close to its mother and still drinks "
            "her milk for a while."),
         _s("adult kangaroo", ["adult", "adults", "adult kangaroo"], "the adult kangaroo", "an adult kangaroo",
            "At about two years old the kangaroo is grown and can have joeys of its own, starting the cycle again."),
     ]},
    {"id": "mammal",
     "names": ("mammal", "mammals"),
     "of": "a mammal's life cycle", "cycle": True, "verb": "grows into", "strict": True,
     "stages": [
         _s("birth", ["birth", "newborn", "newborns", "baby", "babies", "born"], "birth", "a newborn",
            "Most mammals grow inside their mother and are born live, not hatched from eggs; only the platypus and "
            "the echidnas lay eggs."),
         _s("young", ["young", "infant", "infants", "juvenile", "juveniles", "cub", "cubs"], "the young stage",
            "a young animal",
            "The young drink their mother's milk and learn skills like finding food and staying safe, often by "
            "copying their parents."),
         _s("adolescent", ["adolescent", "adolescents", "adolescence"], "adolescence", "an adolescent",
            "The adolescent is nearly full size and more independent, and many leave their family group around "
            "now."),
         _s("adult", ["adult", "adults", "adulthood"], "the adult", "an adult",
            "The adult is fully grown and can mate and have young of its own, starting the cycle again."),
     ]},
    # ---- plants and fungi ----
    {"id": "plant",
     "names": ("plant", "plants", "flowering plant", "flowering plants", "flower", "flowers", "bean", "beans",
               "bean plant", "bean plants", "sunflower", "sunflowers", "pea", "peas", "pea plant", "tomato",
               "tomatoes", "tomato plant", "pumpkin", "pumpkins", "corn"),
     "implied": ("germination", "seedling", "seedlings", "sprout", "sprouts"),
     "of": "a plant's life cycle", "cycle": True, "strict": True, "verb": "grows into",
     "not": ("power plant", "power plants", "nuclear", "factory", "treatment plant", "chemical plant"),
     "summary": "A flowering plant's life cycle has four main stages: seed, sprout, seedling and adult plant. The "
                "adult plant flowers, gets pollinated, often by bees, and makes new seeds, usually inside a fruit, "
                "which spread and start the cycle again.",
     "stages": [
         _s("seed", ["seed", "seeds"], "the seed", "a seed",
            "A seed holds a tiny baby plant and a store of food inside a tough coat, and it waits in the soil until "
            "it has enough water and warmth to sprout."),
         _s("sprout", ["sprout", "sprouts", "germination", "germinate", "germinates"], "the sprout, or germination",
            "a sprout",
            "In germination the seed soaks up water and swells, its coat splits, and a root grows down while a "
            "shoot pushes up toward the light."),
         _s("seedling", ["seedling", "seedlings"], "the seedling", "a seedling",
            "The seedling opens its first leaves above the soil and starts making its own food from sunlight by "
            "photosynthesis."),
         _s("adult plant", ["adult", "adults", "adult plant", "mature plant", "flower", "flowers", "flowering",
                            "pollination", "fruit", "fruits"],
            "the adult plant", "an adult plant",
            "The adult plant grows flowers, which are pollinated, often by bees, and then make seeds, usually inside "
            "a fruit; the seeds spread by wind, water or animals and the cycle starts again."),
     ]},
    {"id": "tree",
     "names": ("tree", "trees", "oak", "oaks", "oak tree", "oak trees", "apple tree", "apple trees", "maple",
               "maple tree", "maple trees", "pine tree", "pine trees"),
     "implied": ("sapling", "saplings", "acorn", "acorns"),
     "of": "a tree's life cycle", "cycle": True, "strict": True, "verb": "grows into", "adult": 4,
     "summary": "A tree's life cycle is usually taught in six stages: seed, sprout, seedling, sapling, mature tree "
                "and snag, the standing dead tree that becomes a home for birds, insects and fungi before it rots "
                "back into the soil.",
     "stages": [
         _s("seed", ["seed", "seeds", "acorn", "acorns", "pine cone", "pine cones"], "the seed", "a seed",
            "Every tree starts as a seed, like an acorn, a maple's winged seed or a seed inside a pine cone, which "
            "lands on the soil and waits for water and warmth."),
         _s("sprout", ["sprout", "sprouts", "germination"], "the sprout", "a sprout",
            "The seed germinates: a root pushes down into the soil and a tiny shoot pushes up toward the light."),
         _s("seedling", ["seedling", "seedlings"], "the seedling", "a seedling",
            "The seedling is a small young tree, under about 1 meter (3 feet) tall, with its first true leaves."),
         _s("sapling", ["sapling", "saplings"], "the sapling", "a sapling",
            "The sapling is a young tree taller than about 1 meter with a thin, flexible trunk, but it can't make "
            "fruit or seeds yet."),
         _s("mature tree", ["mature tree", "mature trees", "adult", "adult tree", "grown tree", "full grown"],
            "the mature tree", "a mature tree",
            "The mature tree is fully grown and makes flowers, fruit, nuts or cones with seeds, often for decades or "
            "even centuries."),
         _s("snag", ["snag", "snags", "dead tree", "dead trees", "old tree", "decline"], "the snag",
            "a snag",
            "When a tree grows old and dies, the standing dead trunk, called a snag, becomes a home for birds, "
            "insects and fungi, then falls and rots back into the soil."),
     ]},
    {"id": "fern",
     "names": ("fern", "ferns"),
     "implied": ("prothallus", "fiddlehead", "fiddleheads"),
     "of": "a fern's life cycle", "cycle": True,
     "stages": [
         _s("spore", ["spore", "spores"], "the spore", "a spore",
            "Ferns have no flowers or seeds; they start from tiny spores released from brown dots under their "
            "leaves, which drift away on the wind."),
         _s("prothallus", ["prothallus", "gametophyte"], "the prothallus", "a prothallus",
            "A spore that lands somewhere damp grows into a tiny heart-shaped plant called a prothallus, which makes "
            "eggs and sperm; sperm swim through water to fertilize an egg."),
         _s("young fern", ["young fern", "fiddlehead", "fiddleheads"], "the young fern", "a young fern",
            "The fertilized egg grows into a young fern, whose new leaves unroll from tight coils called "
            "fiddleheads."),
         _s("adult fern", ["adult", "adult fern", "mature fern"], "the adult fern", "an adult fern",
            "The adult fern grows spore cases under its leaves and releases new spores, starting the cycle again."),
     ]},
    {"id": "mushroom",
     "names": ("mushroom", "mushrooms", "fungus", "fungi", "funguses"),
     "implied": ("mycelium", "hyphae"),
     "of": "a mushroom's life cycle", "cycle": True, "strict": True,
     "stages": [
         _s("spore", ["spore", "spores"], "the spore", "a spore",
            "A mushroom starts as a microscopic spore, released by the millions from the gills under a mushroom "
            "cap and carried by wind, water or animals."),
         _s("hyphae", ["hyphae", "hypha"], "the hyphae", "hyphae",
            "A spore that lands somewhere damp sprouts thin threads called hyphae, which grow through soil or wood "
            "and digest food."),
         _s("mycelium", ["mycelium", "mycelia"], "the mycelium", "a mycelium",
            "The hyphae branch and join into a big hidden web called a mycelium, which is the main body of the "
            "fungus and can live for years."),
         _s("mushroom", ["mushroom", "mushrooms", "fruiting body", "adult"], "the mushroom", "a mushroom",
            "When conditions are right, often after rain, the mycelium pushes up a mushroom, its fruiting body, "
            "which releases new spores and starts the cycle again."),
     ]},
    # ---- stars ----
    {"id": "star",
     "names": ("star", "stars", "sun", "sun's", "our sun"),
     "implied": ("protostar", "protostars", "red giant", "red giants", "white dwarf", "white dwarfs",
                 "main sequence", "nebula", "supernova", "supernovas"),
     "of": "a star's life cycle",
     "now": "The Sun is a main sequence star, the longest and steadiest stage of a star's life, fusing hydrogen "
            "into helium in its core. It's about 4.6 billion years old, roughly halfway through, and in about 5 "
            "billion years it will swell into a red giant and end as a white dwarf.",
     "not": ("movie", "film", "rock star", "pop star", "celebrity", "famous", "career", "actor", "actress",
             "singer", "hotel", "review", "rating", "michelin", "all star", "all stars", "starfish", "star fruit",
             "star wars", "star trek", "athlete", "player", "student", "star sign",
             "five star", "5 star", "gold star"),
     "summary": "A star like the Sun goes through five main stages: nebula, protostar, main sequence star, red "
                "giant and white dwarf. Stars much more massive than the Sun swell into red supergiants instead, "
                "explode as supernovas, and leave behind a neutron star or a black hole.",
     "stages": [
         _s("nebula", ["nebula", "nebulas", "nebulae", "stellar nebula", "cloud of gas"], "a nebula", "a nebula",
            "Every star is born in a nebula, a huge cloud of gas and dust, where gravity pulls clumps of material "
            "together."),
         _s("protostar", ["protostar", "protostars"], "a protostar", "a protostar",
            "As a clump of gas collapses it heats up into a protostar, a young star that isn't yet hot enough in its "
            "core to fuse hydrogen."),
         _s("main sequence star", ["main sequence", "main sequence star", "main sequence stars"],
            "the main sequence star", "a main sequence star",
            "Once its core starts fusing hydrogen into helium, it's a main sequence star, the longest stage; the Sun "
            "has been one for about 4.6 billion years and has about 5 billion to go."),
         _s("red giant", ["red giant", "red giants", "red supergiant", "red supergiants"], "a red giant",
            "a red giant",
            "When a star like the Sun runs low on hydrogen in its core, it swells into a red giant, hundreds of "
            "times wider than before."),
         _s("white dwarf", ["white dwarf", "white dwarfs", "black dwarf", "neutron star", "black hole", "supernova"],
            "a white dwarf", "a white dwarf",
            "A star like the Sun sheds its outer layers as a glowing cloud and leaves a small, hot core called a "
            "white dwarf that slowly cools; much bigger stars explode as supernovas and leave a neutron star or a "
            "black hole."),
     ]},
]


# The grown form a young stage turns into ("A caterpillar turns into an adult butterfly, but first
# it becomes a pupa"): the last stage, unless a row says otherwise. Stars and people have none.
for _row in SEQUENCES:
    if _row["id"] not in ("star", "human"):
        _row.setdefault("adult", len(_row["stages"]) - 1)
