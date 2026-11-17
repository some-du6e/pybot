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

    {"id": "school.health.wash_hair",
     "any": ["wash my hair", "wash your hair", "washing my hair", "wash hair", "shampoo my hair", "shampoo your hair",
             "washing your hair", "shampooing"],
     "also": [["how often", "how many times", "every day", "everyday", "daily", "each day", "every other day",
               "how frequently", "is it bad", "is it okay", "is it ok", "too often"]],
     "not": _PETS + _YOUNG + ["dye", "dyed", "color treated", "colored", "bleach*", "after coloring", "lice", "wig",
                              "extensions", "keratin", "perm"],
     "answers": ["Most people do well washing their hair every two or three days; oily or fine hair may need it daily, "
                 "while dry, curly or coily hair can go a week or more. Washing too often strips the natural oils and "
                 "can leave hair dry and frizzy, so shampoo the scalp, condition the ends, and just rinse with water "
                 "after a sweaty workout."]},
    {"id": "school.health.bad_breath",
     "any": ["bad breath", "breath smell", "breath smells", "breath stink", "breath stinks", "smelly breath",
             "halitosis", "freshen my breath", "stinky breath", "morning breath", "breath fresh", "fresh breath"],
     "also": [["how", "get rid", "stop", "fix", "cure", "prevent", "why", "what causes", "cause", "help", "keep",
               "tips", "remedy", "remedies", "what can i do", "what should i do", "what do i do", "worried",
               "embarrass*"]],
     "not": _PETS + _YOUNG,
     "answers": ["Most bad breath comes from bacteria on the teeth and tongue, so brush twice a day, floss daily, and "
                 "gently brush or scrape your tongue. Drink plenty of water, since a dry mouth makes it worse, and chew "
                 "sugar-free gum after meals. If it lasts despite good habits, see a dentist, as gum disease or a "
                 "cavity can be the cause."]},
    {"id": "school.health.prevent_cavities",
     "any": ["prevent cavities", "avoid cavities", "stop cavities", "prevent tooth decay", "avoid tooth decay",
             "stop tooth decay", "prevent a cavity", "fewer cavities", "keep my teeth healthy", "keep teeth healthy",
             "keep your teeth healthy", "cause cavities", "causes cavities", "causes tooth decay", "get cavities",
             "get a cavity", "how do cavities form", "cavities form"],
     "not": _PETS + _YOUNG + ["filling", "fillings", "hurts", "pain", "toothache", "insurance", "cost"],
     "answers": ["To prevent cavities, brush twice a day for two minutes with fluoride toothpaste, floss once a day, and "
                 "cut back on sugary snacks and drinks, especially sipping or snacking all day. Cavities form when mouth "
                 "bacteria turn sugar into acid that eats into the enamel, so rinsing with water after meals and seeing "
                 "a dentist every six months help too."]},
    {"id": "school.health.wash_fruit",
     "any": ["wash fruit", "wash fruits", "wash vegetables", "wash produce", "washing fruit", "washing vegetables",
             "wash my fruit", "wash apples", "wash berries", "wash veggies", "washing produce"],
     "also": [["why", "should", "need to", "important", "do i have to", "do you have to", "is it necessary",
               "how"]],
     "not": ["dog", "cat", "dishwasher"],
     "answers": ["Washing fruit and vegetables rinses off dirt and germs like E. coli and salmonella picked up on the "
                 "farm, in shipping and from other shoppers' hands, plus some pesticide residue. Rub them under cool "
                 "running water for 20 to 30 seconds, even ones you peel, like melons and oranges, since a knife can "
                 "drag germs inside; soap isn't needed."]},
    {"id": "school.health.why_floss",
     "any": ["floss", "flossing", "dental floss"],
     "also": [["why", "important", "need to", "do i need", "do we need", "should i", "point of", "is it necessary",
               "benefits", "really", "should we", "do you need"]],
     "not": _PETS + _YOUNG + ["dance", "dancing", "fortnite", "braces"],
     "answers": ["Flossing cleans between your teeth and just under the gumline, where a toothbrush can't reach. Food and "
                 "plaque left there feed the bacteria that cause cavities between teeth, gum disease and bad breath, so "
                 "dentists suggest flossing, or using interdental brushes or a water flosser, once a day."]},
    {"id": "school.health.clean_nails",
     "any": ["nails clean", "clean my nails", "clean nails", "dirt under my nails", "dirt under nails",
             "clean under my nails", "under my fingernails", "fingernails clean", "nail hygiene",
             "take care of my nails", "healthy nails", "clean fingernails", "clean my fingernails"],
     "not": _PETS + ["polish", "gel", "acrylic*", "manicure", "fungus", "fungal", "paint", "salon", "brittle", "ridges"],
     "answers": ["Keep your nails short and trimmed straight across, and scrub under them with a nail brush and soap when "
                 "you wash your hands, since dirt and germs collect there. Dry your hands well, push back softened "
                 "cuticles gently instead of cutting them, and avoid biting or picking, which spreads germs and damages "
                 "the nail."]},
]
