"""Work: stress and burnout. Managing work stress, recovering from or preventing burnout, an
overwhelming workload, dreading work, a mistake at work, mindfulness and meditation at work,
and unwinding after a hard day.

Stress words also fit exams, parenting and moving house, so every entry needs a work word, and
asks with their own answers (interview nerves, the signs of burnout, a list of ways to relax)
are kept out with `not` lists."""

from ._people import FAMILY, SCHOOL, WORK

NOT_HERE = FAMILY + SCHOOL + ["interview*", "wedding", "moving house", "pregnan*", "my dog", "my cat", "puppy",
                              "test anxiety", "driving test", "new job", "first day", "first week", "start a new job",
                              "starting a new job", "starting my new job"]
HELP = ["how", "tips", "advice", "ways", "help", "what can i do", "what should i do", "any ideas", "suggest*",
        "manage", "managing", "cope", "coping", "deal with", "dealing with", "handle", "handling", "reduce",
        "reducing", "relieve", "less", "trouble", "struggl*"]

ENTRIES = [
    {"id": "work.stress.manage",
     "any": ["stress", "stressed", "stressful", "stressing", "pressure", "tense", "anxious", "anxiety", "on edge"],
     "also": [WORK, HELP],
     "not": NOT_HERE + ["signs of", "symptoms of", "what causes", "blood pressure", "tire pressure", "water pressure",
                        "burnout", "burned out", "burnt out", "overwhelm*", "dread*", "relax*", "unwind*",
                        "decompress*", "after work", "mindful*", "meditat*", "balance", "family time", "boundar*",
                        "lunch break", "short break", "on my break", "during my break", "breaks at work",
                        "peer pressure", "pressure washer", "pressure cooker"],
     "weight": 0.05,
     "answers": ["Pin down the main source first, whether it's workload, a person or uncertainty, and tackle that: ask "
                 "your manager to rank priorities, block focus time and say no to extras. Daily habits help too: a "
                 "walk at lunch, a fixed finish time, 7 to 9 hours of sleep and slow breathing (in for 4, out for 6) "
                 "when tension builds. What's causing most of the stress right now?"]},
    {"id": "work.stress.burnout",
     "any": ["burnout", "burned out", "burnt out", "burning out", "burn out", "running on empty", "completely drained",
             "emotionally drained", "mentally exhausted", "exhausted all the time"],
     "also": [WORK + ["recover*", "recovery", "get over", "bounce back", "what can i do", "what should i do", "help",
                      "how do i", "how can i", "tips", "advice"]],
     "not": NOT_HERE + ["signs of", "symptoms of", "sign of", "symptom of", "what is burnout", "what does burnout",
                        "prevent*", "avoid*", "before i burn out", "athlete*", "training", "running training",
                        "candle*", "engine", "bulb*", "clutch", "tires"],
     "weight": 0.1,
     "answers": ["Start with rest and limits: take real time off if you can, set a firm finish time, and drop or hand "
                 "off anything that isn't essential. Rebuild sleep, exercise and time with people you enjoy, talk to "
                 "your manager about your workload, and see a doctor or therapist if exhaustion or low mood lasts "
                 "more than a few weeks. How long have you been feeling this way?"]},
    {"id": "work.stress.prevent_burnout",
     "any": ["prevent burnout", "preventing burnout", "avoid burnout", "avoiding burnout", "avoid burning out",
             "not burn out", "before i burn out", "keep from burning out", "stop burnout", "prevent burning out"],
     "not": NOT_HERE + ["athlete*", "training", "candle*"],
     "weight": 0.1,
     "answers": ["Protect your recovery time: a firm end to the workday, real lunch breaks, all your vacation days and "
                 "no email in the evening. Tell your manager early when the workload is too much, rather than when "
                 "you're already exhausted, and keep time each week for exercise, sleep and people outside work. What "
                 "part of your job drains you the most?"]},
    {"id": "work.stress.overwhelmed",
     "any": ["overwhelm*", "too much work", "too much on my plate", "drowning in work", "work overload",
             "overloaded", "swamped", "buried in work", "heavy workload", "huge workload", "workload is too",
             "too much to handle", "can not keep up", "can not cope", "unmanageable", "doing the work of two"],
     "also": [WORK + ["workload", "deadlines", "projects", "tasks", "emails"]],
     "not": NOT_HERE + ["chores", "housework", "my house", "new baby", "laundry", "wedding planning", "information",
                        "choices", "options"],
     "weight": 0.1,
     "answers": ["Get everything out of your head onto one list, then sort it: what's urgent, what can wait and what "
                 "someone else could do. Take that list to your manager and ask, 'Which of these should come first, "
                 "and what can slip?'; that's a normal conversation, and it beats quietly working late. How long has "
                 "the workload been this heavy?"]},
    {"id": "work.stress.dread",
     "any": ["dread*", "anxious before work", "anxious about work", "anxiety about work", "anxiety about going to work",
             "sunday scaries", "sunday night blues", "hate going to work", "do not want to go to work",
             "scared to go to work", "nervous about going to work", "sick at the thought of work",
             "every morning before work", "monday blues"],
     "also": [WORK + ["monday*", "sunday*", "morning*"]],
     "not": NOT_HERE + ["first day", "new job tomorrow", "starting a new job", "start a new job", "dreadlock*",
                        "dread hair"],
     "weight": 0.05,
     "answers": ["Prepare the night before so mornings feel lighter: lay out your clothes, write tomorrow's top three "
                 "tasks and stop checking email after a set time. Slow breathing or a short walk helps in the moment, "
                 "and if the dread is daily, pin down its cause, like a person, the workload or the job itself, and "
                 "talk to someone you trust or a therapist. What part of the day feels worst?"]},
    {"id": "work.stress.mistake",
     "any": ["made a mistake", "made a big mistake", "made a huge mistake", "made a bad mistake", "made an error",
             "messed up", "screwed up", "my mistake", "a costly mistake", "big mistake at work", "mistake at work",
             "mistake on a project", "mistake with a client", "dropped the ball"],
     "also": [WORK + ["project", "client*", "report"]],
     "not": NOT_HERE + ["recipe", "cake", "bread", "hair", "tattoo", "text", "paint", "relationship"],
     "weight": 0.05,
     "answers": ["Own it quickly: tell your manager what happened, what you've already done to limit the damage and how "
                 "you'll prevent it next time. Most managers respect fast honesty far more than a perfect record, so "
                 "fix what you can, note the lesson and move on. Has anyone else noticed it yet?"]},
    {"id": "work.stress.mindfulness",
     "any": ["mindful*", "meditat*", "breathing exercise*", "deep breathing"],
     "also": [WORK + ["at my desk", "during work", "workday", "work day", "work stress", "busy day", "meetings"]],
     "not": NOT_HERE + ["what is mindfulness", "what is meditation", "types of meditation", "kinds of meditation",
                        "lunch break", "short break", "on my break", "during my break", "work break*", "breaks at work",
                        "coffee break", "sleep", "bedtime", "eating"],
     "weight": 0.1,
     "answers": ["Start small: three slow breaths before you open email, a 5-minute guided meditation at lunch with an "
                 "app like Headspace or Calm, or one task done with full attention instead of multitasking. A short "
                 "walk without your phone between meetings counts too, and doing it at the same time each day makes "
                 "it stick. When in your day could you fit five quiet minutes?"]},
    {"id": "work.stress.unwind_after_work",
     "any": ["relax*", "unwind*", "decompress*", "wind down", "winding down", "switch off", "switching off",
             "turn off my brain", "stop thinking about work", "leave work at work", "detach from work", "let go of work",
             "disconnect from work", "recharge", "de stress", "destress"],
     "also": [["after work", "from work", "after a long day at work", "long day at work", "stressful day at work",
               "hard day at work", "workday", "work day", "after my shift", "after a shift", "after a long shift",
               "about work", "workweek", "work week", "after the office", "end of the workday",
               "end of my shift", "work stress"]],
     "not": NOT_HERE + ["lunch break", "short break", "on my break", "during my break", "breaks at work",
                        "vacation", "weekend trip", "kids to bed", "dog", "cat"],
     "weight": 0.1,
     "answers": ["Build a short transition ritual: change out of work clothes, take a 15-minute walk or a workout, and "
                 "write tomorrow's to-do list so work stops looping in your head. Then turn off work notifications "
                 "and do something absorbing, like cooking, a hobby, a show or time with people you like. What do you "
                 "usually enjoy doing in the evening?"]},
]
