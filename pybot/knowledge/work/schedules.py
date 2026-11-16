"""Work: working hours and schedules (full-time, part-time, the 9-to-5, flexible schedules,
overtime, night shifts).

"full time" and "hours a week" turn up in study, parenting and exercise questions, and
"overtime" in sports, so those contexts are excluded. Remote-work asks go to workplaces.py."""

NOT_STUDY = ["student", "students", "study", "studying", "school", "college", "university", "homework",
             "mom", "dad", "parent", "parents", "parenting", "daycare", "preschool", "kid", "kids", "child",
             "children", "baby", "rv", "travel", "traveling", "caregiver"]
NOT_EXERCISE = ["work out", "working out", "workout", "workouts", "exercise", "exercising", "gym", "practice",
                "practise", "train", "training", "run", "running", "walk", "walking", "cardio", "sleep",
                "sleeping", "screen", "tv", "games", "gaming", "volunteer", "volunteering", "dog", "puppy"]
SCHED_ASK = ["schedule", "schedules", "hours", "how many hours", "typical", "week", "workweek", "work week",
             "days", "mean", "means", "considered", "count as", "counts as", "standard", "normal", "usual",
             "how long", "what time"]

ENTRIES = [
    {"id": "work.schedule.full_time",
     "any": ["full time"],
     "also": [SCHED_ASK],
     "not": NOT_STUDY + ["part time", "remote", "remotely", "from home"],
     "answers": ["Full-time usually means 35 to 40 hours a week, most often Monday to Friday, about 8 hours a day "
                 "such as 9 a.m. to 5 p.m. with a lunch break. Some jobs use other patterns, like four 10-hour days "
                 "or rotating shifts, and in the US 30 or more hours a week is the line large employers use for "
                 "full-time health benefits."]},
    {"id": "work.schedule.part_time",
     "any": ["part time"],
     "also": [SCHED_ASK],
     "not": ["full time", "remote", "remotely", "from home", "summer job", "teen", "teenager", "jobs for"],
     "answers": ["Part-time usually means fewer than 30 to 35 hours a week, often 15 to 29, with shifts that can "
                 "change from week to week, including evenings and weekends in retail and restaurants. Part-time "
                 "jobs often come with fewer benefits, so ask about paid time off and health coverage if they "
                 "matter to you."]},
    {"id": "work.schedule.full_vs_part",
     "any": ["full time"],
     "also": [["part time"], ["job", "jobs", "work", "working", "employee", "employees", "position", "positions",
                              "difference", "vs", "versus", "better", "or"]],
     "not": NOT_STUDY,
     "answers": ["Full-time jobs usually run 35 to 40 hours a week and are more likely to include benefits like "
                 "health insurance, paid time off and a retirement plan. Part-time jobs, typically under 30 hours, "
                 "pay for fewer hours and often lack benefits, but leave room for school, family or a second job."]},
    {"id": "work.schedule.office_hours",
     "any": ["9 to 5", "nine to five", "work schedule", "work schedules", "working hours", "work hours",
             "typical workday", "typical work day", "typical working day", "typical work week", "typical workweek",
             "standard work week", "standard workweek", "normal work week", "office job", "office jobs",
             "office schedule", "business hours", "hours do most people work", "office workers"],
     "also": [["typical", "usual", "usually", "standard", "normal", "average", "common", "how many", "what time",
               "regular", "most office", "most jobs", "most people work", "start and end", "start and finish"]],
     "not": NOT_STUDY + NOT_EXERCISE + ["remote", "remotely", "from home", "full time", "part time", "flexible",
                                        "job categories", "types of jobs", "kinds of jobs", "night shift",
                                        "what are some", "examples of", "list of", "jobs are there"],
     "answers": ["Most office jobs run Monday to Friday, roughly 9 a.m. to 5 p.m. with a 30- to 60-minute lunch "
                 "break, which comes to 35 to 40 hours a week. Many employers now allow flexible start times "
                 "between about 7 and 10 a.m. or a hybrid mix of office and home days."]},
    {"id": "work.schedule.hours_per_week",
     "any": ["hours a week", "hours per week", "hours each week", "hours in a week", "hours a day",
             "hours per day"],
     "also": [["job", "jobs", "work", "working", "employee", "employees", "employer", "employers", "office",
               "career", "shift", "shifts"],
              ["how many", "typical", "average", "normal", "usual", "standard", "most people", "legal", "too many",
               "too much"]],
     "not": NOT_STUDY + NOT_EXERCISE + ["part time"],
     "answers": ["Most full-time jobs are around 40 hours a week, usually five 8-hour days; France's legal workweek "
                 "is 35 hours, and many European countries sit between 35 and 40. Anything under about 30 to 35 "
                 "hours a week usually counts as part-time, and regularly working over 50 raises the risk of "
                 "burnout."]},
    {"id": "work.schedule.flexible",
     "any": ["flexible schedule", "flexible schedules", "flexible hours", "flexible working", "flexible work",
             "flextime", "flex time", "flexi time", "flexitime", "compressed work week", "compressed workweek",
             "compressed schedule", "four day work week", "4 day work week", "four day week", "4 day week",
             "four day workweek", "4 day workweek", "job sharing", "job share", "flexible work arrangement"],
     "not": ["remote", "remotely", "from home"],
     "answers": ["Common flexible setups are flextime (you choose your start and end times around core hours like "
                 "10 to 3), compressed weeks such as four 10-hour days, part-time or job sharing, and hybrid or "
                 "remote days. To ask for one, propose a specific schedule, explain how your work and availability "
                 "will be covered, and suggest a trial of a month or two."]},
    {"id": "work.schedule.overtime",
     "any": ["overtime"],
     "also": [["pay", "paid", "salary", "salaried", "hourly", "wage", "wages", "job", "work", "boss", "employer",
               "employee", "employees", "shift", "shifts", "hours", "rules", "law", "time and a half"]],
     "not": ["game", "games", "hockey", "football", "basketball", "soccer", "nfl", "nba", "nhl", "match", "team",
             "score", "period", "sudden death", "shootout", "playoff", "playoffs", "tie", "tied", "referee"],
     "answers": ["In the US, hourly (non-exempt) workers must get at least 1.5 times their regular pay for hours "
                 "over 40 in a workweek, while many salaried (exempt) employees aren't covered. A few states, like "
                 "California, also require overtime after 8 hours in a single day."]},
    {"id": "work.schedule.night_shift",
     "any": ["night shift", "night shifts", "overnight shift", "overnight shifts", "graveyard shift", "third shift",
             "rotating shifts", "rotating shift", "shift work", "work nights", "working nights"],
     "answers": ["Keep the same sleep times even on days off as much as you can, sleep in a dark, cool room with "
                 "blackout curtains and earplugs, and wear sunglasses on the way home so morning light doesn't wake "
                 "your brain up. Have caffeine early in the shift rather than in the last few hours, and eat a "
                 "light meal before sleeping."]},
]
