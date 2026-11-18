"""Health: colds, flu and being sick. Treating a cold (adult or child), avoiding one, sore throats,
coughs, the flu, the flu shot (whether, when, side effects, where, why yearly), staying home from
work or school, feeling better when under the weather, how long you're contagious, antibiotics for
a cold, and fevers (what counts, when to call the doctor).

List asks ("what are some home remedies for a cold?", "symptoms of the flu") belong to the examples
rows health.cold_remedies, health.cold_symptoms and health.flu_symptoms; working out while sick to
fitness.recovery.when_sick; soup and food for a cold to the food entries; "flu shot near me" to the
live module.
"""

import re

from ...understanding import focus
from ._shared import CHILDREN, PETS, is_yesno

COLD = ["a cold", "head cold", "common cold", "chest cold", "my cold", "this cold", "his cold", "her cold",
        "caught a cold", "catch a cold", "catching a cold", "coming down with a cold", "colds", "runny nose",
        "stuffy nose", "blocked nose", "stuffed up", "congestion", "congested", "sniffles", "the sniffles"]

WORKOUT = ["workout*", "work out", "working out", "exercis*", "gym", "run", "running", "jog*", "lift*", "train",
           "training", "yoga", "swim*", "practice", "game"]

FOOD = ["eat", "eating", "food*", "soup*", "recipe*", "meal*", "snack*"]

PREVENT = ["avoid*", "prevent*", "stop getting", "keep getting", "keep catching", "not get", "not getting",
           "stay healthy", "staying healthy", "stay well", "ward off", "protect*", "immune*"]

LIST_ASK = ("list",)


def _focus_has(turn, rx):
    return rx.search(turn.focus or turn.text) is not None


def _cold(turn, ctx):
    if turn.qtype in LIST_ASK:
        return ""  # the examples row health.cold_remedies lists them
    if turn.has_any(CHILDREN):
        return ("For a child's cold, rest, fluids and a cool-mist humidifier help most; saline drops clear a stuffy "
                "nose, and a spoonful of honey soothes a cough in kids over 1. Skip over-the-counter cough and cold "
                "medicines under age 6, and use children's paracetamol or ibuprofen for aches or fever. Call the "
                "doctor for trouble breathing, ear pain, a high fever or symptoms past 10 days.")
    return ("There's no cure, and most colds clear up in 7 to 10 days, but you can feel better meanwhile: rest, "
            "drink plenty of fluids, and try warm drinks with honey and lemon, saltwater gargles for a sore throat, "
            "and a saline spray or a steamy shower for a stuffy nose. Paracetamol or ibuprofen ease the aches. See "
            "a doctor if it lasts beyond 10 days, or you have a high fever or trouble breathing.")


_PREVENT_ASK = re.compile(r"(?:^| )(?:avoid\w*|prevent\w*|stop getting|keep (?:getting|catching)|not (?:get|getting|catch)"
                          r"|stay(?:ing)? (?:healthy|well)|keep\w* (?:me |myself |us )?from|ward\w* off|fight\w* off"
                          r"|protect\w*|immune|catch\w*|get sick|getting sick|stay safe)(?= |$)")


def _prevent(turn, ctx):
    if focus.own_subject(turn) is not None and not _focus_has(turn, _PREVENT_ASK):
        return ""  # "I'm trying to stay healthy this winter. <some other ask>?" is about that ask
    return ("Wash your hands with soap for 20 seconds often, especially before eating and after being out, and keep "
            "your hands away from your eyes, nose and mouth. Get a flu shot each fall, sleep 7 to 9 hours, stay "
            "active, eat plenty of fruit and vegetables, and keep your distance from people who are sick. Wiping "
            "down phones, keyboards and door handles helps too.")


def _sore_throat(turn, ctx):
    if turn.has_any(CHILDREN):
        return ("For a child, offer cool drinks, ice pops and soft foods, and children's paracetamol or ibuprofen "
                "for the pain; warm water with honey helps kids over 1. See a doctor if they have a high fever, "
                "white spots on the tonsils, a rash, drooling or trouble swallowing or breathing, since strep "
                "throat needs antibiotics.")
    return ("Gargle with warm salt water (half a teaspoon of salt in a cup of warm water) a few times a day, sip warm "
            "tea with honey, suck on lozenges and drink plenty of fluids; paracetamol or ibuprofen help with the "
            "pain. Most sore throats clear up within a week. See a doctor if it's severe, lasts longer, or comes "
            "with a high fever, white spots on the tonsils or trouble swallowing or breathing.")


_WORRY = ("worried", "worry", "concerned", "normal", "how long", "lasted", "lasting", "still have", "still coughing",
          "for days", "for a week", "for weeks", "few days", "few weeks", "two weeks", "three weeks", "serious",
          "should i see", "see a doctor", "go to the doctor")


def _cough(turn, ctx):
    if turn.has_any(CHILDREN):
        return ("For a child's cough, warm fluids, a cool-mist humidifier and a spoonful of honey at bedtime (only "
                "over age 1) help most; skip over-the-counter cough medicines under age 6. See a doctor if they're "
                "breathing fast or hard, wheezing, have a high fever or the cough lasts more than three weeks, and "
                "call 911 if their lips look blue.")
    lead = ("A cough after a cold commonly lasts one to three weeks, so a few days isn't usually a worry. "
            if turn.has_any(_WORRY) else "")
    return (lead + "A spoonful of honey, warm drinks, steam from a hot shower, an extra pillow at night and plenty "
            "of fluids soothe most coughs, and lozenges help a tickly throat. See a doctor if it lasts more than "
            "three weeks, or you cough up blood, feel short of breath, or have chest pain or a high fever.")


def _flu_shot(turn, ctx):
    if turn.has_any(("side effect", "side effects", "make me sick", "make you sick", "made me sick",
                     "get sick from", "give me the flu", "give you the flu", "gives you the flu", "get the flu from",
                     "safe", "sore arm", "reaction", "reactions", "hurt", "hurts", "feel sick")):
        return ("The flu shot can't give you the flu, since it contains no live virus. The usual side effects are a "
                "sore arm, and sometimes a mild headache, tiredness, aches or a low fever for a day or two, which "
                "just means your immune system is responding. Serious reactions are very rare; tell the pharmacist "
                "if you've ever had a severe allergic reaction to a vaccine.")
    if turn.has_any(("every year", "each year", "again", "annual", "annually", "yearly", "last year")):
        return ("Flu viruses change from year to year and the protection from the shot fades over a few months, so "
                "each fall's vaccine is updated for the strains expected that winter. That's why a yearly shot is "
                "recommended for everyone 6 months and older.")
    if turn.has_any(("when", "what time of year", "best time", "too late", "how early", "what month")):
        return ("Early fall is ideal, September or October in the Northern Hemisphere, since protection takes about "
                "two weeks to build and needs to last through the winter peak. Getting it later is still worthwhile, "
                "as flu often circulates into spring.")
    if turn.has_any(("where", "how much", "cost", "costs", "free", "price", "pay")):
        return ("Most pharmacies, like CVS and Walgreens, and doctor's offices give flu shots from early fall, often "
                "without an appointment. They're free with most insurance plans, or about $30 to $50 without, and "
                "many workplaces and community clinics run free flu-shot days.")
    lead = "Yes, a" if is_yesno(turn) else "A"
    return (lead + " yearly flu shot is recommended for almost everyone 6 months and older, and it matters most for "
            "people over 65, pregnant women, young children and anyone with asthma, diabetes or heart disease. It "
            "lowers your chance of catching the flu and makes it milder if you do. Pharmacies and doctor's offices "
            "offer it, usually free with insurance.")


def _stay_home(turn, ctx):
    if turn.has_any(CHILDREN) or turn.has_any(("school", "daycare", "day care")):
        return ("Keep them home with a fever, until they've been fever-free for 24 hours without medicine, after "
                "vomiting or diarrhea until 48 hours after it stops, or with a heavy cough, pink eye or if they're "
                "too tired to join in. A mild cold with a runny nose and no fever is usually fine for school, with "
                "tissues and regular handwashing.")
    return ("Stay home if you have a fever, until you've been fever-free for 24 hours without medicine, vomiting or "
            "diarrhea, until 48 hours after it stops, or a heavy cough, or if you feel too unwell to function. With "
            "a mild cold and no fever, going in is usually fine if you wash your hands often, cough into your elbow "
            "and keep your distance.")


_FEVER_WHAT = ("what is a fever", "what counts", "counts as a fever", "considered a fever", "is that a fever",
               "is this a fever", "normal temperature", "normal body temperature", "how high", "what temperature",
               "high fever", "a fever at")


# Asks that are only about fevers beside a body or a sick person (health.fever.how_high).
_BARE_ASKS = ("how high", "what temperature", "what counts", "normal temperature")
_FEVER_NOT = PETS + ["hay fever", "cabin fever", "spring fever", "fever dream*", "saturday night fever",
                     "football fever", "dengue", "yellow fever", "fever tree", "scarlet fever", "oven", "grill",
                     "water heater", "thermostat", "weather", "outside", "symptom*", "go to work", "go to school",
                     "daycare"]


def _fever(turn, ctx):
    if turn.has_any(_FEVER_WHAT):
        return ("A temperature of 38 C (100.4 F) or higher counts as a fever. Normal body temperature is about 37 C "
                "(98.6 F), give or take half a degree, a little lower in the morning and higher in the evening, and "
                "39.4 C (103 F) or more is a high fever in adults.")
    if turn.has_any(CHILDREN):
        return ("Call the doctor right away for any fever of 38 C (100.4 F) or higher in a baby under 3 months. For "
                "older children, call if it reaches 39.4 C (103 F), lasts more than 2 to 3 days, or comes with a "
                "stiff neck, a rash that doesn't fade when pressed, trouble breathing, unusual sleepiness or few "
                "wet diapers. Otherwise rest, fluids and children's paracetamol or ibuprofen help.")
    return ("Rest, drink plenty of fluids and dress in light layers; paracetamol or ibuprofen bring it down if "
            "you're uncomfortable. See a doctor if it's 39.4 C (103 F) or higher, lasts more than three days, or "
            "comes with a stiff neck, a rash, chest pain, trouble breathing or confusion.")


def _cold_supplement(turn, ctx):
    if turn.has_any(("zinc",)):
        return ("Zinc lozenges or syrup started within a day of the first symptoms may shorten a cold by a day or two, "
                "but they can leave a bad taste or nausea, so don't take them for more than a week, and skip zinc "
                "nasal sprays, which can damage your sense of smell.")
    if turn.has_any(("echinacea", "elderberry", "elderberries", "sambucol")):
        return ("The evidence is weak: studies on echinacea and elderberry show small effects at best on how long a "
                "cold lasts, and they don't prevent one. They're generally safe for short use, but rest, fluids and "
                "handwashing matter more.")
    return ("It won't prevent colds for most people, but taking 200 mg or more every day may make them a little "
            "shorter, by about a day, while starting it once you're sick does little. An orange, a kiwi or half a red "
            "pepper covers your daily need, and sleep, handwashing and the flu shot do more to keep you well.")


ENTRIES = [
    {"id": "health.cold.supplements",
     "any": ["vitamin c", "zinc", "echinacea", "elderberry", "elderberries", "sambucol"],
     "also": [["cold", "colds", "flu", "sick", "immune*", "cold season", "flu season", "getting sick", "prevent*",
               "fight off", "sniffles", "illness*", "germs", "winter", "stay healthy", "staying healthy",
               "stay well", "keep healthy"]],
     "not": PETS + ["foods", "food", "sources", "source", "fruit*", "vegetable*", "eat", "rich in", "high in",
                    "skin", "serum*", "face", "sunscreen", "oxide", "kid*", "child*", "baby", "babies", "toddler*",
                    "pregnan*", "cold sore*"],
     "answers": [_cold_supplement],
     "weight": 0.05,
     "ask": ""},
    {"id": "health.immune.boost",
     "any": ["boost my immune", "boost your immune", "boost the immune", "boost immunity", "boost my immunity",
             "immune system", "strengthen my immune", "stronger immune", "immune boost*", "build my immunity",
             "improve my immune", "improve my immunity", "support my immune"],
     "not": PETS + ["autoimmune", "foods", "food", "eat", "eating", "fruit*", "vegetable*", "kid*", "child*",
                    "son", "daughter", "toddler*", "baby", "babies", "how does the immune", "what is the immune",
                    "what does the immune", "how does your immune", "explain", "white blood", "vaccin*"],
     "answers": ["There's no single trick, but the basics work: sleep 7 to 9 hours, eat plenty of fruit, vegetables, "
                 "beans and whole grains, move most days, keep stress and alcohol down, and don't smoke. Stay up to "
                 "date on vaccines like the flu shot, and if you're low on vitamin D in winter, a supplement helps; "
                 "most other immune-boosting supplements do little."],
     "ask": ""},
    {"id": "health.cold.treat",
     "any": COLD,
     "also": [["remed*", "treat*", "get over", "get rid of", "feel better", "relief", "relieve", "help", "helps",
               "fastest", "quick*", "fast", "medicine*", "what can i do", "what should i do", "what to do", "tips",
               "advice", "cure", "recover*", "soothe", "best thing", "take for", "anything i can", "how long",
               "give him", "give her", "give them", "give my", "what can i give", "can i take", "what to take",
               "should i take", "work for", "works for", "good for", "honey", "helpful"]],
     "not": PETS + WORKOUT + FOOD + PREVENT + ["symptom*", "antibiotic*", "contagious", "go to work", "going to work",
                                              "go into work", "at work", "school", "daycare",
                                              "sick day", "flu shot*", "cold sore*", "plant*", "car", "engine",
                                              "cold or flu", "cold and flu", "cold vs", "or the flu", "allerg*",
                                              "difference", "drink*", "tea", "teas", "soup", "vitamin c", "zinc"],
     "answers": [_cold],
     "ask": ""},
    {"id": "health.cold.prevent",
     "any": ["avoid catching", "avoid getting sick", "avoid getting a cold", "avoid getting colds", "avoid the flu",
             "avoid colds", "avoid a cold", "prevent a cold", "prevent colds", "prevent getting sick",
             "prevent the flu", "stop getting sick", "stop getting colds", "keep getting sick", "keep catching colds",
             "keep getting colds", "not get sick", "not getting sick", "stay healthy", "stay well", "staying healthy",
             "ward off", "fight off", "protect myself", "keep from getting sick", "from catching", "catching colds",
             "germs at", "avoid germs", "get sick every", "get sick a lot", "get sick often", "always get sick",
             "always getting sick", "get sick so often", "sick all the time", "sick so often", "getting sick so often"],
     "also": [["cold", "colds", "flu", "sick", "germs", "virus*", "bug", "bugs", "cold season", "flu season",
               "winter", "illness*", "ill", "infection*"]],
     "not": PETS + FOOD + ["wash my hands", "washing my hands", "wash hands", "hand wash*", "handwash*", "sanitizer*",
                           "how often", "flu shot*", "flu jab*", "flu vaccin*", "vaccin*", "vitamin*", "supplement*",
                           "zinc", "elderberry", "echinacea", "exercise*", "workout*", "mask*", "travel*", "trip",
                           "flight", "plane", "cruise", "cold weather", "warm", "dress", "clothes", "layers", "heating",
                           "plant*", "garden*", "car"],
     "answers": [_prevent],
     "ask": ""},
    {"id": "health.cold.sore_throat",
     "any": ["sore throat", "throat hurts", "throat is sore", "throat is killing me", "scratchy throat",
             "throat is scratchy", "throat pain", "strep throat", "strep", "swollen tonsils", "tonsillitis",
             "painful to swallow", "hurts to swallow", "hurts when i swallow"],
     "not": PETS + WORKOUT + FOOD + ["tea for", "best tea", "which tea", "what tea", "singing", "singer", "voice",
                                     "symptom*", "go to work", "go to school", "contagious"],
     "answers": [_sore_throat],
     "ask": ""},
    {"id": "health.cold.cough",
     "any": ["cough", "coughs", "coughing", "coughed"],
     "not": PETS + WORKOUT + ["cover*", "cough into", "why do we cough", "why do people cough", "why do we sneeze",
                              "whooping", "kennel", "smoker*", "smoking", "laugh*", "cough up the", "cough up money",
                              "elbow", "etiquette", "polite", "symptom*", "go to work", "go to school", "contagious",
                              "mask*",
                              "syrup recipe", "cat", "horse"],
     "answers": [_cough],
     "ask": ""},
    {"id": "health.flu.treat",
     "any": ["the flu", "flu", "influenza"],
     "also": [["have", "got", "caught", "think", "coming down", "treat*", "get over", "recover*", "feel better",
               "what should i do", "what can i do", "what to do", "how long", "help", "medicine*", "tamiflu",
               "antiviral*", "remed*", "rest", "fastest", "quick*"]],
     "not": PETS + WORKOUT + FOOD + PREVENT + ["flu shot*", "flu jab*", "vaccin*", "stomach flu", "bird flu",
                                              "swine flu", "symptom*", "flu season", "cold or flu", "cold and flu",
                                              "cold vs", "or a cold", "or the flu", "difference", "flu like",
                                              "contagious", "go to work", "going to work", "at work", "school",
                                              "daycare", "spanish flu", "pandemic",
                                              "history", "1918"],
     "answers": ["Stay home and rest, drink plenty of fluids, and take paracetamol or ibuprofen for fever and aches; "
                 "most people feel better within a week, though tiredness can linger for two. Call your doctor in "
                 "the first two days if you're over 65, pregnant or have a long-term condition, since antivirals "
                 "like Tamiflu work best early. Get help right away for trouble breathing, chest pain or confusion."],
     "ask": ""},
    {"id": "health.flu.shot",
     "any": ["flu shot", "flu shots", "flu jab", "flu jabs", "flu vaccine", "flu vaccines", "flu vaccination",
             "flu vaccinations", "influenza vaccine", "influenza vaccines"],
     "not": PETS + ["near me", "nearby", "in my area", "open now", "dog", "cat"],
     "answers": [_flu_shot],
     "weight": 0.15,
     "ask": ""},
    {"id": "health.sick.stay_home",
     "any": ["stay home", "stay at home", "go to work", "go into work", "go in to work", "going to work",
             "go to school", "send him to school", "send her to school", "send my son to school",
             "send my daughter to school", "send my kid to school", "send them to school", "keep him home",
             "keep her home", "keep them home", "keep my son home", "keep my daughter home", "keep my kid home",
             "skip work", "miss work", "take a sick day", "take the day off", "call in sick", "work from home",
             "go to daycare", "go to day care"],
     "also": [["sick", "ill", "a cold", "cold", "flu", "fever", "cough*", "sore throat", "vomit*", "throwing up",
               "threw up", "diarrhea", "stomach bug", "contagious", "under the weather", "unwell", "not feeling well",
               "feel awful", "runny nose", "pink eye", "strep"]],
     "not": PETS + ["how do i tell", "how to tell", "what do i say", "what should i say", "text my boss",
                    "email my boss", "message", "excuse", "fake", "sick of", "sick and tired", "homesick",
                    "sick leave", "paid", "pto", "policy", "fired", "cold weather", "too cold", "snow", "commute",
                    "drive", "driving", "car", "bike", "walk to"],
     "answers": [_stay_home],
     "weight": 0.05,
     "ask": ""},
    {"id": "health.sick.feel_better",
     "any": ["under the weather", "feeling sick", "feel sick", "feeling ill", "feel ill", "not feeling well",
             "not feeling good", "not feeling great", "feeling unwell", "feel unwell", "feel awful", "feeling awful",
             "feel crummy", "feeling crummy", "coming down with something", "getting sick", "i am sick",
             "i got sick", "came down with something", "caught a bug", "picked up a bug"],
     "also": [["feel better", "what can i do", "what should i do", "help", "remed*", "recover*", "get better", "tips",
               "advice", "suggest*", "what to do", "anything", "best way", "speed up", "faster", "quick*", "heal"]],
     "not": PETS + WORKOUT + FOOD + ["stomach", "nause*", "throw up", "throwing up", "vomit*", "queasy", "work",
                                    "school", "boss", "sick of", "sick and tired", "homesick", "car sick*",
                                    "carsick", "motion", "seasick", "sea sick", "airsick", "plant*", "mentally",
                                    "anxious", "anxiety", "stress*", "depress*", "sad", "lonely", "feeling down",
                                    "hangover", "hungover", "drunk", "alcohol", "pregnan*", "morning sickness",
                                    "travel*", "trip", "flight", "vacation"],
     "answers": ["Rest as much as you can, keep sipping water, broth or herbal tea, and eat light, easy foods like "
                 "soup, toast, rice or bananas when you feel hungry. Paracetamol or ibuprofen help with aches or a "
                 "fever, and a warm shower or a humidifier eases congestion. If you're getting worse after a few "
                 "days, or have a high fever, trouble breathing or can't keep fluids down, call your doctor."],
     "ask": ""},
    {"id": "health.sick.contagious",
     "any": ["contagious", "infectious", "spread it", "give it to", "pass it on", "pass it to", "catch it from"],
     "also": [["cold", "colds", "flu", "sick", "virus", "bug", "fever", "sore throat", "cough*", "stomach bug",
               "strep"]],
     "not": PETS + ["laugh*", "yawn*", "smile*", "enthusiasm", "energy", "music", "song", "pink eye", "covid",
                    "cold sore*", "herpes", "warts", "lice"],
     "answers": ["A cold is most contagious in the first 2 to 3 days of symptoms and can spread for up to a week, "
                 "and flu from a day before symptoms start until about 5 to 7 days after. Stay home until you've "
                 "been fever-free for 24 hours without medicine, wash your hands often and cough into your elbow to "
                 "protect the people around you."],
     "ask": ""},
    {"id": "health.cold.antibiotics",
     "any": ["antibiotic", "antibiotics"],
     "also": [["cold", "colds", "flu", "virus*", "viral", "sore throat", "cough*", "sinus*", "runny nose",
               "congest*"]],
     "not": PETS + ["alcohol", "drink", "probiotic*", "yogurt", "birth control"],
     "answers": ["No: colds and flu are caused by viruses, and antibiotics only work on bacteria, so they won't help "
                 "you get better faster and can cause side effects. Your doctor may prescribe them for a bacterial "
                 "infection like strep throat, or a sinus infection lasting more than about 10 days. For a cold, "
                 "rest, fluids and pain relievers are what help."],
     "ask": ""},
    {"id": "health.fever.care",
     "any": ["fever", "fevers", "feverish", "running a temperature", "running a high temperature"]
            + [p for p in _FEVER_WHAT if p not in _BARE_ASKS],
     "not": _FEVER_NOT,
     "answers": [_fever],
     "ask": ""},
    # "How high?", "What temperature?" and "a high temperature" name a fever only beside a body or a sick
    # person: "What temperature should I bake chicken at?", "How high should a desk be?" and "How high is
    # Everest?" are not health asks.
    {"id": "health.fever.how_high",
     "any": list(_BARE_ASKS) + ["what temp", "high temperature", "too high", "too hot"],
     "also": [["temperature", "temp", "temps", "thermometer"],
              ["body", "my temperature", "his temperature", "her temperature", "their temperature",
               "your temperature", "a temperature", "baby", "babies", "infant", "infants", "toddler", "toddlers",
               "child", "children", "kid", "kids", "son", "daughter", "newborn*", "sick", "ill", "flu", "covid",
               "infection",
               "forehead", "armpit", "oral", "rectal", "chills", "doctor", "hospital", "tylenol", "ibuprofen",
               "paracetamol", "acetaminophen", "adult", "adults", "person", "dangerous", "worry", "worried"]],
     "not": _FEVER_NOT + ["bake", "baking", "baked", "cook", "cooking", "cooked", "roast*", "fry", "frying",
                          "fried", "chicken", "turkey", "steak", "pork", "beef", "fish", "salmon", "meat", "bread",
                          "cake", "cookies", "pizza", "oil", "candy", "chocolate", "milk", "formula", "bottle",
                          "bottles", "fridge", "freezer", "refrigerator", "pool", "bath", "bathwater", "shower",
                          "water", "room", "rooms", "nursery", "bedroom", "house", "home", "heater", "car", "outdoors",
                          "wash", "washing", "laundry", "dryer", "dishwasher", "tank", "aquarium", "wine", "coffee",
                          "tea", "sleep*", "soil", "plants", "seeds", "garden*", "hair", "iron"],
     "answers": [_fever],
     "ask": ""},
]
