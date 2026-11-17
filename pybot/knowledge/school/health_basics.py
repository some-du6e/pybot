"""Grade-school health and hygiene: why we wash hands, brush teeth, bathe, drink water, sneeze,
cover coughs and get fevers, answered the way a school lesson asks them.

Personal symptoms and care for babies or pets belong to the health and family areas, so those
words are excluded here."""

_HANDS = ["wash hands", "wash your hands", "wash our hands", "wash my hands", "wash their hands", "wash his hands",
          "wash her hands", "washing hands", "washing your hands", "washing our hands", "washing my hands",
          "washing their hands", "hand washing", "handwashing", "hand wash", "hand hygiene", "washing of hands",
          "clean hands", "wash the hands"]
_CARE_NOT = ["baby", "babies", "infant*", "newborn*", "toddler*", "dog", "dogs", "cat", "cats", "puppy", "kitten",
             "pet", "pets"]

ENTRIES = [
    {"id": "school.health.why_wash_hands",
     "any": _HANDS,
     "also": [["why", "important", "importance", "reason", "reasons", "need to", "should we", "should you",
               "should i", "should people", "germs", "when"]],
     "not": ["how long", "seconds", "dry skin", "eczema", "cracked", "lotion", "soap brand*", "raw chicken",
             "raw meat", "sweater", "laundry", "delicates", "clothes"],
     "answers": ["Washing your hands with soap is one of the best ways to stop germs spreading. Your hands pick up "
                 "bacteria and viruses from everything you touch, and those germs get into your body when you touch "
                 "your eyes, nose or mouth; soap breaks them apart and water rinses them away. Wash before eating, "
                 "after using the toilet and after coughing or sneezing."]},
    {"id": "school.health.how_wash_hands",
     "any": _HANDS,
     "also": [["how long", "seconds", "how should", "how do", "how to", "properly", "right way", "correct way", "steps",
               "best way"]],
     "not": ["dry skin", "eczema", "cracked", "lotion", "sweater", "laundry", "delicates", "clothes", "dishes",
             "machine"],
     "answers": ["Wash your hands for at least 20 seconds, about as long as humming \"Happy Birthday\" twice. Wet them, "
                 "lather soap over the backs of your hands, between your fingers and under your nails, rinse under "
                 "running water and dry them with a clean towel."]},
    {"id": "school.health.why_brush_teeth",
     "any": ["brush teeth", "brush your teeth", "brush our teeth", "brush my teeth", "brush their teeth",
             "brushing teeth", "brushing your teeth", "brushing our teeth", "brushing my teeth", "brushing their teeth",
             "brushing of teeth", "brush his teeth", "brush her teeth", "teeth brushing", "brush the teeth"],
     "also": [["why", "important", "importance", "what happens", "reason", "need", "how often", "how many times",
               "should"]],
     "not": _CARE_NOT + ["electric", "brand", "best toothbrush", "hair", "toothbrush to buy", "gums bleed",
                         "bleeding", "braces", "after eating", "before or after"],
     "answers": ["Brushing removes plaque, a sticky film of bacteria that turns the sugar in food into acid; the acid "
                 "eats holes called cavities in your tooth enamel and makes your gums red and sore. Brush twice a day "
                 "for two minutes with fluoride toothpaste, which strengthens enamel, and floss once a day to clean "
                 "between your teeth."]},
    {"id": "school.health.why_sneeze",
     "any": ["sneeze", "sneezes", "sneezing"],
     "also": [["why", "what makes", "what causes", "cause", "causes", "how come", "what happens", "how does",
               "purpose"]],
     "not": _CARE_NOT + ["allerg*", "hay fever", "pollen", "stop sneezing", "medicine", "constantly", "all day",
                         "every morning", "won't stop", "keep sneezing", "can not stop"],
     "answers": ["A sneeze is your body's reflex for clearing your nose. When something irritates its lining, like "
                 "dust, pollen, pepper or a cold virus, nerves signal your brain, which fires a powerful blast of air "
                 "out through your nose and mouth to blow the irritant away. Bright sunlight makes about one in four "
                 "people sneeze, too."]},
    {"id": "school.health.why_fever",
     "any": ["fever", "fevers"],
     "also": [["why", "what causes", "cause", "causes", "what is a", "what makes", "how does", "purpose", "how come",
               "what temperature", "how high", "good for"]],
     "not": _CARE_NOT + ["hay fever", "cabin fever", "scarlet fever", "yellow fever", "dengue", "fever dream*",
                         "spring fever", "saturday night fever", "my son", "my daughter", "my kid", "my child",
                         "bring down", "reduce", "lower", "treat", "medicine", "should i go", "doctor", "er",
                         "emergency"],
     "answers": ["A fever is your immune system turning up the heat to fight an infection. When germs like viruses or "
                 "bacteria get in, your body signals your brain to raise your temperature above the normal 37 C "
                 "(98.6 F); many germs multiply more slowly when it's warmer, and your immune cells work faster. A "
                 "temperature of 38 C (100.4 F) or higher counts as a fever."]},
    {"id": "school.health.why_drink_water",
     "any": ["drink water", "drinking water", "drink enough water", "need water", "water important",
             "water is important", "water good for", "stay hydrated", "staying hydrated", "hydration",
             "drink lots of water", "drink plenty of water", "body need water", "bodies need water", "need to drink water",
             "importance of water", "water do for", "water does for"],
     "also": [["why", "important", "importance", "need", "benefit*", "good for", "what does", "what do", "how does",
               "reason"]],
     "not": _CARE_NOT + ["plant", "plants", "how much", "how many", "filter*", "tap", "bottled", "safe to drink",
                         "travel*", "abroad", "hike", "hiking", "run", "running", "marathon", "workout", "gym",
                         "electrolyte*", "sports drink*", "pregnan*", "headache"],
     "answers": ["Your body is about 60% water, and it needs a steady supply to work properly: water carries nutrients "
                 "and oxygen to your cells, keeps your temperature steady through sweat, cushions your joints, helps "
                 "digestion and flushes out waste. Even mild dehydration can cause headaches, tiredness and trouble "
                 "concentrating."]},
    {"id": "school.health.cover_cough",
     "any": ["cover your mouth", "cover our mouth", "cover our mouths", "cover your nose", "cover my mouth",
             "cover their mouth", "cover their mouths", "into your elbow", "into my elbow", "into the elbow",
             "into our elbow", "your elbow", "cover a cough", "cover your cough", "cover coughs", "cover a sneeze",
             "cover sneezes", "cover your sneeze", "cough into", "sneeze into", "cover when you cough",
             "cover when you sneeze"],
     "answers": ["Covering your mouth catches the tiny droplets you spray when you cough or sneeze, which can carry "
                 "cold and flu germs a couple of meters to other people and onto surfaces. Coughing into your elbow "
                 "or a tissue is best, because germs on your hands spread to everything you touch next; if you use a "
                 "tissue, throw it away and wash your hands."]},
    {"id": "school.health.why_bathe",
     "any": ["take a bath", "take baths", "taking a bath", "have a bath", "bathe", "bathing", "take a shower",
             "taking a shower", "take showers", "shower every day", "bath every day", "shower daily", "bathe daily",
             "wash our bodies", "wash your body", "wash our body", "keep our bodies clean", "keep your body clean",
             "keep clean", "stay clean"],
     "also": [["why", "important", "importance", "need", "how often", "reason", "should"]],
     "not": _CARE_NOT + ["bath bomb*", "shower head", "shower curtain", "baby shower", "bridal shower",
                         "meteor shower*", "april showers", "cold shower*", "hot shower*", "before bed", "sleep",
                         "morning or night", "hair", "workout", "gym", "eczema", "dry skin", "house", "home",
                         "kitchen", "car", "room"],
     "weight": 0.05,
     "answers": ["Washing your body with soap and water removes sweat, dead skin, dirt and the bacteria that feed on "
                 "them and cause body odor, and it helps prevent skin infections and rashes. Most kids need a bath or "
                 "shower every day or two, and every day once they reach puberty or after sweaty sports."]},
    {"id": "school.health.hygiene",
     "any": ["hygiene", "personal hygiene", "good hygiene", "hygienic"],
     "also": [["why", "important", "importance", "what is", "what does", "mean", "habits", "examples", "good",
               "practice", "practices", "rules"]],
     "not": _CARE_NOT + ["dental", "oral", "sleep hygiene", "food hygiene", "kitchen", "restaurant", "feminine",
                         "menstrual", "period", "work", "office", "hospital"],
     "answers": ["Good personal hygiene means keeping your body clean so germs don't spread and you stay healthy and "
                 "comfortable around others. The key habits are washing your hands with soap, bathing or showering "
                 "regularly, brushing your teeth twice a day, wearing clean clothes and covering coughs and sneezes."]},
    {"id": "school.health.how_germs_spread",
     "any": ["germs spread", "germs get", "germs travel", "germs move", "spread germs", "spreading germs",
             "germs enter", "germs come from", "illness spread", "colds spread", "flu spread", "sickness spread",
             "diseases spread", "disease spread", "viruses spread", "virus spread", "infections spread",
             "catch a cold", "catch colds"],
     "also": [["how", "why", "where"]],
     "not": _CARE_NOT + ["my son", "my daughter", "my kid", "my child", "always", "keep getting", "every time",
                         "so often", "travel*", "flight", "plane", "work", "office", "stop", "after", "vaccine",
                         "immune", "boost", "medicine", "symptom*", "what should", "what to", "best", "eat",
                         "remedy", "remedies", "feel better", "recover*", "how long"],
     "answers": ["Germs spread in four main ways: through droplets in the air when people cough, sneeze or talk; "
                 "through touch, from hands, door handles and shared toys to your eyes, nose or mouth; through food or "
                 "water that isn't clean; and through bites from insects like mosquitoes. Washing hands and covering "
                 "coughs block the most common routes."]},
]
