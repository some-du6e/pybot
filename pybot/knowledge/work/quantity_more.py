"""How long interview answers should run and how long to prepare (task #977), asked on their own or
after interview prep advice ("I have a big interview on Monday." -> "How much time should I spend preparing?")."""

_INTERVIEW = ["interview", "interviews", "interviewing", "interviewer"]

ENTRIES = [
    {"id": "work.interview.answer_length",
     "any": _INTERVIEW,
     "also": [["how long should my answers", "how long should answers", "how long should each answer",
               "how long should an answer", "how long should my answer", "how long should i talk",
               "how long should i speak", "answer length", "length of my answers", "how long to answer",
               "how many minutes per answer", "how long should my responses", "how long should my response",
               "how long should i answer", "how long should i take to answer"]],
     "weight": 0.15,
     "ask": "",
     "answers": ["Keep most answers to a minute or two. That's time for a STAR story (situation, task, action, result) "
                 "with one concrete detail or number, before the interviewer starts drifting. If you hit the "
                 "two-minute mark, land on the result and offer to say more."]},

    {"id": "work.interview.prep_time",
     "any": _INTERVIEW,
     "also": [["how long should i spend", "how much time should i spend", "how many hours", "how long should i prepare",
               "how long should i prep", "how long to prepare", "how much prep", "how much time do i need",
               "how long does it take to prepare", "how much time should i put", "how much preparation"]],
     "weight": 0.15,
     "ask": "",
     "answers": ["Plan on a few hours in total, split across two or three days: one to two hours researching the "
                 "company and the role, about an hour writing out STAR stories, and an hour or two rehearsing out "
                 "loud, ideally with a friend. Keep the night before light and get to bed early."]},
]
