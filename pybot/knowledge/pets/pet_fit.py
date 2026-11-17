"""Choosing and qualifying a pet: whether a cat suits a busy owner in a small home, getting a dog
certified as a therapy dog, and finding a breed-specific rescue that is legit. The dog side of the
busy owner is pets.dogs.working_full_time (dog_life.py); what therapy animals are is
pets.people.therapy_animals (pet_people.py)."""

from .words import CAT, CAT_MORE, DOG, NOT_DOG, OTHER_PETS

CATS = CAT + CAT_MORE

ENTRIES = [
    {"id": "pets.cats.busy_owner",
     "any": ["long hours", "work all day", "working all day", "gone all day", "away all day", "out all day",
             "busy schedule", "busy lifestyle", "busy life", "work full time", "working full time", "full time job",
             "small apartment", "small flat", "tiny apartment", "tiny flat", "studio apartment", "one bedroom",
             "travel for work", "work late", "never home", "not home much"],
     "also": [CATS, ["good fit", "a fit", "good choice", "right for me", "good idea", "good pet", "suit*", "ideal",
                     "should i get", "should i adopt", "can i have", "can i keep", "okay to", "ok to",
                     "lots of attention", "a lot of attention", "much attention", "need attention", "lonely",
                     "get a cat", "adopt a cat", "getting a cat", "adopting a cat", "is it fair", "unfair", "cruel",
                     "would a cat", "is a cat", "do cats need", "are cats"]],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "puppies", "litter", "smell*", "scratch*", "sitter",
                                    "feeder", "camera"],
     "answers": ["Yes, cats suit busy apartment life well: they sleep 12 to 16 hours a day, use a litter box and do "
                 "not need walks. Give one 15 to 20 minutes of play a day, a scratching post and a cat tree or "
                 "window perch, and think about an adult cat over two, which is calmer and less needy than a "
                 "kitten, or a bonded pair that keeps each other company while you are out."],
     "ask": ""},
    {"id": "pets.dogs.therapy_certification",
     "any": ["certif*", "register*", "registration", "qualif*", "evaluat*", "become a therapy", "be a therapy",
             "therapy dog test*", "trained as a therapy", "train him as a therapy", "train her as a therapy",
             "train my dog to be a therapy", "train him to be a therapy", "train her to be a therapy"],
     "also": [["therapy dog*", "therapy animal*", "therapy pet*", "therapy team*", "therapy work", "therapy visits",
               "therapy"]],
     "not": NOT_DOG + OTHER_PETS + ["emotional support", "esa", "service dog*", "service animal*", "psychiatric",
                                    "physical therapy", "physiotherapy", "hydrotherapy", "laser therapy",
                                    "i am in therapy", "my therapist"],
     "answers": ["Start with solid basic obedience and the AKC Canine Good Citizen test, which most groups expect, then "
                 "sign up with a national therapy dog organization like Pet Partners, Alliance of Therapy Dogs or "
                 "Therapy Dogs International. They test the two of you as a team on handling, strangers, noise and "
                 "other dogs, usually once the dog is at least a year old, and once registered you can visit "
                 "hospitals, schools and care homes."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.adopt.breed_rescue",
     "any": ["breed specific rescue*", "breed rescue*", "breed specific", "purebred rescue*", "purebred*",
             "pure bred*", "specific breed", "particular breed", "certain breed", "a specific breed",
             "breed club*"],
     "also": [["rescue", "rescues", "rescue group*", "rescue organi*", "shelter", "shelters", "adopt", "adopting",
               "adoption"],
              ["find", "finding", "locate", "search*", "look for", "looking for", "legit*", "reputable", "real",
               "scam*", "trust*", "good one", "near me", "where", "how do i", "how can i", "are there",
               "is there", "any"]],
     "not": NOT_DOG + OTHER_PETS,
     "answers": ["Start with the breed's national club: the AKC Rescue Network lists rescue groups for nearly every "
                 "breed, often by state, and Petfinder and Adopt-a-Pet let you filter shelters and rescues by "
                 "breed. A legit rescue is a registered nonprofit that fosters dogs in homes, shares vet records, "
                 "does an application and home check, charges a set fee and takes the dog back if it does not work "
                 "out; skip any that ships pets sight unseen or wants cash only."],
     "ask": "",
     "weight": 0.1},
]
