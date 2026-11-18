"""Things to do with a dog: trips, weekend outings, dog sports, a dog's birthday, training books, and
finding dog-friendly trails. Without these, the examples module's general lists answered ("a dog
sport for my collie" got soccer, "a book about dog training" got novels, "dog-friendly hikes" got
the Inca Trail). Asks for a named place or "near me" are left to the live module."""

from .words import DOG, NOT_DOG

_NEAR = ["near me", "nearby", "around here", "in my area", "in town", "this weekend in", "open now", "tonight"]

ENTRIES = [
    {"id": "pets.dogs.bored",
     "any": ["bored", "boredom", "entertain*", "keep him busy", "keep her busy", "keep them busy", "keep my dog busy",
             "mental stimulation", "mentally stimulat*", "occupied", "stimulat*", "things to do at home",
             "activities at home", "indoor activities", "indoor games", "rainy day*", "rainy days"],
     "also": [DOG],
     # Alone at home is pets.dogs.alone_enrichment; the owner being bored is not this ask.
     "not": NOT_DOG + _NEAR + ["alone", "at work", "while i work", "while i am", "when i leave", "when i am gone",
                               "leave him", "leave her", "gone", "crate", "car", "road trip", "flight", "i am bored",
                               "i get bored", "i am getting bored", "bored with walking", "bored of walking", "kids",
                               "children"],
     "answers": ["Bored dogs need work for their nose and brain, not just longer walks: let them sniff on walks, feed "
                 "meals from a puzzle feeder or a frozen stuffed KONG, hide treats around the house for a search "
                 "game, and spend 5 to 10 minutes a day teaching a new trick. Rotate a few toys each week, and add "
                 "fetch, tug or a playdate with a friendly dog."],
     "ask": "How old is your dog, and how much exercise does he get now?",
     "weight": 0.1},
    {"id": "pets.dogs.trip_ideas",
     "any": ["dog friendly vacation*", "dog friendly trip*", "dog friendly holiday*", "dog friendly getaway*",
             "pet friendly vacation*", "pet friendly trip*", "pet friendly holiday*", "pet friendly getaway*",
             "vacation", "vacations", "holiday", "holidays", "getaway", "getaways", "trip", "trips", "travel"],
     # "pet friendly" counts as the dog: "a pet-friendly vacation spot" is nearly always a dog trip.
     "also": [DOG + ["pet friendly"], ["dog friendly", "pet friendly", "with my dog", "with our dog", "with my puppy", "bring my dog",
                    "bring the dog", "take my dog", "take the dog", "bringing my dog", "taking my dog",
                    "with dogs", "with a dog"]],
     "not": NOT_DOG + _NEAR + ["flight", "fly", "flying", "plane", "airline*", "car sick*", "carsick", "crate", "pack", "in the car", "comfortable",
                               "comfy", "car ride*", "keep him", "keep her",
                               "packing", "what to bring",
                               "sitter*", "boarding", "board", "kennel*", "leave my dog", "leaving my dog",
                               # a place to stay is pets.friendly_hotels
                               "hotel*", "motel*", "lodging", "accommodation*", "place to stay", "places to stay"],
     "answers": ["Dog-friendly trips that work well are a cabin or cottage rental (filter Vrbo or Airbnb for pets), a "
                 "beach town with an off-leash dog beach, or a road trip using BringFido to find pet-friendly hotels; "
                 "Kimpton hotels welcome pets at no extra fee. National forests and most state parks allow leashed "
                 "dogs on trails, while most US national parks limit them to paved areas, with Acadia and "
                 "Shenandoah as exceptions."],
     "ask": "Would you rather drive somewhere, or fly?"},
    {"id": "pets.dogs.weekend_activities",
     "any": ["fun things to do", "things to do", "something to do", "something fun", "activity", "activities",
             "fun ideas", "weekend", "day out", "outing", "outings", "adventure*"],
     "also": [DOG, ["with my dog", "with our dog", "with my puppy", "with the dog", "with dogs", "with a dog",
                    "for my dog", "for dogs", "dog friendly"]],
     "not": NOT_DOG + _NEAR + ["vacation*", "holiday*", "trip", "trips", "alone", "while i am at work",
                               "while i work", "bored when"],
     "answers": ["Fun things to do with your dog are a hike on a new trail, a trip to a lake or dog beach, a slow "
                 "sniffing walk somewhere new, a playdate with a dog friend, or lunch on a dog-friendly patio. At "
                 "home, try hide-and-seek with treats, a backyard obstacle course or teaching a new trick, and a "
                 "beginner agility or nose-work class is great for active dogs."],
     "ask": "Is your dog more of a runner or a sniffer?"},
    {"id": "pets.dogs.dog_sports",
     "any": ["dog sport*", "sport", "sports", "agility", "flyball", "dock diving", "disc dog", "frisbee",
             "nose work", "scent work", "herding", "canicross", "rally obedience", "obedience trial*"],
     "also": [DOG],
     "not": NOT_DOG + ["sports team*", "watch", "watching", "football", "soccer", "basketball", "baseball",
                       "hockey", "my son", "my daughter", "my kids", "for me"],
     "answers": ["Popular dog sports are agility (an obstacle course of jumps, tunnels and weave poles), flyball (a "
                 "relay race with tennis balls), disc dog, dock diving, nose work and rally obedience. Herding breeds "
                 "like border collies and Aussies shine at agility, herding trials and treibball, while canicross, "
                 "running together on a harness, suits any fit, energetic dog. Most clubs offer beginner classes."],
     "ask": "What breed is your dog, and how old?"},
    {"id": "pets.dogs.birthday",
     "any": ["birthday", "birthdays", "gotcha day", "adoption anniversary", "pupcake*", "dog cake*", "cake for my dog",
             "party for my dog", "dog party", "puppy party"],
     "also": [DOG],
     # a person's party held at the dog park is not the dog's birthday
     "not": NOT_DOG + ["my son", "my daughter", "my kid", "my kids", "my child", "my husband", "my wife", "my mom",
                       "my dad", "my friend", "my sister", "my brother", "my birthday", "son's", "daughter's",
                       "kid's", "child's", "husband's", "wife's", "mom's", "dad's", "mum's", "friend's", "sister's",
                       "brother's", "mother's", "father's", "partner's", "boyfriend*", "girlfriend*", "baby's",
                       "nephew*", "niece*", "grandma*", "grandpa*", "my own"],
     "answers": ["Bake a dog-safe cake from banana, plain xylitol-free peanut butter, an egg and whole-wheat flour, "
                 "with plain yogurt as frosting, and skip chocolate, grapes and raisins. Invite a few dog friends for "
                 "a park playdate, hide treats for a sniffing hunt, and add a new toy or a party bandana. Keep it "
                 "small and calm, since crowds can overwhelm some dogs."],
     "ask": "How old is your dog turning?"},
    {"id": "pets.dogs.training_books",
     "any": ["book", "books", "read", "reading"],
     "also": [DOG, ["train*", "behavior", "behaviour", "puppy", "puppies", "obedience", "understand"]],
     "not": NOT_DOG + ["children's book*", "picture book*", "novel*", "story", "stories", "read to",
                       "read aloud", "bedtime"],
     "answers": ["Great dog training books are 'The Other End of the Leash' by Patricia McConnell, on how dogs read "
                 "us; 'Don't Shoot the Dog' by Karen Pryor, the classic on positive reinforcement; 'The Culture "
                 "Clash' by Jean Donaldson; and 'Zak George's Dog Training Revolution' for step-by-step puppy "
                 "basics. For a new puppy, Ian Dunbar's 'Before and After Getting Your Puppy' is a quick, practical "
                 "read."],
     "ask": ""},
    {"id": "pets.dogs.hike_packing",
     "any": ["what should i bring", "what should we bring", "what to bring", "what do i need", "what do we need",
             "what should i pack", "what should we pack", "what to pack", "packing list", "bring", "pack"],
     "also": [DOG, ["hike", "hikes", "hiking", "trail", "trails", "camping", "camp", "backpacking", "mountain*"]],
     "not": NOT_DOG + _NEAR + ["find", "finding", "where can", "where should", "best trails", "good trails"],
     "answers": ["For a hike with your dog, bring plenty of water and a collapsible bowl, snacks or a meal, poop bags, "
                 "a 6-foot leash and ID tags, and a small first aid kit with gauze, a wrap and a tick remover. Rest in "
                 "the shade on hot days, check paws and coat for ticks, burrs and cuts afterward, and build up to long "
                 "or steep trails slowly."],
     "ask": "How long is the hike, and how fit is your dog?"},
    {"id": "pets.dogs.trails",
     "any": ["hike", "hikes", "hiking", "trail", "trails", "walking route*", "camping", "camp"],
     "also": [DOG, ["dog friendly", "with my dog", "with our dog", "with a dog", "with dogs", "take my dog",
                    "bring my dog", "allow dogs", "allows dogs", "dogs allowed"]],
     "not": NOT_DOG + _NEAR,
     "answers": ["AllTrails lets you filter for dog-friendly trails, and BringFido lists pet-friendly hikes, beaches "
                 "and parks by area. National forests and most state parks welcome leashed dogs, while most US "
                 "national parks keep them to paved paths. Bring plenty of water and a collapsible bowl, poop bags, "
                 "and check for ticks afterwards, and build up distance slowly for puppies and seniors."],
     "ask": "How long a hike can your dog handle?"},
]
