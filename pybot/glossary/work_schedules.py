"""Work schedule terms: compressed weeks, flextime, job sharing, shifts (split, rotating, swing,
graveyard), on call, overtime and comp time. Before this file "What is X?" for these got the
four-day-week or night-shift sleep tips, or the fallback. Hybrid and remote work, PTO and the gig
economy are in study_work.py; four-day weeks and full vs part time are knowledge entries
(pybot/knowledge/work/)."""

TERMS = [
    {"term": "compressed workweek", "aka": ["compressed work week", "compressed week", "compressed schedule",
                                            "compressed work schedule", "compressed hours", "compressed workweeks"],
     "def": "A compressed workweek fits your full-time hours into fewer days, most often four 10-hour days instead "
            "of five 8-hour ones, or a 9/80 schedule with every other Friday off. You trade longer workdays for a "
            "longer weekend and fewer commutes."},
    {"term": "9/80 schedule", "aka": ["9 80 schedule", "9 80 work schedule", "9/80 work schedule", "nine eighty schedule"],
     "def": "A 9/80 schedule fits 80 hours into nine working days every two weeks: eight 9-hour days, one 8-hour day "
            "and one day off, usually every other Friday. You work an extra hour most days in exchange for 26 extra "
            "days off a year."},
    {"term": "flextime", "aka": ["flexitime", "flex time", "flex hours", "flexible hours", "flexible working hours"],
     "def": "Flextime lets you choose when you start and finish work, as long as you put in your total hours and are "
            "there for any set core hours, often about 10 a.m. to 3 p.m. It helps you fit work around school runs, "
            "appointments or rush hour."},
    {"term": "core hours", "aka": ["core working hours", "core hours at work"],
     "def": "Core hours are the part of the day when everyone on a flexible schedule must be working, often about "
            "10 a.m. to 3 p.m., so meetings can happen; you choose your start and finish times around them."},
    {"term": "job sharing", "aka": ["job share", "job-share", "job-sharing", "a job share"],
     "def": "Job sharing is when two part-time employees split one full-time job, dividing the hours, pay and duties, "
            "for example one works Monday to Wednesday and the other Wednesday to Friday with a handover. It suits "
            "people who want part-time hours in a role that needs full-time cover."},
    {"term": "split shift", "aka": ["split shifts", "a split shift"],
     "def": "A split shift is a workday broken into two parts with a long unpaid gap between them, like 6 to 10 a.m. "
            "and then 4 to 8 p.m. It's common in restaurants, public transit and home care, where the busy times "
            "come at either end of the day."},
    {"term": "shift work", "aka": ["shift worker", "shift workers", "working shifts", "shift job", "shift jobs"],
     "def": "Shift work is any schedule outside the usual 9-to-5, where a workplace runs in shifts so someone is "
            "always on duty: day, evening (swing) and night (graveyard) shifts, common in hospitals, factories, "
            "police and retail. Shifts can be fixed or rotate between times."},
    {"term": "rotating shift", "aka": ["rotating shifts", "rotating schedule", "shift rotation", "rotating shift work",
                                       "rotating work schedule"],
     "def": "A rotating shift is a schedule where you switch between day, evening and night shifts on a regular "
            "cycle, like a week of days, then a week of nights. It shares out the unpopular shifts fairly but makes "
            "steady sleep harder; rotating forward (days, then evenings, then nights) is easiest on the body."},
    {"term": "swing shift", "aka": ["second shift", "swing shifts"],
     "def": "The swing shift is the evening shift between the day and night shifts, usually about 3 or 4 p.m. to "
            "midnight, also called the second shift. It suits night owls and leaves mornings free."},
    {"term": "graveyard shift", "aka": ["third shift", "graveyard shifts", "overnight shift"],
     "def": "The graveyard shift is the overnight shift, usually around midnight to 8 a.m., also called the third "
            "shift. It's common in hospitals, security, factories and hotels, and often pays a little more, known "
            "as a shift differential."},
    {"term": "shift differential", "aka": ["shift premium", "night differential", "shift diff"],
     "def": "A shift differential is extra pay for working less popular shifts, like evenings, nights or weekends, "
            "often an extra dollar or two an hour or a 10 to 15% bump on your base rate."},
    {"term": "on call", "aka": ["on-call", "being on call", "on call shift", "on call shifts", "on call duty",
                                "on call work", "on call schedule"],
     "def": "Being on call means you're not at work but must stay reachable and ready to come in or handle problems "
            "for a set period, like a night or a weekend. Doctors, IT staff and repair technicians often work on "
            "call, usually for extra pay or time off."},
    {"term": "overtime", "aka": ["overtime pay", "overtime hours", "time and a half"],
     "def": "Overtime is time worked beyond your normal hours. In the US, hourly workers covered by federal law must "
            "get at least time and a half, 1.5 times their usual rate, for every hour over 40 in a week; many "
            "salaried workers are exempt, and rules vary by state and country."},
    {"term": "comp time", "aka": ["compensatory time", "time off in lieu", "lieu time", "comp days"],
     "def": "Comp time (compensatory time) is paid time off given instead of overtime pay for extra hours you "
            "worked, like a day off after a busy weekend. In the US, private employers generally have to pay "
            "overtime in cash, so comp time is mostly a government-job practice."},
    {"term": "staggered hours", "aka": ["staggered shifts", "staggered schedule", "staggered start times",
                                        "staggered working hours"],
     "def": "Staggered hours mean employees start and finish at different set times, like 7, 8 or 9 a.m., so a "
            "workplace is covered for longer and fewer people arrive at once, which eases rush hour and crowding."},
    {"term": "zero hours contract", "aka": ["zero-hours contract", "zero hour contract", "zero-hour contract",
                                            "zero hours contracts"],
     "def": "A zero-hours contract is a job agreement, common in the UK, where the employer doesn't guarantee any "
            "minimum hours and you're paid only for the hours you work. It offers flexibility but makes income "
            "unpredictable."},
]
