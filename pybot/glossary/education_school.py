"""Glossary: school life, teaching methods, graduation, admissions, tests and paying for college.
Study methods and learning apps live in education_tools.py. Format in docs/glossary.md."""

SCHOOL = ["school", "schools", "class", "classes", "classroom", "teacher", "teachers", "teaching", "student",
          "students", "kid", "kids", "child", "children", "parent", "parents", "college", "university", "grade",
          "grades", "education", "lesson", "lessons", "learning", "high", "elementary", "homework", "study"]

TERMS = [
    # ---- Teaching methods ----
    {"term": "bloom's taxonomy", "aka": ["blooms taxonomy", "bloom taxonomy", "bloom's revised taxonomy"],
     "def": "Bloom's taxonomy is a framework from Benjamin Bloom (1956, revised in 2001) that ranks thinking skills "
            "in six levels: remember, understand, apply, analyze, evaluate and create. Teachers use it to write "
            "questions and tasks that move students past memorizing."},
    {"term": "scaffolding", "sense": SCHOOL + ["learner", "learners", "instruction", "reading", "writing"],
     "def": "In teaching, scaffolding is temporary support, like modeling a problem, worked examples, hints or "
            "sentence starters, that the teacher removes step by step as students become able to do the task on "
            "their own."},
    {"term": "blended learning", "aka": ["hybrid learning"],
     "def": "Blended learning mixes face-to-face teaching with online work: students might spend part of a lesson on "
            "videos and practice on a laptop and the rest in small groups with the teacher. Station rotation and the "
            "flipped classroom are common models."},
    {"term": "gamification",
     "def": "Gamification adds game elements like points, badges, levels, leaderboards and challenges to something "
            "that isn't a game, such as lessons or a fitness app, to make it more motivating. In class, quiz games "
            "like Kahoot and team point systems are popular ways to do it."},
    {"term": "inquiry based learning", "aka": ["inquiry-based learning", "inquiry learning", "inquiry based teaching"],
     "def": "Inquiry-based learning starts with a question instead of the answer: students ask questions, investigate, "
            "gather evidence and explain what they found, while the teacher guides rather than lectures. A science "
            "class might test why some objects float before learning about density."},
    {"term": "socratic method", "aka": ["socratic questioning", "socratic seminar", "socratic teaching"],
     "def": "The Socratic method is teaching through questions: instead of giving answers, the teacher asks a chain "
            "of probing questions that lead students to examine their ideas and reason their way to a conclusion. "
            "It's named after the Greek philosopher Socrates and is common in law schools."},
    {"term": "cooperative learning", "aka": ["collaborative learning"],
     "def": "Cooperative learning has students work in small groups toward a shared goal, where each member is "
            "responsible for a part and for helping the others learn. Common structures are think-pair-share, the "
            "jigsaw method and group projects with assigned roles."},
    {"term": "think pair share", "aka": ["think-pair-share"],
     "def": "Think-pair-share is a quick discussion routine: students think about a question alone for a minute, "
            "talk it over with a partner, then share with the class. It gets everyone talking, not just the students "
            "who always raise their hands."},
    {"term": "jigsaw method", "aka": ["jigsaw technique", "jigsaw strategy", "jigsaw activity", "jigsaw classroom"],
     "def": "In the jigsaw method, each student in a group studies one piece of a topic, meets with students from "
            "other groups who had the same piece to become an expert, then goes back and teaches it to their own "
            "group, so everyone depends on everyone else."},
    {"term": "universal design for learning", "aka": ["udl"],
     "def": "Universal Design for Learning (UDL) is a way of planning lessons that work for every learner from the "
            "start, by giving several ways to take in information, to show what they know and to stay engaged, such "
            "as offering a text, video and audio version of the same material."},
    {"term": "social emotional learning", "aka": ["social-emotional learning", "social and emotional learning", "sel"],
     "def": "Social-emotional learning (SEL) teaches skills like managing emotions, setting goals, showing empathy, "
            "building friendships and making responsible decisions, often through morning meetings, class "
            "discussions and short lessons built into the school day."},
    {"term": "reggio emilia", "aka": ["reggio emilia approach", "reggio approach", "reggio emilia method"],
     "def": "Reggio Emilia is an early-childhood approach from the Italian town of that name, where children's own "
            "interests drive long projects, the classroom is treated as a 'third teacher' full of natural materials, "
            "and teachers document the children's work with photos and notes."},
    {"term": "waldorf education", "aka": ["waldorf school", "waldorf method", "steiner school", "steiner education",
                                          "waldorf schools"],
     "def": "Waldorf (Steiner) education, founded by Rudolf Steiner in Germany in 1919, puts imagination, art, music, "
            "nature and hands-on work at the center, waits until about age 7 to teach formal reading, and keeps "
            "screens out of the early years."},
    {"term": "formative assessment", "aka": ["formative assessments"],
     "def": "Formative assessment checks understanding during learning, with quick quizzes, exit tickets, "
            "thumbs-up checks or draft feedback, so the teacher can adjust the next lesson; it usually isn't graded. "
            "Summative assessment, like a final exam, measures what was learned at the end."},
    {"term": "summative assessment", "aka": ["summative assessments"],
     "def": "Summative assessment measures what students learned at the end of a unit or course, with a final exam, "
            "end-of-unit test, project or standardized test, and it usually counts toward the grade. Formative "
            "assessment is the ungraded checking along the way."},
    {"term": "mastery learning", "aka": ["mastery based learning", "competency based learning", "competency-based education"],
     "def": "Mastery learning means students move on only after showing they've mastered a topic, often by scoring "
            "around 80 to 90% on a check, and those who haven't get more help and another try instead of the class "
            "moving on at a fixed pace."},
    {"term": "experiential learning", "aka": ["learning by doing", "hands on learning", "hands-on learning"],
     "def": "Experiential learning is learning by doing and then reflecting on it, through labs, field trips, "
            "internships, service projects or simulations, instead of only reading and listening. David Kolb "
            "described it as a cycle: experience, reflect, draw a lesson, try it again."},
    {"term": "personalized learning", "aka": ["personalised learning", "individualized learning", "adaptive learning"],
     "def": "Personalized learning fits the pace, path and content to each student, often with adaptive practice "
            "software like Khan Academy or IXL that adjusts to their answers, plus regular one-on-one goal setting "
            "with the teacher."},
    {"term": "exit ticket", "aka": ["exit tickets", "exit slip", "exit slips"],
     "def": "An exit ticket is a quick question or two that students answer on a slip of paper or online at the end "
            "of a lesson, like 'what's one thing you learned today?', so the teacher can see who understood and plan "
            "the next class."},
    {"term": "zone of proximal development", "aka": ["zpd"],
     "def": "The zone of proximal development, an idea from psychologist Lev Vygotsky, is the gap between what a "
            "learner can do alone and what they can do with help. Teaching works best inside that zone, with support "
            "that's removed as skills grow."},
    {"term": "metacognition", "aka": ["metacognitive skills", "metacognitive strategies"],
     "def": "Metacognition is thinking about your own thinking: planning how to tackle a task, checking whether you "
            "really understand as you go, and reflecting afterward on what worked. Asking 'could I explain this to "
            "a friend?' is a simple metacognitive check."},
    {"term": "lesson plan", "aka": ["lesson planning"],
     "def": "A lesson plan is a teacher's outline for one class: the learning goal, materials, a warm-up, the main "
            "activities with rough timings, a quick check for understanding at the end and any homework."},
    {"term": "tenure", "sense": SCHOOL + ["professor", "professors", "academic", "faculty", "track"],
     "def": "In education, tenure is job protection that teachers or professors earn after a probation period, often "
            "3 to 7 years, so they can be dismissed only for a documented cause. For professors it's meant to protect "
            "academic freedom."},

    # ---- School life and events ----
    {"term": "prom", "aka": ["senior prom", "junior prom"],
     "def": "Prom is a formal dance for high school juniors and seniors, usually held in the spring near the end of "
            "the school year, with gowns and suits or tuxedos, photos, often dinner beforehand, and the crowning of a "
            "prom king and queen."},
    {"term": "homecoming", "aka": ["homecoming week", "homecoming dance"],
     "def": "Homecoming is a fall tradition at US high schools and colleges that welcomes back alumni, built around a "
            "home football game, usually with a parade, a spirit week, a homecoming court and a dance."},
    {"term": "spirit week",
     "def": "Spirit week is a week of themed dress-up days at school, like pajama day, twin day, decades day, "
            "crazy hat or sock day and school colors day, usually leading up to homecoming or a big game."},
    {"term": "field day", "aka": ["sports day", "school field day"],
     "sense": SCHOOL + ["games", "races", "relay", "outdoor", "event", "organizing", "planning"],
     "def": "Field day is an outdoor school day of games and friendly races, like sack races, tug of war, relays, an "
            "egg-and-spoon race, water balloon tosses and an obstacle course, usually held near the end of the school "
            "year."},
    {"term": "science fair", "aka": ["science fairs", "science fair project", "science fair projects"],
     "def": "A science fair is a school event where students design their own experiment or engineering project and "
            "present it on a display board, explaining their question, hypothesis, method, results and conclusion to "
            "judges and visitors."},
    {"term": "spelling bee", "aka": ["spelling bees"],
     "def": "A spelling bee is a contest where students spell words aloud one at a time and are out after a mistake, "
            "with harder words each round. The best known is the Scripps National Spelling Bee, held near "
            "Washington, D.C., every year in late May or early June."},
    {"term": "book fair", "aka": ["book fairs", "school book fair", "scholastic book fair"],
     "def": "A school book fair is a pop-up bookstore set up at school for about a week, often run by Scholastic, "
            "where students browse and buy books, posters and small gifts, and part of the money goes back to the "
            "school library."},
    {"term": "back to school night", "aka": ["back-to-school night", "curriculum night", "meet the teacher night",
                                             "meet the teacher"],
     "def": "Back-to-school night is an evening early in the year when parents visit their child's classrooms, meet "
            "the teachers and hear about the curriculum, homework, grading and how to stay in touch. It's a group "
            "overview; one-on-one talks come at parent-teacher conferences."},
    {"term": "open house", "aka": ["open houses"],
     "def": "An open house is a set time, often a weekend afternoon, when a home for sale is open for anyone to walk "
            "through without an appointment, hosted by the seller's agent."},
    {"term": "open house", "sense": SCHOOL + ["campus"],
     "def": "A school open house is an event where families tour the building, see classrooms and student work and "
            "meet teachers, either at the start of the year or for families deciding whether to enroll."},
    {"term": "pta", "aka": ["parent teacher association", "parent-teacher association",
                            "parent teacher organization", "ptas"],
     "sense": SCHOOL + ["school's", "join", "joining", "meeting", "meetings", "volunteer", "volunteering", "member"],
     "def": "The PTA (Parent Teacher Association) is a group of parents, teachers and staff who support a school by "
            "running events and fundraisers, volunteering, and giving families a voice in school decisions. Some "
            "schools call theirs a PTO."},
    {"term": "parent teacher conference", "aka": ["parent-teacher conference", "parent teacher conferences",
                                                  "parent-teacher conferences", "parent teacher meeting",
                                                  "parent-teacher meeting", "parents evening"],
     "def": "A parent-teacher conference is a short meeting, often 15 to 20 minutes, where a teacher and parents talk "
            "about a child's progress, strengths, grades and any concerns, and agree on ways to help at home and at "
            "school."},
    {"term": "recess", "sense": SCHOOL + ["playground", "lunch", "break", "play", "outside"],
     "def": "Recess is a break in the school day, usually 15 to 30 minutes, when children play outside or in the gym. "
            "Kids tend to focus and behave better in class after a chance to run around."},
    {"term": "homeroom", "aka": ["home room", "form tutor"],
     "def": "Homeroom is a short period at the start of the school day when students meet with the same teacher for "
            "attendance, announcements and school business."},
    {"term": "study hall",
     "def": "Study hall is a supervised class period with no lesson, set aside for students to do homework, study or "
            "read quietly."},
    {"term": "show and tell", "aka": ["show-and-tell"],
     "def": "Show and tell is a classroom activity for young children where each child brings in something special, "
            "like a toy, photo or shell, and talks about it to the class, which builds speaking and listening "
            "skills."},
    {"term": "field trip", "aka": ["field trips", "school trip", "school trips", "class trip"],
     "def": "A field trip is a class outing away from school, like a visit to a museum, zoo, farm, science center or "
            "historic site, so students can see what they're learning about firsthand."},
    {"term": "yearbook", "aka": ["yearbooks"],
     "def": "A yearbook is a book printed at the end of each school year with photos of every student and teacher, "
            "teams, clubs and events, which classmates sign for each other with messages."},
    {"term": "honor roll", "aka": ["honour roll", "principal's list"],
     "def": "The honor roll is a list of students who earn high grades in a grading period, often a B average or "
            "better, with a higher tier, like high honors or the principal's list, for straight A's."},
    {"term": "report card", "aka": ["report cards"],
     "def": "A report card is a regular summary of a student's grades in each subject, often with teacher comments "
            "on effort and behavior, sent home each term or quarter."},
    {"term": "transcript", "sense": SCHOOL + ["official", "gpa", "apply", "applying", "application", "applications",
                                              "credits", "courses"],
     "def": "A school transcript is the official record of every course you've taken, with grades, credits and GPA, "
            "which colleges, scholarships and some employers ask for when you apply."},
    {"term": "honors class", "aka": ["honors classes", "honors course", "honors courses", "honours class"],
     "def": "An honors class covers the same subject as a regular class in more depth and at a faster pace, and it "
            "often adds weight to your GPA. AP and IB classes go further and can earn college credit."},
    {"term": "dual enrollment", "aka": ["dual credit", "concurrent enrollment", "dual enrolment"],
     "def": "Dual enrollment lets high school students take real college courses, often at a local community college "
            "or online, and earn high school and college credit at the same time, usually at low or no cost."},
    {"term": "gifted program", "aka": ["gifted and talented", "gifted and talented program", "gate program",
                                       "gifted education", "gifted class"],
     "def": "A gifted program (often called GATE or TAG) gives students who work well above grade level extra "
            "challenge, through pull-out classes, enrichment projects or accelerated courses."},
    {"term": "special education", "aka": ["special ed"],
     "def": "Special education is teaching designed for students with disabilities, like dyslexia, autism or ADHD, "
            "with individual goals, specialized instruction and supports such as extra time, set out in an IEP."},
    {"term": "esl", "aka": ["english as a second language", "esol", "english language learner",
                            "english language learners"],
     "def": "ESL (English as a Second Language) means classes that teach English to students whose first language is "
            "something else, covering speaking, listening, reading and writing; schools also call it ELL or EL "
            "support."},
    {"term": "class ring", "aka": ["class rings", "senior ring", "graduation ring"],
     "def": "A class ring is a ring students buy to mark their graduating class, usually ordered in junior or senior "
            "year and engraved with the school name, graduation year and symbols of their activities or sports."},
    {"term": "honor cords", "aka": ["honor cord", "graduation cords", "graduation cord", "graduation stole",
                                    "graduation stoles", "honor stole", "honor stoles", "cords and stoles"],
     "def": "Honor cords are braided cords worn around the neck over a graduation gown to show academic honors "
            "(often gold) or membership in a group like the National Honor Society; stoles and colored tassels "
            "mark clubs, majors or degrees in the same way."},
    {"term": "latin honors", "aka": ["cum laude", "magna cum laude", "summa cum laude"],
     "def": "Latin honors are distinctions on a college diploma for high grades: cum laude (with honor), magna cum "
            "laude (with great honor) and summa cum laude (with highest honor), often set at GPAs around 3.5, 3.7 and "
            "3.9."},
    {"term": "commencement", "aka": ["commencement ceremony"],
     "def": "Commencement is the formal graduation ceremony where graduates in caps and gowns hear speeches, have "
            "their names read, walk across the stage and receive their diplomas. The word means 'beginning', for the "
            "start of life after school."},
    {"term": "alma mater",
     "def": "Your alma mater is the school or university you graduated from. The Latin phrase means 'nourishing "
            "mother', and it's also the name for a school's official song."},
    {"term": "freshman", "aka": ["freshmen", "sophomore", "sophomores", "first year student"],
     "def": "In US high schools and colleges, a freshman is a first-year student, a sophomore is in their second "
            "year, a junior their third and a senior their fourth and final year."},

    # ---- Kinds of school ----
    {"term": "charter school", "aka": ["charter schools"],
     "def": "A charter school is a free, publicly funded school run independently of the local school district under "
            "a contract (its charter), which gives it more freedom over curriculum and schedule in exchange for "
            "meeting performance goals. Admission is often by lottery."},
    {"term": "magnet school", "aka": ["magnet schools", "magnet program"],
     "def": "A magnet school is a free public school with a special focus, like STEM, the arts or languages, that "
            "draws students from across a district, sometimes by application or lottery."},
    {"term": "private school", "aka": ["private schools", "independent school"],
     "def": "A private school is funded by tuition and donations rather than taxes, so it sets its own curriculum, "
            "class sizes and admissions. Many are religious, and fees range from a few thousand dollars a year to "
            "more than $30,000 at elite day schools."},
    {"term": "public school", "aka": ["public schools"],
     "def": "A public school is free to attend and paid for by taxes, run by the local school district, and it must "
            "accept every child who lives in its area, following state standards for what's taught."},
    {"term": "boarding school", "aka": ["boarding schools"],
     "def": "A boarding school is a school where students live on campus during term, with dorms, meals and "
            "supervised study time, and go home for holidays; most are private secondary schools."},
    {"term": "preschool", "aka": ["pre k", "pre-k", "prek", "pre school", "nursery school", "pre kindergarten"],
     "def": "Preschool is early education for children of about 3 to 5, before kindergarten, built around play, "
            "social skills, early letters and numbers and routines like circle time; pre-K is the year just before "
            "kindergarten."},
    {"term": "kindergarten",
     "def": "Kindergarten is the first year of formal school, usually starting at age 5 in the US, where children "
            "learn letters and early reading, counting, classroom routines and how to get along in a group."},
    {"term": "middle school", "aka": ["junior high", "junior high school", "intermediate school"],
     "def": "Middle school covers grades 6 to 8 in most of the US, roughly ages 11 to 14, between elementary and high "
            "school; students usually move between classrooms and have a different teacher for each subject."},
    {"term": "associate degree", "aka": ["associate's degree", "associates degree", "associate degrees"],
     "def": "An associate degree is a two-year college degree, usually from a community college, that can lead "
            "straight to a job, like nursing or IT support, or transfer as the first half of a bachelor's degree."},
    {"term": "liberal arts college", "aka": ["liberal arts colleges", "liberal arts school"],
     "def": "A liberal arts college is a small, mostly undergraduate college focused on broad study across the "
            "humanities, sciences and social sciences, with small classes and close contact with professors; "
            "Williams and Amherst are well-known examples."},
    {"term": "ivy league", "aka": ["the ivy league", "ivy league schools", "ivy league colleges"],
     "def": "The Ivy League is a group of eight old, highly selective private universities in the northeastern US: "
            "Harvard, Yale, Princeton, Columbia, Penn, Brown, Dartmouth and Cornell. Officially it's their athletic "
            "conference, formed in 1954."},
    {"term": "dissertation", "aka": ["dissertations", "doctoral thesis"],
     "def": "A dissertation is the long piece of original research written to earn a doctorate (PhD), often a few "
            "hundred pages, which the student defends before a committee of professors. In the UK the word also "
            "means a final-year undergraduate project."},

    # ---- Admissions, tests and money ----
    {"term": "fafsa", "aka": ["free application for federal student aid", "the fafsa form"],
     "def": "The FAFSA (Free Application for Federal Student Aid) is the free US form that decides whether you "
            "qualify for federal grants, loans and work-study, and many states and colleges use it for their own aid. "
            "It opens each fall for the next school year, and filing early matters because some aid runs out."},
    {"term": "common app", "aka": ["common application", "the common app"],
     "def": "The Common App is one online college application accepted by more than 1,000 colleges, so you enter your "
            "details, activities and a personal essay of up to 650 words once and send it to every school on your "
            "list."},
    {"term": "early decision", "aka": ["ed application", "early decision application"],
     "def": "Early decision is a binding college application, usually due in November: if you're accepted, you "
            "commit to attend and withdraw your other applications. Early action has the same early deadlines but "
            "isn't binding."},
    {"term": "early action",
     "def": "Early action lets you apply to a college early, usually by November 1 or 15, and hear back by about "
            "December or January, without being bound to attend, so you can still compare offers until May 1."},
    {"term": "safety school", "aka": ["safety schools", "reach school", "reach schools", "target school",
                                      "target schools", "match school", "match schools"],
     "def": "A safety school is a college where your grades and scores are well above most admitted students', so "
            "you're very likely to get in. A balanced list mixes safety, target (match) and reach schools, often two "
            "or three of each."},
    {"term": "personal statement", "aka": ["college essay", "admissions essay", "application essay"],
     "def": "A personal statement is the essay in a college or grad school application that shows who you are beyond "
            "grades, usually through one specific story about a moment, challenge or interest and what it taught you; "
            "the Common App limit is 650 words."},
    {"term": "letter of recommendation", "aka": ["letters of recommendation", "recommendation letter",
                                             "recommendation letters", "reference letter"],
     "def": "A letter of recommendation is written by a teacher, counselor or boss who knows you well, describing "
            "your strengths and character for a college, scholarship or job application. Ask at least a month ahead "
            "and give them a short list of your highlights."},
    {"term": "pell grant", "aka": ["pell grants", "federal pell grant"],
     "def": "A Pell Grant is US federal money for undergraduates with financial need that, unlike a loan, doesn't "
            "have to be paid back. The maximum is about $7,400 a year, and you apply for it through the FAFSA."},
    {"term": "work study", "aka": ["work-study", "federal work study", "federal work-study"],
     "def": "Federal Work-Study is US financial aid that gives students with financial need part-time jobs, often on "
            "campus in a library or office, to help pay for college; you apply through the FAFSA."},
    {"term": "tuition", "aka": ["tuition fees", "tuition fee"],
     "def": "Tuition is what a school or college charges for teaching, not counting housing, food, books and fees. "
            "Average US tuition is roughly $4,000 a year at community colleges, $11,000 at in-state public "
            "universities and over $40,000 at private colleges."},
    {"term": "credit hour", "aka": ["credit hours", "college credit", "college credits", "semester hour"],
     "def": "A credit hour is how colleges measure coursework: about one hour of class a week for a semester, so a "
            "typical course is worth 3 credits, a full-time load is 12 to 15 credits, and a bachelor's degree needs "
            "about 120."},
    {"term": "elective", "aka": ["electives"],
     "sense": SCHOOL + ["course", "courses", "take", "taking", "semester", "credit", "credits", "required"],
     "def": "An elective is a class you choose rather than one that's required, like art, a foreign language, "
            "photography or computer science. Electives are a good way to explore interests or earn credits toward a "
            "major."},
    {"term": "prerequisite", "aka": ["prerequisites", "prereq", "prereqs"],
     "def": "A prerequisite is a course or requirement you must complete before you can take another one, like "
            "passing Algebra 1 before Geometry or Biology 101 before Genetics."},
    {"term": "psat", "aka": ["psat nmsqt", "psat test"],
     "def": "The PSAT is a practice version of the SAT, usually taken in 10th or 11th grade. In 11th grade it also "
            "decides who qualifies for National Merit Scholarships, and it's scored from 320 to 1520."},
    {"term": "gre", "aka": ["gre test", "gre exam", "graduate record examination", "graduate record exam"],
     "def": "The GRE is the admissions test many graduate schools use, with verbal reasoning, quantitative reasoning "
            "and analytical writing sections. It takes about 2 hours, the two main sections are each scored from 130 "
            "to 170, and you can take it at a test center or at home."},
    {"term": "gmat", "aka": ["gmat test", "gmat exam"],
     "def": "The GMAT is the admissions test for business schools and MBA programs. The current version takes about "
            "2 hours 15 minutes, with quantitative, verbal and data insights sections, and is scored from 205 to "
            "805."},
    {"term": "lsat", "aka": ["lsat test", "lsat exam", "law school admission test"],
     "def": "The LSAT is the law school admissions test in the US and Canada, measuring reading comprehension and "
            "logical reasoning. It's scored from 120 to 180, with the median around 150."},
    {"term": "mcat", "aka": ["mcat test", "mcat exam", "medical college admission test"],
     "def": "The MCAT is the medical school admissions test in the US and Canada, covering biology, chemistry, "
            "physics, psychology and critical reading across four sections. It takes about 7.5 hours and is scored "
            "from 472 to 528."},
]
