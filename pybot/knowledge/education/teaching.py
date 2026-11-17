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
             "every student", "each student", "all my students", "students who finish early",
             "differentiate instruction", "differentiating instruction", "differentiate my instruction",
             "differentiate my lessons", "differentiate lessons", "differentiate my teaching"],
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
    {"id": "education.teach.rewards",
     "any": ["reward system", "reward systems", "rewards", "incentive*", "behavior chart", "sticker chart",
             "point system", "points system", "prize box", "treasure box", "class reward*", "classroom reward*"],
     "also": [TEACHER + ["classroom", "teacher", "students", "pupils"]],
     "not": MY_KID + ["employee*", "my team", "credit card", "loyalty"],
     "answers": ["Popular systems are a class marble jar that fills toward a shared reward like extra recess or a "
                 "pajama day, table points, ClassDojo points, and 'caught being good' tickets drawn weekly for a "
                 "small prize. Reward specific behaviors and effort, not just results, and mix in free perks like "
                 "choosing a seat, being line leader or lunch with the teacher."]},
    {"id": "education.teach.encourage_reading",
     "any": ["encourage reading", "love of reading", "love reading", "reluctant readers", "get my students to read",
             "students to read more", "students reading", "independent reading", "silent reading", "reading culture",
             "excited about reading", "interested in reading"],
     "also": [TEACHER + ["classroom", "teacher", "students", "class"]],
     "not": MY_KID,
     "answers": ["Give them choice and time: a classroom library with graphic novels, series and nonfiction, 10 to 20 "
                 "minutes of free reading every day, and a chapter book you read aloud with all the voices. Short book "
                 "talks, a reading bingo or challenge, and letting students recommend books to each other build the "
                 "habit."]},
    {"id": "education.teach.grading",
     "any": ["grading", "grade papers", "grading papers", "grade faster", "grade essays", "grading essays",
             "marking", "mark papers", "marking papers", "feedback faster", "give feedback", "giving feedback"],
     "also": [TEACHER + ["teacher", "students", "essays", "papers", "assignments", "tests", "quizzes"]],
     "not": MY_KID + ["my boss", "employee*", "coworker*", "performance review", "manager"],
     "answers": ["Grade with a short rubric of three or four criteria, mark one question across the whole stack at a "
                 "time, and comment on the one or two things that matter most rather than every error. Keep a bank of "
                 "comments to paste, let self-grading quizzes in Google Forms handle the practice work, and set a "
                 "timer for each batch."]},
    {"id": "education.teach.participation",
     "any": ["participation", "participate", "participating", "class discussion*", "raise their hands",
             "speak up in class", "quiet students", "shy students", "students to talk", "students to speak"],
     "also": [TEACHER + ["teacher", "students", "classroom"]],
     "not": MY_KID + ["meeting", "meetings", "my team", "employee*"],
     "answers": ["Give everyone a way in: wait five seconds after a question, use think-pair-share before calling on "
                 "anyone, and let students answer on mini whiteboards or a quick poll in Kahoot or Mentimeter. Draw "
                 "names from a cup so everyone expects a turn, keep it low-stakes, and praise good attempts, not just "
                 "right answers."]},
    {"id": "education.teach.fractions",
     "any": ["fractions", "fraction"],
     "also": [["teach", "teaching", "explain", "explaining", "my students", "my class", "lesson", "lessons",
               "understand", "help my"]],
     "not": ["what is a fraction", "what are fractions", "simplify", "convert", "1/2", "calculate", "add"],
     "answers": ["Start concrete, then pictures, then numbers: cut pizzas, chocolate bars or paper strips into equal "
                 "parts, fold paper to show that 2/4 equals 1/2, and place fractions on a number line. Once that "
                 "clicks, move to symbols, and use recipes and measuring cups for real practice with adding and "
                 "comparing."]},
    {"id": "education.teach.times_tables",
     "any": ["times tables", "times table", "multiplication tables", "multiplication table", "multiplication facts"],
     "also": [["teach", "teaching", "learn", "learning", "memorize", "memorise", "remember", "practice", "help",
               "tips", "tricks", "how", "struggling"]],
     "answers": ["Learn them in order of difficulty: 2s, 5s and 10s first, then 3s, 4s and 9s, and save 6s, 7s and 8s "
                 "for last. Patterns help, like the 9s trick where the digits add to 9, and the commutative rule "
                 "halves the work (7 x 8 is 8 x 7). Practice a few minutes a day with flashcards, skip-counting songs "
                 "or a game like Times Tables Rock Stars."]},
    {"id": "education.teach.inclusive",
     "any": ["inclusive", "inclusion", "belong", "belonging", "welcoming", "diverse classroom", "diversity"],
     "also": [TEACHER + ["classroom", "teacher", "students", "class"]],
     "not": MY_KID + ["workplace", "my team", "office", "company", "hiring"],
     "answers": ["Learn every student's name and how to say it, stock your shelves with books whose characters reflect "
                 "many backgrounds and abilities, and give several ways to show learning. Clear routines and visual "
                 "schedules help students who need predictability, and a firm, calm response to every put-down shows "
                 "the room is safe for everyone."]},
    {"id": "education.teach.class_library",
     "any": ["classroom library", "class library", "book corner", "reading corner", "reading nook"],
     "not": ["my house", "my home", "our house", "our home", "my apartment", "my bedroom", "my living room",
             "at home", "in my room", "under the stairs"],
     "also": [HOWTO + ["start", "starting", "build", "building", "set up", "setting up", "organize", "organizing",
                       "books", "free", "cheap"]],
     "answers": ["Collect books cheaply from library sales, thrift stores, Scholastic book club points and parent "
                 "donations, or post a DonorsChoose project. Sort them into labeled bins by genre or series with "
                 "covers facing out, let students vote on new additions, and use a simple sign-out sheet; a cozy "
                 "corner with cushions makes it the place they want to be."]},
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
