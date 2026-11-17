"""Health: getting older. Which screenings to get, keeping your mind sharp, and exercise at your age,
in the pool's "I'm getting older and ... ?" shape.

Vitamins for older adults belong to the examples row health.vitamins_older, a list of senior exercises
to fitness.senior_exercises, "am I too old to start exercising?" to fitness.start.age, falls to the
home hazard entries, and how often to see the doctor to health.doctor.how_often.
"""

from ._shared import PETS

OLDER = ["older", "getting old*", "aging", "ageing", "as i age", "as we age", "as you age", "my age", "over 50",
         "over 60", "over 65", "over 70", "in my 50s", "in my 60s", "in my 70s", "in my fifties", "in my sixties",
         "turned 50", "turned 60", "turning 50", "turning 60", "senior*", "elderly", "retire*", "older adult*",
         "middle aged", "middle age"]

NOT_OLDER = PETS + ["older brother", "older sister", "older sibling*", "older kid*", "older child*", "older son",
                    "older daughter", "older car", "older house", "older home", "older phone", "older laptop",
                    "older computer", "older model", "older version", "senior year", "senior project", "high school",
                    "college", "senior prom", "aging wine", "aging cheese", "aging beef", "dry aging"]

ENTRIES = [
    {"id": "health.aging.shingles",
     "any": ["shingles vaccine*", "shingles shot*", "shingrix", "shingles jab*", "vaccine for shingles",
             "shot for shingles", "shingles vaccination*"],
     "not": PETS + ["roof*", "roofing", "kid*", "child*"],
     "answers": ["Yes, if you're 50 or older: the shingles vaccine, Shingrix, is recommended for all adults 50 and "
                 "over, even if you've had chickenpox or shingles before. It's two shots two to six months apart and "
                 "prevents more than 90% of cases; a sore arm, tiredness or aches for a day or two are common. Most "
                 "insurance plans and Medicare Part D cover it."],
     "ask": ""},
    {"id": "health.aging.vaccines",
     "any": ["vaccine", "vaccines", "vaccination", "vaccinations", "shots", "immunization*", "jabs", "boosters"],
     "also": [OLDER],
     "not": NOT_OLDER + ["flu shot*", "flu vaccine*", "shingles", "shingrix", "covid", "travel*", "trip", "dog",
                         "cat", "kid*", "child*", "baby", "babies", "how do vaccines", "how vaccines", "history",
                         "invented", "shots of", "photo*", "camera", "basketball", "golf", "tequila", "espresso"],
     "answers": ["The main ones for adults 50 and up are a flu shot every fall (a high-dose one from 65), the "
                 "two-dose shingles vaccine Shingrix, the pneumococcal vaccine against pneumonia, a tetanus booster "
                 "every 10 years, and an RSV vaccine from 75, or from 60 if you have heart or lung disease. Your "
                 "doctor or pharmacist can check which ones you're due for."],
     "ask": ""},
    {"id": "health.aging.joints",
     "any": ["joints hurt", "joint pain", "joints ache", "joints are aching", "achy joints", "aching joints",
             "stiff joints", "joints are stiff", "joints feel stiff", "arthritis", "joints are sore", "sore joints",
             "joint stiffness", "my knees hurt", "knees ache", "my hips hurt", "creaky joints"],
     "not": PETS + ["run", "running", "jog*", "soccer", "basketball", "tennis", "football", "skiing", "after my workout",
                    "after the gym", "what is arthritis", "types of arthritis", "rheumatoid", "kid*", "child*",
                    "weather", "rain", "barometric"],
     "answers": ["Keep moving: low-impact exercise like walking, swimming, cycling and tai chi, plus strengthening the "
                 "muscles around the joint, eases stiffness more than rest does. Warmth helps morning stiffness, "
                 "losing even a little weight takes pressure off knees and hips, and paracetamol or an ibuprofen gel "
                 "helps flare-ups. See a doctor if a joint is red, hot or swollen, or the pain limits daily life."],
     "ask": ""},
    {"id": "health.aging.screenings",
     "any": ["screening", "screenings", "screen for", "tests should i", "tests do i need", "checks do i need",
             "health checks", "health tests", "medical tests", "check ups do i need", "checkups do i need"],
     "also": [OLDER],
     "not": NOT_OLDER + ["job", "tenant*", "background", "movie", "film", "screen time", "screens"],
     "answers": ["The main ones are blood pressure at least yearly, cholesterol and blood sugar every few years, "
                 "colon cancer screening from 45, mammograms every two years for women from 40, a bone density scan "
                 "for women from 65, and lung screening if you've smoked heavily. Keep up eye and hearing checks and "
                 "vaccines like flu, shingles and pneumonia; your doctor will fit the list to your history."],
     "ask": ""},
    {"id": "health.aging.mind_sharp",
     "any": ["mind sharp", "brain sharp", "mentally sharp", "sharp mind", "my memory", "memory", "keep my brain",
             "brain healthy", "brain health", "cognitive", "prevent dementia", "dementia", "alzheimer*",
             "forgetful", "forgetting things", "brain fog"],
     "also": [OLDER],
     "not": NOT_OLDER + ["phone", "computer", "storage", "ram", "memory card*", "memory foam", "mattress", "pillow*",
                         "stick", "usb", "my mom", "my mother", "my dad", "my father", "my grandma", "my grandpa",
                         "my grandmother", "my grandfather", "my parent*", "caregiver*", "caring for", "stress*",
                         "study", "studying", "exam*", "test", "vocabulary", "language", "lyrics", "lines"],
     "answers": ["Exercise is the best-studied habit: about 150 minutes of brisk walking a week boosts blood flow to "
                 "the brain. Keep learning new, challenging things like a language, an instrument or dancing, stay "
                 "socially active, sleep 7 to 8 hours, and eat a Mediterranean-style diet rich in vegetables, fish, "
                 "nuts and olive oil. Treating high blood pressure and hearing loss protects memory too."],
     "ask": ""},
    {"id": "health.aging.exercise",
     "any": ["exercise", "exercises", "exercising", "workout*", "work out", "stay active", "keep active",
             "staying active", "physical activit*", "fitness", "keep fit", "stay fit", "stay in shape"],
     "also": [OLDER],
     "not": NOT_OLDER + ["too old", "too late", "at my age to start", "dog", "cat", "kid*", "child*", "brain",
                         "memory", "mind", "students", "class", "teach*"],
     "answers": ["Walking, swimming, water aerobics, cycling and tai chi are all great, gentle choices. Aim for 150 "
                 "minutes of moderate activity a week, plus strength exercises like sit-to-stands, wall push-ups or "
                 "light weights twice a week, and balance work, like standing on one leg or heel-to-toe walking, to "
                 "prevent falls. Start slowly, and check with your doctor first if you have heart or joint problems."],
     "ask": ""},
]
