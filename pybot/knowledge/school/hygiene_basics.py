"""Grade-school health and hygiene the existing entries miss: how germs make us sick, how
vaccines work, how to stop germs spreading, how often to shower and to replace a toothbrush,
and what happens to the heart during exercise.

Hand washing, brushing, sneezing, fevers and how germs spread are in health_basics.py; the
glossary defines germs, bacteria, viruses and hygiene."""

from ..pets.words import PET

# Pet words with plurals, possessives and dog breeds ("give my poodle a bath"), from the pets folder.
_PETS = PET + ["bird", "rabbit", "hamster", "guinea pig", "horse"]
_YOUNG = ["baby", "babies", "newborn", "infant", "toddler", "my son", "my daughter", "my kid", "my child"]

ENTRIES = [
    {"id": "school.health.germs_make_sick",
     "any": ["germs make", "germs cause", "bacteria make", "viruses make", "virus make", "germs do", "germs work",
             "germs affect", "germs harm", "germs hurt", "germs attack", "make us sick", "makes us sick",
             "make you sick", "makes you sick", "make people sick", "makes people sick", "get sick from germs",
             "germs get us sick", "germs make us ill", "germs make you ill"],
     "also": [["germ", "germs", "bacteria", "virus", "viruses", "microbe", "microbes", "pathogen*"],
              ["how", "why", "what"]],
     "not": _PETS + _YOUNG + ["food", "eat", "eating", "ate", "milk", "chicken", "meat", "leftover*", "fridge",
                              "travel*", "flight", "plane", "stress", "anxiety", "always", "keep getting", "smell",
                              "air conditioning", "cold weather", "rain", "wet hair", "good bacteria", "probiotic*"],
     "answers": ["Germs like bacteria and viruses make us sick when they get inside the body, through the mouth, "
                 "nose, eyes or a cut, and start multiplying. Bacteria can give off poisons that harm our cells, and "
                 "viruses take over cells to make copies of themselves. The fever, cough and tiredness we feel are "
                 "mostly our immune system fighting back."]},
    {"id": "school.health.vaccines_how",
     "any": ["vaccine", "vaccines", "vaccination", "vaccinations", "immunization", "immunizations",
             "immunisation", "immunisations", "flu shot", "flu shots"],
     "also": [["how do", "how does", "work", "works", "what do", "what does", "why do we", "why do", "why are",
               "important", "protect", "protects", "keep us", "help"]],
     "not": _PETS + _YOUNG + ["rabies", "vet", "travel*", "trip", "abroad", "side effect*", "sore arm", "after my",
                              "after the", "schedule", "how often", "when should", "where can", "where to", "cost",
                              "insurance", "booster", "autism", "safe", "pregnan*", "school require*", "exempt*",
                              "how long", "last", "how many doses", "doses", "how soon", "invent*", "who"],
     "answers": ["A vaccine trains your immune system to recognize a germ before you ever catch it. It holds a "
                 "harmless piece, copy or weakened form of the virus or bacterium, so your body makes antibodies and "
                 "memory cells against it. If the real germ shows up later, your immune system knows it and fights "
                 "it off fast, so you don't get sick or get only mildly ill."]},
    {"id": "school.health.stop_germs",
     "any": ["stop germs", "prevent germs", "keep germs", "germs from spreading", "spread of germs",
             "stop the spread", "prevent the spread", "stop spreading germs", "prevent spreading germs",
             "germ free", "kill germs", "get rid of germs", "reduce germs", "fewer germs", "avoid germs",
             "stop spreading", "prevent spreading", "keep germs away", "protect against germs"],
     "also": [["germ", "germs", "spread", "spreading", "bacteria", "virus", "viruses", "infection", "infections",
               "cold", "colds", "flu"]],
     "not": _PETS + ["kitchen sponge", "cutting board", "plane", "flight", "travel*", "gym", "toothbrush", "laundry",
                     "towel*", "pool", "rumor*", "rumour*", "gossip", "fire", "wildfire", "weed*", "mold", "mould",
                     "cancer", "lice", "bed bug*", "plant*", "garden*"],
     "answers": ["To stop germs spreading, wash your hands with soap for 20 seconds before eating, after the toilet "
                 "and when you come in from outside, and cough or sneeze into a tissue or your elbow. At home, wipe "
                 "the things everyone touches, like door handles, light switches, remotes and taps, don't share "
                 "cups or towels with someone who's ill, and let a sick person rest at home."]},
    {"id": "school.health.replace_toothbrush",
     "any": ["replace my toothbrush", "replace your toothbrush", "replace a toothbrush", "new toothbrush",
             "change my toothbrush", "change your toothbrush", "change toothbrush*", "replace toothbrush*",
             "toothbrush last", "toothbrushes last", "toothbrush head", "brush head", "brush heads",
             "throw away my toothbrush", "toothbrush be replaced", "toothbrush be changed", "change a toothbrush",
             "get a new toothbrush"],
     "also": [["how often", "when", "how long", "how many months", "should i", "do i need", "should you"]],
     "not": _PETS + ["which", "best toothbrush", "recommend*", "buy"],
     "answers": ["Replace your toothbrush, or the head of an electric one, every three to four months, or sooner if "
                 "the bristles look frayed or splayed, since worn bristles clean much less well. It's also worth "
                 "swapping it after a cold or flu, and kids often wear theirs out faster."]},
    {"id": "school.health.shower_how_often",
     "any": ["shower", "showers", "showering", "bathe", "bath", "baths", "bathing", "take a bath", "wash my body"],
     "also": [["how often", "how many times", "every day", "everyday", "each day", "daily", "every other day",
               "twice a day", "once a day", "how frequently", "is it bad", "is it okay", "is it ok"]],
     "not": _PETS + _YOUNG + ["clean the shower", "cleaning the shower", "shower head", "showerhead",
                              "shower curtain", "mold", "mould", "grout", "drain", "tile*", "glass", "bathroom",
                              "baby shower", "bridal shower", "meteor shower*", "rain shower*", "water heater",
                              "hot water", "pressure", "tattoo", "piercing", "surgery", "stitches", "pregnan*",
                              "eczema", "sunburn", "hair", "cold shower*", "hot shower*", "salt", "bath bomb*",
                              "bubble bath", "bathtub", "tub", "clean the", "cleaning", "bath mat", "bath towel*"],
     "answers": ["For most people a daily shower is plenty, and every other day is fine too if you're not sweaty or "
                 "dirty; showering more can dry out your skin. Do shower after exercise or a hot, sweaty day, keep "
                 "it to about 5 to 10 minutes in warm rather than hot water, and focus the soap on your armpits, "
                 "groin and feet."]},
    {"id": "school.fitness.heart_exercise",
     "any": ["heart when you exercise", "heart during exercise", "heart when we exercise", "heart when i exercise",
             "heart beat faster", "heart beats faster", "heartbeat faster", "heart rate go up", "heart rate goes up",
             "heart rate increase", "heart rate increases", "heart pump faster", "heart pounds", "heart pound",
             "exercise affect the heart", "exercise affect your heart", "exercise affects the heart",
             "exercise good for your heart", "exercise good for the heart", "exercise help your heart",
             "exercise help the heart", "exercise strengthen the heart", "happens to your heart",
             "happens to the heart", "happens to my heart", "heart work during exercise"],
     "also": [["exercise", "exercising", "workout", "working out", "run", "running", "sport", "sports", "active",
               "activity", "physical activity", "play", "playing", "jog", "jogging", "cardio", "pe"]],
     "not": ["anxiety", "anxious", "panic", "stress", "caffeine", "coffee", "chest pain", "heart attack",
             "palpitation*", "doctor", "skip*", "irregular", "dizzy", "faint*", "pregnan*", "medication", "zone 2",
             "zones", "max heart rate", "maximum heart rate", "target heart rate", "watch", "monitor", "tracker",
             "fitbit", "crush", "love", "romantic", "date", "dog", "cat"],
     "answers": ["When you exercise, your muscles need more oxygen, so your heart beats faster and harder to pump "
                 "more oxygen-rich blood to them. A resting heart beats about 60 to 100 times a minute and can "
                 "roughly double during hard exercise. With regular activity the heart muscle gets stronger, so it "
                 "pumps more blood with each beat and your resting heart rate drops."]},
]
