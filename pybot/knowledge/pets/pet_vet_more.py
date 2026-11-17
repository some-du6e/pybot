"""Vet asks with a specific angle: what a fecal test checks, a pet that is terrified at the vet, and
how a food elimination trial works. Routine visits and prep are pets.dogs.vet_prep (dog_health.py)
and pets.cats.vet_prep (cat_care.py); before these a fecal test got the routine-visit fallback and a
dog shaking at the vet got the shivering answer."""

from .pet_food import by_species
from .words import CAT_MORE, NOT_DOG, OTHER_PETS, PET

PETS = PET + CAT_MORE

_FEAR = ["scared", "afraid", "fear", "fearful", "terrified", "anxious", "anxiety", "nervous", "stress", "stressed",
         "stresses", "shake", "shakes", "shaking", "trembl*", "pant", "pants", "panting", "panic*", "freak*",
         "hates", "hate", "cries", "howls", "growls", "hisses", "bites the vet", "bit the vet", "muzzle"]

ENTRIES = [
    {"id": "pets.vet.fecal_test",
     "any": ["fecal test*", "fecal exam*", "fecal sample*", "fecal float*", "fecal", "faecal", "stool sample*",
             "stool test*", "poop sample*", "poo sample*", "sample of his poop", "sample of her poop"],
     "also": [PETS + ["vet", "vets", "veterinarian"]],
     "not": NOT_DOG + ["blood in", "diarrhea", "my doctor", "colonoscopy"],
     "answers": ["A fecal test looks for intestinal parasites: the lab floats a small bit of poop in a solution so the "
                 "eggs of roundworms, hookworms and whipworms rise to the top, and many clinics also test for "
                 "giardia. Plenty of pets carry worms without looking sick, and some can pass to people, so vets "
                 "suggest one at each yearly checkup and more often for puppies and kittens; bring a fresh sample "
                 "from the last 12 hours in a sealed bag."],
     "ask": ""},
    {"id": "pets.vet.fear",
     "any": ["the vet", "the vets", "the vet's", "vet visit*", "vet trip*", "vet appointment*", "the veterinarian",
             "vet office", "vet clinic", "the clinic", "exam room"],
     "also": [PETS, _FEAR],
     # Carrier training for cats and the general prep asks keep their own entries.
     "not": NOT_DOG + OTHER_PETS + ["carrier", "carriers", "i am nervous", "i am anxious", "i get nervous",
                                    "i am scared", "i am worried", "bill*", "cost*", "afford*", "euthan*"],
     "answers": [by_species(
         "Make the trip calmer in steps: leave the carrier out at home as a bed, spray Feliway on a towel over it "
         "15 minutes before you leave, and keep the car quiet. Ask for a Fear Free or cat-friendly clinic that "
         "lets your cat stay in the carrier's base during the exam, and if the fear is strong, ask your vet about "
         "a pre-visit dose of gabapentin given a couple of hours before.",
         "Make the vet a better place in steps: drop in for a few 'happy visits' where your dog just gets treats "
         "from the staff and leaves, come a little hungry with very tasty treats, and wait in the car until the "
         "exam room is free. Ask for a Fear Free certified vet who examines on the floor or a non-slip mat, and if "
         "the fear is strong, ask about a calming medicine such as gabapentin or trazodone given a couple of hours "
         "before the visit.",
         "Make the vet a better place in steps: bring very tasty treats, wait outside or in the car until the "
         "exam room is free, and keep the trip calm and quiet. Ask for a Fear Free certified vet, and if the fear "
         "is strong, ask about a calming medicine such as gabapentin given a couple of hours before the visit.")],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.food.elimination_diet",
     "any": ["elimination diet*", "elimination trial*", "food trial*", "diet trial*", "hydrolyzed", "hydrolysed",
             "novel protein*", "hypoallergenic diet*", "hypoallergenic food*"],
     "also": [PETS],
     "not": NOT_DOG + OTHER_PETS,
     "answers": ["For 8 to 12 weeks your pet eats only one prescription hydrolyzed diet, or a food with a protein it "
                 "has never had, like rabbit or venison, and nothing else: no treats, table scraps, flavored "
                 "medicines or the other pets' food. If the itching or tummy trouble clears up, the vet has you add "
                 "back the old food, and a flare-up within a week or two confirms the allergy and shows what to "
                 "avoid for good."],
     "ask": "",
     "weight": 0.1},

    {"id": "pets.food.allergy_signs",
     "any": ["food allergy", "food allergies", "allergic to his food", "allergic to her food", "allergic to food",
             "allergic to its food", "food sensitivit*", "food intoleran*", "allergic to chicken", "allergic to beef",
             "allergic to fish", "allergic to grain*", "allergic to something in"],
     "also": [PETS, ["signs", "symptoms", "how do i know", "how can i tell", "how do i tell", "how would i know",
                     "does my cat have", "does my dog have", "could it be", "could she have", "could he have",
                     "might have", "what does", "look like", "think"]],
     # What to feed once the allergy is known is the food entries'.
     "not": NOT_DOG + OTHER_PETS + ["elimination", "food trial", "what food", "which food", "best food",
                                    "recommend*", "brand*", "what should i feed", "what can i feed",
                                    "dietary restriction*", "allergic to cats", "allergic to dogs", "i am allergic"],
     "answers": [by_species(
         "The usual signs are itching around the head, face and neck, scabs, over-grooming or bald patches, and "
         "sometimes vomiting, soft stool or repeat ear infections, all year round rather than in one season. Fleas "
         "and pollen allergies look much the same, so the only reliable test is an 8 to 12 week elimination diet "
         "with a prescription or novel-protein food; blood and hair tests for food allergy are not accurate.",
         "The usual signs are itchy paws, ears, face, belly and rear end, constant paw licking and chewing, repeat "
         "ear infections, and sometimes vomiting, gas or soft stool, all year round rather than in one season. "
         "Fleas and pollen allergies look much the same, so the only reliable test is an 8 to 12 week elimination "
         "diet with a prescription or novel-protein food; blood and saliva tests for food allergy are not "
         "accurate.",
         "The usual signs are year-round itching, over-grooming or licking, repeat ear infections, and sometimes "
         "vomiting or soft stool. Fleas and pollen allergies look much the same, so the only reliable test is an "
         "8 to 12 week elimination diet with a prescription or novel-protein food.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.vet.fasting",
     "any": ["fast", "fasting", "fasted", "no food", "skip breakfast", "eat before", "food before", "feed him before",
             "feed her before", "feed before", "withhold food", "empty stomach", "stop eating"],
     "also": [PETS, ["bloodwork", "blood work", "blood test*", "blood draw", "lab work", "surgery", "anesthesia",
                     "anaesthesia", "spay*", "neuter*", "dental cleaning", "dental", "sedation", "sedated",
                     "procedure", "x ray*", "ultrasound", "operation"]],
     "not": NOT_DOG + OTHER_PETS + ["eats too fast", "eating too fast", "eats so fast", "fast food", "recover*",
                                    "after surgery", "after his surgery", "after her surgery", "after the surgery"],
     "answers": ["Usually yes: for routine bloodwork most vets ask for no food for 8 to 12 hours, since a recent meal "
                 "clouds the sample with fat and raises blood sugar, while water stays fine. Before anesthesia the "
                 "usual rule is no food after midnight or about 8 hours before, but young puppies and kittens fast "
                 "for less and diabetic pets need their own plan, so follow your clinic's instructions."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.signs.pain",
     "any": ["in pain", "hurting", "pain", "sore", "suffering"],
     "also": [PETS, ["how can i tell", "how do i tell", "how do i know", "how would i know", "how can i know",
                     "signs", "is my cat", "is my dog", "tell if", "know if", "tell when", "know when", "hide pain",
                     "hides pain", "hiding pain", "show pain", "shows pain"]],
     "not": NOT_DOG + OTHER_PETS + ["teething", "painkiller*", "pain relie*", "pain medic*", "pain pill*",
                                    "medicine", "ibuprofen", "tylenol", "aspirin", "give my", "end of life",
                                    "euthan*", "put down", "put to sleep", "growing pains", "pain in the"],
     "answers": [by_species(
         "Cats hide pain well, so look for changes: no longer jumping up to favorite spots, missing the litter "
         "box, grooming less or over-licking one area, hiding, sitting hunched with the head low, squinting, or "
         "grumpiness when touched. In an older cat these usually mean arthritis or dental pain, both very "
         "treatable, so a vet visit is worth it, and never give human painkillers, which are toxic to cats.",
         "Watch for limping or stiffness, not wanting to jump, climb stairs or be picked up, panting or "
         "restlessness at rest, licking one spot, a hunched back, shaking, or snapping when one area is touched. "
         "Many older dogs that just seem to slow down are actually in arthritis pain, so a vet visit and a "
         "dog-safe pain reliever can change a lot; never give human painkillers.",
         "Pets hide pain, so look for changes: moving or jumping less, hiding, licking one spot, a hunched "
         "posture, less appetite, or grumpiness when touched. A vet visit is worth it, and never give human "
         "painkillers.")],
     "ask": "",
     "weight": 0.1},
]
