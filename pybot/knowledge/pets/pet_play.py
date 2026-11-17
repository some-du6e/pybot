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
     "answers": ["Pick toys made to float and stay visible: Chuckit Amphibious balls and bumpers, the KONG Aqua with "
                 "its rope, West Paw Zogoflex toys and canvas or foam training bumpers in bright orange or yellow, "
                 "which are easiest to spot on the water. Skip tennis balls, which waterlog and wear teeth down, and "
                 "let toys dry between swims so they do not mold."],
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
     "answers": ["Move up a level: puzzles with sliding lids, drawers and flaps, like Nina Ottosson's level 3 boards "
                 "or Trixie's harder ones, take more steps. Make the old ones tougher too: hide treats under paper "
                 "cups or tennis balls in a muffin tin, wrap kibble in paper or a towel, stuff and freeze a KONG, "
                 "and rotate three or four puzzles so each feels new again."],
     "ask": ""},
    {"id": "pets.cats.indoor_exercise",
     "any": ["exercise*", "get her moving", "get him moving", "get them moving", "moving more", "move more",
             "more active", "active", "burn calories", "burn energy", "play more", "lazy", "couch potato*"],
     "also": [CATS, ["indoor*", "inside", "apartment", "flat", "house", "home", "lazy", "chubby", "fat", "overweight",
                     "chunky", "heavy", "couch potato*", "sleeps all day"]],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "puppies", "diet", "food", "feed*", "calorie*", "kitten",
                                    "kittens", "senior", "older", "elderly"],
     "answers": ["Short, frequent play works best: two or three 10-minute sessions a day with a wand toy like Da Bird, "
                 "a laser pointer that ends on a toy your cat can catch, or kibble tossed down a hallway or stairs to "
                 "chase. A puzzle feeder for meals, a cat tree by a window and moving the food bowl upstairs add "
                 "movement between sessions."],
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
         "Yes, it can be: sharp plastic can cut the mouth or gut, and larger pieces can block the intestines. Tiny "
         "soft bits often pass in a day or two, but call your vet if your cat vomits, stops eating, hides or "
         "strains in the litter box. Put away toys that are breaking apart, and anything with string or ribbon.",
         "Yes, it can be: sharp plastic shards can cut the mouth or gut, and bigger chunks or squeakers can cause "
         "choking or an intestinal blockage that needs surgery. Small soft bits usually pass in a day or two, but "
         "call your vet if your dog vomits, strains, will not eat or seems sore. Switch to tough natural rubber "
         "toys like the KONG Extreme, supervise chewing and throw toys out once they start breaking apart.",
         "Yes, it can be: sharp plastic can cut the mouth or gut, and bigger pieces can cause choking or an "
         "intestinal blockage. Small soft bits usually pass in a day or two, but call your vet if your pet "
         "vomits, strains, will not eat or seems sore, and throw toys out once they start breaking apart.")],
     "ask": "",
     "weight": 0.1},
]
