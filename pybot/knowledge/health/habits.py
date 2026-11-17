"""Health: everyday habits. Boosting low energy, drinking less alcohol, and wearing a mask when
germs are going around.

Waking up tired and how much sleep you need are the sleep entries', the afternoon slump is
school.health.afternoon_slump, energy drinks are food.energy_drinks, alcohol and stress is
health.stress.alcohol, and alcohol and sleep is sleep.alcohol.
"""

from ._shared import PETS, STRESS_WORDS

ENTRIES = [
    {"id": "health.habits.energy",
     "any": ["boost my energy", "boost energy", "more energy", "increase my energy", "energy levels",
             "energy level", "low energy", "no energy", "lack of energy", "run down", "drained", "sluggish",
             "lethargic", "feel more energetic", "energy boost", "natural energy", "get my energy back",
             "zero energy", "low on energy"],
     "not": PETS + ["energy drink*", "home", "house", "electric*", "solar", "bill", "bills", "renewable*", "battery",
                    "batteries", "phone", "laptop", "car", "physics", "kinetic", "potential", "kid*", "child*",
                    "toddler*", "son", "daughter", "afternoon", "after lunch", "team", "class", "students",
                    "party", "crowd", "audience", "song*", "music", "playlist", "room", "decor*", "colors",
                    "crystal*", "drain", "drains", "sink", "pool", "battery drain*", "sleep*", "nap*", "insomnia",
                    "workout*", "work out", "working out", "exercis*", "gym", "run", "running", "training", "game",
                    "match", "race", "pre workout"],
     "answers": ["Keep a regular sleep schedule, get outside in daylight in the morning, and move for even 10 to 15 "
                 "minutes, since a brisk walk lifts energy more than another coffee. Eat regular meals with protein "
                 "and fiber instead of sugary snacks, drink water through the day, and stop caffeine by early "
                 "afternoon. If you're still worn out after a few weeks, ask your doctor to check your iron, thyroid "
                 "and vitamin D."],
     "ask": ""},
    {"id": "health.habits.tired_coffee",
     "any": ["coffee", "caffeine", "espresso", "energy drink", "energy drinks"],
     "also": [["tired", "sleepy", "exhausted", "drowsy", "wake me up", "stay awake", "keep me awake", "groggy",
               "worn out"]],
     "not": PETS + ["kid*", "child*", "teen*", "baby", "babies", "pregnan*", "before bed", "at night", "sleep*",
                    "insomnia", "dog", "cat", "shop", "cafe*", "barista*", "maker", "machine", "grinder", "beans",
                    "recipe*", "how to make", "brew*", "after lunch", "afternoon slump", "decaf"],
     "answers": ["A cup of coffee is fine if it's before about 2 pm, since caffeine stays in your system for six "
                 "hours or more and can cost you tonight's sleep. Drink a glass of water first, as tiredness is often "
                 "mild dehydration, and a 10-minute walk outside works surprisingly well too. If you can, a 20-minute "
                 "nap right after the coffee leaves you sharper than either alone."],
     "ask": ""},
    {"id": "health.habits.tired_workout",
     "any": ["work out", "working out", "workout", "exercise", "exercising", "go to the gym", "hit the gym",
             "the gym", "go for a run", "go running", "train", "training"],
     "also": [["tired", "exhausted", "sleepy", "low energy", "drained", "worn out", "no energy", "fatigued"]],
     "not": PETS + ["after work", "after a long day", "tired after", "too tired after", "after my workout",
                    "after a workout", "after exercise", "after exercising", "after running", "after the gym",
                    "sick", "cold", "flu", "fever", "sore", "injur*", "kid*", "child*", "dog", "cat", "pregnan*",
                    "why am i", "why do i", "always tired", "tired all the time", "sleep*", "nap*", "insomnia",
                    "tired of", "sick of", "bored", "boring", "motivat*"],
     "answers": ["If you're just a bit sluggish, a light or moderate workout usually leaves you with more energy, so "
                 "start with a 10-minute warm-up and see how you feel. Rest instead if you've slept badly for a few "
                 "nights, feel run down or ill, are sore all over, or your resting heart rate is higher than usual, "
                 "since pushing hard then raises your injury risk. A walk or gentle yoga is a good middle ground."],
     "ask": ""},
    {"id": "health.habits.drink_less",
     "any": ["drink less", "drinking less", "cut back on alcohol", "cut down on alcohol", "cut back on drinking",
             "cut down on drinking", "reduce my drinking", "stop drinking", "quit drinking", "less alcohol",
             "quit alcohol", "give up alcohol", "giving up alcohol", "sober curious", "dry january", "dry month",
             "drinking too much alcohol", "drink too much alcohol", "too much alcohol"],
     "not": PETS + STRESS_WORDS + ["water", "coffee", "soda", "pop", "juice", "caffeine", "sugar", "milk", "tea",
                                   "energy drink*", "plant*", "baby", "babies", "pregnan*", "sleep", "party",
                                   "wedding", "mocktail*"],
     "answers": ["Set a limit, like no more than one or two drinks on any day and several alcohol-free days a week, "
                 "and decide it before you go out. Alternate each drink with water, switch to smaller glasses or "
                 "lower-strength or alcohol-free beers, and have a line ready when someone offers another. Apps like "
                 "Try Dry help you track it, and if cutting down feels hard, your doctor or a group like AA can "
                 "help."],
     "ask": ""},
    {"id": "health.habits.mask",
     "any": ["mask", "masks", "face mask", "face masks", "n95", "kn95", "surgical mask*"],
     "also": [["flu", "cold", "colds", "sick", "germs", "virus*", "flu season", "cold season", "covid", "plane",
               "flight", "crowd*", "public", "subway", "bus", "train", "clinic", "doctor*", "hospital"]],
     "not": PETS + ["skin", "sheet mask*", "clay mask*", "skincare", "skin care", "acne", "hair mask*", "halloween",
                    "costume*", "sleep mask*", "eye mask*", "snorkel*", "ski", "scuba", "paint*", "dust", "sanding",
                    "mold", "smoke", "wildfire*", "pollen", "allerg*", "hockey", "goalie", "welding", "masquerade"],
     "answers": ["A mask is worth it in crowded indoor places like planes, buses and clinics while flu and colds are "
                 "going around, and whenever you're sick yourself, to protect others. A well-fitting N95 or KN95 "
                 "filters far better than a cloth or loose surgical mask, as long as it covers your nose and chin "
                 "without gaps. Outdoors or in uncrowded spaces it matters much less."],
     "ask": ""},
]
