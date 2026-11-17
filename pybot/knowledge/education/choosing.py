"""Choosing and applying (task #202): the most useful majors, how long a college essay should be, and
what to have ready for the Common App. Choosing a college or a major, the essay itself and the
application timeline are in college.py; big against small schools is a compare pair."""

ENTRIES = [
    {"id": "education.choose.useful_majors",
     "any": ["most useful majors", "most useful college majors", "best majors", "best college majors",
             "most useful major", "highest paying majors", "highest paying major", "best paying majors",
             "majors that pay", "majors with the best", "majors in demand", "in demand majors", "majors with good jobs",
             "majors for jobs", "useful degrees", "most useful degrees", "best degrees", "degrees that pay",
             "highest paying degrees", "worthless majors", "useless majors", "majors to avoid", "worst majors",
             "most employable majors", "practical majors", "best majors for the future", "best degree to get",
             "best degrees to get", "most valuable majors", "most valuable degrees", "good majors", "safe majors",
             "majors that lead to jobs", "majors that get jobs"],
     "not": ["my son", "my daughter", "for pre med", "for law school", "for medical school"],
     "answers": ["Majors with the strongest job prospects and pay are usually computer science, engineering, nursing "
                 "and other health fields, economics, finance and accounting, and math and statistics, which often "
                 "start above $65,000 a year. Education, social work and the arts pay less on average but suit "
                 "people who love that work. Pick a field you can stick with and add internships or practical "
                 "skills along the way."],
     "ask": "Which subjects do you enjoy most?"},
    {"id": "education.college.essay_length",
     "any": ["how long should", "how many words", "word limit", "word count", "how long is", "how long can",
             "length", "too long", "too short", "how many pages", "how many paragraphs", "word maximum",
             "maximum words", "minimum words", "650 words"],
     "also": [["college essay", "college essays", "application essay", "application essays", "admissions essay",
               "admission essay", "personal statement", "common app essay", "college application essay",
               "essay for college", "supplemental essay", "supplemental essays", "supplement essay",
               "why this college essay", "why us essay"]],
     "answers": ["The Common App personal statement can be 250 to 650 words, and most strong essays land between "
                 "about 500 and 650, so use most of the space without padding. Supplemental essays are usually "
                 "shorter, often 100 to 300 words; stay within each prompt's limit, since the portal won't let you "
                 "go over."],
     "weight": 0.15,
     "ask": ""},
    {"id": "education.college.common_app_checklist",
     "any": ["common app", "common application", "college application", "college applications", "coalition app"],
     "also": [["what do i need", "need to have", "have ready", "get ready", "what to include", "what goes on",
               "what information", "documents", "checklist", "what does it ask", "what do they ask", "sections",
               "what is required", "requirements", "need to submit", "what to submit", "what should i include",
               "what goes into", "what is on", "what to put", "prepare", "gather", "fill out", "filling out"]],
     "not": ["essay", "essays", "personal statement", "fee waiver", "deadline", "deadlines"],
     "answers": ["Have your high school transcript or self-reported grades, your activities list with hours per week "
                 "(up to ten), honors and awards, test scores if you're sending them, and your parents' education "
                 "and job details. You'll also need your personal essay, up to 650 words, any college-specific "
                 "supplemental essays, the names and emails of your counselor and recommenders, and a fee or fee "
                 "waiver for each school."],
     "weight": 0.1,
     "ask": ""},
]
