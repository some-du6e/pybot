"""Older cats and dogs, one ask at a time: senior bloodwork, what an older pet costs at the vet, joint
supplements, acupuncture, play for an old cat, and an older dog rather than a puppy for an elderly
owner. Older-dog care with no such angle (stairs, confusion, exercise) is dog_senior.py; before
these, the broad vet and joints rows answered every one with off-facet text."""

from .pet_food import by_species
from .words import CAT, CAT_MORE, DOG, NOT_DOG, OTHER_PETS, PET, PUPPY

PETS = PET + CAT_MORE

# An older pet, without bare "old", which "a 2 year old dog" also has.
AGES = ["%d year old" % n for n in range(7, 24)] + ["%d years old" % n for n in range(7, 24)]
SENIOR = AGES + ["senior", "seniors", "older", "elderly", "aging", "ageing", "geriatric", "old age", "old dog*",
                 "old cat*", "old pet*", "old lab", "old boy", "old girl", "old man", "old lady", "getting old",
                 "getting older", "getting on"]

ENTRIES = [
    {"id": "pets.senior.bloodwork",
     "any": ["bloodwork", "blood work", "blood test*", "blood panel*", "senior panel*", "wellness panel*",
             "chem panel*", "chemistry panel*", "lab work", "labwork", "senior screen*", "blood screen*"],
     "also": [PETS],
     # Reading a result, or bloodwork before surgery, is another ask.
     "not": NOT_DOG + OTHER_PETS + ["came back", "results", "result", "elevated", "high", "low", "abnormal",
                                    "anesthe*", "anaesthe*", "surgery", "dental", "spay*", "neuter*", "allerg*",
                                    "fast", "fasting", "fasted", "eat before", "food before", "feed him before",
                                    "feed her before", "breakfast"],
     "answers": ["A senior panel measures kidney and liver values, blood sugar, thyroid hormone and red and white "
                 "cells, often with a urine sample and a blood pressure reading. For a pet past about 8 to 10 it is "
                 "usually money well spent, because kidney disease, an overactive thyroid and diabetes show in the "
                 "numbers well before symptoms, when they are simpler and cheaper to manage."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.senior.costs",
     "any": ["vet bill*", "vet cost*", "health cost*", "medical cost*", "medical bill*", "cost", "costs", "costly",
             "expens*", "afford*", "price*"],
     "also": [PETS, SENIOR],
     "not": NOT_DOG + OTHER_PETS + PUPPY + ["insurance", "insure*", "food", "feed*", "kibble", "adoption fee*",
                                            "euthan*", "put down", "put to sleep", "cremat*", "burial", "funeral"],
     "answers": ["Budget for a wellness exam with blood and urine tests every six months, about $200 to $500 a "
                 "year, and a dental cleaning every year or two at $300 to $1,000, more if teeth come out. Many "
                 "older pets also need daily medicine for joints, thyroid or kidneys, around $30 to $100 a month. "
                 "Get the medical history from the shelter or rescue and keep a cushion for surprises, since "
                 "insurers exclude conditions that predate the policy."],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.senior.joint_supplements",
     "any": ["joint supplement*", "hip and joint", "glucosamine", "chondroitin", "supplement*", "fish oil",
             "omega 3*", "green lipped mussel*", "cosequin", "dasuquin", "msm"],
     "also": [PETS, ["joint", "joints", "stiff*", "arthritis", "arthritic", "hip", "hips", "mobility", "limp*",
                     "sore", "achy", "getting up", "stairs"] + SENIOR],
     "not": NOT_DOG + OTHER_PETS + ["coat", "skin", "itch*", "shed*", "calming", "anxiety", "probiotic*", "vitamin*",
                                    "puppy food", "pregnan*"],
     "answers": [by_species(
         "Often a little, yes. Fish oil rich in EPA and DHA has the strongest research behind it for stiff "
         "joints, and glucosamine with chondroitin, such as Cosequin for cats, helps some cats after a month or "
         "so. A vet exam should confirm arthritis first; ask about Solensia, a monthly injection that eases "
         "arthritis pain in cats, and add steps up to favorite perches and a low-sided litter box.",
         "Often a little, yes. Fish oil rich in EPA and DHA has the strongest research behind it for stiff "
         "joints, while glucosamine and chondroitin products such as Dasuquin, or green-lipped mussel, help some "
         "dogs, with any change showing after a month or so. Get a vet exam first to confirm arthritis and the "
         "right amount for your dog's size, since many stiff dogs also need a prescription anti-inflammatory, and "
         "keeping him slim takes the most load off his joints.",
         "Often a little, yes. Fish oil rich in EPA and DHA has the strongest research behind it for stiff "
         "joints, and glucosamine with chondroitin helps some pets after a month or so. Get a vet exam first to "
         "confirm arthritis and the right amount for your pet's size, since many also need prescription pain "
         "relief, and keeping your pet slim takes the most load off the joints.")],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.senior.acupuncture",
     "any": ["acupuncture", "acupuncturist*", "electroacupuncture"],
     "also": [PETS],
     "not": NOT_DOG + OTHER_PETS,
     "answers": [by_species(
         "There is some evidence for it: small trials suggest acupuncture can reduce arthritis pain and "
         "stiffness, side effects are rare, and many cats tolerate it calmly. Treat it as an add-on to weight "
         "control and vet pain medicine rather than a replacement. Choose a vet trained in veterinary acupuncture "
         "(a CVA or similar), budget $50 to $120 a session, usually weekly to start, and decide after four to six "
         "sessions whether your cat moves better.",
         "There is some evidence for it: small trials suggest acupuncture can reduce arthritis pain and "
         "stiffness, side effects are rare, and most dogs settle well during treatment. Treat it as an add-on to "
         "weight control, vet pain medicine and omega-3s rather than a replacement. Choose a vet trained in "
         "veterinary acupuncture (a CVA or similar), budget $50 to $120 a session, usually weekly to start, and "
         "decide after four to six sessions whether your dog moves better.",
         "There is some evidence for it: small trials suggest acupuncture can reduce arthritis pain and "
         "stiffness, and side effects are rare. Treat it as an add-on to weight control and vet pain medicine "
         "rather than a replacement. Choose a vet trained in veterinary acupuncture (a CVA or similar), budget "
         "$50 to $120 a session, and decide after four to six sessions whether your pet moves better.")],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.senior.cat_play",
     "any": ["play", "plays", "playing", "playtime", "toy", "toys", "exercise*", "active", "activity", "games",
             "moving", "enrichment"],
     "also": [CAT + CAT_MORE, SENIOR],
     "not": NOT_DOG + ["kitten", "kittens", "dog", "dogs", "puppy", "food", "litter"],
     "answers": ["Yes, as long as it stays gentle: a little play keeps an old cat supple, trim and mentally sharp. "
                 "Aim for a few very short sessions a day, slowly trailing a feather wand across the floor close to "
                 "where your cat naps or rolling a treat a short way, and leave out leaps and climbing if the joints "
                 "are stiff. Puzzle feeders and a window seat give easy stimulation in between."],
     "ask": ""},
    {"id": "pets.senior.older_pet_for_elderly",
     "any": ["older dog*", "senior dog*", "adult dog*", "mature dog*", "older cat*", "senior cat*", "adult cat*",
             "mature cat*", "older pet*", "senior pet*", "older one", "an older", "a senior"],
     "also": [["puppy", "puppies", "kitten", "kittens", "young dog*", "young cat*", "younger"],
              ["my dad", "my mom", "my father", "my mother", "my parents", "my grandma", "my grandpa",
               "my grandmother", "my grandfather", "my grandparents", "grandparent*", "elderly", "retired",
               "retiree*", "lives alone", "living alone", "in his 70s", "in her 70s", "in his 80s", "in her 80s",
               "in their 70s", "in their 80s", "senior citizen*", "aging parent*", "my aunt", "my uncle"]
              + ["%d" % n for n in range(65, 100)]],
     "not": NOT_DOG,
     "answers": ["For someone in their 70s or 80s, usually yes. A dog of five or older tends to be settled, often "
                 "knows house rules already and is past chewing, while a puppy means months of training, toilet "
                 "trips in the night and a lot of energy to manage. Look for a small or medium dog with a relaxed "
                 "temperament that walks nicely on a leash, or a mellow adult cat, and ask local shelters about "
                 "senior-for-senior programs that reduce the fee."],
     "ask": "",
     "weight": 0.1},

    {"id": "pets.senior.swimming",
     "any": ["swim", "swims", "swimming", "hydrotherapy", "underwater treadmill*", "water therapy", "water treadmill*",
             "pool therapy"],
     "also": [DOG, ["joint", "joints", "hip", "hips", "bad hips", "arthritis", "arthritic", "stiff*", "sore",
                    "dysplasia", "elbow*", "knee*", "acl", "cruciate", "mobility", "injury", "surgery",
                    "recover*"] + SENIOR],
     "not": NOT_DOG + OTHER_PETS + PUPPY + ["toy", "toys", "float*", "ear infection*", "swimmer's ear"],
     "answers": ["Yes, swimming is one of the best exercises for a dog with sore hips or arthritis: the water carries "
                 "the body's weight, so muscles get stronger and joints move without pounding. Start with 5 to 10 "
                 "minutes, use a dog life jacket and an easy ramp or steps in and out, and dry off well after; a "
                 "canine hydrotherapy pool or underwater treadmill with a rehab vet is a good option in cold weather "
                 "or after surgery."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.senior.adopt_worry",
     "any": ["will not live as long", "not live as long", "will not live long", "not live long", "less time",
             "short time", "shorter time", "not much time", "few years left", "only have a few years", "heartbreak*",
             "sad", "get attached", "lose them", "lose him", "lose her", "die soon", "pass away soon",
             "too old to adopt", "worth adopting", "worth it"],
     "also": [["senior dog*", "senior cat*", "senior pet*", "older dog*", "older cat*", "older pet*", "old dog*",
               "old cat*", "elderly dog*", "elderly cat*"] + AGES,
              ["adopt", "adopting", "adoption", "rescue", "rescuing", "take in", "taking in", "get", "getting"]],
     "not": NOT_DOG + OTHER_PETS + ["my dog died", "my cat died", "passed away", "put down", "euthan*",
                                    "vet bill*", "cost*", "expens*"],
     "answers": ["The time together can be shorter, but often not as short as people expect: a healthy small or "
                 "medium dog of 7 or 8, or a cat of 10, can have five to eight good years ahead. Most people who "
                 "adopt seniors say the calm, grateful companionship is worth the earlier goodbye, and you give a pet "
                 "that would likely wait longest at the shelter a comfortable home for its last chapter."],
     "ask": "",
     "weight": 0.1},
]
