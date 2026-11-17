"""Dog problems the behavior entries leave out: fear of fireworks and thunder (pets.dogs.anxiety
vetoes those words for this entry), a dog and a cat who don't get along, and an adult dog peeing
in the house (puppies get the house_training fallback row, written for them). Without these, each
got a generic fallback row."""

from .words import CAT, CAT_MORE, DOG, NOT_DOG, PUPPY

ENTRIES = [
    {"id": "pets.dogs.noise_fear",
     "any": ["firework*", "thunder*", "storm*", "loud noise*", "loud bang*", "bangs", "fourth of july", "4th of july",
             "new year's eve", "new years eve", "bonfire night", "noise phobia", "siren*", "tornado*"],
     # Fear, not "my dog loves running in storms".
     "also": [DOG, ["afraid", "scared", "fear*", "terrified", "panic*", "shak*", "trembl*", "hide", "hides", "hiding",
                    "anxious", "anxiety", "nervous", "freak*", "upset", "stress*", "pant*", "pacing", "cower*",
                    "whin*", "howl*", "calm", "help him", "help her", "cope", "coping", "what can i do",
                    "what should i do"]],
     "not": NOT_DOG + ["brainstorm*", "storm drain*", "took the world by storm"],
     "answers": ["Give your dog a safe den, like a covered crate or an inner room with the blinds shut, a favorite "
                 "blanket and white noise or calm music to mask the bangs, and walk him before dark on fireworks "
                 "nights. A snug ThunderShirt or a long-lasting chew helps some dogs, and it's fine to comfort him. "
                 "For severe fear, ask your vet about medication like Sileo well before the next holiday."],
     "ask": "How does he react: hiding, shaking, or trying to escape?",
     "weight": 0.0},
    {"id": "pets.cat_dog_peace",
     "any": ["get along", "getting along", "gets along", "chases the cat", "chasing the cat", "chases my cat",
             "chasing my cat", "chases our cat", "hates the dog", "hates my dog", "hates our dog", "hisses at the dog",
             "hisses at my dog", "scared of the dog", "afraid of the dog", "scared of my dog", "afraid of my dog",
             "introduce*", "introducing", "introduction*", "live together", "living together", "fight*",
             "fighting", "get used to"],
     "also": [DOG, CAT + CAT_MORE],
     "not": NOT_DOG + ["cat food", "dog food", "raining cats"],
     "answers": ["Give your cat dog-free zones first: baby gates, high shelves or a cat tree, and food and a litter box "
                 "the dog can't reach. Then hold short, calm sessions with the dog on a leash, rewarding him for "
                 "looking away from the cat and her for staying relaxed, and never let him chase. Feeding them on "
                 "either side of a closed door builds good feelings, and most pairs settle within a few weeks to "
                 "months."],
     "ask": "Which one is new to the house?",
     "weight": 0.1},
    {"id": "pets.dogs.house_soiling",
     "any": ["pee*", "peed", "accident*", "marking", "marks", "poop* in the house", "pooping inside", "potty",
             "house train*", "housetrain*", "housebreak*", "urinat*", "wets", "wetting"],
     "also": [DOG, ["in the house", "inside", "indoors", "on the carpet", "on the floor", "on the rug", "on the bed",
                    "on the couch", "in his crate", "in her crate", "at night", "accident*", "marking", "house train*",
                    "housetrain*", "housebreak*"]],
     "not": NOT_DOG + PUPPY + ["peeing outside", "pee pad*", "pee on walks", "excited", "excitement", "submissive",
                               "blood*", "drink*"],
     "answers": ["When an adult dog has accidents indoors, see the vet first to rule out a urinary infection, bladder "
                 "stones or, in older dogs, kidney disease or diabetes. Then go back to basics: take him out after "
                 "meals, naps and play, reward him the moment he goes outside, and clean accidents with an enzyme "
                 "cleaner like Nature's Miracle so the smell doesn't draw him back. Leg-lifting markers often improve "
                 "after neutering."],
     "ask": "How old is he, and is this new?",
     "weight": 0.1},
]
