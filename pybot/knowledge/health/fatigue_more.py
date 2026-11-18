"""Health: more causes people suspect for tiredness ("I'm feeling tired and I'm not sure why. Could it be my
thyroid?", "Can low vitamin D make you exhausted?", "Is my mattress why I wake up tired?"). Diet and water are
fatigue_causes.py's, low iron health.nutrient.iron.low's, coffee health.habits.tired_coffee's; messages with a
sleep word are pybot/modules/sleep_aspects.py's. Causes that often sit in the context sentence only ("I'm stressed
at work and worn out. How do I relax?") need the cause in the ask clause too ("focus")."""

TIRED = ["tired", "tiredness", "exhausted", "exhaustion", "fatigue", "fatigued", "drained", "sluggish", "worn out",
         "no energy", "low energy", "lack of energy", "lethargic", "run down", "wiped out"]

NOT_CAUSE = ["tired of", "sick of", "recipe*", "ideas", "meal plan*", "dog", "dogs", "cat", "cats", "puppy", "kitten*",
             "plant", "plants", "baby", "babies", "newborn*", "toddler*"]

STRESS = ["stress", "stressed", "stressful", "anxiety", "anxious", "burnout", "burned out", "burnt out", "overwork*",
          "overwhelm*"]
INACTIVE = ["not exercising", "no exercise", "lack of exercise", "not enough exercise", "do not exercise",
            "never exercise", "inactive", "sedentary", "sitting all day", "sit all day", "at a desk all day",
            "not active", "out of shape", "unfit"]
SCREENS = ["screen time", "screens", "staring at a screen", "staring at screens", "on my phone", "phone all day",
           "computer all day", "laptop all day", "computer screen*"]
AGE = ["my age", "getting older", "get older", "old age", "aging", "ageing", "over 40", "over 50", "over 60",
       "in my 40s", "in my 50s", "in my 60s"]
BED = ["mattress*", "pillow*", "my bed", "old bed", "new bed"]
BOOZE = ["alcohol", "wine", "beer", "beers", "booze", "nightcap*", "hangover*", "hungover"]

ENTRIES = [
    {"id": "health.fatigue.thyroid",
     "any": ["thyroid", "hypothyroid*", "underactive thyroid"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["It could be: an underactive thyroid is a common cause of lasting tiredness, often with feeling "
                 "cold, weight gain, dry skin or constipation. A simple blood test checks it, so ask your doctor, "
                 "especially if you notice any of those too."]},
    {"id": "health.fatigue.vitamins",
     "any": ["vitamin d", "vitamin b12", "b12", "vitamin deficienc*", "vitamin levels", "low on vitamins",
             "lack of vitamins", "folate", "vitamin", "vitamins"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["Low vitamin D and low B12 are both common causes of tiredness: vitamin D runs low in winter or if "
                 "you're rarely outdoors, B12 in vegans and people over 50. A blood test shows whether you're short, "
                 "and the fix is usually a modest daily supplement rather than big doses."]},
    {"id": "health.fatigue.depression",
     "any": ["depress*", "low mood", "feeling down", "feel down", "mental health"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["It can be: depression often shows up as tiredness and low energy, with sleeping too much or too "
                 "little and losing interest in things you used to enjoy. If that sounds familiar and has lasted two "
                 "weeks or more, talk to your doctor, because it's very treatable."]},
    {"id": "health.fatigue.stress",
     "any": STRESS,
     "also": [TIRED],
     "focus": [STRESS],
     "not": NOT_CAUSE,
     "not_qtypes": ["ideas"],
     "answers": ["Stress is one of the most common causes: it keeps your body on alert, which is tiring in itself, "
                 "and it spoils sleep, so you wake up unrefreshed. Short breaks, exercise, a calm wind-down before "
                 "bed and sharing the load help; with burnout, real time off matters most."]},
    {"id": "health.fatigue.inactivity",
     "any": INACTIVE,
     "also": [TIRED],
     "focus": [INACTIVE],
     "not": NOT_CAUSE,
     "answers": ["Being inactive makes you more tired, not less: regular moderate exercise lifts your energy within "
                 "a few weeks and deepens your sleep. Start with a brisk 20 to 30 minute walk most days and build up, "
                 "keeping hard workouts a few hours away from bedtime."]},
    {"id": "health.fatigue.screens",
     "any": SCREENS,
     "also": [TIRED],
     "focus": [SCREENS],
     "not": NOT_CAUSE,
     "answers": ["Long hours on screens can tire you out: they strain your eyes and keep your brain busy, and evening "
                 "use pushes your sleep later. Look at something far away for 20 seconds every 20 minutes, get up "
                 "every hour, and put the phone down an hour before bed."]},
    {"id": "health.fatigue.medication",
     "any": ["medication*", "medicine*", "meds", "my pills", "new pills", "tablets", "antihistamine*",
             "antidepressant*", "beta blocker*", "side effect*"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["It might be: tiredness is a common side effect of antihistamines, some antidepressants, blood "
                 "pressure tablets, strong painkillers and anti-anxiety medicines. Check the leaflet or ask your "
                 "pharmacist, and don't stop a prescribed medicine without talking to your doctor first."]},
    {"id": "health.fatigue.winter",
     "any": ["winter", "dark mornings", "dark evenings", "short days", "shorter days", "gets dark early",
             "less daylight", "no sunlight", "lack of sunlight", "not enough sunlight", "seasonal"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["Short, dark days are a common cause: less daylight lets melatonin linger and throws off your body "
                 "clock, so many people feel sluggish in winter. Get outside in the morning light, keep moving and "
                 "keep regular sleep times; if it hits hard every year, ask your doctor about a light box."]},
    {"id": "health.fatigue.allergies",
     "any": ["allerg*", "hay fever", "hayfever", "pollen"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["Allergies can wear you out: the inflammation itself is tiring, a blocked nose spoils your sleep, "
                 "and older antihistamines add drowsiness. A non-drowsy antihistamine or a steroid nose spray, and "
                 "keeping pollen out of the bedroom, usually help."]},
    {"id": "health.fatigue.blood_sugar",
     "any": ["diabet*", "prediabet*", "blood sugar", "insulin"],
     "also": [TIRED],
     "not": NOT_CAUSE,
     "answers": ["It can be: high blood sugar from undiagnosed or poorly controlled diabetes often causes tiredness, "
                 "along with thirst, peeing more and blurry vision. A simple blood test checks it, so see your doctor "
                 "if that sounds familiar."]},
    {"id": "health.fatigue.age",
     "any": AGE,
     "also": [TIRED],
     "focus": [AGE],
     "not": NOT_CAUSE,
     "answers": ["Partly: energy dips a little with age as sleep gets lighter and muscle mass drops, but lasting "
                 "tiredness isn't something to put down to age alone. Staying active and keeping regular sleep times "
                 "help, and if it's new or getting worse, ask your doctor to check iron, thyroid and vitamin levels."]},
    {"id": "health.fatigue.mattress",
     "any": BED,
     "also": [TIRED],
     "focus": [BED],
     "not": NOT_CAUSE,
     "answers": ["It could be: a mattress that sags, is too firm or too soft, or is more than 8 to 10 years old "
                 "causes aches and restless nights, so you wake up tired. If you feel stiff in the mornings or sleep "
                 "better in other beds, it's probably time for a new one."]},
    {"id": "health.fatigue.alcohol",
     "any": BOOZE,
     "also": [TIRED],
     "focus": [BOOZE],
     "not": NOT_CAUSE,
     "answers": ["Alcohol is a common culprit: even a couple of evening drinks cut deep and REM sleep and wake you "
                 "in the night, so you feel drained the next day. Try a few alcohol-free nights a week, or stop "
                 "drinking at least 3 hours before bed, and see if your energy picks up."]},
]
