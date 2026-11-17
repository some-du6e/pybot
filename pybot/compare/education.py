"""Education pairs: graduation honors, learning apps and course platforms, flashcard apps, school
philosophies, parent groups and teaching models. College, degree, test and aid pairs are in
home_life.py."""

PAIRS = [
    {"id": "edu.valedictorian_salutatorian",
     "sides": [["valedictorian", "valedictorians"], ["salutatorian", "salutatorians"]],
     "answer": "The valedictorian has the highest academic record in the graduating class and gives the farewell "
               "speech at graduation; the salutatorian is second and traditionally gives the opening speech, or "
               "'salutation'. Schools usually decide by GPA, and some now honor several top students instead of "
               "naming just one."},
    {"id": "edu.iep_504",
     "sides": [["iep", "ieps", "individualized education program"], ["504 plan", "504 plans", "504"]],
     "answer": "Both are free US public-school plans for students with disabilities. An IEP, under the IDEA law, "
               "adds specialized instruction and services, like reading intervention or speech therapy, with "
               "yearly goals. A 504 plan gives accommodations only, like extra test time, preferred seating or "
               "breaks, for students who can learn in a regular class with that support."},
    {"id": "edu.duolingo_babbel",
     "sides": [["duolingo"], ["babbel"]],
     "answer": "Duolingo is free and game-like, great for building a daily habit and vocabulary in 40-plus "
               "languages, but it teaches little real conversation. Babbel costs about $7 to $18 a month and "
               "teaches practical dialogues and grammar more clearly in 14 languages. Many learners use Duolingo "
               "for streaks and Babbel, or a tutor, for speaking."},
    {"id": "edu.duolingo_rosetta",
     "sides": [["duolingo"], ["rosetta stone"]],
     "answer": "Duolingo is free, with short game-like lessons and streaks in 40-plus languages. Rosetta Stone is "
               "paid and teaches through immersion, matching pictures and audio in the new language with no "
               "translations, plus speech recognition for pronunciation. Duolingo is easier to stick with; Rosetta "
               "Stone suits people who like a structured, all-in-one course."},
    {"id": "edu.coursera_udemy",
     "sides": [["coursera"], ["udemy"]],
     "answer": "Coursera's courses come from universities and companies like Google and IBM, with graded work and "
               "certificates, many free to audit. Udemy is a marketplace where anyone can teach, so quality varies, "
               "but its practical courses in coding, design or Excel often sell for $10 to $20 and are yours to "
               "keep. Pick Coursera for credentials and Udemy for cheap hands-on skills."},
    {"id": "edu.coursera_edx",
     "sides": [["coursera"], ["edx"]],
     "answer": "Both offer university courses you can audit free and pay for certificates. Coursera is bigger, with "
               "career certificates from Google, IBM and Meta and a Coursera Plus subscription. edX, founded by "
               "Harvard and MIT, leans academic, with courses like CS50 and MicroMasters programs. Check both for "
               "the subject you want, since the best course matters more than the site."},
    {"id": "edu.quizlet_anki",
     "sides": [["quizlet"], ["anki"]],
     "answer": "Quizlet is quicker to start: make or borrow ready-made flashcard sets and study with games and "
               "practice tests, though the best features need a paid plan. Anki is free on computers and Android "
               "and uses strict spaced repetition, scheduling each card just before you'd forget it, which makes "
               "it the favorite for big memorizing jobs like medical school or a language."},
    {"id": "edu.montessori_waldorf",
     "sides": [["montessori"], ["waldorf", "steiner"]],
     "answer": "Both are child-centered alternatives to traditional school. Montessori, started by Maria Montessori "
               "in 1907, has mixed-age classes where children choose hands-on materials and work at their own pace, "
               "with a focus on independence and real-life skills. Waldorf, started by Rudolf Steiner in 1919, puts "
               "imagination, art, music and nature first and waits until about age 7 for formal reading."},
    {"id": "edu.pta_pto",
     "sides": [["pta", "ptas", "parent teacher association"], ["pto", "ptos", "parent teacher organization"]],
     "answer": "A PTA is part of the national PTA, so members pay small dues and it follows the national group's "
               "rules and advocacy work. A PTO is an independent group that serves only its own school, with no "
               "national dues or bylaws. Day to day they do the same things: raise money, run events and support "
               "teachers."},
    {"id": "edu.flipped_blended",
     "sides": [["flipped classroom", "flipped classrooms", "flipped learning", "flipped"],
               ["blended learning", "hybrid learning", "blended"]],
     "also": [["classroom", "learning", "teaching", "class", "lesson", "lessons", "model", "models"]],
     "answer": "Blended learning is any mix of face-to-face teaching and online work, and the flipped classroom is "
               "one kind of it: students watch the lecture or read at home, then use class time for practice and "
               "projects with the teacher. Station rotation, where groups move between online and teacher-led "
               "stations, is another common blended model."},
    {"id": "edu.inquiry_project",
     "sides": [["inquiry based learning", "inquiry based", "inquiry learning", "inquiry"],
               ["project based learning", "project based", "pbl"]],
     "also": [["learning", "teaching", "approach", "approaches", "method", "methods", "classroom", "lessons"]],
     "answer": "They overlap, but inquiry-based learning centers on a question: students investigate, gather "
               "evidence and explain what they found, in a single lesson or a unit. Project-based learning centers "
               "on a product: over weeks, students tackle a real problem and make something public, like a "
               "presentation, model or campaign, usually using inquiry along the way."},
    {"id": "edu.big_small_college",
     "sides": [["big university", "large university", "big universities", "large universities", "big school",
                "large school", "big schools", "large schools", "big college", "large college", "big state school",
                "big state university", "large state university", "big campus", "large campus"],
               ["small college", "small colleges", "small school", "small schools", "small university",
                "small universities", "small liberal arts college", "small liberal arts school", "small campus",
                "liberal arts college", "liberal arts colleges"]],
     "answer": "It depends on how you like to learn: a big university offers more majors, research, sports and "
               "social options, but intro classes can have hundreds of students and you have to seek out help. A "
               "small college gives you small classes, professors who know you and a close community, with fewer "
               "programs and a quieter scene. Visit one of each and notice where you can picture yourself."},
    {"id": "edu.certificate_diploma",
     "sides": [["certificate", "certificates", "certificate program", "certificate programs"],
               ["diploma", "diplomas", "diploma program", "diploma programs"]],
     "answer": "A certificate is a short, focused credential, often a few months to a year, in one skill like "
               "medical billing, welding or IT support. A diploma usually means more: in the US it's what you get "
               "for finishing high school, and in Canada, the UK and Australia it's a one- to three-year college "
               "program that goes deeper than a certificate but is shorter than a degree."},
]
