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
