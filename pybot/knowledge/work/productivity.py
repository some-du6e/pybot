"""Work: getting your own work done. Time management, focus and distractions, procrastination,
meeting your deadlines, prioritizing a long list, and juggling several projects.

These asks also come up about studying and housework, so each entry needs a work word and keeps
school and home out. A coworker or vendor who misses deadlines is in conflict.py and
relationships.py; "what is time management" is a glossary term."""

from ._people import FAMILY, SCHOOL, WORK

NOT_HERE = FAMILY + SCHOOL + ["chores", "housework", "cleaning", "homeschool*", "my house", "at home with",
                              "vendor*", "supplier*", "contractor*", "coworker*", "colleague*", "employee*",
                              "my team", "my staff", "team members", "definition", "what is time management",
                              "what does time management mean"]

_PRIORITIZE = ("Sort your list with the Eisenhower matrix: do what's urgent and important now, schedule what's "
               "important but not urgent, delegate what's urgent but minor, and drop the rest. When two deadlines "
               "clash, ask your manager which comes first rather than guessing. How many things are on your plate "
               "right now?")

ENTRIES = [
    {"id": "work.productivity.time_management",
     "any": ["time management", "manage my time", "managing my time", "manage time", "managing time",
             "use my time", "using my time", "plan my day", "planning my day", "plan my workday", "not enough time",
             "run out of time", "never have enough time", "waste time", "wasting time", "more time at work"],
     "also": [WORK],
     "not": NOT_HERE + ["mean", "means", "meaning"],
     "weight": 0.05,
     "answers": ["Start each day by choosing your top three tasks, block time in your calendar for them, and do the "
                 "hardest one first while your energy is high. Batch email into two or three set times, work in 25 "
                 "to 50 minute focus sessions with notifications off, and say no to tasks that don't fit your "
                 "priorities. What usually eats up your day?"]},
    {"id": "work.productivity.focus",
     "any": ["stay focused", "staying focused", "lose focus", "losing focus", "trouble focusing", "can not focus",
             "hard to focus", "focus better", "improve my focus", "distracted", "distraction*", "concentrate",
             "concentrating", "concentration", "mind wanders", "keep getting interrupted", "zone out", "zoning out"],
     "also": [WORK],
     "not": NOT_HERE + ["chatty", "talks too much", "noise from", "neighbors", "adhd medication", "driving"],
     "weight": 0.05,
     "answers": ["Silence notifications and close email and chat while you work in focused blocks of 25 to 50 "
                 "minutes, and keep your phone in a drawer or another room. Noise-canceling headphones or a 'do not "
                 "disturb' status help in open offices, and jotting stray thoughts on a notepad lets you get back to "
                 "the task. What distracts you most at work?"]},
    {"id": "work.productivity.procrastination",
     "any": ["procrastinat*", "put things off", "putting things off", "keep putting off", "putting off tasks",
             "avoid tasks", "avoiding tasks", "can not get started", "hard to get started", "trouble getting started"],
     "also": [WORK],
     "not": NOT_HERE,
     "weight": 0.05,
     "answers": ["Shrink the first step until it feels easy, like 'open the file and write the headings', and set a "
                 "timer for just 10 minutes; starting is the hard part. Do the task you're avoiding first thing, "
                 "break big projects into small pieces with their own mini-deadlines, and tell someone when you'll "
                 "have a draft ready. What kind of tasks do you tend to put off?"]},
    {"id": "work.productivity.deadlines",
     "any": ["missing deadlines", "miss deadlines", "miss my deadlines", "missed deadlines", "missed a deadline",
             "meet deadlines", "meeting deadlines", "meet my deadlines", "meeting my deadlines", "tight deadline*",
             "deadline pressure", "behind on my work", "behind at work", "fall behind", "falling behind",
             "always late with", "keep missing", "hit my deadlines", "make deadlines", "short deadline*"],
     "also": [WORK + ["deadline*", "project*", "tasks", "assignments at work"]],
     "not": NOT_HERE + ["my employee*", "my direct report*", "one of my", "behind on rent", "behind on bills",
                        "behind on payments"],
     "weight": 0.05,
     "answers": ["Break each project into small steps with their own mini-deadlines, plan backward from the due date, "
                 "and add a buffer of about 20% for surprises. Start the hardest piece first, and if a deadline is "
                 "at risk, tell your manager early with a new date; a heads-up two days before beats an apology "
                 "after. What usually makes you run late?"]},
    {"id": "work.productivity.prioritize",
     "any": ["prioritiz*", "prioritis*", "set priorities", "my priorities", "too much to do", "too many tasks",
             "so many tasks", "everything is urgent", "everything feels urgent",
             "most important tasks", "urgent and important", "eisenhower"],
     "also": [WORK + ["tasks", "to do list*", "workload", "deadline*", "projects"]],
     "not": NOT_HERE + ["eisenhower was", "president"],
     "weight": 0.05,
     "answers": [_PRIORITIZE]},
    # "Where to start" alone is any goal's opener ("I'm trying to find a new job / dress more professionally /
    # start a business, but I don't know where to start"), so it means a long list only next to one.
    {"id": "work.productivity.prioritize_start",
     "any": ["know where to start", "what to do first", "where do i start", "where to begin"],
     "also": [["tasks", "to do list*", "to dos", "workload", "deadline*", "too much to do", "so much to do",
               "so much work", "too much work", "too many things", "so many things", "piling up", "backlog",
               "swamped", "buried in"]],
     "not": NOT_HERE + ["dress*", "wear", "wearing", "clothes", "clothing", "outfit*", "wardrobe*", "attire"],
     "weight": 0.05,
     "answers": [_PRIORITIZE]},
    {"id": "work.productivity.multitasking",
     "any": ["multitask*", "multi task*", "juggle", "juggling", "too many things at once", "many projects at once",
             "several projects", "multiple projects", "too many projects", "switching between tasks",
             "keep switching", "spread too thin", "stretched too thin"],
     "also": [WORK + ["projects", "tasks", "deadline*"]],
     "not": NOT_HERE + ["circus", "juggling balls", "learn to juggle", "how to juggle", "juggle balls", "kids"],
     "weight": 0.05,
     "answers": ["Multitasking is mostly fast switching, which costs time and causes mistakes, so batch similar tasks "
                 "and give one thing your full attention for 25 to 50 minutes at a time. Keep a single list of every "
                 "project with its next step, check email and chat at set times, and ask your manager to rank "
                 "priorities when everything feels urgent. How many projects are you juggling right now?"]},
]
