"""More pet quirks asked as "why does my cat/dog...?" (task #347, beside pet_signals.py): cats eating
grass, hissing, ankle attacks, drinking from the faucet, sitting on you and grooming a lot, and dogs
panting or shivering when they aren't cold.

Before this file the cat asks got pet_species' catch-all cells (0.70): grass got the treats cell, a
hiss or an ankle attack the clicker-training cell, grooming the brushing cell, a cat at the faucet the
plumbing tip, and the dog asks the 0.01 "more detail" reply. Cat entries carry weights that put them
just above those cells, as in pet_signals.py; the dog entries only compete with the broad dog rows.
Answers give the reason first, then the one tip that matters, so they get no follow-up."""

from .words import CAT, CAT_MORE, DOG, NOT_DOG

_CATS = CAT + CAT_MORE

ENTRIES = [
    {"id": "pets.quirks.cat_eats_grass",
     "any": ["eat grass", "eats grass", "eating grass", "ate grass", "chew grass", "chews grass", "chewing grass",
             "nibble grass", "nibbles grass", "nibbling grass", "eat my plants", "eats my plants", "eating my plants",
             "chews my plants", "chewing my plants", "chews on plants", "chewing on plants", "eat plants", "eats plants",
             "eating plants", "cat grass"],
     "also": [_CATS],
     "answers": ["Many cats nibble grass, and it's usually harmless: it may help them bring up hairballs or pass fur, "
                 "adds a little fiber, and some cats just like the texture. Grow a pot of cat grass (wheat or oat "
                 "grass) for her, and keep lilies, pothos and other toxic houseplants out of reach."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.quirks.cat_hissing",
     "any": ["hiss", "hisses", "hissing", "hissed"],
     "also": [_CATS],
     "not": ["introduc*"],
     "answers": ["Hissing is a warning, not spite: your cat feels scared, cornered or sore and is asking for space. "
                 "Back off, never punish it, and let her come to you; if the hissing is new and comes with hiding or "
                 "flinching when touched, a vet check rules out pain."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.quirks.cat_ankle_attacks",
     "any": ["attack my feet", "attacks my feet", "attacking my feet", "attack my ankles", "attacks my ankles",
             "attacking my ankles", "attack my legs", "attacks my legs", "attacking my legs", "pounce on my feet",
             "pounces on my feet", "pouncing on my feet", "bite my feet", "bites my feet", "biting my feet",
             "bite my ankles", "bites my ankles", "biting my ankles", "ambush*", "attack my hands", "attacks my hands",
             "attacking my hands", "jumps out at me", "jump out at me"],
     "also": [_CATS],
     "answers": ["Ankle attacks are play hunting: moving feet look like prey, and a young or indoor cat with energy "
                 "to burn will stalk and pounce on them. Give her two short wand-toy sessions a day that end with a "
                 "'catch', keep a toy handy to redirect her mid-pounce, and never play with your hands or feet, so "
                 "she learns skin isn't a toy."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.quirks.cat_faucet",
     "any": ["faucet*", "tap water", "running water", "from the tap", "dripping tap", "the sink", "the bathtub",
             "the shower", "glass of water", "my glass", "my water glass"],
     "also": [_CATS, ["drink", "drinks", "drinking", "drank", "lap", "laps", "lapping", "water"]],
     "answers": ["Many cats prefer running water because it seems fresher and cooler than a still bowl, which is "
                 "why a dripping faucet is so tempting. A cat water fountain gives her the same thing all day; keep "
                 "her bowl wide and shallow, and set it away from her food, since cats prefer to drink apart from "
                 "their meals."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.quirks.cat_sits_on_you",
     "any": ["sit on me", "sits on me", "sitting on me", "sit on my lap", "sits on my lap", "sitting on my lap",
             "lie on me", "lies on me", "lying on me", "lay on me", "lays on me", "laying on me", "sleep on me",
             "sleeps on me", "sleeping on me", "sleep on my chest", "sleeps on my chest", "sleeping on my chest",
             "sits on my chest", "sitting on my chest", "lies on my chest", "lays on my chest", "lap cat"],
     "also": [_CATS],
     "answers": ["Sitting on you is a sign of trust: you're warm, you smell familiar, and being close to her favorite "
                 "person feels safe. Some cats also do it to ask for attention or to leave their scent on you. When "
                 "you need to move, lift her onto a warm blanket beside you rather than pushing her off."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.quirks.cat_grooming_a_lot",
     "any": ["groom herself so much", "grooms herself so much", "grooming herself so much", "groom himself so much",
             "grooms himself so much", "grooming himself so much", "over groom*", "overgroom*", "licks herself",
             "licking herself", "licks himself", "licking himself", "licks her fur", "licking her fur", "licks his fur",
             "licking his fur", "bald spot*", "bald patch*", "pulling out her fur", "pulls out her fur",
             "pulling out his fur", "pulls out his fur", "grooms all the time", "grooming all the time",
             "always grooming", "grooming a lot", "grooms a lot", "cleans herself", "cleaning herself", "cleans himself",
             "cleaning himself", "clean herself", "clean himself"],
     "also": [_CATS],
     "answers": ["Cats spend up to half their waking hours grooming, to keep clean, cool off and calm down, so a lot "
                 "of licking is normal. If she licks until the fur thins or bald patches appear, it points to itchy "
                 "skin from fleas or allergies, pain, or stress, so check for fleas and see your vet."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.quirks.dog_panting",
     "any": ["pant", "pants so much", "pants a lot", "pants all the time", "pants heavily", "panting", "panted",
             "breathing heavily", "breathing hard", "heavy breathing", "breathes heavily", "breathes hard"],
     "also": [DOG],
     "not": NOT_DOG + ["wear*", "buy", "pair of", "yoga pants", "dog pants", "pants for"],
     "answers": ["Panting is how dogs cool down, since they sweat only through their paw pads, so it's normal after "
                 "exercise, in the heat or when excited. Heavy panting at rest or in a cool room, or with "
                 "restlessness, drooling or pale gums, can mean pain, stress or heatstroke: move him somewhere "
                 "cool, offer water and call your vet if it doesn't settle."],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.quirks.dog_shivering",
     "any": ["shake", "shakes", "shaking", "shiver", "shivers", "shivering", "tremble", "trembles", "trembling",
             "quiver*"],
     "also": [DOG],
     "not": NOT_DOG + ["shake off", "shakes off", "shaking off", "shake himself", "shakes himself", "shaking himself",
                       "shake herself", "shakes herself", "shake his head", "shakes his head", "shaking his head",
                       "shake her head", "shakes her head", "shaking her head", "head shak*", "shake hands",
                       "shake a paw", "paw", "teach*", "train*", "trick*", "wet", "bath", "toy", "toys", "protein",
                       "milkshake*", "winter", "snow", "freezing", "coat", "coats", "sweater*", "jacket*", "tail"],
     "answers": ["Shivering when he isn't cold usually means fear, excitement or stress, like at the vet, during "
                 "storms or when you come home, and small dogs like Chihuahuas shiver more because they lose heat "
                 "fast. Shaking that comes with weakness, vomiting, pain or after eating something odd needs a vet "
                 "promptly, since it can mean illness or poisoning."],
     "ask": "",
     "weight": 0.05},
]
