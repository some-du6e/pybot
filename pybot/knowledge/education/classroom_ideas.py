"""Teachers' asks the general engagement tip (fallback edu.teaching) didn't answer: using gamification,
making math fun (with a parent version), new ways to assess, teaching vocabulary, supporting students
with ADHD, keeping parents informed, becoming a substitute teacher and surviving a day as one, and teacher
burnout. Classroom
management, lesson plans, differentiation, icebreakers and rewards are in teaching.py; "what is X"
definitions of methods are glossary terms."""

from .words import MY_KID, TEACHER

_TEACHERS = TEACHER + ["teacher", "teachers", "classroom", "students", "pupils", "lesson", "lessons", "class"]
_PARENT = MY_KID + ["parent", "parents", "mom", "dad", "at home"]

_MATH_CLASS = ("Make it hands-on and playful: review with games like Blooket, Prodigy or a dice and card game, use "
               "real problems such as planning a class party budget or measuring the playground, and run number "
               "talks where students share different ways to solve one problem. Movement helps too, like a "
               "scavenger hunt with problems taped around the room.")
_MATH_HOME = ("Make math part of play: board and card games like Uno, Yahtzee, Monopoly and dominoes, cooking "
              "together and measuring ingredients, letting them pay and count change at the store, and puzzles or "
              "apps like Prodigy and Khan Academy Kids. Praise effort over speed, and never say you're 'bad at "
              "math', since kids pick that up.")


def _math_fun(turn, ctx):
    return _MATH_HOME if any(turn.has(w) for w in _PARENT) and not any(turn.has(w) for w in TEACHER) else _MATH_CLASS


ENTRIES = [
    {"id": "education.teach.gamification",
     "any": ["gamification", "gamify", "gamifying", "gamified", "game based learning", "games in my classroom",
             "games in class", "games in my class", "classroom games", "games into my lessons", "games in my lessons",
             "make learning a game", "points and badges"],
     "also": [_TEACHERS],
     "not": _PARENT + ["fitness", "workout", "app design", "marketing", "employees", "my team"],
     "answers": ["Gamification means adding game elements like points, levels, badges and friendly competition to "
                 "lessons. Start small: turn review into a game with Kahoot, Blooket or Quizizz, give team points for "
                 "things you want more of, like homework turned in or kind teamwork, and keep leaderboards by team so "
                 "no one is shamed. Quests or levels for a unit, with small rewards like picking the music, keep it "
                 "going."],
     "ask": "What age and subject do you teach?"},
    {"id": "education.teach.math_fun",
     "any": ["math", "maths", "math class", "math lessons", "math fun", "math games", "maths games", "fun math"],
     "also": [["fun", "more fun", "boring", "engaging", "interesting", "enjoy", "love", "like", "hate", "hates",
               "games", "exciting", "dread", "dreads"],
              ["how", "make", "help", "ways", "ideas", "tips", "activities", "get my", "get them", "teach",
               "teaching", "encourage", "what can i", "suggest*"]],
     "not": ["app for adults", "for adults", "i hate math", "i do not like math", "i am bad at math",
             "i do not enjoy math", "i am terrible at math", "i love math", "i like math", "i enjoy math", "become",
             "career", "job", "major"],
     "answers": [_math_fun],
     "ask": "What age are they?"},
    {"id": "education.teach.assessment",
     "any": ["assess my students", "assessing my students", "assess students", "assessing students",
             "ways to assess", "assessment ideas", "assessment strategies", "assessment methods",
             "alternative assessment*", "check for understanding", "checking for understanding", "check understanding",
             "assess learning", "assess understanding", "assess their learning", "assess what they learned",
             "instead of tests", "alternatives to tests", "besides tests", "other than tests"],
     "also": [_TEACHERS + ["assess", "assessment", "assessments"]],
     "not": _PARENT,
     "answers": ["Mix quick checks with bigger tasks: exit tickets, mini whiteboards, thumbs up or down and short "
                 "Kahoot or Google Forms quizzes show who's lost today, while projects, presentations, portfolios and "
                 "short written explanations show deeper understanding. Sharing a rubric up front and letting "
                 "students grade themselves against it makes expectations clear."],
     "ask": "What grade and subject do you teach?"},
    {"id": "education.teach.vocabulary",
     "any": ["vocabulary", "vocab", "new words", "sight words", "spelling words", "word lists"],
     "also": [TEACHER + ["teach vocabulary", "teaching vocabulary", "students", "pupils", "my learners",
                         "learners", "teacher"],
              ["how", "help", "ways", "ideas", "tips", "teach", "teaching", "remember", "learn", "games",
               "activities", "strategies", "practice"]],
     "not": _PARENT + ["my vocabulary", "i want to improve", "for myself"],
     "answers": ["Teach five to ten words at a time with a student-friendly definition, an example and a picture or "
                 "gesture, then have students use each word in their own sentences. Bring the words back often with "
                 "games like charades, Pictionary or Quizlet Live and a word wall, since most students need ten or "
                 "more meetings with a word before it sticks."],
     "ask": "What grade do you teach?"},
    # "What is a word wall?" gets the glossary term (glossary/word_compounds.py); this entry answers
    # the other word wall asks, like setting one up or using it in class.
    {"id": "education.teach.word_wall",
     "any": ["word wall", "word walls"],
     "not": ["paint", "wallpaper", "decal*", "sticker*", "for my living room", "for my bedroom"],
     "answers": ["A word wall is a big display of important words on a classroom wall, like sight words or unit "
                 "vocabulary, usually in alphabetical order, that students use while they read and write. It works "
                 "best when it grows with lessons and students touch it, adding words, playing games with them and "
                 "using them in their writing."],
     "ask": ""},
    {"id": "education.teach.adhd",
     "any": ["adhd", "attention deficit", "attention issues", "attention problems", "can not sit still",
             "trouble focusing", "trouble paying attention", "easily distracted", "fidgety", "hyperactive"],
     "also": [TEACHER + ["students", "student", "pupils", "pupil", "classroom", "teacher"]],
     "not": _PARENT,
     "answers": ["Seat the student near you and away from doors and windows, give instructions one step at a time and "
                 "in writing, and break work into short chunks with quick check-ins. Build in movement, like errands, "
                 "a standing spot or fidget tools, praise effort right away, and agree on a private signal to "
                 "refocus. If they have an IEP or 504 plan, follow its accommodations and keep the family in the "
                 "loop."],
     "ask": "What age are your students?"},
    {"id": "education.teach.parent_communication",
     "any": ["communicate with parents", "communicating with parents", "communication with parents",
             "parent communication", "contact parents", "contacting parents", "keep parents informed",
             "update parents", "updates to parents", "newsletter for parents", "parent emails", "talk to parents",
             "involve parents", "get parents involved", "parent involvement", "reach parents", "connect with parents",
             "relationships with parents", "relationship with parents", "families informed", "communicate with families"],
     "also": [TEACHER + ["teacher", "teachers", "students", "classroom", "class"]],
     "not": MY_KID + ["my own parents", "my parents"],
     "answers": ["Send a short welcome note in the first week, then a regular, predictable update, like a Friday "
                 "email or newsletter with what's coming up. Use one app families already have, such as ClassDojo, "
                 "Remind or Seesaw, and share good news, not just problems: a quick positive message early makes "
                 "harder conversations easier later. Offer translation and reply within a day or two."],
     "ask": "What grade do you teach?"},
    {"id": "education.teach.become_substitute",
     "any": ["substitute teacher", "substitute teaching", "substitute teach", "sub teacher", "become a sub",
             "substitute for teachers", "substitute teachers", "work as a sub", "substitute license",
             "substitute permit", "substitute certificate"],
     "also": [["become", "becoming", "how do i", "requirements", "qualifications", "qualified", "certified",
               "license", "permit", "certificate", "get a job", "apply", "applying", "need to", "start", "pay",
               "paid", "earn", "make", "how much", "degree"]],
     "not": ["our substitute", "my substitute", "the substitute", "we have a substitute"],
     "answers": ["It depends on your state or district: many want a bachelor's degree, but some accept 60 college "
                 "credits or even a high school diploma, plus a background check, fingerprints and sometimes a short "
                 "training or substitute permit. Apply on the district's website or through an agency like Kelly "
                 "Education, and expect roughly $100 to $200 a day."],
     "ask": ""},
    {"id": "education.teach.substitute_day",
     "any": ["substitute teacher", "substitute teaching", "as a sub", "as a substitute", "subbing", "sub for a class",
             "substitute for a class", "first day as a substitute", "substitute for the first time"],
     "also": [["tips", "advice", "how", "first day", "nervous", "prepare", "survive", "handle", "control",
               "manage", "what should i", "what do i"]],
     "not": ["become", "becoming", "requirements", "qualifications", "license", "permit", "certificate", "pay",
             "paid", "earn", "how much", "degree", "our substitute", "my substitute", "the substitute"],
     "answers": ["Arrive early to find the sub plans, seating chart and emergency procedures, and introduce yourself "
                 "with two or three clear expectations. Take attendance by name to learn faces, stick to the "
                 "teacher's plan, and keep a few backup activities, like a word game or quick writing prompt, for "
                 "spare minutes. Leave a short note saying what you covered and who was helpful."],
     "ask": "What grade are you subbing for?"},
    {"id": "education.teach.burnout",
     "any": ["burnout", "burned out", "burnt out", "burning out", "teacher burnout", "i am exhausted",
             "i am so tired", "i am overwhelmed", "i am so overwhelmed", "feeling overwhelmed", "feeling exhausted",
             "feeling burned out", "stressed out", "so stressed", "quit teaching", "leave teaching", "overwhelmed",
             "so overwhelmed", "exhausted"],
     "also": [["i am a teacher", "as a teacher", "i teach", "teaching", "new teacher", "teacher burnout",
               "first year teacher"],
              ["what can i do", "what should i do", "help", "how do i", "how can i", "tips", "advice", "cope",
               "recover", "deal with", "survive", "keep going", "should i"]],
     "not": _PARENT + ["my students are", "students are burned", "students are stressed", "students are exhausted"],
     "answers": ["Set a firm end time for schoolwork most days, and cut grading by checking a few key questions, using "
                 "rubrics and letting students peer-review drafts. Reuse and share lesson plans with colleagues "
                 "instead of building everything from scratch, protect your lunch and weekends, and keep a teacher "
                 "friend to vent to. If it lasts for months, talk to your doctor or your district's employee "
                 "assistance program."],
     "ask": "Is it the workload, the students or something else?"},
]
