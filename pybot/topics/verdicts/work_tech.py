"""Yes/no verdicts for technology, work, education, shopping and money topics (format in
__init__.py)."""

YESNO = {
    "tech.camera": {
        "need:expensive|good camera|dslr|fancy|professional|pro camera|real camera|new camera": "No, a recent "
            "smartphone takes excellent photos, and learning light and composition matters far more than gear. If you "
            "want to upgrade later, a used mirrorless camera with a kit lens is a great next step.",
    },
    "tech.smart_home": {
        "worth": "Yes, for many people: smart plugs, a smart thermostat and smart bulbs are cheap ways to save energy "
                 "and automate routines. Start with one ecosystem, like Alexa, Google Home or Apple Home, so "
                 "everything works together.",
        "worth:thermostat*": "Usually, yes: a smart thermostat costs about $100 to $250 and typically saves around 8 to "
            "10% on heating and cooling, so it often pays for itself within two years.",
    },
    "tech.backup": {
        "need": "Yes, a backup is the only way to get your photos and files back if a device is lost, stolen or "
                "breaks. Turn on iCloud or Google backup for your phone, and keep important files in two places, "
                "one of them off-site or in the cloud.",
    },
    "tech.coding": {
        "hard": "No, coding is easier than it looks: most beginners write simple programs within a few weeks of steady practice. "
                "Start with Python or JavaScript, a free course like freeCodeCamp or CS50, and small projects you "
                "care about.",
        "late": "No, people start coding at every age, and employers care about what you can build, not when you "
                "started. An hour a day with a free course and small projects of your own adds up fast.",
        "good:python": "Yes, Python is one of the best first languages: its syntax reads almost like English, it's "
            "free, and it's used for everything from web apps to data science. Good free starts are CS50P and "
            "Automate the Boring Stuff.",
    },
    "tech.social_media": {
        "healthy": "In moderation it's fine, but heavy use is linked to anxiety, poor sleep and constant comparison. "
                   "Try a daily limit of 30 to 60 minutes, mute accounts that make you feel worse, and keep your phone "
                   "out of the bedroom.",
    },
    "tech.wearables": {
        "worth": "Yes, for many people, especially if you exercise: a smartwatch or fitness tracker counts steps, "
                 "tracks heart rate, sleep and workouts, and shows notifications at a glance. A basic Fitbit or "
                 "Amazfit covers the essentials cheaply.",
    },
    "work.resume": {
        "need:cover letter*": "Usually, yes: even when it's optional, a short cover letter tailored to the job helps "
            "you stand out. Keep it to three or four paragraphs on why this role and what you'd bring to it.",
    },
    "work.raise": {
        "okay": "Yes, asking for a raise is normal and expected: pick a good moment, like after a strong review or a "
                "big win, bring market salary data and your results, and ask for a specific figure.",
    },
    "work.quitting": {
        "should": "It depends: if you feel stuck, burned out or underpaid and talking with your manager hasn't helped, "
                  "it may be time. Line up savings or a new offer first, and leave politely with the notice your "
                  "contract asks for.",
    },
    "edu.online": {
        "worth": "Yes, for many people: platforms like Coursera, edX and Khan Academy offer courses from top "
                 "universities, many free to audit. They pay off most when you pick a clear goal and set a weekly "
                 "schedule, since self-paced courses are easy to drop.",
    },
    "edu.languages": {
        "hard": "It depends on the language: for English speakers, Spanish, Italian, French and Dutch are the quickest, "
                "about 600 to 750 class hours, while Japanese, Chinese, Korean and Arabic are the hardest, about "
                "2,200. Daily practice matters more than talent.",
        "late": "No, adults learn languages very well: you may keep an accent, but adults often pick up grammar and "
                "vocabulary faster than kids at first. Fifteen minutes a day with an app, plus podcasts or shows, adds "
                "up quickly.",
        "can:duolingo|app|apps": "Yes, an app like Duolingo is a great way to build a daily habit and basic "
            "vocabulary, but on its own it won't make you fluent: add podcasts, shows, reading and real conversation "
            "practice, like a language exchange or tutor.",
        "worth": "Yes, a second language opens up travel, jobs and friendships, and learning it keeps your brain "
                 "sharp. Even a basic level makes trips richer, and 15 minutes a day is enough to make steady "
                 "progress.",
    },
    "shop.secondhand": {
        "idea": "Yes, secondhand is a great way to save 30 to 70% and cut waste, especially on furniture, kids' gear, "
                "books and clothes. Inspect items, test electronics before paying, and buy from sellers with good "
                "reviews.",
    },
    "money.emergency_fund": {
        "need": "Yes, aim for 3 to 6 months of essential expenses in an easy-access savings account, so a job loss or "
                "car repair doesn't land on a credit card. Start with a smaller goal, like $500 to $1,000, and build "
                "from there.",
    },
}
