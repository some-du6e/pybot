"""Cat health asks with a specific angle: hyperthyroidism and its radioactive iodine treatment, and
whether an indoor cat needs heartworm and flea prevention. Thyroid diets are pet_feeding.py; flea
products alone are pets.cats.flea_prevention (cat_care.py)."""

from .words import CAT, CAT_MORE, NOT_DOG, OTHER_PETS

CATS = CAT + CAT_MORE

ENTRIES = [
    {"id": "pets.cats.radioiodine",
     "any": ["radioactive iodine", "radioiodine", "radio iodine", "i 131", "iodine therapy", "iodine treatment",
             "radioactive", "radiation treatment", "radiation therapy"],
     "also": [CATS, ["thyroid", "hyperthyroid*", "iodine", "i 131", "radioactive*"]],
     "not": NOT_DOG + OTHER_PETS + ["cancer", "tumor*", "tumour*"],
     "answers": ["It is one shot of radioactive iodine (I-131), usually given under the skin. The thyroid takes up "
                 "iodine, so the radiation concentrates in the overactive tissue and kills it while healthy tissue "
                 "and other organs are barely touched, and about 95% of cats are cured by that single dose. Your cat "
                 "boards at a licensed hospital for several days to a week while it wears off, then you keep "
                 "cuddles short and dispose of litter as instructed for a couple of weeks. Expect roughly $1,500 to "
                 "$3,000."],
     "ask": ""},
    {"id": "pets.cats.hyperthyroid",
     "any": ["hyperthyroid*", "overactive thyroid", "thyroid"],
     "also": [CATS],
     "not": NOT_DOG + OTHER_PETS + ["food", "foods", "diet", "diets", "feed*", "y d", "kibble", "treats",
                                    "radioactive*", "radioiodine", "i 131", "hypothyroid*", "underactive"],
     "answers": ["Hyperthyroidism is common in cats over 10 and shows as weight loss despite a big appetite, thirst, "
                 "vomiting and restlessness. It is very treatable: daily methimazole pills or a gel rubbed on the "
                 "ear, a prescription iodine-restricted diet like Hill's y/d, or a one-time radioactive iodine "
                 "treatment, which cures most cats. Your vet will also check the kidneys and blood pressure, since "
                 "an overactive thyroid can hide kidney disease."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.indoor_heartworm",
     "any": ["heartworm*", "heart worm*"],
     "also": [CATS, ["indoor*", "inside", "indoors", "house cat*", "never goes out*", "never go out*", "stays in*",
                     "never leaves", "outside", "outdoors", "apartment", "flat"]],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy"],
     "answers": ["Most vets say yes. Fleas hitch a ride indoors on shoes, clothing and other pets, and mosquitoes "
                 "slip in through doors and screens: in one study about a quarter of cats with heartworm were "
                 "indoor-only. Since heartworm in cats can not be cured, a monthly combined preventive like "
                 "Revolution Plus or Bravecto Plus is cheap protection against both."],
     "ask": "",
     "weight": 0.1},

    {"id": "pets.cats.excess_thirst",
     "any": ["drinking a lot", "drinks a lot", "drinking more", "drinks more", "drinking so much", "drinks so much",
             "drinking way more", "drinks way more", "way more water", "more water than usual", "drinking too much",
             "drinks too much", "always thirsty", "very thirsty", "so thirsty", "excessive thirst", "extra thirsty",
             "thirsty", "clumps are huge", "clumps are bigger", "clumps are getting bigger", "larger clumps",
             "always at the water bowl", "constantly drinking", "always drinking", "peeing more", "pees more",
             "bigger clumps", "huge clumps"],
     "also": [CATS, ["water", "drink*", "thirst*", "bowl", "pee*", "clumps", "urinat*"]],
     # Getting a cat to drink enough is pets.drinking_more (cat_gear.py).
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "get her to drink", "get him to drink", "get my cat to drink",
                                    "encourage*", "fountain*", "not drinking", "does not drink", "will not drink",
                                    "barely", "hardly", "dehydrat*"],
     "answers": ["Yes, it is worth a vet visit within a few days: a cat suddenly drinking and peeing more is a classic "
                 "early sign of kidney disease, diabetes or an overactive thyroid, all common in middle-aged and older "
                 "cats. Bring a fresh urine sample if you can, or note how big the litter clumps are, since a blood "
                 "and urine test usually finds the cause, and all three are manageable when caught early."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.weight_loss",
     "any": ["losing weight", "lost weight", "lost a lot of weight", "weight loss", "getting thin", "getting thinner",
             "getting skinny", "getting skinnier", "so thin", "too thin", "so skinny", "too skinny", "skin and bones",
             "bony", "can feel her spine", "can feel his spine", "feel her bones", "feel his bones", "dropping weight"],
     "also": [CATS],
     # Helping a cat slim down is the weight cells; this is weight lost without trying.
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "lose weight", "help her lose", "help him lose", "diet",
                                    "overweight", "obese", "fat", "chubby", "too much weight", "after having",
                                    "after giving birth"],
     "answers": ["A cat that loses weight while eating normally, or even more than usual, most often has "
                 "hyperthyroidism, diabetes or kidney disease, and sometimes intestinal disease, dental pain or "
                 "cancer, so book a vet visit with bloodwork soon rather than waiting it out. Weigh your cat on a "
                 "kitchen or baby scale to track the trend, and tell the vet about any extra thirst, vomiting or "
                 "change in appetite."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.night_yowling",
     "any": ["yowl*", "howl*", "crying at night", "cries at night", "cry at night", "meowing at night", "meows at night",
             "meow at night", "loud at night", "screaming at night", "screams at night", "wailing", "wails",
             "middle of the night", "all night", "at 3 am", "at 4 am", "at 5 am", "at night"],
     "also": [CATS, ["yowl*", "howl*", "cry", "cries", "crying", "meow*", "scream*", "wail*", "loud", "vocal*",
                     "noise*", "noisy"]],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "puppies", "kitten", "kittens", "new cat", "litter"],
     "answers": ["In an older cat, loud yowling at night is often medical: an overactive thyroid, high blood "
                 "pressure, hearing loss or feline cognitive dysfunction, so a vet check with bloodwork is worth "
                 "it. In a young unspayed female it is usually heat. Otherwise it is often boredom or hunger: play "
                 "hard before bed, give a late meal or use a timed feeder, and do not get up to answer it."],
     "ask": "",
     "weight": 0.05},

    {"id": "pets.cats.eye_problem",
     "any": ["eye", "eyes", "eyelid*", "third eyelid"],
     "also": [CATS, ["red", "watery", "weepy", "goopy", "gunk*", "discharge", "squint*", "swollen", "cloudy", "crusty",
                     "infect*", "tearing", "half closed", "pink", "irritated", "runny"]],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "eye color*", "eye colour*", "blue eyes", "green eyes",
                                    "dilated", "slow blink*", "eye contact", "stare*", "staring", "allergic to cats"],
     "answers": ["A red, watery eye in a cat is most often conjunctivitis, frequently from the feline herpes virus, "
                 "though a scratch or ulcer looks similar. Wipe away discharge with a cotton pad and warm water and "
                 "book a vet visit within a day or two, or the same day if your cat is squinting, the eye looks "
                 "cloudy or it is swollen shut. Never use human eye drops, which can make an ulcer worse."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.dry_only",
     "any": ["only dry food", "dry food only", "just dry food", "only kibble", "just kibble", "kibble only",
             "all dry food", "dry food diet", "only eats dry", "only eat dry", "only feed dry", "nothing but dry",
             "only dry", "only feed her kibble", "only feed him kibble", "only feed kibble", "only eats kibble",
             "only eat kibble", "eats only kibble", "eats only dry", "only eats dry food", "nothing but kibble"],
     "also": [CATS],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy"],
     "answers": ["It is not bad as long as the food is complete and balanced, and plenty of cats live long lives on it. "
                 "The drawback is water: dry food is about 10% moisture against 75 to 80% in wet, so dry-only cats "
                 "take in less fluid overall, which raises the risk of urinary crystals and bladder trouble, "
                 "especially in males. Adding one wet meal a day, or a water fountain, is an easy fix."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.fish_daily",
     "any": ["fish", "tuna", "salmon", "sardine*", "seafood"],
     "also": [CATS, ["every day", "daily", "everyday", "too much", "a lot", "all the time", "bad", "safe", "okay", "ok",
                     "healthy", "only", "every meal"]],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "fish oil", "fish tank*", "aquarium*", "my fish",
                                    "pet fish", "fish food", "catfish", "allerg*", "fishing", "fish bowl*",
                                    "fishbowl*", "kitten", "kittens"],
     "answers": ["A fish-flavored cat food that is complete and balanced is fine every day, but plain tuna or other "
                 "human fish daily is not: it lacks nutrients cats need, tuna builds up mercury, and raw fish breaks "
                 "down thiamine, a B vitamin. Keep plain cooked fish to an occasional treat, choose tuna packed in "
                 "water, and rotate in chicken or turkey flavors, since some cats get hooked on fish and refuse "
                 "anything else."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.wall_staring",
     "any": ["staring at the wall", "stares at the wall", "staring at walls", "stares at walls", "staring at nothing",
             "stares at nothing", "staring into space", "stares into space", "staring at the ceiling",
             "stares at the ceiling", "staring at a corner", "stares at the corner", "staring at the corner",
             "stare at the wall", "stare at nothing", "stare into space", "stare at walls", "stare at the ceiling"],
     "also": [CATS],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy"],
     "answers": ["Usually it is nothing: cats hear much higher sounds than we do and are often tracking a bug, a mouse "
                 "in the wall or ticking pipes. Watch for other changes, though: in an older cat, staring along with "
                 "confusion, night yowling or getting lost can be cognitive dysfunction or high blood pressure, and "
                 "staring spells with twitching or a glassy, unresponsive look need a vet to rule out seizures."],
     "ask": "",
     "weight": 0.1},

    {"id": "pets.cats.owner_allergy",
     "any": ["allergic to cats", "allergic to my cat", "allergic to our cat", "allergic to the cat", "cat allerg*",
             "allergies to cats", "is allergic to cats", "are allergic to cats", "sneeze around cats",
             "allergic to her cat", "allergic to his cat"],
     "also": [CATS],
     "not": NOT_DOG + OTHER_PETS + ["dog", "dogs", "puppy", "food allerg*", "allergic to chicken", "allergic to fish",
                                    "my cat is allergic", "my cat has allergies"],
     "answers": ["Often yes, if the allergy is mild. The allergen is a protein called Fel d 1 in cat saliva and skin, so "
                 "spend time with a few cats before adopting; some people react less to a female or a neutered male, "
                 "or to breeds like the Siberian or Balinese. At home, keep the cat out of your bedroom, run a HEPA "
                 "air purifier, wash hands after petting, and ask an allergist about allergy shots or a nasal spray; "
                 "Purina's LiveClear food also cuts the allergen on the cat's coat."],
     "ask": "",
     "weight": 0.1},
]
