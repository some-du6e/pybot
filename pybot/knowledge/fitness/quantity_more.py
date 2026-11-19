"""How long 5K training takes and how long a swim workout should be (task #977), asked on their own or
after beginner tips ("I signed up for my first 5K!" -> "How many weeks do I need to train?")."""

ENTRIES = [
    {"id": "fitness.running.5k_plan_length",
     "any": ["5k", "5 k", "c25k", "couch to 5k", "5 km", "five k", "5 kilometer*", "5 kilometre*"],
     "also": [["how long", "how many weeks", "how many months", "how much time", "how soon", "how quickly"]],
     "not": ["walk", "walking", "stroller", "dog", "dogs"],
     "weight": 0.15,
     "ask": "",
     "answers": ["A 5K is 5 km (3.1 miles). Starting from scratch, expect two to two and a half months of training at "
                 "three runs a week; Couch to 5K runs 9 weeks, moving from run-walk intervals to 30 minutes of steady "
                 "running. If you can already jog 20 minutes, 4 to 6 weeks will do."]},

    {"id": "fitness.swimming.session_length",
     "any": ["swim", "swimming", "swims", "laps", "lap swimming"],
     "also": [["how long per session", "how long each session", "per session", "each session", "how long should i swim",
               "how long should each", "how long should a session", "how long at a time", "how many minutes",
               "how long should my session*", "how long should i stay in"]],
     "not": ["baby", "babies", "toddler", "after eating", "eat", "dog", "dogs", "pool party"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Begin with sessions of 20 to 30 minutes, resting at the wall whenever you need to, and add a few "
                 "minutes each week until you can swim about 45. Three or four sessions a week brings steady progress."]},
]
