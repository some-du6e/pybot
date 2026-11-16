"""Work: jobs for students and teens, side hustles, freelancing and internships.

Questions about the first day of such a job go to new_job.py; saving or investing extra income
is a money question, not a side-hustle question."""

ENTRIES = [
    {"id": "work.side.student_jobs",
     "any": ["summer job", "summer jobs", "part time job", "part time jobs", "first job", "after school job",
             "after school jobs", "weekend job", "weekend jobs", "jobs for students", "jobs for teens",
             "jobs for teenagers", "jobs for a teenager", "jobs for a teen", "job for a teenager", "job for a teen",
             "student job", "student jobs", "teen jobs", "jobs for college students", "jobs for high school students",
             "campus job", "campus jobs", "job while in school", "jobs while in school", "job while studying",
             "work while studying", "jobs while studying", "job in college", "jobs in college", "jobs for",
             "job for a", "jobs can a", "jobs can teens", "jobs can students", "summer work", "summer employment"],
     "also": [["teen", "teens", "teenager", "teenagers", "student", "students", "college", "high school", "school",
               "summer", "studying", "university", "13", "14", "15", "16", "17", "kid", "son", "daughter", "young",
               "campus", "first job"],
              ["ideas", "good", "best", "what", "which", "options", "types", "kinds", "find", "get", "where",
               "suggest", "suggestions", "recommend", "some", "popular", "examples"]],
     "not": ["expect", "first day", "first week", "nervous", "starts", "starting", "started", "resume", "cv",
             "interview", "taxes", "tax", "graduate", "graduated", "grad", "graduating", "graduation"],
     "answers": ["Good options for teens and students include cashier or stocking jobs at grocery and retail stores, "
                 "fast food or coffee shop crew, lifeguard, camp counselor, babysitter, tutor, dog walker, and campus "
                 "jobs like library or dining hall work. Look for flexible shifts that fit around classes; in the US "
                 "most jobs need you to be at least 14 to 16."]},
    {"id": "work.side.part_time_ideas",
     "any": ["part time job", "part time jobs", "part time work", "part time position", "part time positions"],
     "also": [["ideas", "good", "best", "options", "types", "kinds", "find", "where", "suggest", "suggestions",
               "recommend", "popular", "examples", "what are some", "common"]],
     "not": ["expect", "first day", "first week", "resume", "cv", "interview", "full time", "hours", "schedule"],
     "answers": ["Popular part-time jobs include retail sales associate or cashier, barista, restaurant server or host, "
                 "grocery stocker, delivery driver, receptionist, tutor, pet sitter or dog walker, and fitness "
                 "instructor. Indeed and Snagajob list lots of hourly openings, and stores often hire extra "
                 "part-time staff before the holidays."]},
    {"id": "work.side.hustles",
     "any": ["side hustle", "side hustles", "side gig", "side gigs", "side job", "side jobs", "side income",
             "extra income", "make extra money", "earn extra money", "making extra money", "earning extra money",
             "make money on the side", "earn money on the side", "second job", "gig work", "gig economy",
             "ways to make money", "make some money", "earn some money", "make money from home"],
     "not": ["invest", "investing", "investment", "save", "saving", "savings", "budget", "budgeting", "spend",
             "spending", "tax", "taxes", "kids", "teen", "teenager"],
     "answers": ["Popular side hustles include freelancing a skill on Upwork or Fiverr (writing, design, bookkeeping), "
                 "tutoring online, pet sitting or dog walking through Rover, delivery or rideshare driving, selling "
                 "crafts or secondhand items on Etsy or eBay, and seasonal retail work. Pick one that fits the hours "
                 "you actually have free and any skills you already use at work."]},
    {"id": "work.side.freelancing",
     "any": ["freelance", "freelancing", "freelancer", "freelancers", "be my own boss", "self employed",
             "independent contractor", "contract work"],
     "not": ["tax", "taxes", "insurance", "job categories", "types of jobs"],
     "answers": ["To start freelancing, pick one service you can already do well, put together 3 to 5 samples, and "
                 "set your rate by checking what others charge. Find first clients through your network, LinkedIn, or "
                 "platforms like Upwork and Fiverr, use a simple written agreement for each job, and set aside about "
                 "25 to 30% of income for taxes since nobody withholds them for you."]},
    {"id": "work.side.freelancing_pros_cons",
     "any": ["freelance", "freelancing", "freelancer", "freelancers", "self employed", "independent contractor"],
     "also": [["pros", "cons", "advantages", "disadvantages", "downsides", "drawbacks", "benefits", "worth it",
               "good idea", "risks", "risky"]],
     "not": ["tax", "taxes"],
     "answers": ["Freelancing gives you control over your hours, clients and rates, and you can often work from anywhere, "
                 "but income can be irregular, you pay for your own health insurance and retirement, and finding "
                 "clients and handling taxes is on you. Many people start part-time alongside a job until they have "
                 "steady clients and a few months of savings."]},
    {"id": "work.side.internships",
     "any": ["internship", "internships", "intern position", "intern positions", "become an intern"],
     "not": ["first day", "first week", "medical internship", "unpaid", "paid or unpaid"],
     "answers": ["Check your school's career center and Handshake, plus LinkedIn, Indeed and the careers pages of "
                 "companies you like; many large companies recruit summer interns in the fall, so apply three to six "
                 "months ahead. A tailored one-page resume, a short cover letter, and asking professors or family "
                 "friends for leads all help."]},
    {"id": "work.side.unpaid_internship",
     "any": ["unpaid internship", "unpaid internships", "paid or unpaid", "paid internship", "paid internships"],
     "answers": ["Paid internships are usually better if you can get one: they're more common in business, tech and "
                 "engineering, and paid interns get more job offers afterward. An unpaid internship can still be worth "
                 "it if it's short, gives real experience or school credit, and fits around paid work; in the US, "
                 "for-profit companies can only offer unpaid internships that mainly benefit the intern."]},
]
