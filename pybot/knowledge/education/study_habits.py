"""Study habits: how long and when to study, music, focus, motivation, procrastination, study
groups, tutors, flashcards, mind maps, remembering formulas, raising grades and balancing school
with a job or a sport. Named methods (Pomodoro, Feynman, SQ3R...) are glossary entries."""

from .words import KIDS, MY_KID, STUDY

_STUDYING = ["study", "studying", "studies", "revise", "revising", "revision", "homework", "schoolwork", "exam",
             "exams", "test", "tests", "finals", "learn", "learning", "lectures", "my classes"]
_WORK = ["at work", "my job", "my boss", "meeting", "meetings", "office", "coworker*", "colleague*", "employee*",
         "workplace", "while working", "remote work", "work from home", "working from home"]

_TUTOR_FIND = ("Start with free help: ask the teacher about extra help sessions, and check the school's peer tutoring "
               "program, your college's tutoring or writing center, or Khan Academy. For a paid tutor, sites like "
               "Wyzant, Varsity Tutors and Tutor.com let you compare reviews and rates, often $25 to $80 an hour, and "
               "many tutors offer a trial session. Which subject do you need help with?")
_TUTOR_COST = ("Private tutors in the US usually charge about $25 to $80 an hour, with test-prep, college-level and "
               "specialist tutors often $100 or more; online tutors and college students tend to cost less. Sites like "
               "Wyzant and Varsity Tutors list each tutor's rate, and school peer tutoring, library programs and Khan "
               "Academy are free. Which subject is it for?")


def _tutor(turn, ctx):
    if turn.has_any(("cost", "costs", "how much", "price", "prices", "rate", "rates", "charge", "charges",
                     "expensive", "afford", "per hour", "an hour", "pay")):
        return _TUTOR_COST
    return _TUTOR_FIND


ENTRIES = [
    {"id": "education.study.how_long",
     "any": ["how many hours", "how long should i", "how much time should i", "how much should i",
             "how many minutes", "how long do i need", "how long does it take", "hours a day", "hours a week",
             "hours per day", "hours per week"],
     "also": [["study", "studying", "revise", "revising", "homework"]],
     "not": ["sleep", "sleeping", "exercise", "workout", "gym", "run", "running", "piano", "guitar", "practice piano",
             "language", "fluent", "spanish", "french", "japanese", "abroad", "degree", "become"],
     "answers": ["Quality matters more than hours: most high school students do well with one to two hours of "
                 "focused study a day outside class, more before exams, in 25 to 50-minute blocks with short breaks. "
                 "A common college rule of thumb is two to three hours a week for each credit hour, so about 30 hours "
                 "a week for a full load."]},
    {"id": "education.study.best_time",
     "any": ["morning or night", "morning or at night", "night or morning", "morning or evening",
             "best time to study", "best time of day", "time of day", "study at night", "studying at night",
             "study in the morning", "studying in the morning", "study late", "studying late", "when should i study",
             "early morning or"],
     "also": [["study", "studying", "revise", "revising", "homework", "learn", "learning"]],
     "not": ["vitamin*", "multivitamin*", "supplement*", "medicine*", "medication*", "pill", "pills", "take them",
             "take it", "workout*", "exercise", "run", "water my", "post", "posting"],
     "answers": ["There's no single best time: study when you're most alert, which for many people is late morning, "
                 "though night owls often focus better in the evening. Consistency matters more, so pick a regular "
                 "time, save the hardest subject for your sharpest hours, and stop an hour before bed so you sleep "
                 "well."]},
    {"id": "education.study.music",
     "any": ["music", "lofi", "lo fi", "songs", "white noise", "background noise", "spotify", "playlist*"],
     "also": [["while studying", "while i study", "when i study", "when studying", "to study", "for studying",
               "study music", "help me study", "help you study", "help with studying", "study with", "studying with",
               "while doing homework", "while i do homework", "focus while", "concentrate while", "help me focus",
               "help focus", "help concentration", "help me concentrate"]],
     "not": ["music class", "music lessons", "music theory", "study music theory", "major in music",
             "music school", "music degree", "play music", "learn music", "learning music", "studying music"],
     "answers": ["It depends on the music and the task. Instrumental music, lo-fi beats, classical or nature sounds "
                 "at low volume can help you focus and block out noise, but songs with lyrics compete with reading "
                 "and writing for your attention. For memorizing or hard problems, silence or white noise usually "
                 "works best. What do you usually put on?"]},
    {"id": "education.study.focus",
     "any": ["focus", "focused", "focusing", "concentrate", "concentrating", "concentration", "distracted",
             "distraction",
             "distractions", "get distracted", "attention span", "stay on task"],
     "also": [_STUDYING + ["student", "students"]],
     "not": _WORK + KIDS + ["focus on", "subjects", "which subject*", "meditat*", "adhd", "medication", "workout",
                           "gym", "driving", "drive", "lens",
                           "camera", "photo*", "music", "lofi", "lo fi", "playlist*", "songs"],
     "answers": ["Put your phone in another room or use a blocker app like Forest, clear your desk, and work in "
                 "25-minute blocks with 5-minute breaks. Start each session with one specific goal, like 'finish ten "
                 "problems', keep water and a snack nearby, and study in the same quiet spot each day so your brain "
                 "switches into focus mode faster. What usually pulls you away, your phone or something else?"]},
    {"id": "education.study.motivation",
     "any": ["motivat*", "unmotivated", "lazy", "do not feel like", "can not get myself", "can not make myself",
             "hard to start", "get started", "no energy", "burned out", "burnt out", "burnout", "procrastinat*",
             "put off", "putting off", "keep delaying", "keep avoiding"],
     "also": [["study", "studying", "studies", "revise", "revising", "homework", "schoolwork", "assignment",
               "assignments", "essay", "essays", "exam", "exams", "classes", "school", "college", "student"]],
     "not": _WORK + MY_KID + ["exercise", "gym", "workout", "work out", "running", "run", "diet", "weight", "clean",
                              "cleaning", "chores", "teach", "teacher", "my students", "employees"],
     "answers": ["Start tiny: commit to just ten minutes, or one problem or one sentence, since starting is the "
                 "hardest part and you'll usually keep going. Give each session a specific goal, set your own "
                 "deadline a day or two before the real one, keep your phone out of reach, and reward yourself when "
                 "you finish. Studying with a friend or in the library helps if home is distracting. Which subject is hardest to get started on?"]},
    {"id": "education.study.study_group",
     "any": ["study group", "study groups", "study with friends", "study with a friend", "study with my friends",
             "study buddy", "study partner", "group study", "studying with friends", "studying with others",
             "study with others", "study together", "studying together"],
     "answers": ["Study groups work best small and focused: three to five people who agree on the topics beforehand, "
                 "take turns explaining ideas and quiz each other with practice questions. They're great for catching "
                 "gaps and staying motivated, as long as everyone reviews on their own first and it doesn't turn "
                 "into a hangout. What class is it for?"]},
    {"id": "education.study.tutor",
     "any": ["tutor", "tutors", "tutoring", "private lessons", "extra help"],
     "also": [["find", "finding", "need", "hire", "hiring", "get", "getting", "worth", "cost", "how much", "online",
               "where", "good", "recommend", "suggest", "looking for"]],
     "not": ["become a tutor", "be a tutor", "start tutoring", "as a tutor", "i am a tutor", "tutoring business",
             "tutoring job", "work as a tutor", "my students", "language tutor", "spanish", "french", "japanese",
             "italki"],
     "answers": [_tutor]},
    {"id": "education.study.flashcards",
     "any": ["flashcard", "flashcards", "flash card", "flash cards", "index cards", "note cards", "cue cards"],
     "also": [["make", "making", "use", "using", "best way", "how", "tips", "effective", "good", "better", "study",
               "studying", "remember", "memorize", "memorise", "learn"]],
     "not": ["app", "apps", "which app", "anki vs", "quizlet vs", "baby", "babies", "toddler"],
     "answers": ["Keep each card to one question or term, write the answer in your own words, and add a quick "
                 "picture or example. Test yourself in both directions, shuffle the deck, and sort cards into 'know' "
                 "and 'don't know' piles, reviewing the hard pile most; apps like Anki and Quizlet space the reviews "
                 "for you. What are you studying with them?"]},
    {"id": "education.study.mind_map",
     "any": ["mind map", "mind maps", "mindmap", "mindmaps", "mind mapping", "concept map", "concept maps"],
     "also": [["make", "making", "create", "creating", "draw", "drawing", "how", "tips", "start", "use", "using"]],
     "answers": ["Write the main topic in the middle of a blank page, draw thick branches for the big subtopics and "
                 "thinner ones for details, using single keywords, colors and small doodles. Keep it to one page so "
                 "you can see the whole topic at once; free apps like MindMeister, XMind or Canva work too. What topic are you mapping?"]},
    {"id": "education.study.formulas",
     "any": ["remember formulas", "remembering formulas", "memorize formulas", "memorizing formulas",
             "memorise formulas", "learn formulas", "learning formulas", "remember the formulas",
             "memorize the formulas", "formulas", "formula", "equations"],
     "also": [["remember", "remembering", "memorize", "memorizing", "memorise", "memorising", "forget", "forgetting",
               "keep track", "recall"]],
     "not": ["baby formula", "infant formula", "formula feeding", "formula 1", "formula one", "excel", "spreadsheet*"],
     "answers": ["Understand where each formula comes from, since a formula you can derive is one you can't really "
                 "forget. Then write them all on one sheet, rewrite it from memory every day and check it, use "
                 "mnemonics like SOH CAH TOA for trig, and use each formula in practice problems until it's "
                 "automatic."]},
    {"id": "education.study.grades",
     "any": ["improve my grades", "raise my grades", "better grades", "get good grades", "bring up my grades",
             "bring my grades up", "get my grades up", "my grades up", "grades are low", "low grades", "bad grades",
             "failing a class", "failing my class", "failing classes", "improve my gpa", "raise my gpa",
             "my gpa up", "boost my gpa", "boost my grades", "straight a", "straight as", "good student",
             "do better in school", "do well in school", "succeed in school", "do better in class",
             "do well in class", "grades are slipping", "grades slipping", "grades are dropping", "grades dropping",
             "grades have dropped", "grades went down", "grades are going down", "grades are falling",
             "falling grades", "grades are suffering", "grades suffer", "poor grades", "grades are bad",
             "grades got worse", "grades are getting worse", "slipping grades", "dropping grades"],
     "not": MY_KID + KIDS + ["teacher", "teach"],
     "answers": ["Find out exactly where the points are going: check your grades online, ask your teacher what "
                 "would help most, and go to extra help or office hours. Then hand in every assignment, even late or "
                 "imperfect, review your notes for 15 minutes a day, and start studying for each test at least three "
                 "days ahead by quizzing yourself. Which class is giving you the most trouble?"]},
    {"id": "education.study.balance",
     "any": ["balance", "balancing", "juggle", "juggling", "manage my time", "time management", "manage time",
             "managing my time", "managing time", "keep up with", "too busy", "so busy"],
     "also": [["school", "schoolwork", "studies", "studying", "classes", "college", "homework", "school work",
               "university", "coursework", "student"]],
     "not": MY_KID + ["work life balance", "family and work", "kids and work", "teacher", "teach", "my students",
                      "balance beam", "bank balance", "account balance", "credit card", "diet", "hormone*",
                      "chemical", "equation", "ph balance"],
     "answers": ["Put everything fixed into one calendar first: classes, shifts, practices and due dates. Then block "
                 "regular study times around them, even 30 to 60 minutes on busy days, use dead time like bus rides "
                 "for flashcards, and tell your coach or manager about exam weeks early. Protect your sleep, since "
                 "it's the first thing to go and the one that hurts grades most. How many hours a week do you work or train?"]},
]
