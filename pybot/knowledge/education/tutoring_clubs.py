"""Becoming a tutor and choosing school clubs (task #202). Finding or paying for a tutor is
education.study.tutor (study_habits.py); starting a club is education.student.start_club and
whether activities matter for college is in admissions.py."""

ENTRIES = [
    {"id": "education.tutor.become",
     "any": ["become a tutor", "becoming a tutor", "be a tutor", "start tutoring", "starting tutoring",
             "work as a tutor", "working as a tutor", "tutoring business", "tutoring job", "tutoring jobs",
             "tutor for money", "tutoring for money", "tutoring side hustle", "tutoring clients", "students to tutor",
             "start a tutoring", "starting a tutoring", "get into tutoring", "getting into tutoring",
             "tutor on the side", "tutor part time", "part time tutor", "online tutor", "tutoring online",
             "how much should i charge for tutoring", "charge for tutoring", "how much to charge as a tutor",
             "become an online tutor", "tutor kids for money"],
     "not": ["my son", "my daughter", "my child", "my kid", "find a tutor", "finding a tutor", "hire a tutor",
             "need a tutor"],
     "answers": ["Pick the subjects and grade levels you know best, then start close to home: tell teachers and "
                 "parents you know, post on school or community boards, Nextdoor and local Facebook groups, or join "
                 "Wyzant, Varsity Tutors or, for languages, italki and Preply. You don't need a teaching license, "
                 "though a degree or top grades in the subject help; new tutors often charge $20 to $40 an hour and "
                 "raise their rates as reviews come in."],
     "weight": 0.1,
     "ask": "Which subjects would you tutor?"},
    {"id": "education.school.clubs",
     "any": ["clubs", "club", "extracurricular", "extracurriculars", "extracurricular activities",
             "after school activities", "after school activity", "activities"],
     "also": [["join", "should i join", "what clubs", "which clubs", "good clubs", "best clubs", "fun clubs",
               "clubs to join", "club to join", "sign up for", "get involved", "try out", "pick"],
              ["high school", "middle school", "college", "school", "freshman", "university", "campus", "sophomore",
               "junior year", "senior year", "new school"]],
     "not": ["my son", "my daughter", "my child", "my kid", "book club", "golf club", "golf clubs", "night club",
             "nightclub", "fan club", "costco", "sam's club", "start a club", "starting a club", "for college",
             "college applications", "look good", "as a teacher", "i am a teacher", "my students"],
     "answers": ["Join one or two things you actually enjoy rather than a long list: a club tied to an interest, like "
                 "robotics, art, drama, debate or coding, a sport or music group, and maybe a service club. Try a "
                 "few first meetings early in the year, when everyone is new, and stick with what feels right; "
                 "commitment and leadership in a couple of activities count for more than a long list."],
     "weight": 0.05,
     "ask": "What are you into outside class?"},
]
