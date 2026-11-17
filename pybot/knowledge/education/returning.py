"""Adults going back to school (task #202): finishing a degree with kids at home, going back after
dropping out, and college online while working full time. Starting over as an adult in general is
education.student.adult_learner (student_skills.py), and further study for a career is
work.career.continuing_education."""

from .openers import verdict

_BACK = ["finish my degree", "finishing my degree", "go back to school", "going back to school", "back to college",
         "go back to college", "going back to college", "get my degree", "getting my degree", "earn my degree",
         "earning my degree", "finish college", "finishing college", "complete my degree", "completing my degree",
         "college classes", "take classes", "taking classes", "go to college", "going to college", "start college",
         "starting college", "get a degree", "getting a degree", "my bachelor's", "my bachelors", "my master's",
         "my masters", "nursing school", "grad school", "study", "studying"]
_AS_PARENT = ["with kids", "with my kids", "with a baby", "with young kids", "with little kids", "with children",
              "with a toddler", "with toddlers", "with a family", "as a mom", "as a mother", "as a parent", "as a dad",
              "as a father", "single mom", "single mother", "single parent", "single dad", "i am a mom",
              "i am a mother", "i am a dad", "i am a father", "i am a parent", "stay at home mom", "stay at home dad",
              "working mom", "working mother", "mom of", "mother of", "dad of", "father of", "i have kids",
              "i have children", "i have a baby", "i have young kids", "i have little kids", "i have a toddler",
              "i have two kids", "i have three kids", "manage it with kids", "while raising", "raising kids",
              "around my kids", "family and school", "kids and school"]

ENTRIES = [
    {"id": "education.returning.with_kids",
     "any": _BACK,
     "also": [_AS_PARENT],
     "not": ["kids are going back", "kids go back", "kids back to school", "kids starting school", "school supplies",
             "shopping", "my son is", "my daughter is", "my kids are starting", "for my kids", "teach my kids",
             "my students", "i am a teacher", "my class", "teacher", "homeschool*", "grants", "grant",
             "scholarship*", "financial aid", "fafsa", "pay for"],
     "answers": ["It's very doable with a plan: look for online or evening programs built for working parents, start "
                 "with one or two classes a term, and ask about credit for past courses or work experience. Study in "
                 "short blocks around the kids' routine, like nap time, early mornings or after bedtime, and line up "
                 "backup childcare for exam weeks. Many colleges have campus childcare, and the FAFSA counts your "
                 "kids when it works out your aid."],
     "weight": 0.1,
     "ask": "What are you planning to study?"},
    {"id": "education.returning.dropped_out",
     "any": ["dropped out", "drop out", "droped out", "dropout", "left college", "quit college", "stopped going to college",
             "never finished college", "never finished my degree", "did not finish college", "did not finish my degree",
             "some college", "unfinished degree", "left school", "quit school", "left university", "quit university",
             "flunked out", "failed out", "withdrew from college", "took a break from college", "stopped out"],
     "also": [["go back", "going back", "return", "returning", "finish", "re enroll", "reenroll", "re enrolling",
               "start again", "start over", "years ago", "credits", "too late", "can i", "back to", "complete",
               "re apply", "reapply", "readmission", "re admission"]],
     "not": ["my son", "my daughter", "my child", "my kid", "my teen", "should i drop out", "thinking about dropping",
             "want to drop out", "wants to drop out", "high school"],
     "answers": [verdict("Yes, and it's common: ", "Not at all: ", "It's common: ",
                         "about 36 million Americans have some college but no degree. Request your old transcripts, "
                         "since most credits still count, and ask an admissions advisor about readmission or "
                         "transferring them to a program built for returning adults, often online. Fill out the FAFSA "
                         "again, and if you left with a low GPA or an unpaid balance, ask about academic renewal or a "
                         "payment plan.")],
     "weight": 0.1,
     "ask": "What were you studying before?"},
    {"id": "education.returning.online_while_working",
     "any": ["college online", "online college", "online degree", "degree online", "online classes", "online class",
             "study online", "studying online", "online study", "online studies",
             "online program", "online programs", "online school", "school online", "classes online",
             "online university", "university online", "online bachelor's", "online bachelors", "online master's",
             "online masters"],
     "also": [["while working", "working full time", "work full time", "full time job", "full time work",
               "while i work", "while holding a job", "with a full time job", "with a job", "and work full time",
               "around my job", "around work", "working adult", "working adults", "night shift", "while employed"]],
     "not": ["teach", "teaching", "my students", "keep up", "falling behind", "behind", "platform", "platforms"],
     "answers": [verdict("Yes, lots of people do: ", "Not at all, lots of people do: ", "Lots of people do: ",
                         "online programs built for working adults, like WGU, SNHU, ASU Online and many state "
                         "universities, let you study evenings and weekends, often in eight-week terms. Plan on about "
                         "15 to 20 hours a week for two classes, ask your employer about tuition help, and start with "
                         "one or two courses to see what fits.")],
     "weight": 0.1,
     "ask": "What would you like to study?"},
]
