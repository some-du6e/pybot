"""Health: stomach trouble. Nausea, food poisoning, heartburn and reflux, a stomach ache, a stomach
bug with vomiting (adult or child), diarrhea, constipation and bloating.

Stress that upsets the stomach belongs to health.stress.stomach, motion sickness to the travel and
transport entries, a pet's upset stomach to pets.dogs.upset_stomach, teas for digestion to
food.drinks.tea_for, and food safety (cooking temperatures, leftovers) to the cooking entries.
"""

from ._shared import CHILDREN, PETS, STRESS_WORDS

# Being sick on the road, at sea, while pregnant or after drinking has entries or advice of its own.
NOT_STOMACH = PETS + STRESS_WORDS + ["nervous", "butterflies", "car sick*", "carsick*", "motion sick*", "seasick*",
                                     "sea sick*", "travel sick*", "airsick*", "roller coaster*", "morning sickness",
                                     "pregnan*", "hangover*", "hungover", "drunk", "alcohol", "make myself",
                                     "bulimi*", "eating disorder*", "tea for", "what tea", "which tea", "best tea",
                                     "teas for"]


def _ache(turn, ctx):
    if turn.has_any(CHILDREN):
        return ("Most tummy aches in kids pass within a few hours and come from gas, constipation, a stomach bug, "
                "eating too much or worry. Let them rest, sip water and eat something bland if they're hungry; a "
                "warm, not hot, water bottle helps. Call the doctor if the pain is severe or constant, moves to the "
                "lower right side, or comes with fever, repeated vomiting or blood.")
    return ("Rest, sip water or peppermint or ginger tea, and stick to small, bland meals like toast, rice, bananas or "
            "plain crackers for a day. A warm water bottle on your belly can ease cramps, and skip fatty or spicy "
            "food, alcohol and coffee until it settles. See a doctor if the pain is severe, sits low on the right "
            "side, lasts more than a couple of days, or comes with fever, blood or vomiting you can't stop.")


def _bug(turn, ctx):
    if turn.has_any(CHILDREN):
        return ("Give small sips of an oral rehydration solution like Pedialyte, about a teaspoon every few minutes, "
                "and keep offering breast milk or formula to babies; bland foods can come back once the vomiting "
                "stops. Call the doctor if they can't keep fluids down, have no wet diaper or pee for 8 hours, are "
                "unusually sleepy, or vomit blood or green bile.")
    return ("A stomach bug like norovirus usually passes in one to three days, and the main job is staying "
            "hydrated: small sips of water or an oral rehydration drink every few minutes, then bland foods like "
            "toast, rice and bananas once the vomiting stops. Wash your hands with soap, since sanitizer doesn't "
            "kill norovirus, and see a doctor if you can't keep fluids down for a day.")


ENTRIES = [
    {"id": "health.stomach.nausea",
     "any": ["nausea", "nauseous", "nauseated", "queasy", "sick to my stomach", "feel like throwing up",
             "feel like i am going to throw up", "feel like vomiting", "want to throw up", "going to be sick",
             "feel like i am going to be sick"],
     "not": NOT_STOMACH,
     "answers": ["Sip small amounts of clear fluids like water, ginger ale or ginger or peppermint tea, and when you "
                 "can eat, start with plain foods like crackers, toast, rice or bananas in small portions. Fresh "
                 "air, resting with your head raised and avoiding strong smells and greasy food help too. See a "
                 "doctor if you can't keep fluids down for a day, or have severe stomach pain, a high fever or "
                 "signs of dehydration."],
     "ask": ""},
    {"id": "health.stomach.food_poisoning",
     "any": ["food poisoning", "ate something bad", "something i ate", "bad sushi", "bad chicken", "bad takeout",
             "bad seafood", "bad oysters", "undercooked chicken", "ate something off", "ate spoiled",
             "ate some spoiled", "ate expired"],
     "not": PETS + ["avoid*", "prevent*", "safe to eat", "safely", "store", "storing", "leftover*", "fridge",
                    "freezer", "thaw*", "defrost*", "cook it", "cooking", "internal temperature", "bbq", "barbecue",
                    "picnic", "potluck", "risk*", "what causes", "how do you get", "bacteria in", "pregnan*"],
     "answers": ["Most food poisoning passes on its own in one to two days. Rest, take small, frequent sips of water "
                 "or an oral rehydration drink like Pedialyte to replace lost fluids, and go back to bland foods like "
                 "toast, rice and bananas once you can keep things down. See a doctor for blood in your stool, a "
                 "fever over 39 C (102 F), vomiting for more than two days or signs of dehydration."],
     "ask": ""},
    {"id": "health.stomach.heartburn",
     "any": ["heartburn", "acid reflux", "reflux", "indigestion", "gerd", "acid indigestion", "burning in my chest"],
     "not": PETS + ["baby", "babies", "infant*", "newborn*", "what is gerd", "what does gerd", "stand for",
                    "soil", "garden*", "battery", "pool"],
     "answers": ["Eat smaller meals, stay upright for two to three hours after eating, and cut back on the usual "
                 "triggers: fatty or fried food, spicy dishes, tomato sauces, citrus, chocolate, coffee, alcohol and "
                 "fizzy drinks. Raising the head of your bed a few inches helps at night, and antacids like Tums or "
                 "Gaviscon give quick relief. See a doctor if it happens more than twice a week or you have trouble "
                 "swallowing."],
     "ask": ""},
    {"id": "health.stomach.ache",
     "any": ["stomach ache*", "stomachache*", "upset stomach", "stomach hurts", "stomach is upset", "stomach pain*",
             "tummy ache*", "tummy hurts", "belly ache*", "bellyache*", "stomach cramp*", "sore stomach",
             "stomach is killing me", "stomach feels", "pain in my stomach", "pain in my belly", "belly hurts",
             "abdominal pain", "stomach is bothering me", "stomach has been bothering me"],
     "not": NOT_STOMACH + ["period", "menstrua*", "cramps from my period", "ab workout", "abs", "crunches",
                           "sit ups", "plank*"],
     "answers": [_ache],
     "ask": ""},
    {"id": "health.stomach.bug",
     "any": ["stomach bug", "stomach flu", "stomach virus", "tummy bug", "norovirus", "gastro", "gastroenteritis",
             "throwing up", "threw up", "vomiting", "been vomiting", "keeps vomiting", "keep vomiting",
             "stop throwing up", "puking", "throw up"],
     "not": NOT_STOMACH + ["feel like throwing up", "feel like i am going to throw up", "want to throw up",
                           "make me throw up", "made me throw up", "induce vomiting", "make them vomit",
                           "make him vomit", "make her vomit", "swallow*", "poison*", "bleach", "dog", "cat",
                           "rehydrat*"],
     "answers": [_bug],
     "ask": ""},
    {"id": "health.stomach.diarrhea",
     "any": ["diarrhea", "diarrhoea", "the runs", "loose stool*", "runny stool*"],
     "not": PETS + ["travel*", "trip", "abroad", "mexico", "india", "pack", "packing", "baby", "babies", "infant*",
                    "newborn*"],
     "answers": ["Keep drinking: water plus an oral rehydration solution like Pedialyte, or broth, replaces the salts "
                 "you lose. Eat small, bland meals such as rice, bananas, toast and potatoes, and skip dairy, fatty "
                 "food, coffee and alcohol for a couple of days; loperamide (Imodium) can help adults if there's no "
                 "fever or blood. See a doctor if it lasts more than two days, or there's blood, a high fever or "
                 "signs of dehydration."],
     "ask": ""},
    {"id": "health.stomach.constipation",
     "any": ["constipat*", "can not poop", "cannot poop", "not pooping", "have not pooped", "hard to poop",
             "trouble pooping", "bowel movement*"],
     "not": PETS + ["baby", "babies", "infant*", "newborn*", "sink", "drain", "toilet is", "pipe*", "traffic",
                    "email*", "work", "files", "printer", "sewer"],
     "answers": ["Most adults need 25 to 30 g of fiber a day, so add fruit (prunes, kiwis and pears are especially "
                 "good), vegetables, beans, oats and whole grains, and drink plenty of water with it. A daily walk "
                 "helps, and so does going when you feel the urge instead of holding it. A fiber supplement like "
                 "psyllium works too; see a doctor if it lasts more than three weeks or comes with blood or severe "
                 "pain."],
     "ask": ""},
    {"id": "health.stomach.bloating",
     "any": ["bloat", "bloats", "bloated", "bloating", "gassy", "flatulence", "farting", "fart a lot", "so much gas", "lot of gas", "trapped gas",
             "gas pain*", "gas and bloating"],
     "not": NOT_STOMACH + ["budget", "software", "code", "app", "apps", "website", "laptop", "computer", "phone",
                           "dog", "cat", "car", "tank", "price",
                           "gas station", "gas prices", "gas mileage", "gas stove", "gas bill", "period",
                           "menstrua*", "water retention", "face", "eyes", "puffy"],
     "answers": ["Eat more slowly and skip fizzy drinks, chewing gum and straws, which all make you swallow air. "
                 "Common culprits are beans, onions, cabbage, broccoli, dairy if you're lactose intolerant, and "
                 "sugar-free sweeteners; a food diary helps spot yours. A short walk after meals and peppermint tea "
                 "ease it, and see a doctor if it's persistent or comes with pain or weight loss."],
     "ask": ""},
]
