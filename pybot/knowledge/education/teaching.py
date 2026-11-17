"""Teaching: classroom management, technology in class, reaching students with different
needs, first-day icebreakers, homeschooling and lesson planning. Named methods (flipped classroom,
Bloom's taxonomy, scaffolding...) are glossary entries; engaging lessons are a fallback topic."""

from .words import HOWTO, MY_KID, TEACHER

_CLASS = TEACHER + ["teacher", "teachers", "classroom", "students", "pupils", "lesson", "lessons", "class"]

ENTRIES = [
    {"id": "education.teach.classroom_management",
     "any": ["classroom management", "manage my classroom", "managing my classroom", "manage my class",
             "managing my class", "control my class", "control the class", "behavior problems", "behaviour problems",
             "behavior issues", "behaviour issues", "behavior management", "behaviour management", "bad behavior",
             "bad behaviour", "student behavior", "student behaviour", "disruptive", "misbehav*",
             "talking in class", "will not stop talking", "keeps talking", "keep talking", "talk too much",
             "talks too much", "chatty", "noisy class", "noisy classroom", "noisy students", "classroom rules",
             "discipline my students", "discipline students", "classroom discipline", "out of control",
             "are not listening", "do not listen to me", "will not listen", "does not listen", "do not respect me",
             "does not respect me", "no respect"],
     "also": [_CLASS],
     "not": MY_KID + ["my son", "my daughter", "toddler", "dog", "puppy", "cat", "my boss", "coworker*",
                      "employee*", "parent teacher"],
     "answers": ["Set two or three clear rules and routines in the first week and practice them, like how to come in, "
                 "hand in work and get quiet. Praise the behavior you want specifically and often, deal with "
                 "chatter with proximity and a quiet word rather than calling students out, and apply consequences "
                 "calmly and consistently. Busy, well-paced lessons prevent most problems."]},
    {"id": "education.teach.technology",
     "any": ["technology", "tech tools", "digital tools", "edtech", "ed tech", "apps", "online tools", "websites",
             "tools"],
     "also": [TEACHER + ["classroom", "in class", "my class", "lessons", "teach"],
              ["use", "using", "integrate", "integrating", "incorporate", "incorporating", "suggest*", "recommend*",
               "ideas", "best", "good", "ways", "popular", "free"]],
     "not": MY_KID + ["screen time", "ban", "phones in class", "cell phones", "learn to code", "my own"],
     "answers": ["Popular, mostly free tools are Google Classroom for assignments, Kahoot and Blooket for review "
                 "games, Nearpod and Pear Deck for interactive slides, Padlet for class discussion boards and Canva "
                 "for student projects. Start with one tool that solves a real problem, like faster feedback, and "
                 "add more once it's routine."]},
    {"id": "education.teach.differentiation",
     "any": ["different learning needs", "different needs", "different levels", "different abilities",
             "different ability levels", "mixed ability", "mixed abilities", "struggling students",
             "advanced students", "gifted students", "students who struggle", "students with special needs",
             "special needs students", "learning disabilit*", "different learning styles", "all learners",
             "every student", "each student", "all my students", "students who finish early"],
     "also": [_CLASS + ["support", "help", "reach", "teach"]],
     "not": MY_KID,
     "answers": ["Give everyone the same goal but different routes: tiered tasks at two or three levels, flexible "
                 "small groups that change by skill, choice boards for showing learning, and supports like graphic "
                 "organizers, sentence starters or audio versions. Quick checks like exit tickets tell you who needs "
                 "what next."]},
    {"id": "education.teach.icebreakers",
     "any": ["icebreaker", "icebreakers", "ice breaker", "ice breakers", "get to know you", "getting to know you",
             "first day of class", "first day of school", "first week of school", "first day with my students",
             "first day of teaching"],
     "also": [TEACHER + ["students", "class", "classroom", "teacher"]],
     "not": MY_KID + ["meeting", "team building", "coworker*", "party", "date", "wedding", "nervous", "anxious"],
     "answers": ["Easy first-day icebreakers are two truths and a lie, a 'find someone who' bingo sheet, 'would you "
                 "rather' with students moving to either side of the room, a name game with an alliterative "
                 "adjective, and an 'all about me' bag with three objects. Keep them low-pressure, since some "
                 "students dread speaking to a new class."]},
    {"id": "education.teach.homeschool",
     "any": ["homeschool", "homeschooling", "homeschooled", "home school", "home schooling", "home educate",
             "home educating", "home education"],
     "also": [HOWTO + ["start", "starting", "begin", "need to know", "curriculum", "thinking about", "considering",
                       "pros", "cons", "good idea", "legal", "requirements", "get started", "benefits", "worth"]],
     "not": ["what is homeschooling", "what is home schooling"],
     "answers": ["First check your state's homeschool law (HSLDA.org summarizes each one), since some require "
                 "notifying the district, set subjects or yearly testing. Then pick a curriculum style, like an "
                 "all-in-one boxed program, an online school or a mix, join a local homeschool co-op for group "
                 "classes and friends, and keep a simple record of work. Two to four hours a day of focused lessons "
                 "is plenty for most kids. How old are your kids?"]},
    {"id": "education.teach.lesson_plan",
     "any": ["lesson plan", "lesson plans", "plan a lesson", "planning a lesson", "plan my lessons",
             "planning lessons", "plan lessons", "lesson planning"],
     "also": [HOWTO + ["write", "writing", "make", "create", "good", "template", "structure", "faster"]],
     "not": ["what is a lesson plan"],
     "answers": ["Start with the goal, what students should be able to do by the end, and plan backward. A simple "
                 "structure is a 5-minute warm-up or hook, a 10 to 15-minute mini-lesson with examples, guided "
                 "practice, independent or group work, and a quick exit ticket to check understanding. Note "
                 "materials and timings, and plan an extension for early finishers."]},
]
