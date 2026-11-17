"""Learning apps and course sites asked about one practical aspect: how many minutes a day of Duolingo,
whether the streak helps, how long online courses take, and how much screen time on educational apps
suits a young child. The verdict rows (platform_verdicts.py) answer "is X worth it"; these need the
platform plus the aspect."""


def _has(turn, phrases):
    padded = " %s " % turn.text
    return any(" %s " % p in padded for p in phrases)


_COURSE_SITES = ["futurelearn", "future learn", "coursera", "edx", "udemy", "linkedin learning", "skillshare",
                 "online course", "online courses", "mooc", "moocs", "khan academy", "codecademy", "udacity"]


def _course_length(turn, ctx):
    if _has(turn, ("futurelearn", "future learn")):
        return ("Most FutureLearn short courses run 2 to 6 weeks at about 2 to 5 hours a week, and you can go at "
                "your own pace within your access period. ExpertTracks bundle several courses over a few months, "
                "and microcredentials take around 10 to 12 weeks.")
    if _has(turn, ("coursera",)):
        return ("A single Coursera course usually takes 4 to 6 weeks at a few hours a week, and the Google, IBM or "
                "Meta professional certificates take about 3 to 6 months at around 10 hours a week. Deadlines are "
                "flexible, so you can go faster or reset them.")
    if _has(turn, ("edx",)):
        return ("Most edX courses take 4 to 12 weeks at 2 to 10 hours a week, and many are self-paced. Programs "
                "such as MicroMasters stack several courses and take 6 months to a year.")
    if _has(turn, ("udemy", "skillshare", "linkedin learning")):
        return ("Courses there are video series you take at your own pace, usually 1 to 30 hours of video in total, "
                "so many people finish one in a week or two of evenings. The listed hours are a good guide.")
    return ("Most online courses take 4 to 8 weeks at 2 to 6 hours a week, though self-paced ones let you go "
            "faster. The course page lists the weekly effort, which is a better guide than the total length.")


ENTRIES = [
    {"id": "education.platform.duolingo_daily",
     "any": ["duolingo"],
     "also": [["minutes a day", "minutes per day", "hours a day", "how long", "how much time", "how many lessons",
               "how many minutes", "per day", "a day", "each day", "every day", "daily"],
              ["progress", "learn", "learning", "fluent", "results", "improve", "enough", "should i", "do i need",
               "make progress", "spend"]],
     "not": ["streak"],
     "answers": ["Aim for 15 to 30 minutes a day, which works out to several lessons, and keep it daily rather than "
                 "binging on weekends. Past the basics, progress comes faster if you split that time: some "
                 "Duolingo, and some listening to podcasts or shows in the language and speaking out loud, since the "
                 "app alone gives you little real conversation."],
     "ask": "Which language are you learning?",
     "weight": 0.1},
    {"id": "education.platform.duolingo_streak",
     "any": ["streak", "streaks"],
     "also": [["duolingo", "language app", "app"],
              ["help", "helps", "matter", "matters", "worth", "learn", "learning", "actually", "keep", "keeping",
               "lose", "lost", "losing", "point", "important", "motivat*", "pressure", "anxious", "stress"]],
     "answers": ["It helps with the hardest part, showing up every day, and daily practice is what makes words stick. "
                 "Just don't let it become the goal: one easy lesson to save the streak teaches little, so make "
                 "most days a real 15 minutes with new material, and don't panic if it breaks, since what you "
                 "learned doesn't vanish."],
     "ask": "",
     "weight": 0.1},
    {"id": "education.platform.course_length",
     "any": _COURSE_SITES,
     "also": [["how long", "how many weeks", "how many hours", "how much time", "hours a week", "hours per week",
               "time commitment", "take to finish", "take to complete", "finish one", "complete one", "duration"]],
     "not": ["cost", "how much does", "how much is", "price", "free"],
     "answers": [_course_length],
     "ask": "",
     "weight": 0.1},
    {"id": "education.platform.app_screen_time",
     "any": ["screen time", "screentime", "how much time", "how long", "how many minutes", "how many hours",
             "too much"],
     "also": [["educational app", "educational apps", "learning app", "learning apps", "educational games",
               "learning games", "abcmouse", "abc mouse", "khan academy kids", "starfall", "pbs kids", "educational",
               "tablet", "ipad"],
              ["year old", "years old", "toddler", "preschooler", "kindergartener", "kid", "kids", "child",
               "children", "son", "daughter"]],
     "answers": ["For ages 2 to 5, pediatric guidance is about an hour a day of good-quality content, educational "
                 "apps included, ideally with you nearby talking about what they're doing. Keep sessions short, 15 "
                 "to 20 minutes, pick apps without ads or endless rewards, like Khan Academy Kids or PBS Kids, and "
                 "keep screens out of meals and the hour before bed. Older kids just need consistent limits."],
     "ask": "",
     "weight": 0.1},
]
