"""Choosing and qualifying a pet: whether a cat suits a busy owner in a small home, getting a dog
certified as a therapy dog, breed-specific rescues, questions for a shelter, meet-and-greets, adoption
fees, pets and stress, and kids with pets. The dog side of the busy owner is
pets.dogs.working_full_time (dog_life.py); what therapy animals are is pets.people.therapy_animals
(pet_people.py). Asks in breed-rescue words ("breed-specific", "purebred") come here; a rescue for a
named breed with none of those words is pets.adopt.named_breed_rescue (breed_rescue.py)."""

from .words import CAT, CAT_MORE, NOT_DOG, OTHER_PETS, PET

CATS = CAT + CAT_MORE
PETS = PET + CAT_MORE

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

    {"id": "pets.adopt.questions_to_ask",
     "any": ["questions to ask", "questions should i ask", "what to ask", "what should i ask", "should i ask",
             "what do i ask", "what questions", "ask the shelter", "ask the rescue", "ask the foster", "ask about"],
     "also": [["shelter", "shelters", "rescue", "rescues", "adopt*", "adoption", "foster*", "pound"],
              PETS],
     "not": NOT_DOG + OTHER_PETS + ["breeder*", "vet", "vets", "veterinarian", "groomer", "sitter", "walker",
                                    "trainer", "volunteer*", "landlord", "interview", "job"],
     "answers": ["Ask why the pet was given up and how long it has been there, what staff and fosters have seen of "
                 "its energy, house training and behavior with kids, cats and other dogs, and whether it has any "
                 "health problems, medicines or bite history. Also ask which vaccines, spay or neuter and microchip "
                 "are included, whether you can foster to adopt or do a trial, and what the return policy is if it "
                 "does not work out."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.benefits.stress",
     "any": ["lower stress", "lowers stress", "reduce stress", "reduces stress", "less stress", "stress relief",
             "relieve stress", "relieves stress", "help with stress", "help with anxiety", "help my anxiety",
             "help with depression", "help my depression", "mental health", "loneliness", "blood pressure",
             "cortisol", "health benefits", "good for your health", "good for my health"],
     "also": [["having a dog", "having a cat", "having a pet", "owning a dog", "owning a cat", "owning a pet",
               "getting a dog", "getting a cat", "getting a pet", "dog owners", "cat owners", "pet owners",
               "petting a dog", "petting a cat", "petting", "a dog", "a cat", "a pet", "pets", "dogs", "cats"],
              ["really", "actually", "does", "do", "can", "is it true", "science", "studies", "research", "proven",
               "help", "benefit*"]],
     # The pet's own stress, anxiety or loneliness is another ask.
     "not": NOT_DOG + ["my dog is", "my cat is", "my dog has", "my cat has", "my dog gets", "my cat gets",
                       "dog seems", "cat seems", "for my dog", "for my cat", "my dog's", "my cat's", "his anxiety",
                       "her anxiety", "separation", "service dog*", "emotional support", "therapy dog*", "allerg*",
                       "get lonely", "gets lonely", "for dogs", "for cats", "for pets", "for a dog", "for a cat",
                       "for puppies", "in dogs", "in cats", "cbd", "medication*", "calming"],
     "answers": ["For most people, yes: studies find that petting a dog or cat for a few minutes lowers cortisol and "
                 "blood pressure, dog owners walk more and report less loneliness, and the daily care routine gives "
                 "structure on hard days. The lift is biggest when the pet fits your time, home and budget, since a "
                 "mismatch adds stress instead."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.kids.gentle",
     "any": ["gentle", "gently", "be nice", "be kind", "rough", "grabs", "grabbing", "squeez*", "pet the cat",
             "pet the dog", "touch the cat", "touch the dog", "respect"],
     "also": [["toddler*", "my son", "my daughter", "my kids", "my kid", "my child", "the kids", "the baby",
               "my baby", "my grandson", "my granddaughter", "preschooler*", "little one", "year old"],
              ["teach", "teaching", "show", "how do i get", "how can i get", "help"],
              ["dog", "dogs", "cat", "cats", "kitten*", "puppy", "puppies", "pet", "pets", "bunny", "rabbit*",
               "hamster*", "guinea pig*"]],
     # Teaching the pet to be gentle with the child is a training ask.
     "not": NOT_DOG + ["my dog is rough", "dog is rough with", "cat is rough with", "bites my", "nips", "teach my dog",
                       "teach my puppy", "teach my cat", "teach my kitten", "teach the dog", "teach the puppy",
                       "train my dog", "train my puppy", "year old dog", "year old cat", "year old puppy",
                       "year old kitten"],
     "answers": ["Show your child how to pet with a flat, open hand in the direction of the fur, on the back or "
                 "shoulders, and practice on a stuffed animal first. Set simple rules: let the pet come to them, no "
                 "hugging, grabbing tails or chasing, and leave it alone when it is eating, sleeping or walks away. "
                 "Supervise every time at this age, praise gentle touches, and give the pet a high spot or gated "
                 "room it can escape to."],
     "ask": "",
     "weight": 0.1},

    {"id": "pets.adopt.meet_and_greet",
     "any": ["meet and greet", "meet the dog", "meet a shelter dog", "meet the new dog", "bring my dog", "bring our dog",
             "take my dog", "introduce my dog", "meet my dog", "meet our dog", "dog meet", "bring my other dog",
             "my current dog", "our current dog", "my other dog", "our other dog"],
     "also": [["shelter", "shelters", "rescue", "rescues", "adopt", "adopting", "adoption", "foster*", "new dog"]],
     "not": NOT_DOG + OTHER_PETS + ["cat", "cats", "kitten*", "died", "passed away", "vet", "groomer"],
     "answers": ["Yes, and most shelters and rescues encourage it, some even require it: ask to book a dog-to-dog meet "
                 "before you sign anything. It goes best on neutral ground, like the shelter yard or a quiet street, "
                 "starting with a parallel walk at a distance, then a short sniff on loose leashes, with treats and "
                 "breaks. Loose, wiggly bodies and play bows are good signs, while stiffness, staring or raised "
                 "hackles mean the introduction needs to go slower."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.adopt.fees",
     "any": ["adoption fee*", "adoption cost*", "cost to adopt", "costs to adopt", "much to adopt",
             "much does it cost to adopt", "price to adopt", "adoption price*", "fee to adopt", "fees to adopt",
             "pay to adopt", "charge to adopt", "charge for adoption"],
     "also": [["shelter", "shelters", "rescue", "rescues", "adopt", "adopting", "adoption", "humane society", "spca",
               "pound", "dog", "cat", "pet", "puppy", "kitten"]],
     "not": NOT_DOG + ["child", "baby", "children", "embryo*", "foster care", "highway"],
     "answers": ["Most shelters charge about $50 to $150 for a cat and $100 to $300 for a dog, with puppies, kittens, "
                 "small breeds and private rescues often higher, up to $500 or more. The fee usually includes the "
                 "spay or neuter, first vaccines, a microchip and a health check, which would cost far more on your "
                 "own, and many shelters run fee-waived events and cut fees for seniors and veterans."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.kids.walk_alone",
     "any": ["walk the dog", "walk our dog", "walking the dog", "walk the puppy", "walk our puppy", "walk him alone",
             "walk her alone", "walk the dog alone", "walk our dog alone"],
     "also": [["child", "kid", "kids", "son", "daughter", "my boy", "my girl", "year old", "children", "teen",
               "teenager*", "tween*"],
              ["alone", "by himself", "by herself", "on his own", "on her own", "without me", "without an adult",
               "what age", "old enough", "how old"]],
     "not": NOT_DOG + ["dog walker*", "year old dog", "year old puppy", "year old lab", "how often", "how long",
                       "how far", "leave the dog alone", "leave him alone", "leave her alone"],
     "answers": ["Around 10 to 12 is when many kids can walk a calm, leash-trained dog alone on a familiar route, as "
                 "long as the dog weighs well under what the child does and does not pull or react to other dogs. "
                 "Practice together first, teach them never to wrap the leash around a wrist and to cross the street "
                 "to avoid off-leash dogs, and keep strong or reactive dogs an adult's job."],
     "ask": "",
     "weight": 0.1},
]
