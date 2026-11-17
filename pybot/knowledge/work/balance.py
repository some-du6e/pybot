"""Work: work-life balance. Boundaries between work and personal life, family time, balance in
general, work email after hours, saying no to extra work, taking time off without guilt,
fitting in exercise, hobbies and self-care around a job.

Each entry needs a work word, so "balance" in yoga or a budget and "boundaries" with a parent
stay out. How many vacation days people get and asking the boss for a day off are in pay.py;
quick workouts for a busy week are in fitness."""

from ._people import BOSS, COWORKER, FAMILY, SCHOOL, WORK

NOT_HERE = SCHOOL + ["yoga", "balance board", "balance exercises", "my balance", "lose my balance", "balance a budget",
                     "bank balance", "balance sheet", "account balance", "wheel balanc*", "balance bike", "tire*",
                     "hormone*", "ph balance"]
WORK_TIME = WORK + ["work time", "work emails", "work email", "work calls", "work phone", "work laptop",
                    "busy with work", "busy at work", "with work", "from work", "work long hours",
                    "working long hours", "work late", "working late", "work so much", "work a lot"]

ENTRIES = [
    {"id": "work.balance.boundaries",
     "any": ["boundar*", "separate work", "separating work", "separate my work", "separating my work",
             "work and personal life", "work from my personal", "work from personal", "work and my personal",
             "personal life", "work stays at work", "work into my personal", "work creeps into", "always available",
             "always on call", "on call 24"],
     "also": [WORK_TIME + ["personal life", "personal time", "work take over", "work takes over", "work taking over",
                          "work from home", "working from home", "work into", "work does not"]],
     "not": NOT_HERE + ["kids", "children", "toddler*", "teen*", "my mother", "my father", "my mom", "my dad",
                        "in law*", "partner", "family time", "time with my family", "spend more time with my"],
     "weight": 0.05,
     "answers": ["Pick a fixed end time and close the laptop then, turn off work notifications on your phone after "
                 "hours, and keep work out of your bedroom or living room if you work from home. Tell your team when "
                 "you're reachable, so nobody expects late-night replies. Is it the hours, the messages, or both?"]},
    {"id": "work.balance.family_time",
     "any": ["family time", "time with my family", "time with my kids", "time with my children", "time with the kids",
             "time for my family", "work and family", "family and work", "balancing family", "balance family",
             "spend more time with my", "miss my kids", "missing my kids", "family life", "home life",
             "my kids grow up", "time with my husband", "time with my wife", "time with my partner"],
     "also": [WORK_TIME],
     "not": NOT_HERE + ["vacation ideas", "activities to do", "things to do", "game night", "movie*"],
     "weight": 0.1,
     "answers": ["Block family time in your calendar like a meeting and protect it: a firm end to the workday, phones "
                 "away at dinner and one weekend day kept work-free. Planning the week on Sunday helps, and if school "
                 "runs or pickups clash with work, ask about flexible hours or a remote day. What eats into your family time most?"]},
    {"id": "work.balance.general",
     "any": ["work life balance", "life balance", "balance work and life", "balance between work",
             "better balance", "find a balance", "finding a balance", "find balance", "finding balance",
             "balance my work", "balancing work", "balancing my work", "balance work", "work and life",
             "work and my life", "work is taking over", "work takes over", "work is my life", "no life outside work",
             "live to work"],
     "not": NOT_HERE + ["family time", "time with my family", "time with my kids", "boundar*", "school and work",
                        "work and school", "study and work", "college and work", "what does work life balance mean",
                        "what is work life balance"],
     "weight": 0.05,
     "answers": ["Set a clear stop time and stick to it, turn off email and chat notifications after hours, and take "
                 "your full lunch break and all your vacation days. Then schedule what recharges you, like exercise, "
                 "a hobby or time with friends, as firmly as a meeting. What's taking up most of your time outside "
                 "work hours?"]},
    {"id": "work.balance.after_hours_email",
     "any": ["email* at night", "email* after hours", "after hours", "after work hours", "outside work hours",
             "outside of work hours", "checking email*", "check email*", "check my email*", "checking my email*",
             "checking work email*", "check work email*", "answer emails", "answering emails", "answer work emails",
             "respond to emails", "messages at night", "slack at night", "texts from my boss", "calls from my boss",
             "emails on weekends", "email on weekends", "emails on the weekend", "work on weekends",
             "working on weekends", "emails on vacation"],
     "also": [WORK_TIME + ["night", "nights", "evening*", "weekend*", "vacation", "bed", "dinner"]],
     "not": NOT_HERE + ["spam", "hacked", "inbox zero", "too many emails", "unsubscribe", "phishing", "password",
                        "doctor", "pharmacy", "store*", "restaurant*", "gym"],
     "weight": 0.1,
     "answers": ["Turn off email notifications after a set time, or take work email off your phone, and use scheduled "
                 "send so your own late messages don't set expectations. Tell your team you reply during work hours "
                 "and that anything truly urgent can come by phone; most people respect a clear rule. Does your job "
                 "expect you to be on call?"]},
    {"id": "work.balance.say_no",
     "any": ["say no", "saying no", "turn down", "turning down", "decline", "declining", "push back on", "take on more",
             "taking on more", "extra work", "extra tasks", "extra projects", "too many requests", "keep asking me",
             "keeps asking me", "always say yes", "can not say no", "more responsibilities", "more work on me",
             "dumping work on me", "dumps work on me", "piling work on me"],
     "also": [BOSS + COWORKER + WORK],
     "not": NOT_HERE + FAMILY + ["job offer*", "offer", "interview*", "invitation*", "invite", "party", "dessert",
                                 "sugar", "alcohol", "drink*", "credit card", "candidate*", "applicant*", "client*"],
     "weight": 0.1,
     "answers": ["Say no to the task, not the person, and point to your priorities: 'I'd like to help, but I'm on the "
                 "Q3 report until Friday. Should that move, or can I help next week?' Offering an alternative or "
                 "asking your manager to choose keeps you looking cooperative. Who's asking most often, your boss or "
                 "coworkers?"]},
    {"id": "work.balance.time_off",
     "any": ["guilty about taking", "guilt about taking", "feel guilty taking", "feel bad taking", "feel bad about taking",
             "important to take time off", "important to take a vacation", "important to take vacation",
             "importance of time off", "importance of vacation", "need a vacation", "need a break from work",
             "need time off", "mental health day", "unplug on vacation", "disconnect on vacation", "relax on vacation",
             "work on vacation", "working on vacation", "never take vacation", "never take time off",
             "use my vacation days", "use all my vacation", "not taking vacation", "not take vacation",
             "take a break from work", "taking a break from work", "worth taking time off", "should i take time off",
             "time off from work"],
     "not": NOT_HERE + ["how many vacation days", "how many days off", "how do i ask", "ask my boss", "ask my manager",
                        "request time off", "requesting time off", "paid time off policy", "maternity", "paternity",
                        "where should i go", "destination*", "trip ideas"],
     "weight": 0.1,
     "answers": ["Yes, time off matters: regular breaks lower stress and burnout risk, and most people come back "
                 "sharper. Book it a few weeks ahead, hand off your work with a short note, set an out-of-office reply "
                 "and leave the laptop at home; even a long weekend helps. When did you last take a proper break?"]},
    {"id": "work.balance.exercise",
     "any": ["exercise", "exercising", "workout*", "work out", "working out", "gym", "physically active",
             "stay active", "staying active", "stay fit", "get fit", "keep fit", "stay in shape", "get in shape"],
     "also": [["busy work schedule", "work schedule", "full time job", "work full time", "working full time",
               "long hours", "long shifts", "office job", "desk job", "work all day", "busy job", "demanding job",
               "around my job", "around work", "with my job", "with work", "with a job", "workday", "work day",
               "work 50", "work 60", "my shifts", "shift work", "9 to 5"]],
     "not": NOT_HERE + ["what exercises", "which exercises", "stretch*", "back pain", "neck pain", "desk exercises",
                        "exercises at my desk", "exercises i can do at my desk"],
     "answers": ["Schedule it like a meeting: a 20 to 30 minute workout before work, a brisk walk at lunch, or walking "
                 "or cycling part of your commute all count. Short sessions add up, so aim for about 150 minutes of "
                 "moderate activity a week, and keep a gym bag packed so there's no excuse. What time of day suits "
                 "you best?"]},
    {"id": "work.balance.hobbies",
     "any": ["hobby", "hobbies", "passion project*", "side project*", "creative outlet", "things i enjoy",
             "things i love", "time for myself", "me time", "time for fun"],
     "also": [["full time", "busy schedule", "busy work", "long hours", "work schedule", "after work", "with work",
               "and work", "my job", "with a job", "with my job", "around work", "working full time", "work all day",
               "long shifts", "workweek", "work week", "since i started working"]],
     "not": NOT_HERE + FAMILY + ["make money", "into a business", "into a career", "side hustle*", "income",
                                 "what hobbies", "which hobbies", "hobby ideas", "new hobby", "a hobby to"],
     "weight": 0.05,
     "answers": ["Put it in your calendar: even two 30-minute sessions a week keep a hobby going. Pick a fixed slot, "
                 "like Tuesday evenings or Saturday mornings, keep your supplies ready to grab, and swap out one "
                 "low-value habit, like evening scrolling, to make room. Which hobby are you trying to get back to?"]},
    {"id": "work.balance.self_care",
     "any": ["self care", "take care of myself", "taking care of myself", "look after myself", "looking after myself",
             "take better care of myself", "my wellbeing", "my well being", "my mental health", "stay healthy",
             "staying healthy", "my health"],
     "also": [["long hours", "working long hours", "work long hours", "long shifts", "busy job", "demanding job",
               "stressful job", "full time job", "working full time", "at work", "my job", "workday", "work day",
               "while working", "work schedule", "night shift*", "the office", "desk job", "office job"]],
     "not": NOT_HERE + FAMILY + ["insurance", "doctor", "symptom*", "sick leave", "diet", "nutrition", "night shift",
                                 "night shifts", "sleep"],
     "weight": 0.05,
     "answers": ["Protect the basics first: 7 to 9 hours of sleep, real meals instead of desk snacks, water within "
                 "reach and a short walk or stretch every hour or so. Keep one small daily thing that's just for you, "
                 "like a walk, a call with a friend or a book, and use your breaks and vacation days. What's been "
                 "slipping most lately?"]},
]
