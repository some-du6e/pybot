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
