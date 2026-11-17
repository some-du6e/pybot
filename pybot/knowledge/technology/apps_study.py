"""Apps by purpose for study and work: flashcards and studying, homework help, typing, focus and
blocking distractions, and tracking time. Same three-part match as apps.py: an app word, the purpose
and a recommendation ask. Language and coding asks stay with their own entries."""

from .apps import APP, APP_TROUBLE, LIST_ASK, OTHER_SOFTWARE, PETS, answer

_TOOLS = ["tool", "tools", "website", "websites", "site", "sites", "resources"]
_LANGUAGES = ["language", "languages", "spanish", "french", "german", "italian", "japanese", "korean", "chinese",
              "mandarin", "portuguese", "arabic", "vocabulary", "coding", "programming", "code", "python"]

ENTRIES = [
    {"id": "technology.apps.study",
     "any": APP + _TOOLS,
     "also": [["flashcard", "flashcards", "flash card", "flash cards", "studying", "study", "revise", "revision",
               "revising", "memorize", "memorise", "memorizing", "memorising", "exam", "exams", "test prep",
               "finals", "quiz myself"],
              LIST_ASK + ["help me", "help with", "better"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + _LANGUAGES + [
         "bible study", "case study", "study abroad", "music", "focus", "concentrat*", "distract*", "procrastinat*",
         "homework", "driving test", "drivers test", "driving theory", "permit test", "eye exam*", "medical exam*",
         "sat", "act", "gre", "gmat", "mcat", "lsat"],
     "ask": "What are you studying for?",
     "answers": [answer("Quizlet is the most popular flashcard app, with millions of ready-made sets and quick practice "
                        "games, and Anki uses spaced repetition to show each card just before you'd forget it (free "
                        "on computers and Android). Knowt turns your notes into flashcards, Forest keeps you off your "
                        "phone while you study, and Khan Academy has free lessons and practice for most school "
                        "subjects.")]},
    {"id": "technology.apps.homework",
     "any": APP + _TOOLS,
     "also": [["homework", "assignments", "school work", "schoolwork"],
              LIST_ASK + ["help", "help with", "help me"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + _LANGUAGES + ["planner", "cheat*", "do my homework",
                                                               "write my essay", "too much homework"],
     "ask": "Which subject is giving you trouble?",
     "answers": [answer("Khan Academy has free videos and practice for nearly every school subject, Photomath walks "
                        "through math problems step by step from a photo of the question, and Quizlet turns notes "
                        "into flashcards and quick tests. Wolfram Alpha checks math and science working, Grammarly "
                        "tidies up essays, and many public libraries offer free online tutoring with a library "
                        "card.")]},
    {"id": "technology.apps.typing",
     "any": APP + _TOOLS + ["game", "games", "program", "programs"],
     "also": [["typing", "type faster", "touch type", "touch typing", "keyboarding", "typing speed"],
              LIST_ASK + ["practice", "practise", "learn", "learning", "improve", "help me"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["typing indicator", "keyboard app*", "voice typing", "speech to text",
                                            "dictation"],
     "ask": "",
     "answers": [answer("Typing.com and TypingClub are free, structured courses that start with the home row and build "
                        "up to full speed, and Keybr makes lessons from the keys you miss most. Once you know the "
                        "layout, Monkeytype and 10FastFingers are great for timed speed tests. Ten to fifteen minutes "
                        "a day without looking at the keys builds speed fastest.")]},
    {"id": "technology.apps.focus",
     "any": APP + ["tool", "tools", "website blocker*", "app blocker*"],
     "also": [["focus", "focused", "concentrate", "concentrating", "concentration", "procrastinate",
               "procrastinating", "procrastination", "distraction", "distractions", "distracted", "distracting",
               "pomodoro",
               "stay on task", "block websites", "block distracting"],
              LIST_ASK + ["help", "help me", "stop", "block", "stay"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["camera", "photo*", "lens", "kids", "kid", "child", "children",
                                                   "adhd medication", "meditation", "meditate", "music",
                                                   "white noise", "brown noise", "sounds"],
     "ask": "",
     "answers": [answer("Forest grows a virtual tree while you stay off your phone, and Freedom or Cold Turkey block "
                        "distracting apps and websites on a schedule. Focus To-Do and Pomofocus run Pomodoro timers "
                        "(25 minutes on, 5 off), and your phone's own Focus or Do Not Disturb mode silences "
                        "notifications for free. Putting the phone in another room helps most of all.")]},
    {"id": "technology.apps.time_tracking",
     "any": APP + ["software", "tool", "tools"],
     "also": [["track my time", "time tracking", "time tracker", "track time", "track my hours", "hours worked",
               "work hours", "working hours", "timesheet", "timesheets", "time sheet", "time sheets", "billable",
               "clock in", "where my time goes", "how i spend my time"],
              LIST_ASK + ["help me", "track", "log"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["screen time", "kids", "sleep", "workout*", "fitness"],
     "ask": "",
     "answers": [answer("Toggl Track is the most popular: one tap starts a timer for each task or client, its reports "
                        "show where the hours go, and it's free for small teams. Clockify is free for unlimited "
                        "users, Harvest adds invoicing for freelancers, and RescueTime runs in the background to show "
                        "how much time goes to each app and website.")]},
]
