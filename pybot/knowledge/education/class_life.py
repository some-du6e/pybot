"""Everyday class situations: speaking up, asking for an extension, emailing a professor,
catching up after missing class, bouncing back from a failed test, showing work in math,
asking for a recommendation, extra credit, textbooks, where and with whom to study, choosing a
language class and learning Latin."""

from .words import HOWTO, MY_KID, TEST

ENTRIES = [
    {"id": "education.class.raise_hand",
     "any": ["raise my hand", "raising my hand", "speak up in class", "speaking up in class", "talk in class",
             "talking in class", "participate in class", "participating in class", "answer questions in class",
             "ask questions in class", "asking questions in class", "speaking in class", "speak in class",
             "confident in class", "confidence in class", "class participation", "class discussions",
             "speak up in seminars", "speaking in seminars"],
     "also": [["nervous", "scared", "afraid", "shy", "anxious", "embarrassed", "hard", "confidence", "confident",
               "how", "tips", "advice", "worried"]],
     "not": MY_KID + ["teacher here", "i am a teacher", "my students", "will not stop", "keeps talking", "too much"],
     "answers": ["Start small: prepare one question or comment before class and raise your hand early in the "
                 "discussion, when easy answers are still open. Sitting near the front helps, and remember most "
                 "classmates are busy worrying about themselves. If it's really hard, tell your teacher; many will "
                 "help by giving you a heads-up before calling on you."]},
    {"id": "education.class.extension",
     "any": ["extension", "extensions", "more time on", "extra time on", "more time for", "extra time for",
             "late assignment", "turn in late", "hand in late", "submit late", "miss the deadline", "missed the deadline",
             "past the deadline"],
     "also": [["teacher", "professor", "assignment", "essay", "paper", "homework", "project", "class", "due"]],
     "not": ["hair extension*", "eyelash*", "lash extension*", "browser", "chrome", "file extension*", "tax",
             "taxes", "visa", "warranty", "extension cord*", "phone extension", "house extension", "home extension",
             "my boss", "at work", "client"],
     "answers": ["Ask before the deadline, in person or with a short polite email: say briefly why, how much extra time "
                 "you need, and what you've done so far, like 'Could I have until Friday? I've finished the research "
                 "but have been sick this week.' Check the syllabus first, since some classes have a set late "
                 "policy."]},
    {"id": "education.class.email_professor",
     "any": ["email my professor", "email a professor", "email to my professor", "email to a professor",
             "emailing my professor", "emailing a professor", "email my teacher", "email to my teacher",
             "email my instructor", "message my professor", "write to my professor", "contact my professor"],
     "answers": ["Use your school email, a clear subject line with the course and topic, and a greeting like 'Dear "
                 "Professor Lee.' Say who you are and which class, ask your question in two or three sentences, "
                 "and sign off with thanks and your full name. Check the syllabus first in case the answer is "
                 "there."]},
    {"id": "education.class.catch_up",
     "any": ["missed class", "missed a class", "missed classes", "missed a week", "missed two weeks",
             "missed school", "missed a lot of school", "missed a lot of class", "missed several classes",
             "fell behind", "fallen behind", "falling behind", "behind in my classes", "behind in class",
             "catch up"],
     "also": [["school", "class", "classes", "lecture", "lectures", "homework", "notes", "teacher",
               "professor", "course", "semester", "assignments", "sick"]],
     "not": MY_KID + ["sleep", "emails", "laundry", "my boss", "at work", "my job", "friends", "tv show", "series"],
     "answers": ["Email your teacher for the work and handouts you missed, borrow notes from a reliable classmate, and "
                 "check the class website for slides and deadlines. Then make a short catch-up list, do a little each "
                 "day alongside the new work, and book office hours for anything that doesn't make sense."]},
    {"id": "education.class.failed_test",
     "any": ["failed", "bombed", "flunked", "got an f", "bad grade", "bad grades on", "bad test grade",
             "bad score", "did badly", "did poorly", "did terribly", "low score", "low grade"],
     "also": [TEST],
     "not": MY_KID + ["driving test", "driver's test", "drug test", "blood test", "covid", "pregnancy",
                      "emissions", "inspection"],
     "answers": ["Don't panic; one test rarely sinks a grade. Go through exactly what you missed and why, ask your "
                 "teacher whether you can retake it or earn points back with corrections, and change how you study "
                 "for the next one, with practice questions instead of rereading. Getting help early is what turns "
                 "it around."]},
    {"id": "education.class.show_work",
     "any": ["show my work", "showing my work", "show your work", "show work", "show the steps", "showing steps",
             "show my steps"],
     "also": [["math", "maths", "algebra", "geometry", "points", "teacher", "problems", "test", "homework"]],
     "answers": ["Write each step on its own line, starting with the formula or what you're solving for, then plug in "
                 "the numbers and keep the equals signs lined up. Label your answer with units and box it. Teachers "
                 "give partial credit for correct steps, so even a wrong final answer can earn most of the points."]},
    {"id": "education.class.ask_recommendation",
     "any": ["letter of recommendation", "letters of recommendation", "recommendation letter", "recommendation letters",
             "rec letter", "rec letters", "reference letter"],
     "also": [["ask", "asking", "get", "getting", "request", "requesting", "who should", "who to ask", "how"]],
     "not": ["write a letter of recommendation", "writing a letter of recommendation", "write a recommendation",
             "employee", "my students", "for my student", "for a student", "i am a teacher", "coworker", "former"],
     "answers": ["Ask a teacher who knows you well, ideally from a core subject in junior year, in person at least a "
                 "month before the deadline. Then follow up with a short email listing the deadlines, how to submit, "
                 "and a one-page summary of your activities and goals, and send a thank-you note once it's in."]},
    {"id": "education.class.extra_credit",
     "any": ["extra credit"],
     "answers": ["Ask your teacher directly what's available, since policies vary. Common options are extra practice "
                 "problems, correcting a test, a short research project, attending a related event or lecture, or "
                 "revising an earlier assignment. Turning in every regular assignment is still worth far more."]},
    {"id": "education.class.textbooks",
     "any": ["textbook", "textbooks", "course books", "college books"],
     "also": [["rent", "renting", "rental", "buy", "buying", "cheap", "cheaper", "save money", "afford", "expensive",
               "cost", "used", "free"]],
     "not": ["publish", "write a textbook", "writing a textbook"],
     "answers": ["Rent the ones you won't need after the course: rentals from Chegg, Amazon or the campus bookstore "
                 "often cost half or less of a new copy. Buy used for books in your major you'll come back to, and "
                 "check the library, older editions and free open textbooks from OpenStax before paying anything."]},
    {"id": "education.class.study_place",
     "any": ["place to study", "places to study", "spot to study", "study spot", "study spots", "where to study",
             "where should i study", "study space", "study area", "study environment"],
     "answers": ["Libraries are the classic choice, school, public or university, many with bookable study rooms; "
                 "quiet cafes off-peak, an empty classroom or a campus lounge work too. At home, set up one tidy spot "
                 "used only for study, with good light and noise-cancelling headphones, and go to the same place each "
                 "time so your brain links it with focus."]},
    {"id": "education.class.alone_or_group",
     "any": ["study alone or", "alone or in a group", "alone or with friends", "alone or with others",
             "by myself or with", "study by myself", "studying alone", "study alone"],
     "answers": ["Do both, in that order: study alone first to learn the material at your own pace, then meet a small "
                 "group to quiz each other, explain the hard parts and catch what you missed. Groups help most before "
                 "exams; alone works better for reading and memorizing."]},
    {"id": "education.class.which_language",
     "any": ["spanish or french", "french or spanish", "spanish or german", "german or spanish", "french or german",
             "german or french", "spanish or italian", "italian or spanish", "which language should i",
             "which foreign language", "what language should i", "what foreign language", "easiest language"],
     "also": [["take", "learn", "study", "class", "school", "easier", "easiest", "choose", "pick", "useful"]],
     "answers": ["For English speakers, Spanish, French, Italian and other Romance languages are among the quickest to "
                 "learn, about 24 to 30 weeks of full-time study by the US Foreign Service Institute's estimate. "
                 "Spanish has more regular spelling and is the most useful in the Americas; French opens doors in "
                 "Europe, Canada and Africa. Pick the one you're most likely to use or enjoy."]},
    {"id": "education.class.latin",
     "any": ["latin", "ancient greek"],
     "also": [["learn", "learning", "study", "studying", "resources", "books", "textbook", "app", "course", "class",
               "self taught", "teach myself"]],
     "not": ["latin america*", "latin music", "latin dance", "latin food", "latin american", "latino", "latina",
             "pig latin", "latin root*", "latin word*", "latin phrase*", "latin name*", "mean in latin"],
     "answers": ["The classic routes are Wheelock's Latin, a clear grammar-first textbook, and Lingua Latina per se "
                 "Illustrata, which teaches entirely in easy Latin. Duolingo has a free beginner course, the "
                 "Legentibus app has graded readers, and The Latin Library website has free classical texts once "
                 "you're reading."]},
    {"id": "education.class.no_reply",
     "any": ["not responding", "is not responding", "not answering", "will not respond", "will not answer",
             "will not reply", "ignoring my emails", "ignores my emails", "ignoring my email", "ignoring me",
             "no response", "has not replied", "has not responded", "has not answered", "not replying",
             "never replies", "never responds", "never answers", "does not reply", "does not respond",
             "does not answer", "did not reply", "did not respond", "no reply", "not gotten a reply",
             "not heard back", "have not heard back", "not getting back to me", "never gets back to me",
             "has not gotten back to me", "slow to respond", "takes forever to respond", "takes forever to reply"],
     "also": [["professor", "professors", "teacher", "teachers", "instructor", "instructors", "tutor", "ta",
               "advisor", "adviser", "lecturer", "teaching assistant", "dean", "counselor"]],
     "not": ["my son's", "my daughter's", "my child's", "my kid's", "boss", "manager", "landlord", "client",
             "doctor", "my students", "as a teacher", "i am a teacher"],
     "answers": ["Give it two or three school days, then send a short, polite follow-up that restates your question, "
                 "with your class and section in the subject line. If it's urgent, try office hours, the course "
                 "message board, a TA or the department office, and check the syllabus for the way they prefer to be "
                 "contacted. Keep copies of your emails in case you need to show you asked for help."],
     "weight": 0.1,
     "ask": ""},
]
