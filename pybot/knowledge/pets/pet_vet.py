"""Vet asks that pet_species and the dog entries leave out: professional dental cleanings, keeping
vet bills down, when to go to an emergency vet, and questions to ask at a check-up. Without these,
"teeth cleaned at the vet" got the routine-visit fallback row, vet costs got travel budgeting and
an emergency vet got packing tips. They answer for any pet; other kept animals are vetoed where the
answer is about cats and dogs."""

from .pet_food import EATERS, NOT_EATERS
from .words import NOT_DOG

_VET = ["vet", "vets", "vet's", "veterinarian*", "veterinary", "animal hospital*", "clinic"]
# The user is a vet or a veteran, not a pet owner.
_NOT_OWNER = ["i am a vet", "i am a veterinarian", "as a vet", "as a veterinarian", "vet school", "veterinary school",
              "student loan*", "salary", "career", "veteran*", "va benefits", "military", "the army", "my unit"]

ENTRIES = [
    {"id": "pets.vet.dental_cleaning",
     "any": ["teeth cleaned", "teeth cleaning", "dental cleaning*", "dental", "dentistry", "cleaning his teeth",
             "cleaning her teeth", "clean his teeth", "clean her teeth", "scale and polish", "tooth extraction*",
             "teeth pulled", "tooth pulled"],
     "also": [EATERS, _VET + ["anesthesia", "anaesthesia", "anesthetic", "sedat*", "worth it", "safe", "cost*",
                              "how much", "how often", "professional*"]],
     "not": NOT_EATERS + _NOT_OWNER + ["brush*", "toothpaste", "teething", "baby teeth", "chew*", "dental chew*", "food", "kibble",
                          "insurance"],
     "answers": ["A professional dental cleaning is worth it once tartar or red gums show up: under anesthesia the vet "
                 "cleans above and below the gumline, takes X-rays and treats bad teeth, which brushing can't do. "
                 "Blood work beforehand makes anesthesia very safe even for older pets. Most dogs and cats need one "
                 "every one to three years, usually $300 to $1,000 depending on extractions."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.vet.costs",
     "any": ["save money", "saving money", "afford*", "expensive", "cost*", "bills", "bill", "cheap*", "low cost",
             "pay for", "payment plan*", "financ*"],
     # The vet is the pet word: "the cost of vet visits" names no pet.
     "also": [_VET + ["vet care", "vet visits", "vet bills"]],
     "not": NOT_EATERS + _NOT_OWNER + ["insurance", "food", "spay*", "neuter*", "dental", "teeth", "adopt*", "how much does it cost to own",
                          "cost of owning"],
     "answers": ["To keep vet bills down, stay on top of yearly check-ups, vaccines and flea and heartworm prevention, "
                 "which cost far less than treating problems. Low-cost vaccine and spay clinics at shelters and vet "
                 "schools help, prices vary a lot between clinics, so compare, and a wellness plan or pet insurance "
                 "covers surprises. CareCredit and Scratchpay let you spread a big bill over months."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.vet.emergency",
     "any": ["emergency vet*", "emergency animal*", "emergency clinic*", "er vet", "24 hour vet*", "after hours vet*",
             "emergency", "emergencies", "urgent care", "go to the er"],
     # A pet's emergency, not "a family emergency, who can watch our dog?".
     "also": [EATERS + _VET, _VET + ["sick", "symptom*", "signs", "hurt", "injur*", "bleed*", "poison*", "breath*",
                                     "seizure*", "collaps*", "is it an emergency", "is this an emergency",
                                     "how do i know", "when should i", "when do i"]],
     "not": NOT_DOG + NOT_EATERS + _NOT_OWNER + ["kit", "first aid kit", "contact*", "fund*", "savings", "insurance"],
     "answers": ["Go straight to an emergency vet for trouble breathing, collapse, a seizure, heavy bleeding, a swollen, "
                 "hard belly with retching, suspected poisoning, a male cat straining to pee, or repeated vomiting. "
                 "Call on the way so they can prepare, bring any medication list and the packaging of whatever your "
                 "pet ate, and keep your pet still and warm in a carrier or on a blanket."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.vet.questions",
     "any": ["questions should i ask", "questions to ask", "questions i should ask", "what should i ask",
             "what to ask", "what do i ask", "things to ask", "what questions"],
     # a pet or a vet must be named: "a doctor's appointment" alone is the user's own check-up
     "also": [_VET + ["check up", "checkup", "check ups", "annual exam", "appointment"], EATERS + _VET],
     "not": NOT_EATERS + _NOT_OWNER + ["shelter", "rescue", "breeder*", "adopt*", "foster*", "groomer*", "sitter*", "trainer*",
                          "walker*", "new vet", "choosing a vet", "choose a vet", "find a vet", "finding a vet"],
     "answers": ["Good questions at a check-up are: Is my pet at a healthy weight, and how much should they eat? Which "
                 "vaccines and flea, tick and heartworm preventives do they need? How do their teeth look? Is this "
                 "behavior or lump normal? And what should I watch for at their age? Bring a list of anything new "
                 "you've noticed, like changes in appetite, thirst or energy."],
     "ask": "",
     "weight": 0.1},
]
