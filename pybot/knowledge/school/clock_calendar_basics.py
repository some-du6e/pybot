"""Grade-school time facts: leap years, telling time before clocks, how many time zones there
are (in the world and in the US), and why the year has 12 months, the week 7 days and the day
24 hours.

Reading a clock, why we have time zones and daylight saving are in time_measure_basics.py;
pybot/modules/units.py answers "how many X in a Y"; analog vs digital clocks is a compare pair."""

# "every 12 months", "in the last 7 days": a span of time, not a question about the calendar.
_LONG_SPAN_NOT = [w + " " + n + " " + u for w in ("every", "within", "last", "past", "next", "for", "in", "after")
                  for n, u in (("12", "months"), ("twelve", "months"), ("7", "days"), ("seven", "days"),
                               ("24", "hours"), ("twenty four", "hours"))]

ENTRIES = [
    {"id": "school.time.leap_year",
     "any": ["leap year", "leap years", "leap day", "february 29", "february 29th", "29th of february",
             "29 february", "29th february", "extra day in february", "february has 29"],
     "not": ["how many days", "born on", "birthday", "birthdays", "next leap", "is it a leap", "is this year",
             "is 20*", "was 20*", "will 20*", "movie", "film", "proposal", "propose"],
     "answers": ["We have leap years because Earth takes about 365 and a quarter days to orbit the Sun, not "
                 "exactly 365. Adding a 29th day to February every four years catches up those extra quarter days, "
                 "so the calendar stays in step with the seasons. Century years skip it unless they divide by 400, "
                 "which is why 2000 was a leap year but 1900 wasn't."]},
    {"id": "school.time.before_clocks",
     "any": ["before clocks", "before there were clocks", "before the clock", "without clocks", "without a clock",
             "before watches", "tell time in the past", "tell time long ago", "ancient clocks", "first clocks",
             "tell the time before", "tell time before", "keep time before", "measure time before",
             "people used to tell time", "ancient people tell time", "measure time in the past",
             "history of clocks", "history of timekeeping", "tell time in ancient", "told time", "tell time a long time ago"],
     "also": [["how", "what", "did", "used", "use", "before", "ancient", "long ago", "past", "history", "old",
               "early", "invented", "first"]],
     "not": ["phone", "teach", "learn to tell time", "learning to tell time", "analog", "digital", "kid", "child",
             "toddler"],
     "answers": ["Before mechanical clocks, people told time by the Sun. Egyptians used sundials and shadow clocks "
                 "more than 3,500 years ago, water clocks measured the hours by water dripping steadily from a "
                 "bowl, and hourglasses and marked candles ran down at a known rate. Mechanical clocks first "
                 "appeared in European church towers in the late 1200s."]},
    {"id": "school.time.how_many_time_zones",
     "any": ["how many time zones", "number of time zones", "how many timezones", "how many different time zones"],
     "also": [["world", "there", "earth", "globe", "exist", "in total", "altogether", "are there"]],
     "not": ["united states", "the us", "usa", "america", "russia", "china", "canada", "australia", "india",
             "europe", "cross", "crossing", "fly", "flight", "jet lag", "u s"],
     "answers": ["There are 24 standard time zones, one for each hour of the day, each roughly 15 degrees of "
                 "longitude wide. Because some places use half-hour or 45-minute offsets, like India and Nepal, the "
                 "world actually has about 38 different local times in use."]},
    {"id": "school.time.us_time_zones",
     "any": ["time zones", "timezones", "time zone"],
     "also": [["united states", "the us", "usa", "america", "u s", "american", "us have", "in the us"],
              ["how many", "what are", "which", "list", "name", "main", "different"]],
     "not": ["difference between", "convert", "what time is it", "meeting", "call", "flight", "jet lag", "europe",
             "london", "uk", "asia", "australia"],
     "answers": ["The United States has six main time zones: Eastern, Central, Mountain and Pacific across the "
                 "lower 48 states, plus Alaska and Hawaii-Aleutian. Counting territories like Puerto Rico and Guam "
                 "there are nine. When it's noon in New York, it's 9 a.m. in California."]},
    {"id": "school.time.why_12_months",
     "any": ["12 months", "twelve months", "months in a year", "months in the year"],
     "also": [["why", "how come", "reason", "who decided", "where did"], ["year", "calendar"]],
     "not": _LONG_SPAN_NOT + ["baby", "old", "contract", "lease", "plan", "subscription", "loan", "warranty",
                              "budget", "salary", "how many months"],
     "answers": ["A year has 12 months because the Moon goes through its phases about 12 times while Earth circles "
                 "the Sun once. Early calendars counted months by moons, and the Romans settled on the 12 we use "
                 "today; the months later grew to 30 or 31 days so they would add up to the 365-day solar year."]},
    {"id": "school.time.why_7_days",
     "any": ["7 days", "seven days", "days in a week", "days of the week", "seven day week", "7 day week"],
     "also": [["why", "how come", "reason", "who decided", "where did", "where does", "named", "names"],
              ["week", "weeks"]],
     "not": _LONG_SPAN_NOT + ["diet", "trip", "itinerary", "workout", "plan", "meal*", "challenge", "detox", "visit",
                              "travel", "how many days"],
     "answers": ["The seven-day week goes back to the ancient Babylonians, who linked it to the seven moving lights "
                 "they could see in the sky: the Sun, the Moon, Mercury, Venus, Mars, Jupiter and Saturn. That's "
                 "where names like Sunday, Monday and Saturday come from, and seven days is also close to a quarter "
                 "of the Moon's cycle."]},
    {"id": "school.time.why_24_hours",
     "any": ["24 hours", "twenty four hours", "60 minutes", "sixty minutes", "60 seconds", "sixty seconds",
             "hours in a day", "minutes in an hour", "seconds in a minute"],
     "also": [["why", "how come", "reason", "who decided", "where did", "where does"],
              ["day", "a day", "hour", "an hour", "minute", "a minute"]],
     "not": _LONG_SPAN_NOT + ["fast", "fasting", "diet", "pharmacy", "open", "store", "gym", "workout", "news",
                              "tv", "how many", "enough", "feel", "busy", "productive", "schedule"],
     "answers": ["A day is one full spin of Earth, and we split it into 24 hours thanks to the ancient Egyptians, "
                 "who divided daytime and night into 12 parts each. The 60 minutes in an hour and 60 seconds in a "
                 "minute come from the Babylonians, who counted in sixties, a handy number because it divides "
                 "evenly by 2, 3, 4, 5, 6, 10, 12, 15, 20 and 30."]},
]
