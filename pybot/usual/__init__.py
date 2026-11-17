"""Stable "usual" patterns for asks the live module used to answer with a pointer:

- hours.py: opening days and hours by kind of place, and named places (modules/usual_hours.py);
- daylight.py: sunrise, sunset and day length by month, season and place (modules/daylight.py);
- broadcast.py: who shows the biggest events in the US and the UK (modules/broadcasters.py);
- meals.py: usual meal times by country (modules/meal_times.py).

understanding/live.py treats habitual, seasonal and record asks as general, so these answer
them; a here-and-now ask (today, right now, still, this weekend) stays with the live module.

A place in hours.py:

    {"id": "bank",
     "names": [r"banks?(?! holidays?)", r"credit unions?"],   # regexes on whole words
     "not": [r"food banks?"],                                 # optional; none may match
     "subject": "Banks",                                      # for the holiday templates
     "closes": "federal",                                     # optional: holiday set it closes on
     "us": {"hours": "...", "saturday": "...", "sunday": "...", "holiday": "...",
            "closed_tail": ", though ATMs ...", "check": "Your bank's app ..."},
     "uk": {...}}                                             # optional region variants

Aspects: hours, saturday, sunday, weekend, monday ... sunday as weekday names, weekday, late,
lunch, holiday, and one key per holiday in modules/usual_hours.py HOLIDAYS (christmas,
thanksgiving, easter...). A missing aspect falls back along a short chain, ending at hours.
Answers give the usual pattern for the day asked, then `check`, where to confirm one branch.
Never put in a price, a date or a local name that only the user's city could know.
"""
