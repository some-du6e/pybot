"""Older cats and dogs, one ask at a time: senior bloodwork, what an older pet costs at the vet, joint
supplements, acupuncture, play for an old cat, and an older dog rather than a puppy for an elderly
owner. Older-dog care with no such angle (stairs, confusion, exercise) is dog_senior.py; before
these, the broad vet and joints rows answered every one with off-facet text."""

from .pet_food import by_species
from .words import CAT, CAT_MORE, NOT_DOG, OTHER_PETS, PET, PUPPY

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
                                    "anesthe*", "anaesthe*", "surgery", "dental", "spay*", "neuter*", "allerg*"],
     "answers": ["A senior blood panel checks kidney and liver function, blood sugar, thyroid level and red and white "
                 "cell counts, often with a urine test and blood pressure. It is usually worth it: kidney disease, "
                 "hyperthyroidism and diabetes are common after about 10 and show up in the blood months before a "
                 "pet acts sick, while they are easier and cheaper to treat. Doing it yearly also gives your vet a "
                 "baseline to compare against."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.senior.costs",
     "any": ["vet bill*", "vet cost*", "health cost*", "medical cost*", "medical bill*", "cost", "costs", "costly",
             "expens*", "afford*", "price*"],
     "also": [PETS, SENIOR],
     "not": NOT_DOG + OTHER_PETS + PUPPY + ["insurance", "insure*", "food", "feed*", "kibble", "adoption fee*",
                                            "euthan*", "put down", "put to sleep", "cremat*", "burial", "funeral"],
     "answers": ["Plan on two checkups a year with bloodwork, roughly $200 to $500 a year, a dental cleaning every "
                 "year or two at $300 to $1,000 (more with extractions), and possibly daily meds for arthritis, "
                 "thyroid or kidney problems at $30 to $100 a month. Ask the shelter or rescue for the medical "
                 "records and any known conditions, and keep an emergency fund, since insurance will not cover "
                 "problems that started before you enrolled."],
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
         "They can help a bit: omega-3 fish oil (EPA and DHA) has the best evidence for easing arthritis "
         "stiffness, and glucosamine with chondroitin, as in Cosequin, helps some cats after four to six weeks. "
         "Have your vet confirm it is arthritis first and ask about Solensia, a monthly pain shot made for cats, "
         "since supplements alone rarely do enough; soft steps up to favorite spots and a low-sided litter box help "
         "too.",
         "They can help a bit: omega-3 fish oil (EPA and DHA) has the best evidence for easing arthritis "
         "stiffness, and glucosamine with chondroitin, as in Dasuquin or Cosequin, or green-lipped mussel helps "
         "some dogs after four to six weeks. Have your vet confirm it is arthritis and give a dose for his "
         "weight, and ask about a dog pain reliever if he is sore, since supplements alone rarely do enough; "
         "keeping him lean helps his joints most.",
         "They can help a bit: omega-3 fish oil (EPA and DHA) has the best evidence for easing arthritis "
         "stiffness, and glucosamine with chondroitin helps some pets after four to six weeks. Have your vet "
         "confirm it is arthritis and give a dose by weight, and ask about a proper pet pain reliever, since "
         "supplements alone rarely do enough; keeping your pet lean helps the joints most.")],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.senior.acupuncture",
     "any": ["acupuncture", "acupuncturist*", "electroacupuncture"],
     "also": [PETS],
     "not": NOT_DOG + OTHER_PETS,
     "answers": [by_species(
         "It can help some cats: small studies show acupuncture eases arthritis pain and stiffness, it is very "
         "safe, and many cats relax during sessions. It works best alongside proven care like weight control and "
         "a vet-prescribed pain reliever, not instead of it. Look for a vet certified in veterinary acupuncture "
         "(CVA), expect about $50 to $120 a session, weekly at first, and judge it after four to six visits.",
         "It can help some dogs: small studies show acupuncture eases arthritis pain and stiffness, it is very "
         "safe, and most dogs relax during sessions. It works best alongside proven care like weight control, a "
         "vet-prescribed pain reliever and omega-3s, not instead of them. Look for a vet certified in veterinary "
         "acupuncture (CVA), expect about $50 to $120 a session, weekly at first, and judge it after four to six "
         "visits.",
         "It can help some pets: small studies show acupuncture eases arthritis pain and stiffness, and it is "
         "very safe. It works best alongside proven care like weight control and a vet-prescribed pain reliever, "
         "not instead of it. Look for a vet certified in veterinary acupuncture (CVA), expect about $50 to $120 a "
         "session, weekly at first, and judge it after four to six visits.")],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.senior.cat_play",
     "any": ["play", "plays", "playing", "playtime", "toy", "toys", "exercise*", "active", "activity", "games",
             "moving", "enrichment"],
     "also": [CAT + CAT_MORE, SENIOR],
     "not": NOT_DOG + ["kitten", "kittens", "dog", "dogs", "puppy", "food", "litter"],
     "answers": ["Yes, gentle play keeps an older cat's joints, weight and mind in better shape, and most seniors "
                 "still enjoy it in short bursts. Try two or three 5-minute sessions a day with a wand toy dragged "
                 "slowly along the floor near a favorite resting spot, or treats tossed a short way, and skip jumping "
                 "games if your cat is stiff. A puzzle feeder or a sunny window perch adds easy enrichment between "
                 "sessions."],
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
     "answers": ["For most people in their 70s or 80s, yes: an adult pet of five or more is usually house-trained, "
                 "past the chewing stage and calmer, while a puppy or kitten needs months of training, night-time "
                 "trips outside and lots of energy. Look for a calm, small or medium dog that does not pull on the "
                 "leash, or a mellow adult cat, and ask shelters about senior-for-senior programs, which often lower "
                 "the adoption fee."],
     "ask": "",
     "weight": 0.1},
]
