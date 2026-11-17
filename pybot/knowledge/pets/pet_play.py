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
]
