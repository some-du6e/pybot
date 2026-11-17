"""Glossary: admissions terms, graduation items, school fundraisers, teaching approaches, classroom and
learning-management tools, kids' learning programs and language-exchange apps (task #52). The older
school terms are in education_school.py, education_tools.py and study_work.py."""

# Canvas also names a painting surface (society_arts.py), so its sense words avoid "class" and "kids".
LMS = ["school", "schools", "teacher", "teachers", "student", "students", "course", "courses", "assignment",
       "assignments", "homework", "grades", "college", "university", "professor", "lms", "quiz", "quizzes",
       "submit", "district", "semester", "syllabus"]
LANGUAGE = ["language", "languages", "app", "apps", "exchange", "speaking", "conversation", "practice", "learn",
            "learning", "native", "fluent", "spanish", "french", "english", "japanese", "partner"]

TERMS = [
    # ---- Admissions and tests ----
    {"term": "test optional", "aka": ["test-optional", "test optional policy", "test optional admissions",
                                      "test optional colleges", "test optional schools"],
     "def": "Test-optional means a college lets you decide whether to send SAT or ACT scores. If you leave them off, "
            "it judges you on grades, courses, essays and activities instead, so send scores only when they're at "
            "or above the college's typical range."},
    {"term": "superscore", "aka": ["superscoring", "superscored", "superscores"],
     "def": "Superscoring is when a college combines your best section scores from different SAT or ACT test dates "
            "into one top score, like your best math from March and your best reading from June."},
    {"term": "rolling admission", "aka": ["rolling admissions"],
     "def": "Rolling admission means a college reviews applications as they arrive and replies within a few weeks, "
            "until the class is full, instead of using one deadline. Applying early helps, since spots and aid can "
            "run out."},
    {"term": "demonstrated interest",
     "def": "Demonstrated interest is how much a student shows a college they want to attend, by visiting, going to "
            "info sessions, opening its emails or applying early. Some colleges track it and weigh it in "
            "admissions; many large universities don't."},
    {"term": "supplemental essay", "aka": ["supplemental essays", "supplement essay", "supplement essays",
                                           "supplemental questions", "why us essay"],
     "def": "Supplemental essays are the extra, college-specific essays some schools ask for on top of the main "
            "application essay, often 'Why us?', 'Why this major?' or a short answer about your community. Naming "
            "specific courses, programs or traditions makes them strong."},
    {"term": "class rank", "aka": ["class ranking"],
     "def": "Class rank is a student's position in their graduating class by GPA, like 15th out of 300 or the top "
            "10%. Many high schools no longer report it, and colleges then judge grades against the school's "
            "profile instead."},
    {"term": "toefl", "aka": ["toefl test", "toefl ibt", "toefl exam"],
     "def": "The TOEFL is an English test for non-native speakers applying to universities, mostly in the US. It "
            "scores reading, listening, speaking and writing, with a total out of 120, and many colleges ask for "
            "about 80 to 100."},
    {"term": "ielts", "aka": ["ielts test", "ielts exam", "ielts academic"],
     "def": "The IELTS is an English test for study, work or migration, accepted in the UK, Australia, Canada and the "
            "US. It scores listening, reading, writing and speaking on bands from 0 to 9, and universities usually "
            "want 6.0 to 7.0."},
    {"term": "css profile", "aka": ["the css profile", "css financial aid profile"],
     "def": "The CSS Profile is a financial aid form from the College Board that about 200 mostly private colleges "
            "use, alongside the FAFSA, to give out their own grants. It asks for more detail than the FAFSA, like "
            "home equity and both parents' finances after a divorce."},
    {"term": "national merit scholarship", "aka": ["national merit", "national merit scholar",
                                                   "national merit semifinalist", "national merit finalist",
                                                   "national merit program"],
     "def": "The National Merit Scholarship Program picks its contestants from the PSAT taken in 11th grade: the top "
            "scorers in each state, about 16,000 Semifinalists, can go on to become Finalists and compete for "
            "scholarships from the program, companies and colleges."},
    {"term": "504 plan", "aka": ["504 plans", "section 504 plan", "a 504"],
     "def": "A 504 plan is a US school plan, under Section 504 of the Rehabilitation Act, that gives a student with a "
            "disability or health condition, like ADHD, diabetes or anxiety, accommodations such as extra test "
            "time, preferred seating or breaks. Unlike an IEP, it doesn't add specialized instruction."},
    # ---- Graduation ----
    {"term": "diploma", "aka": ["high school diploma"],
     "def": "A diploma is the official certificate a school or college gives you when you finish a course of study, "
            "like a high school diploma after 12th grade. At graduation you often get an empty cover on stage and "
            "the real diploma later."},
    {"term": "mortarboard", "aka": ["mortar board", "graduation cap", "grad cap", "mortarboards"],
     "def": "A mortarboard is the flat, square graduation cap with a tassel, named after the square board bricklayers "
            "use to hold mortar. It comes from the caps worn by scholars at medieval universities."},
    {"term": "pep rally", "aka": ["pep rallies", "pep assembly", "pep assemblies"],
     "def": "A pep rally is a school assembly, often in the gym before a big game or homecoming, where the band, "
            "cheerleaders and students cheer on the teams with chants, games and school colors to build spirit."},
    # ---- Fundraisers ----
    {"term": "read a thon", "aka": ["read-a-thon", "readathon", "read a thons"],
     "def": "A read-a-thon is a school fundraiser and reading challenge where students collect pledges from family "
            "and friends for the minutes they read or books they finish over a week or two."},
    {"term": "walk a thon", "aka": ["walk-a-thon", "walkathon", "walk a thons"],
     "def": "A walk-a-thon is a fundraiser where walkers get sponsors to pledge money per lap or mile, or a flat "
            "donation, often held on a school track or field. Schools and charities use it because it's cheap to run."},
    {"term": "fun run", "aka": ["fun runs", "color run", "colour run"],
     "def": "A fun run is a short, untimed run or walk, often 1 to 5 km, held for fun or to raise money. At school "
            "fun runs, kids collect pledges for each lap they complete."},
    {"term": "silent auction", "aka": ["silent auctions"],
     "def": "A silent auction is a fundraiser where donated items sit on tables with bid sheets, and guests write "
            "down bids instead of calling them out; the highest bid when time runs out wins."},
    # ---- Teaching approaches ----
    {"term": "peer tutoring", "aka": ["peer tutor", "peer tutors", "peer teaching", "cross age tutoring"],
     "def": "Peer tutoring is students teaching each other, usually an older or stronger student helping a classmate "
            "in pairs or small groups. Both gain: the learner gets one-on-one help and the tutor understands the "
            "topic better by explaining it."},
    {"term": "culturally responsive teaching", "aka": ["culturally responsive pedagogy", "culturally relevant teaching",
                                                       "culturally relevant pedagogy"],
     "def": "Culturally responsive teaching connects lessons to students' cultures, languages and experiences, with "
            "examples, books and voices that reflect them, while keeping high expectations for everyone. It builds "
            "on work by educators Gloria Ladson-Billings and Geneva Gay."},
    {"term": "backward design", "aka": ["backwards design", "understanding by design", "ubd"],
     "def": "Backward design is planning a unit from the end: first decide what students should understand and be "
            "able to do, then how you'll assess it, and only then plan the lessons. It comes from Wiggins and "
            "McTighe's 'Understanding by Design' (1998)."},
    {"term": "direct instruction", "aka": ["explicit instruction", "i do we do you do"],
     "def": "Direct instruction is teacher-led, step-by-step teaching: the teacher explains and models a skill, "
            "practices it with the class, then checks students working alone, often called 'I do, we do, you do'. "
            "It works especially well for basics like phonics and math facts."},
    {"term": "peer instruction",
     "def": "Peer instruction, developed by Harvard physicist Eric Mazur, has students answer a concept question on "
            "their own, discuss it with neighbors, then answer again. The discussion moves many more students to "
            "the right answer than a lecture does."},
    {"term": "station rotation", "aka": ["station rotation model", "learning stations", "rotation stations"],
     "def": "Station rotation is a classroom model where small groups move between stations on a timer, usually one "
            "with the teacher, one online and one hands-on or collaborative, so every student gets small-group "
            "time."},
    {"term": "service learning", "aka": ["service-learning"],
     "def": "Service learning ties lessons to community service, like a science class testing a local stream's water "
            "and sharing results with the town, then reflecting on what they learned."},
    {"term": "outdoor education", "aka": ["outdoor learning", "outdoor classroom", "outdoor classrooms"],
     "def": "Outdoor education is learning outside the classroom: nature walks, school gardens, field studies, camps "
            "and adventure activities like canoeing or climbing, which teach science, teamwork and confidence "
            "through real experience."},
    {"term": "forest school", "aka": ["forest schools", "forest kindergarten"],
     "def": "Forest school is an outdoor approach where children spend regular sessions in woods or nature, learning "
            "through play like building shelters, climbing and exploring, guided by trained leaders. It started in "
            "Scandinavia and is popular in the UK."},
    {"term": "learning management system", "aka": ["learning management systems", "lms", "course management system"],
     "def": "A learning management system (LMS) is the website where a school runs its courses: teachers post "
            "materials, assignments, quizzes and grades, and students hand in work. Canvas, Google Classroom, "
            "Schoology, Moodle and Blackboard are common ones."},
    # ---- Classroom and course tools ----
    {"term": "canvas", "aka": ["canvas lms", "canvas app", "instructure canvas"], "sense": LMS,
     "def": "Canvas is a learning management system many schools and universities use to post course materials, "
            "assignments, quizzes, grades and announcements in one place, with apps for students and parents."},
    {"term": "moodle",
     "def": "Moodle is a free, open-source learning management system used by schools, universities and companies "
            "worldwide to run online courses, with assignments, quizzes, forums and grades."},
    {"term": "schoology",
     "def": "Schoology is a learning management system, part of PowerSchool, where K-12 teachers post assignments, "
            "tests and discussions and parents can follow grades and due dates."},
    {"term": "blooket",
     "def": "Blooket is a game-based review site for classrooms: the teacher picks a question set and students answer "
            "on their devices in game modes like Tower Defense or Gold Quest, earning points for right answers."},
    {"term": "quizizz",
     "def": "Quizizz is a quiz platform where students answer questions at their own pace on their devices, with "
            "memes, power-ups and a live leaderboard, while the teacher sees results question by question."},
    {"term": "edpuzzle",
     "def": "Edpuzzle lets teachers turn any video, from YouTube or their own, into a lesson by adding questions and "
            "notes that pause the video, then shows who watched and how each student answered."},
    {"term": "pear deck",
     "def": "Pear Deck is an add-on for Google Slides and PowerPoint that puts questions, drawing and drag-and-drop "
            "slides into a lesson, so every student answers on their own device while the teacher presents."},
    {"term": "newsela",
     "def": "Newsela is a reading site for schools with news articles and nonfiction rewritten at five reading levels, "
            "plus quizzes and writing prompts, so a whole class can read the same story at their own level."},
    {"term": "commonlit",
     "def": "CommonLit is a free reading program for grades 3 to 12 with thousands of short stories, poems and "
            "articles, each with comprehension questions and discussion prompts."},
    {"term": "readworks",
     "def": "ReadWorks is a free nonprofit reading site with thousands of fiction and nonfiction passages for K-12, "
            "each with comprehension questions and vocabulary help."},
    # ---- Free courses and kids' programs ----
    {"term": "mit opencourseware", "aka": ["mit ocw", "opencourseware", "mit open courseware"],
     "def": "MIT OpenCourseWare is a free website with materials from more than 2,500 real MIT courses, including "
            "lecture videos, notes, problem sets and exams, from intro physics to computer science. There's no "
            "sign-up, grading or certificate."},
    {"term": "futurelearn", "aka": ["future learn"],
     "def": "FutureLearn is a UK-based online learning platform with short courses from universities and groups like "
            "the British Council, many free to join for a few weeks, with paid upgrades for certificates."},
    {"term": "mystery science",
     "def": "Mystery Science is a science program for kindergarten to 5th grade with short video lessons that start "
            "from a kid's question, like 'Why do we have seasons?', and end with a hands-on activity using simple "
            "supplies."},
    {"term": "reading eggs", "aka": ["readingeggs", "reading eggspress"],
     "def": "Reading Eggs is a paid online reading program for kids about 2 to 13, with games, songs and e-books that "
            "teach phonics, sight words and comprehension step by step."},
    {"term": "dreambox", "aka": ["dreambox math", "dreambox learning"],
     "def": "DreamBox is an adaptive math program for kindergarten to 8th grade, used in many schools, whose lessons "
            "adjust in real time to how each child answers."},
    {"term": "zearn", "aka": ["zearn math"],
     "def": "Zearn is a free math learning site for kindergarten to 8th grade with short video lessons and practice "
            "that follow the Eureka Math curriculum many schools use."},
    {"term": "lexia", "aka": ["lexia core5", "lexia core 5", "lexia reading"],
     "def": "Lexia Core5 is a reading program used in many elementary schools, with adaptive online activities that "
            "build phonics, vocabulary, fluency and comprehension, and reports that show teachers where each child "
            "needs help."},
    {"term": "geogebra",
     "def": "GeoGebra is free math software for graphing, geometry, algebra and 3D, used in classrooms to explore "
            "functions and shapes by dragging points and sliders."},
    {"term": "splashlearn", "aka": ["splash learn"],
     "def": "SplashLearn is a learning app and website with math and reading games for pre-K to 5th grade, free to "
            "start with a paid premium plan."},
    {"term": "lingokids",
     "def": "Lingokids is a learning app for children about 2 to 8 that teaches English, early math and everyday "
            "skills through games, songs and videos."},
    {"term": "adventure academy",
     "def": "Adventure Academy, from the makers of ABCmouse, is a paid online learning game for kids 8 to 13, who "
            "explore a virtual world and complete quests in math, reading, science and social studies."},
    {"term": "teach your monster to read", "aka": ["teach your monster"],
     "def": "Teach Your Monster to Read is a phonics game from the Usborne Foundation for kids about 3 to 6, free on "
            "computers, where children help a monster learn letters and sounds on its journey home."},
    {"term": "national geographic kids", "aka": ["nat geo kids", "natgeo kids"],
     "def": "National Geographic Kids is National Geographic's magazine, website and video brand for children about "
            "6 to 14, full of animal facts, science, geography, games and quizzes."},
    # ---- Language exchange ----
    {"term": "hellotalk", "aka": ["hello talk"],
     "def": "HelloTalk is a language-exchange app that pairs you with native speakers learning your language, so you "
            "chat by text, voice or video and correct each other's messages."},
    {"term": "tandem", "aka": ["tandem app"], "sense": LANGUAGE,
     "def": "Tandem is a language-exchange app that matches you with native speakers to chat by text, audio or video, "
            "with paid tutors as an option."},
    {"term": "mango languages",
     "def": "Mango Languages is a language-learning app with conversation-based lessons in over 70 languages, often "
            "free through public libraries."},
]
