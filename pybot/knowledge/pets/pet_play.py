"""Play and toy asks with a specific angle: toys that float for a dog that swims, making a puzzle toy
harder, getting a lazy indoor cat moving, and whether swallowed bits of plastic toy are dangerous.
General toy picks are pet_toys.py; before these, "floating toys that won't sink" got the kitchen
sink list and a solved puzzle got the list of puzzle toys."""

from .pet_food import by_species
from .words import CAT, CAT_MORE, DOG, NOT_DOG, OTHER_PETS, PET

PETS = PET + CAT_MORE
CATS = CAT + CAT_MORE

ENTRIES = [
    {"id": "pets.toys.floating",
     "any": ["float", "floats", "floating", "floaty", "water toy*", "pool toy*", "lake toy*", "swim toy*",
             "toys for swimming", "do not sink", "will not sink", "would not sink", "does not sink"],
     "also": [DOG, ["toy", "toys", "ball", "balls", "bumper*", "fetch", "frisbee*", "disc", "dummy", "dummies",
                    "stick", "sticks"]],
     "not": NOT_DOG + OTHER_PETS + ["bath", "bathtub", "life jacket*", "life vest*", "poop*", "stool*"],
     "answers": ["Go for toys built for water work: Chuckit Amphibious balls and bumpers, the KONG Aqua with its "
                 "tug rope, West Paw Zogoflex toys and classic canvas or foam training dummies in orange or yellow, "
                 "which stand out against the water. Tennis balls get waterlogged and grind down teeth, so skip "
                 "them, and dry toys out after each swim to keep mold away."],
     "ask": ""},
    {"id": "pets.toys.harder_puzzle",
     "any": ["puzzle", "puzzles", "treat puzzle*", "puzzle feeder*", "puzzle toy*", "food puzzle*", "snuffle mat*",
             "treat ball*", "treat dispens*", "kong", "kongs", "lick mat*"],
     "also": [PETS, ["harder", "more difficult", "more challenging", "challeng*", "too easy", "so easy",
                     "too quickly", "too fast", "so fast", "so quickly", "figured out", "figures out", "figured it out",
                     "figures it out", "solved", "solves", "solve it", "in seconds", "in a minute", "in two minutes",
                     "in minutes", "advanced", "next level", "level 2", "level 3", "smart", "clever", "genius",
                     "last longer", "make it last"]],
     "not": NOT_DOG + OTHER_PETS,
     "answers": ["Step up to an advanced puzzle, like Nina Ottosson's level 3 and 4 boards or Trixie's Strategy "
                 "Games, where your pet has to slide, lift and pull pieces in sequence. You can make familiar toys "
                 "tougher too: fill a muffin tin with kibble and cover each cup with a tennis ball, roll treats up "
                 "in a towel, or freeze a stuffed KONG overnight, and swap toys in and out every few days so none "
                 "gets stale."],
     "ask": ""},
    {"id": "pets.cats.indoor_exercise",
     "any": ["exercise*", "get her moving", "get him moving", "get them moving", "moving more", "move more",
             "more active", "active", "burn calories", "burn energy", "play more", "lazy", "couch potato*"],
     "also": [CATS, ["indoor*", "inside", "apartment", "flat", "house", "home", "lazy", "chubby", "fat", "overweight",
                     "chunky", "heavy", "couch potato*", "sleeps all day"]],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "puppies", "diet", "food", "feed*", "calorie*", "kitten",
                                    "kittens", "senior", "older", "elderly"],
     "answers": ["Make play short and often: a feather wand like Da Bird or the Cat Dancer, moved like prey for ten "
                 "minutes two or three times a day, burns more than you would expect, especially if each session "
                 "ends with a catch and a treat. Between sessions, serve meals in a puzzle feeder or treat ball, set "
                 "a cat tree by a window, and put the food bowl upstairs or on a perch so your cat has to move to "
                 "eat."],
     "ask": ""},
    {"id": "pets.toys.swallowed_plastic",
     "any": ["swallow*", "ingest*", "ate a piece", "ate pieces", "eats pieces", "eating pieces", "ate part",
             "piece", "pieces", "bits", "chunks", "shards", "fragments"],
     "also": [PETS, ["plastic", "plastic toy*", "toy", "toys", "squeaker*", "rubber", "stuffing", "nylon",
                     "nylabone*", "rope"],
              ["dangerous", "danger", "safe", "harmful", "bad", "okay", "ok", "hurt", "worry", "worried", "concern*",
               "problem", "pass", "what should i do", "what do i do", "a big deal", "toxic", "poison*"]],
     "not": NOT_DOG + OTHER_PETS + ["chocolate", "grape*", "raisin*", "xylitol", "bone", "bones", "sock*", "string"],
     "answers": [by_species(
         "It can be: sharp bits can scratch the mouth or gut, and bigger pieces can block the intestines. Tiny "
         "soft pieces often pass within a day or two, but call your vet if your cat vomits, skips meals, hides or "
         "strains in the litter box, and put away toys that are coming apart, along with string and ribbon.",
         "It can be: hard, sharp bits can scratch the mouth or gut, and larger chunks or a squeaker can lodge in "
         "the throat or block the intestines, which may need surgery. Tiny soft pieces usually pass within a day "
         "or two, but call your vet if your dog vomits, strains to poop, goes off food or has a sore belly. Solid "
         "natural rubber chews like the KONG Extreme hold up far better; check toys often and bin any that crack.",
         "It can be: hard, sharp bits can scratch the mouth or gut, and larger pieces can block the intestines. "
         "Tiny soft pieces usually pass within a day or two, but call your vet if your pet vomits, strains, goes "
         "off food or seems sore, and bin toys as soon as they start to crack.")],
     "ask": "",
     "weight": 0.1},

    {"id": "pets.toys.rope_safety",
     "any": ["rope toy*", "rope", "ropes", "rope chew*", "tug toy*", "tug rope*"],
     "also": [PETS, ["safe", "safety", "dangerous", "danger", "bad", "okay", "ok", "harmful", "risk*", "swallow*",
                     "strings", "threads", "fibers", "fibres", "worried", "good idea"]],
     "not": NOT_DOG + OTHER_PETS + ["leash", "lead", "climbing"],
     "answers": ["Rope toys are fine for tug and fetch with you, but not as chews left with your dog: strands that get "
                 "pulled off and swallowed can bunch up in the gut and cause a blockage that needs surgery. Put the "
                 "rope away after play, throw it out once it frays, and leave a solid rubber toy for unsupervised "
                 "chewing."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.dogs.dog_park_safety",
     "any": ["dog park*", "dog run*", "off leash park*", "off leash area*", "off leash dog park*"],
     "also": [DOG + ["dog park*"], ["safe", "safety", "dangerous", "danger", "small", "little", "tiny", "risk*",
                                    "okay", "ok", "good idea", "bad idea", "worried", "scared", "nervous", "fights",
                                    "attack*", "bullied", "rough", "etiquette", "rules", "first time"]],
     "not": NOT_DOG + OTHER_PETS + ["near me", "nearby", "closest", "where is", "find a"],
     "answers": ["They can be, with care. Use the separate small-dog area if there is one, go at quiet times first, "
                 "and make sure your dog is vaccinated and comes back when called. Watch play closely: a big dog "
                 "chasing or pinning a small one can turn rough fast, so leave if your dog keeps hiding or tucks its "
                 "tail, and skip the park entirely for puppies before their last shots or dogs who do not enjoy "
                 "crowds."],
     "ask": "",
     "weight": 0.1},

    {"id": "pets.toys.squeaky_safety",
     "any": ["squeaky toy*", "squeaker*", "squeaky", "squeakies", "plush toy*", "stuffed toy*", "stuffed animal*",
             "soft toy*", "plushie*"],
     "also": [DOG + ["pet", "pets"], ["safe", "safety", "dangerous", "danger", "bad", "okay", "ok", "harmful", "risk*",
                                      "swallow*", "eat", "eats", "eating", "rip*", "tear*", "destroy*", "worried",
                                      "good idea", "choke", "choking"]],
     "not": NOT_DOG + OTHER_PETS + ["kid", "kids", "child", "baby", "toddler*", "my son", "my daughter"],
     "answers": ["They are fine with supervision: most dogs love them, but many work hard to dig the squeaker out, and "
                 "a swallowed squeaker or a mouthful of stuffing can choke a dog or block the gut. Pick a size bigger "
                 "than your dog's mouth, take the toy away once a seam opens, and for shredders try stuffing-free or "
                 "tough-rated squeaky toys like Tuffy or the KONG Squeakair balls."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.toys.tennis_balls",
     "any": ["tennis ball", "tennis balls"],
     "also": [DOG, ["teeth", "tooth", "enamel", "safe", "safety", "bad", "dangerous", "okay", "ok", "choke", "choking",
                    "harmful", "worried", "wear", "chew*"]],
     "not": NOT_DOG + OTHER_PETS + ["muffin tin", "puzzle*"],
     "answers": ["They can be hard on teeth: the fuzzy felt traps sand and grit and works like sandpaper, so dogs who "
                 "chew them for hours wear their teeth down, and a big dog can choke on a ball that is too small or "
                 "splits. Use them for fetch only and then put them away, and give a rubber ball sized for your dog, "
                 "like the Chuckit Ultra Ball, for chewing and play."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.dogs.sticks",
     "any": ["stick", "sticks", "twig*", "branch", "branches", "wood", "wooden"],
     "also": [DOG, ["chew", "chews", "chewing", "eat", "eats", "eating", "safe", "bad", "okay", "ok", "dangerous",
                    "swallow*", "carry*", "fetch", "obsessed"]],
     "not": NOT_DOG + OTHER_PETS + ["chew stick*", "bully stick*", "dental stick*", "dentastix", "rawhide*",
                                    "stick his tongue", "sticks his tongue", "sticky", "stick to", "stick with",
                                    "toothbrush*", "stick around", "furniture", "floor*", "wood chip*", "crate"],
     "answers": ["Not really: sticks splinter, and the sharp pieces can cut the gums, wedge across the roof of the "
                 "mouth or pierce the throat, and dogs running onto a thrown stick are a classic vet emergency. Swap "
                 "in a stick-shaped rubber toy like the West Paw Bumi or a Chuckit Bumper for fetch, and trade any "
                 "stick your dog picks up on a walk for a treat."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.dogs.ice_cubes",
     "any": ["ice cube*", "ice", "ice water", "frozen treat*"],
     "also": [DOG, ["give", "safe", "okay", "ok", "bad", "dangerous", "can i", "can dogs", "can my dog", "eat", "chew",
                    "summer", "hot", "cool"]],
     "not": NOT_DOG + OTHER_PETS + ["ice cream", "ice melt", "icy", "on ice", "ice pack*", "ice skat*", "ice fishing",
                                    "slippery", "snow"],
     "answers": ["Yes, a few ice cubes are a fine way to cool off on a hot day; the story that ice water causes bloat is "
                 "a myth. Hand them out one at a time, crushed for small dogs, since hard chewers can chip a tooth, "
                 "and try frozen treats like a KONG stuffed with yogurt or mashed banana. For a dog that is truly "
                 "overheated, use cool rather than ice-cold water on the belly and paws and call a vet."],
     "ask": "",
     "weight": 0.1},
]
