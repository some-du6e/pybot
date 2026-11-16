"""Work: finding a job (where to look, networking, LinkedIn, job fairs, references, rejection),
job offers and salary negotiation, and losing a job.

"I'm looking for a new job" is the usual context clause for every work question, so the general
search entry needs a search ask, steps aside for every narrower job topic (`not`) and carries a
negative weight so specific entries outrank it."""

SEARCH = ["job search", "job searching", "job hunt", "job hunting", "find a job", "finding a job",
          "find a new job", "finding a new job", "find work", "finding work", "find jobs", "find a good job",
          "get a job", "getting a job", "land a job", "job sites", "job site", "job websites", "job website",
          "job boards", "job board", "job listings", "job openings", "job postings", "job apps",
          "looking for work", "looking for a job", "looking for a new job", "search for jobs",
          "search for a job", "searching for a job", "apply for jobs", "applying for jobs"]
SEARCH_ASK = ["where", "how do i find", "how can i find", "how to find", "how should i", "how do i start",
              "how do i get", "how can i get", "how do i look", "tips", "advice", "best way", "ways to",
              "strategies", "where to start", "websites", "sites", "site", "apps", "app", "platforms",
              "resources", "faster", "quickly", "any ideas", "suggestions", "help me", "popular", "best places",
              "good places", "recommend"]
# Narrower job topics answered by their own entries.
NOT_SEARCH = ["resume", "resumes", "cv", "cover letter", "interview", "interviews", "categories", "category",
              "types of", "kinds of", "kind of", "type of", "schedule", "full time", "part time", "certification",
              "certifications", "certificate", "remote", "remotely", "from home", "career path", "career change",
              "first day", "student", "students", "teen", "teenager", "summer job", "internship", "internships",
              "workspace", "workplace", "in demand", "high paying", "without a degree", "no degree",
              "negotiate", "negotiating", "salary", "raise", "promotion", "offer", "networking", "linkedin",
              "job fair", "career fair", "references", "rejected", "rejection", "laid off", "fired", "side hustle",
              "freelance", "freelancing", "how long", "what to wear", "wear", "dress", "nervous", "quit",
              "quitting", "first week", "coworkers", "co workers", "boss", "manager", "commute", "lunch"]

ENTRIES = [
    {"id": "work.search.where_to_look",
     "any": SEARCH,
     "also": [SEARCH_ASK],
     "not": NOT_SEARCH,
     "weight": -0.15,
     "answers": ["Start with LinkedIn, Indeed and Glassdoor, plus the careers pages of companies you'd like to work "
                 "for, and set up alerts for your target job title. Tell friends and former coworkers you're "
                 "looking, since many jobs are filled through referrals, and tailor your resume to each posting "
                 "instead of sending the same one everywhere."]},
    {"id": "work.search.duration",
     "any": ["how long does it take to find a job", "how long will it take to find a job",
             "how long does it take to get a job", "how long does a job search take", "how long does job hunting take",
             "how long to find a job", "how long does the hiring process take", "how long does hiring take",
             "how long is the hiring process"],
     "answers": ["A job search commonly takes about three to six months, and longer for senior or specialized "
                 "roles, while hiring for a single job usually runs three to six weeks from application to offer. "
                 "Applying steadily to well-matched jobs and using referrals tends to shorten it."]},
    {"id": "work.search.networking",
     "any": ["networking", "network"],
     "also": [["job", "jobs", "career", "careers", "professional", "professionally", "industry", "linkedin",
               "events", "event", "contacts", "connections", "my field", "referral", "referrals", "hired"]],
     "not": ["wifi", "wi fi", "router", "internet", "computer", "computers", "network security", "home network",
             "social network", "network cable", "ethernet", "it networking", "cisco", "networking equipment",
             "mesh", "tv network", "neural network", "neurons", "brain"],
     "answers": ["Start with people you already know, like former coworkers, classmates and friends, and tell them "
                 "the kind of role you want. Then go to industry meetups and alumni events, and ask people in your "
                 "target field for a 20-minute chat about their work rather than asking for a job outright; "
                 "referrals often grow out of those conversations. Follow up with a thank-you and stay in touch."]},
    {"id": "work.search.linkedin_profile",
     "any": ["linkedin"],
     "also": [["profile", "headline", "summary", "about section", "photo", "picture", "optimize", "improve",
               "better", "stand out", "update", "updating", "tips", "set up", "create", "make", "use"]],
     "not": ["linkedin learning"],
     "answers": ["Use a clear, friendly headshot and a headline that says what you do or want (\"Marketing "
                 "coordinator | social media and content\"), then write a short About section in your own voice. "
                 "List your experience with results as on your resume, add your top skills, turn on \"Open to "
                 "Work\" for recruiters, and connect with people you've worked with."]},
    {"id": "work.search.job_fair",
     "any": ["job fair", "job fairs", "career fair", "career fairs", "career expo", "hiring event", "hiring fair"],
     "answers": ["Check which employers are coming and pick your top five, bring 10 to 20 copies of your resume, "
                 "and practice a 30-second introduction about who you are and what you're looking for. Dress "
                 "business casual, ask each recruiter about open roles and next steps, take their card, and send a "
                 "follow-up email within a day."]},
    {"id": "work.search.elevator_pitch",
     "any": ["elevator pitch", "elevator speech", "personal pitch", "30 second pitch", "30 second introduction",
             "introduce myself professionally", "personal brand statement"],
     "answers": ["Keep it to about 30 seconds: who you are and what you do, one achievement or skill that sets you "
                 "apart, and what you're looking for, like \"I'm a recent accounting grad who streamlined "
                 "invoicing at my internship, and I'm looking for a junior analyst role.\" Practice it until it "
                 "sounds natural rather than memorized."]},
    {"id": "work.search.references",
     "any": ["references", "reference", "referee", "referees", "reference letter", "letter of recommendation",
             "recommendation letter"],
     "also": [["job", "jobs", "employer", "employers", "application", "apply", "applying", "hiring", "work",
               "boss", "manager", "former", "who should", "who can", "ask someone", "ask my", "list of",
               "provide", "new job"]],
     "not": ["cite", "citation", "citations", "bibliography", "essay", "apa", "mla", "book", "books",
             "reference point", "for reference", "reference guide", "college application", "school",
             "scholarship", "resume", "cv"],
     "answers": ["Pick two or three people who've seen your work up close, ideally a former manager plus a "
                 "colleague, teacher or client, and ask their permission first. Send them the job description and "
                 "a reminder of what you did together so they can speak to the right skills, and thank them "
                 "afterward."]},
    {"id": "work.search.rejection",
     "any": ["rejected", "rejection", "rejections", "turned down", "did not get the job", "did not get hired",
             "not get the job", "not getting hired", "no one is hiring", "nobody is hiring", "no responses",
             "not hearing back", "never hear back", "keep getting rejected", "ghosted"],
     "also": [["job", "jobs", "application", "applications", "applying", "applied", "interview", "interviews",
               "employer", "employers", "position", "role", "hired", "hiring", "offer"]],
     "answers": ["Sorry, rejections sting, but they're part of every job search and rarely a verdict on you. Ask "
                 "for brief feedback when you can, look for patterns in your resume or interview answers, and keep "
                 "several applications going so no single result carries too much weight. If you're getting few "
                 "replies, tailoring your resume to each posting usually helps most."]},
    {"id": "work.search.job_loss",
     "any": ["lost my job", "laid off", "got fired", "been fired", "was fired", "got let go", "been let go",
             "was let go", "lost his job", "lost her job", "lost their job", "losing my job", "job loss",
             "layoff", "layoffs", "unemployed"],
     "answers": ["Sorry to hear about the job loss, that's a hard hit. File for unemployment benefits right away, "
                 "since there's often a waiting period, check on your final paycheck and options for keeping health "
                 "insurance, then update your resume and let your network know you're looking. A daily routine "
                 "that treats the search like a part-time job helps keep you moving."]},
    {"id": "work.search.new_grad",
     "any": ["recent graduate", "recent grad", "new grad", "new graduate", "just graduated", "after graduation",
             "after graduating", "after college", "fresh graduate", "college graduate", "graduating soon",
             "about to graduate", "graduate soon", "recently graduated"],
     "also": [["job", "jobs", "career", "work", "employment", "hired", "position", "role", "first job", "apply",
               "applying"]],
     "not": ["resume", "cv", "cover letter", "interview", "interviews", "student loan", "loans", "gift", "party",
             "celebrate", "celebration", "travel", "gap year"],
     "answers": ["Start with your school's career center and alumni network, which many grads underuse, and search "
                 "entry-level postings on LinkedIn, Handshake and Indeed. Count internships, part-time jobs and big "
                 "class projects as experience on your resume, and apply even if you meet only about 70% of the "
                 "listed requirements; your first job doesn't have to be your forever job."]},
    {"id": "work.search.no_experience",
     "any": ["no experience", "no work experience", "without experience", "little experience", "lack of experience",
             "not much experience", "never had a job", "never worked", "entry level", "zero experience",
             "any experience"],
     "also": [["job", "jobs", "hired", "work", "position", "positions", "career", "employer", "employers", "apply",
               "get into"]],
     "not": ["resume", "cv", "cover letter", "interview", "interviews", "graduate", "graduated", "grad",
             "teen", "teenager", "student", "students", "cooking", "recipe", "gym", "workout"],
     "answers": ["Aim at entry-level roles that train on the job, like retail, hospitality, customer service, warehouse "
                 "or administrative assistant work, and lead with transferable skills from school, volunteering, "
                 "sports or caring for family. Ask people you know for referrals, try temp agencies, and consider an "
                 "internship or volunteer role to get that first line on your resume."]},
    {"id": "work.career.mentor",
     "any": ["mentor", "mentors", "mentorship", "mentoring"],
     "also": [["find", "finding", "get", "ask", "asking", "approach", "looking for", "how do i", "need", "want"]],
     "not": ["mentor text", "be a mentor", "become a mentor", "mentor a", "mentoring a", "my mentee", "kids", "child"],
     "answers": ["Look for someone two or three steps ahead of where you want to be, inside your company or through "
                 "LinkedIn, alumni groups or a professional association. Start with one specific question or a "
                 "20-minute coffee chat instead of asking \"Will you be my mentor?\", then keep it going by "
                 "following up on what you did with their advice."]},
    {"id": "work.hiring.interview_candidates",
     "any": ["interview candidates", "interviewing candidates", "hire someone", "hiring someone", "hire an employee",
             "hiring an employee", "hire employees", "hiring employees", "hire staff", "hiring staff",
             "conduct an interview", "conducting interviews", "conduct interviews", "interview a candidate",
             "interview someone", "hire the right person", "hiring the right person", "hire new staff",
             "my first employee", "first hire"],
     "not": ["organizer", "contractor", "plumber", "electrician", "nanny", "babysitter", "cleaner", "cleaning",
             "movers", "lawyer", "dog walker", "painter", "landscaper", "tutor", "handyman", "caterer",
             "photographer", "dj", "wedding", "planner", "trainer", "coach"],
     "answers": ["Write down the three to five skills the job really needs, then ask every candidate the same "
                 "questions, mostly behavioral ones like \"Tell me about a time you...\", so you can compare fairly. "
                 "Score answers right after each interview, add a short practical task if you can, and check "
                 "references before making an offer."]},
    {"id": "work.offer.got_the_job",
     "any": ["got the job", "got a job", "got my dream job", "got hired", "landed a job", "landed the job",
             "got a new job", "got the offer", "offered the job", "offered the position", "accepted a job",
             "accepted the job", "accepted an offer"],
     "not": ["how do i get a job", "first day", "first week", "negotiate", "negotiating", "should i accept"],
     "answers": ["Congratulations, that's great news! The first few weeks are mostly about learning: ask lots of "
                 "questions, take notes, learn your coworkers' names, and ask your manager early on what success "
                 "looks like in your first 90 days. What will you be doing?"]},
    {"id": "work.offer.evaluate",
     "any": ["job offer", "job offers", "offer letter", "an offer", "the offer", "an offer letter"],
     "also": [["accept", "accepting", "decide", "deciding", "consider", "evaluate", "look for", "check", "respond",
               "reply", "should i take", "turn down", "decline", "declining", "what should i", "before i"],
              ["job", "jobs", "position", "role", "employer", "company", "salary", "work", "career", "hired",
               "hiring", "offer letter"]],
     "not": ["negotiate", "negotiating", "negotiation", "counter", "counteroffer", "two offers", "two job offers",
             "both offers", "compare", "house", "car", "apartment", "rent"],
     "answers": ["Before you say yes, check the salary, benefits, start date, schedule, remote policy and who you'd "
                 "report to, and ask for the offer in writing. It's normal to ask for a day or two to decide and to "
                 "negotiate politely if something doesn't fit; once you accept, confirm by email and give your "
                 "current employer notice."]},
    {"id": "work.offer.compare",
     "any": ["two offers", "two job offers", "both offers", "multiple offers", "multiple job offers",
             "two jobs offers", "between two jobs", "choose between two jobs", "deciding between two jobs"],
     "answers": ["Compare more than pay: the work itself, your future manager and team, room to grow, total "
                 "benefits (health insurance, retirement match, time off), the commute or remote options, and job "
                 "security. If the job you prefer pays less, it's fine to tell that employer about the other offer "
                 "and ask whether they can match it."]},
    {"id": "work.offer.negotiate",
     "any": ["negotiate", "negotiating", "negotiation", "counter offer", "counteroffer"],
     "also": [["salary", "offer", "pay", "wage", "wages", "compensation", "raise", "job", "starting", "benefits"]],
     "not": ["car", "house", "rent", "price", "prices", "vendor", "vendors", "kids", "child", "children",
             "teenager", "toddler", "contract with", "landlord"],
     "answers": ["Thank them, ask for a day or two, and research the going rate for the role in your city on "
                 "Glassdoor, Payscale or LinkedIn Salary. Counter with a specific number a little above your target, "
                 "backed by your skills or a competing offer, and if the salary is fixed, ask about a signing bonus, "
                 "extra vacation, remote days or an earlier pay review."]},
]
