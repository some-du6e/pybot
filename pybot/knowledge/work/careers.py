"""Work: choosing or changing a career, informational interviews, professional certifications
and growing in a career.

Certification entries need a career context (`also`), so a birth certificate, a gift certificate
or a dog's training certificate never matches. Field-specific certification entries add the
field as a second group and outrank the general list."""

from .job_fields import ASK_STRONG

CERT = ["certification", "certifications", "certificate", "certificates", "certified", "credential",
        "credentials", "professional certification", "professional certifications", "certs"]
CAREER_CONTEXT = ["career", "careers", "job", "jobs", "professional", "professionally", "resume", "work",
                  "industry", "field", "advance", "advancement", "employers", "hired", "promotion", "skills",
                  "employable", "pay", "salary", "get into", "break into", "recommend", "worth", "should i get",
                  "which", "best", "valuable", "useful", "popular", "in demand", "get certified", "become certified",
                  "employers want", "look good"]
NOT_CERT = ["birth certificate", "gift certificate", "gift certificates", "death certificate",
            "marriage certificate", "car", "vehicle", "ssl", "organic", "certified organic", "pre owned",
            "dog", "dogs", "pet", "therapy dog", "service dog", "scuba", "diving", "lifeguard", "cpr",
            "first aid", "teaching certificate", "teaching license", "stock certificate", "certificate of deposit",
            "cd", "cds", "certificate of occupancy", "certificate of authenticity", "mail", "copy",
            "board certified", "i am certified", "i am a certified", "already certified"]


def _cert(key, field, answer, extra_not=()):
    return {"id": "work.cert." + key, "any": CERT, "also": [CAREER_CONTEXT, field],
            "not": NOT_CERT + list(extra_not), "answers": [answer]}


ENTRIES = [
    {"id": "work.career.choose_path",
     "any": ["career path", "career paths", "career choice", "career choices", "choose a career", "choosing a career",
             "pick a career", "picking a career", "decide on a career", "career advice", "career direction",
             "career counseling", "what career", "which career", "right career", "perfect career",
             "what job is right", "what job should i", "which job should i", "job is right for me",
             "career is right for me", "what i want to do with my life", "what to do with my life",
             "what i want to do for a living", "what i should do for a living", "not sure what job",
             "not sure what career", "what kind of job should", "what type of job should",
             "what type of work i want", "what kind of work i want", "what kind of job i want",
             "what type of job i want", "what kind of career", "what type of career", "career quiz",
             "career test", "career assessment", "job would suit", "jobs would suit", "job suits me", "suit my personality",
             "fit my personality", "match my personality", "for my personality", "job would be good for me",
             "career would suit", "career suits me", "what job would", "what career would", "which career would",
             "job would fit me", "career would fit me"],
     "not": ASK_STRONG + ["career change", "change careers", "changing careers", "switch careers", "switching careers",
                          "certification", "certifications", "cv", "resume"],
     "answers": ["Start with three questions: what you enjoy, what you're good at, and what matters most to you in a "
                 "job, such as pay, stability, flexibility or helping people. A free assessment like the O*NET "
                 "Interest Profiler can suggest careers that match, and a short chat with someone already in a field "
                 "shows you what the work is really like. What kinds of things do you enjoy doing?"]},
    {"id": "work.career.change",
     "any": ["career change", "career changes", "change careers", "changing careers", "change my career",
             "switch careers", "switching careers", "career switch", "change fields", "switch fields",
             "change industries", "switch industries", "new career", "different career", "second career",
             "change professions", "career transition", "career changer"],
     "not": ["certification", "certifications", "resume", "cv", "cover letter", "first day"],
     "answers": ["Start by listing the skills that carry over from your current work, like managing people, customer "
                 "service, budgeting or writing, then test the new field before jumping: take a short course or "
                 "certificate, do a side project or volunteer, and talk to people who already work there. Many "
                 "career changers move first into a bridge role that uses their old experience in the new "
                 "industry."]},
    {"id": "work.career.informational_interview",
     "any": ["informational interview", "informational interviews", "information interview",
             "information interviews", "informational meeting", "coffee chat"],
     "answers": ["An informational interview is a short, casual chat, usually 20 to 30 minutes, with someone in a "
                 "job or company you're curious about, to learn what the work is really like rather than to ask for "
                 "a job. Reach out on LinkedIn or through a mutual contact, bring a few questions about their path "
                 "and day-to-day, and send a thank-you afterward."]},
    {"id": "work.career.advance",
     "any": ["advance my career", "advancing my career", "advance in my career", "career advancement",
             "career growth", "grow my career", "grow in my career", "move up", "moving up", "climb the ladder",
             "next level in my career", "further my career", "boost my career", "develop my career",
             "professional development", "professional growth", "career development"],
     "not": CERT + ["promotion", "promoted", "raise"],
     "answers": ["Talk with your manager about where you want to go and what the next role needs, then build "
                 "those skills on purpose: volunteer for stretch projects, take a course or certification, and find "
                 "a mentor a step or two ahead of you. Keep a running list of your results so you can make your case "
                 "at review time."]},

    {"id": "work.career.start_business",
     "any": ["start a business", "starting a business", "start my own business", "starting my own business",
             "open a business", "opening a business", "start a small business", "starting a small business",
             "become an entrepreneur", "start a company", "starting a company", "launch a business",
             "launching a business", "run my own business", "own my own business"],
     "not": ["name", "logo", "website", "taxes", "tax", "loan", "llc", "insurance"],
     "answers": ["Start by checking demand: talk to potential customers and test a small version of your product or "
                 "service before spending much. Then write a one-page plan covering costs, pricing and how you'll find "
                 "customers, register the business and get any local licenses, and keep business money in a separate "
                 "bank account; a local Small Business Development Center offers free advice."]},
    {"id": "work.career.return_to_work",
     "any": ["going back to work", "go back to work", "returning to work", "return to work", "back to work after",
             "re enter the workforce", "reenter the workforce", "reentering the workforce",
             "re entering the workforce", "back into the workforce", "rejoin the workforce", "rejoining the workforce"],
     "also": [["years", "career break", "stay at home", "staying home", "raising", "gap", "long break", "years off",
               "time out", "decade", "long time"]],
     "not": ["surgery", "sick", "flu", "covid", "cold", "injury", "fever", "doctor", "illness", "operation",
             "contagious", "symptoms", "concussion", "broken"],
     "answers": ["Ease back in by refreshing your skills with a short course, updating your resume with a one-line note "
                 "about the break, and telling former colleagues you're looking, since they're often the fastest route "
                 "back. Returnship programs, part-time roles and temp work make good bridges, and in interviews keep "
                 "the gap to one sentence before talking about what you bring."]},
    {"id": "work.cert.general",
     "any": CERT,
     "also": [CAREER_CONTEXT],
     "not": NOT_CERT,
     "answers": ["It depends on your field, but some of the most valued are the PMP for project management, "
                 "CompTIA A+ or Security+ and AWS certifications in IT, Google Career Certificates (data analytics, "
                 "IT support, UX design) for entry-level tech roles, the CPA for accounting, SHRM-CP for HR, and "
                 "Google Ads or HubSpot for marketing. Which field are you in?"]},
    _cert("it", ["tech", "technology", "information technology", "cybersecurity", "cyber security", "cloud",
                 "networking", "computer", "computers", "software", "help desk", "it support", "it field",
                 "it career", "it industry", "it job", "it jobs", "it certification", "it certifications",
                 "it cert", "it certs", "career in it", "careers in it", "job in it", "jobs in it", "work in it",
                 "working in it", "comptia", "aws"],
          "Strong IT certifications are CompTIA A+ for support roles, Network+ or Cisco's CCNA for networking, "
          "Security+ for cybersecurity, and AWS Certified Cloud Practitioner or Microsoft Azure Fundamentals for "
          "cloud. If you're just starting, the Google IT Support Professional Certificate is beginner-friendly "
          "and can be finished online in a few months."),
    _cert("data", ["data", "analytics", "data analyst", "data analysis", "data science"],
          "For data roles, the Google Data Analytics Certificate is a popular beginner option, followed by "
          "Microsoft's Power BI Data Analyst (PL-300) and Tableau certifications, and cloud data engineering "
          "certificates from AWS or Google Cloud for more advanced work. Pair any of them with a small portfolio "
          "of projects using Excel, SQL and a visualization tool."),
    _cert("healthcare", ["healthcare", "health care", "medical", "nursing", "hospital", "clinic", "patient",
                         "patients"],
          "Common entry-level healthcare certifications are CNA (certified nursing assistant), CMA (certified "
          "medical assistant), phlebotomy technician, pharmacy technician (CPhT), EMT, and medical billing and "
          "coding (CPC). Most take a few weeks to a year, and nearly every clinical job also asks for BLS/CPR "
          "certification."),
    _cert("project_management", ["project management", "project manager", "project managers", "manage projects",
                                 "managing projects", "pmp", "scrum", "agile"],
          "The PMP (Project Management Professional) from PMI is the best-known, but it needs about 3 to 5 years of "
          "project experience; its entry-level sibling is the CAPM. Scrum Master certificates (CSM or PSM) suit "
          "agile software teams, and the Google Project Management Certificate is a good beginner option."),
    _cert("business_finance", ["accounting", "accountant", "finance", "financial", "hr", "human resources",
                               "business", "management", "leadership", "operations"],
          "In accounting the CPA is the gold standard, with the CMA (Certified Management Accountant) for corporate "
          "finance and the CFA for investment work. HR professionals go for the SHRM-CP or PHR, and managers often "
          "add a Lean Six Sigma Green Belt to show they can improve processes.",
          ["project management", "project manager", "pmp", "scrum", "agile"]),
    _cert("marketing", ["marketing", "digital marketing", "social media", "seo", "advertising"],
          "Well-regarded marketing certifications include Google Ads and Google Analytics (free through Google "
          "Skillshop), HubSpot Academy's free inbound and content marketing courses, Meta Certified Digital "
          "Marketing Associate, and the Google Digital Marketing and E-commerce Certificate. They're quick to earn "
          "and look good next to a portfolio of real campaigns."),
]
