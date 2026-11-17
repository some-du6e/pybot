"""Student life outside class: starting a club, running for student council, being bullied,
studying abroad, summer programs, and science kits for kids. A parent's worries about bullying
belong to Family; extracurricular lists are an examples category."""

from .words import HOWTO, MY_KID

ENTRIES = [
    {"id": "education.student.start_club",
     "any": ["club", "clubs", "start a club", "starting a club", "start my own club", "create a club",
             "creating a club", "form a club", "new club"],
     "also": [["start", "starting", "create", "creating", "form", "forming", "found", "founding", "set up",
               "setting up", "begin", "new"],
              ["school", "high school", "middle school", "college", "campus", "university", "student", "students",
               "class", "teacher"]],
     "not": ["book club for adults", "my neighborhood", "running club", "golf club", "night club", "nightclub",
             "join", "joining", "which club", "what club", "clubs to join", "club soda", "sandwich"],
     "answers": ["Find a teacher willing to be your sponsor first, since most schools require one. Then fill in the "
                 "school's club proposal, usually a short purpose, meeting plan and list of interested students, "
                 "and get it approved by the office or student government. Recruit with posters, announcements and "
                 "a club fair table, and plan a fun first meeting with a clear regular time."]},
    {"id": "education.student.student_council",
     "any": ["student council", "student government", "class president", "student body president", "class officer",
             "student senate", "student union president"],
     "also": [["run", "running", "campaign", "campaigning", "elected", "election", "win", "speech", "vote", "votes",
               "tips", "how", "ideas", "slogan", "slogans", "posters"]],
     "not": ["what is", "what does"],
     "answers": ["Pick two or three specific, doable goals students care about, like more spirit days or better "
                 "lunch options, and build a short slogan and colorful posters around them. Talk to students "
                 "one-on-one, especially outside your friend group, and keep your speech to a minute or two with a "
                 "strong opening, your goals and a quick thank-you. Stay positive about the other candidates."]},
    {"id": "education.student.bullied",
     "any": ["being bullied", "getting bullied", "bullying me", "bully me", "bullies me", "bullied at school",
             "bullied in school", "picking on me", "picks on me", "pick on me", "making fun of me", "make fun of me",
             "teasing me", "mean to me", "cyberbullied", "cyberbullying"],
     "also": [["school", "class", "classmates", "classmate", "kids", "students", "girls", "boys", "online", "group chat",
               "bus", "lunch", "recess", "teacher", "college", "dorm"]],
     "not": MY_KID + ["my boss", "coworker*", "at work", "my job", "manager"],
     "answers": ["I'm sorry, that's really hard, and it's not your fault. Tell a trusted adult, like a teacher, "
                 "counselor or parent, and keep telling until something changes. Stay calm and walk away rather "
                 "than fight back, stick with friends in the places it happens, and for online bullying, don't "
                 "reply: screenshot it, block the person and report it."]},
    {"id": "education.student.study_abroad",
     "any": ["study abroad", "studying abroad", "semester abroad", "year abroad", "semester abroad in",
             "study abroad in", "year abroad in", "studying abroad in", "exchange program",
             "exchange student", "study overseas", "studying overseas", "study in another country"],
     "also": [HOWTO + ["start", "apply", "applying", "plan", "planning", "afford", "cost", "worth", "should i",
                       "considering", "thinking about", "want to", "interested", "programs", "program"]],
     "not": ["packing", "pack", "what to bring", "homesick", "my son", "my daughter", "visa interview"],
     "answers": ["Start at your college's study abroad office about a year ahead: choose between exchange programs, "
                 "faculty-led trips and providers like CIEE or IES, and check that the credits will count toward "
                 "your major. Look into scholarships such as the Gilman Scholarship for Pell Grant students, and get "
                 "your passport early, since some visas take months."]},
    {"id": "education.student.summer_programs",
     "any": ["summer program", "summer programs", "summer programme", "summer programmes",
             "programs for high school students", "program for high school students", "high school summer program",
             "high school summer programs", "summer programs for teens", "summer programs for students", "pre college",
             "pre-college", "summer camp for teens", "summer camps for teens", "summer courses",
             "summer classes", "summer school programs", "what to do this summer", "productive summer"],
     "also": [["high school", "high schooler", "high schoolers", "teen", "teens", "teenager", "student", "students",
               "junior", "sophomore", "college", "colleges", "resume", "application"]],
     "not": ["kid", "kids", "toddler", "preschool", "elementary", "my son", "my daughter", "near me"],
     "answers": ["Good options are pre-college programs at universities (many have need-based aid), selective free "
                 "programs like MIT's Research Science Institute or your state's Governor's School, community "
                 "college classes, internships, volunteering and a summer job. Colleges care more that you did "
                 "something you're genuinely into than which program it was; deadlines are often January to "
                 "March."]},
    {"id": "education.student.science_kits",
     "any": ["science kit", "science kits", "stem kit", "stem kits", "stem toys", "science toys", "experiment kit",
             "experiment kits", "chemistry set", "chemistry sets"],
     "answers": ["Popular picks are KiwiCo crates, a monthly project box matched to age, Snap Circuits for "
                 "electronics from about age 8, National Geographic crystal-growing, volcano and rock-tumbler kits, "
                 "and Thames & Kosmos chemistry and engineering sets. For younger kids, a magnifying glass, magnets "
                 "and a simple slime or kitchen-chemistry kit go a long way."]},
]
