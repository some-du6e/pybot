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
     "answers": ["A cat is one of the better pets for long workdays and a small home: adult cats sleep most of the "
                 "day, need no walks and are content with a litter box and a few rooms of territory. Plan on a "
                 "couple of short play sessions daily, a scratching post and a perch or shelf to climb, and consider "
                 "an adult over two, who is more settled than a kitten, or two cats who already get along and keep "
                 "each other company."],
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
     "answers": ["Get the basic manners solid, then pass the AKC Canine Good Citizen test, which most therapy groups "
                 "treat as the starting point. Next, join a national registry such as Pet Partners, Alliance of "
                 "Therapy Dogs or Therapy Dogs International: an evaluator watches the two of you with strangers, "
                 "odd noises, medical equipment and other dogs, and most want the dog to be at least a year old. "
                 "Once registered, you can sign up for visits to hospitals, schools and nursing homes."],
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
     "answers": ["Most breeds have a national club with its own rescue network, and the AKC Rescue Network lists "
                 "breed rescue groups state by state; Petfinder and Adopt-a-Pet also let you filter adoptable dogs "
                 "by breed and distance. A legit rescue is a registered nonprofit that keeps dogs in foster homes, "
                 "shares vet records, asks for an application and home visit, charges a fixed fee and will always "
                 "take the dog back. Walk away from any group that ships dogs unseen or wants cash only."],
     "ask": "",
     "weight": 0.1},
]
