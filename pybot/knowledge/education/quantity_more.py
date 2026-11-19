"""Study session length and daily reading time for kids (task #977), asked on their own or after study
or reading tips ("How long should my study sessions be?", "How many minutes a day should she read?")."""

ENTRIES = [
    {"id": "education.study.session_length",
     "any": ["study", "studying", "studies", "revision", "revise", "revising", "cram", "cramming", "pomodoro"],
     "also": [["how long should each", "how long should a session", "how long should my session*",
               "how long should i study", "how long to study", "how long should study", "each session",
               "per session", "study session*", "at a time", "how many minutes", "how long at a time",
               "how often should i take a break", "how long should breaks", "how long should my breaks"]],
     "not": ["abroad", "bible", "case study", "clinical", "sleep study", "research study"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Keep each session to roughly half an hour to 50 minutes of focused work, then rest 5 to 10 minutes; "
                 "the Pomodoro method is 25 minutes on, 5 off. After three or four rounds, take a longer 20 to 30 "
                 "minute break, since focus fades after about an hour."]},

    {"id": "education.reading.minutes_for_kids",
     "any": ["read", "reading", "reads", "books", "book", "phonics"],
     "also": [["how many minutes", "minutes a day", "minutes each day", "minutes per day", "how long each day",
               "how long a day", "how long every day", "how much time a day", "how much time each day",
               "how long should we read", "how long should he read", "how long should she read",
               "how long should they read", "how much reading"],
              ["son", "daughter", "kid", "kids", "child", "children", "toddler", "year old", "grader", "boy", "girl",
               "he", "she", "him", "her"]],
     "weight": 0.15,
     "ask": "",
     "answers": ["For a young child, a quarter of an hour to 20 minutes of reading each day is enough, and a short "
                 "session they look forward to does more than a long one they dread; by 8 to 10, many kids read 20 to "
                 "30 minutes on their own. Reading aloud together and comics both count."]},
]
