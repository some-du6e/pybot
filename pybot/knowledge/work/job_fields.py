"""Work: what kinds of jobs exist, overall and by field (retail, healthcare, tech...).

Every entry needs a job-category ask. A field entry adds its field as an `also` group, so it
outranks the general list when the message names a field. Messages about something already
in progress (an application, a resume, an interview) are left to the job-search entries."""

# Asks that are clearly about kinds of jobs, safe even with no field named.
ASK_STRONG = [
    "job categories", "job category", "categories of jobs", "categories of work", "types of jobs",
    "type of jobs", "types of job", "kinds of jobs", "kind of jobs", "kinds of job", "sorts of jobs",
    "types of careers", "kinds of careers", "types of roles", "kinds of roles", "types of positions",
    "job types", "job options", "career options", "career fields", "job fields", "jobs are there",
    "jobs are available", "jobs available", "careers are there", "careers available",
    "roles are there", "positions are there", "jobs can i get", "jobs can i do", "jobs could i",
    "careers can i", "what jobs", "which jobs", "what careers", "which careers", "main jobs",
    "common jobs", "popular jobs", "job titles",
]
SKILL_ASK = ["skills do i need", "skills i need", "skills are needed", "skills are required", "skills should i have",
             "skills should i learn", "skills will i need", "skills would i need", "skills does it take",
             "skills do you need", "skills are important", "skills required", "skills needed"]
# Looser asks, only used together with a named field.
ASK = ASK_STRONG + ["jobs in", "careers in", "roles in", "positions in", "what roles", "some jobs",
                    "some careers", "good jobs", "best jobs", "good careers", "best careers",
                    "good career", "job ideas", "career ideas", "other jobs", "other careers", "jobs are in",
                    "careers are in", "jobs exist", "careers exist", "roles exist", "job roles", "jobs does",
                    "jobs do", "job involve", "jobs involve", "job entail", "work involve", "options besides",
                    "options other than", "jobs besides", "careers besides", "common roles", "main roles",
                    "typical roles", "roles are common", "kinds of positions", "sorts of careers", "sorts of roles",
                    "kinds of work", "types of work", "lines of work", "jobs are out there", "careers are out there"]
# "What are some options?" is everywhere ("...a hotel in Rome. What are some options?"), so option asks
# also need a job noun, and list asks ("what are some...") need the field named with "jobs" ("office jobs").
OPTION_ASK = ["what are some options", "what are my options", "what options", "other options", "some options",
              "any options", "options are there", "options do i have"]
JOB_NOUN = ["job", "jobs", "career", "careers", "profession", "professions", "employment", "line of work"]
LIST_ASK = ["what are some", "what are the", "what are", "list some", "name some", "examples of", "suggest some",
            "recommend some", "any ideas",
            # Type and information asks put the field inside the phrase ("kinds of nursing jobs", "info on
            # bank jobs") or point back to it, so they only fire with "<field> jobs" named.
            "types of", "type of", "kinds of", "kind of", "sorts of", "categories of", "variety of", "range of",
            "tell me about", "tell me more", "information about", "information on", "info about", "info on",
            "learn about", "learning about", "know about", "overview of", "what is out there", "what is available"]
# Words that are only safe as a field right before "jobs" ("office jobs", "it jobs", "nursing jobs").
LIST_EXTRA = {"business": ["office", "admin", "administrative", "desk"], "tech": ["it", "computer", "data"],
              "healthcare": ["health", "nurse", "nursing", "doctor"], "hospitality": ["food", "kitchen", "hotel"],
              "trades": ["construction", "blue collar"], "education": ["teacher", "school", "teaching"],
              "creative": ["writing", "design"], "government": ["city", "state", "federal"]}
NOT_OPTIONS = ["shoes", "clothes", "wear", "uniform", "scrubs", "outfit", "lunch", "snacks", "gift", "gifts", "app",
               "apps", "insurance", "treatment", "payment", "pay for", "loan", "loans", "financing", "medicare",
               "medicaid", "daycare", "vacation", "trip", "hotel", "stay", "visit", "field trip", "commute",
               "commuting", "getting to", "get to work", "parking", "childcare options"]
NOT_FIELD = ["applied", "resume", "cv", "cover letter", "interview", "interviews", "heard back",
             "hear back", "from home", "remote", "remotely", "online jobs"]

FIELDS = [
    ("retail", ["retail", "store", "stores", "supermarket", "supermarkets", "grocery", "mall", "malls"],
     "Retail jobs fall into a few groups: sales floor roles (sales associate, cashier), customer service "
     "(service desk, returns), stock and merchandising (stocker, receiver, visual merchandiser), and "
     "management (shift supervisor, assistant manager, store manager). Cashier and sales associate are the "
     "usual entry points, and plenty of store managers started there."),
    ("healthcare", ["healthcare", "health care", "medical", "medicine", "hospital", "hospitals", "clinic",
                    "clinics", "nursing", "health industry", "health field", "health sector"],
     "Healthcare jobs fall into four main groups: clinical care (doctors, nurses, physician assistants, "
     "pharmacists, physical therapists), technicians and allied health (medical assistants, lab and X-ray "
     "techs, paramedics), patient support (nursing assistants, home health aides), and administration "
     "(medical billing and coding, receptionists, practice managers). Nursing assistant and medical "
     "assistant programs take under a year."),
    ("tech", ["tech", "technology", "information technology", "software", "computer", "computers",
              "computing", "computer science", "cybersecurity", "programming", "coding", "it industry",
              "it field", "it jobs", "jobs in it", "careers in it", "work in it", "it roles", "it positions",
              "it careers", "it sector", "in it ?"],
     "Common tech job categories are software development (web, mobile and backend developers), IT support "
     "and networking (help desk technician, systems administrator), data (data analyst, data scientist), "
     "cybersecurity (security analyst), and product and design (product manager, UX designer). IT support "
     "and data analyst roles are popular entry points, often reachable with a certificate instead of a degree."),
    ("education", ["education", "teaching", "schools", "in a school", "at a school", "education field",
                   "education sector"],
     "Education jobs include teaching (preschool, elementary, middle and high school, special education, "
     "college instructors), student support (teaching assistants, tutors, school counselors, librarians, "
     "speech therapists), and administration (principals, admissions officers, district staff). Public school "
     "teaching usually needs a bachelor's degree and a state license, while tutoring and aide jobs are easier "
     "ways in."),
    ("finance", ["finance", "financial", "banking", "bank", "banks", "accounting", "insurance",
                 "investment", "investing"],
     "Finance jobs include banking (bank teller, personal banker, loan officer), accounting (bookkeeper, staff "
     "accountant, auditor, tax preparer), analysis and investing (financial analyst, financial advisor, "
     "investment banker), and insurance (underwriter, claims adjuster, insurance agent). Accountants often "
     "work toward the CPA license, and investment analysts toward the CFA."),
    ("business", ["business", "corporate", "office job", "office jobs", "in an office", "office work"],
     "Business and office jobs include administrative roles (administrative assistant, receptionist, office "
     "manager), human resources (HR assistant, recruiter, HR manager), sales and marketing (sales "
     "representative, marketing coordinator), operations and project management, and finance (accountant, "
     "financial analyst). Administrative assistant and customer service roles are common first steps."),
    ("hospitality", ["hospitality", "hotel", "hotels", "restaurant", "restaurants", "food service",
                     "tourism", "travel industry", "catering", "coffee shop", "cafe", "cafes", "culinary",
                     "food industry", "kitchen", "cooking"],
     "Hospitality jobs include hotel roles (front desk agent, concierge, housekeeper, hotel manager), food and "
     "drink (server, host, bartender, barista, line cook, chef), events (event planner, catering staff), and "
     "travel and tourism (tour guide, travel agent, cruise staff). Front desk, server and barista jobs are "
     "common starting points and usually train you on the job."),
    ("trades", ["trades", "trade", "skilled trades", "construction", "blue collar", "trade school",
                "hands on", "manual labor", "with my hands", "with your hands"],
     "Skilled trades include electricians, plumbers, carpenters, welders, HVAC technicians, mechanics and heavy "
     "equipment operators, plus construction laborers and site supervisors. Most are learned through a paid "
     "apprenticeship of about 3 to 5 years or a trade school program, and electricians and plumbers usually "
     "need a state license."),
    ("engineering", ["engineering", "engineer", "engineers"],
     "The main engineering fields are civil (roads, bridges, buildings), mechanical (machines and engines), "
     "electrical and electronics, chemical, computer and software, biomedical and aerospace, plus "
     "environmental and industrial engineering. Most engineering jobs need a bachelor's degree in the field, "
     "and civil engineers often add a Professional Engineer (PE) license."),
    ("law", ["law", "legal", "lawyer", "lawyers", "criminal justice", "court", "courts"],
     "Legal jobs include lawyers (in areas like criminal, family, corporate, immigration or employment law), "
     "judges, paralegals and legal assistants, legal secretaries, court clerks and court reporters, and "
     "compliance officers. Lawyers need a law degree and must pass the bar exam, while paralegal work often "
     "needs just a certificate or an associate degree."),
    ("government", ["government", "public sector", "public service", "civil service", "federal", "military",
                    "army", "navy", "air force", "public safety"],
     "Government jobs range from public safety (police officers, firefighters, 911 dispatchers) and the "
     "military to administration (clerks, analysts, policy advisors), public health and social services, "
     "postal workers, public school teachers, and parks, transit and utilities staff. In the US, federal "
     "openings are listed on USAJOBS.gov, and states and cities run their own job sites."),
    ("science", ["science", "sciences", "scientific", "research", "laboratory", "lab", "labs", "biology",
                 "chemistry", "physics", "stem"],
     "Science jobs include lab technicians and research assistants, research scientists (biologists, chemists, "
     "physicists), environmental scientists, data scientists, clinical research coordinators, quality control "
     "analysts in food and drug companies, and science teachers and writers. A bachelor's degree opens "
     "technician and assistant roles, while leading your own research usually takes a master's or PhD."),
    ("transport", ["transportation", "transport", "logistics", "shipping", "warehouse", "warehouses",
                   "trucking", "delivery", "aviation", "airline", "airlines", "airport"],
     "Transportation and logistics jobs include drivers (truck, delivery, bus, rideshare), warehouse roles "
     "(picker, packer, forklift operator), logistics and supply chain (dispatcher, logistics coordinator, "
     "supply chain analyst), and aviation and rail (pilots, flight attendants, aircraft mechanics, air traffic "
     "controllers, train conductors). Truck and bus drivers need a commercial driver's license (CDL)."),
    ("customer_service", ["customer service", "call center", "call centre", "customer support",
                          "client services"],
     "Customer service jobs include customer service representative, call center agent, technical support or "
     "help desk, live chat and email support, client success or account manager, and front desk or reception "
     "roles. Many can be done from home, and the skills that matter most are patience, clear communication "
     "and solving problems quickly."),
    ("nonprofit", ["nonprofit", "nonprofits", "non profit", "non profits", "charity", "charities",
                   "social work", "social services", "ngo", "ngos"],
     "Nonprofit jobs include program coordinators and managers, fundraising and development officers, grant "
     "writers, volunteer coordinators, social workers and case managers, and communications and outreach "
     "staff. Volunteering with an organization first is a common way in, and social work roles usually need "
     "a bachelor's or master's in social work (BSW or MSW)."),
    ("environment", ["environment", "environmental", "agriculture", "agricultural", "farming", "farm", "farms",
                     "green", "sustainability", "conservation", "outdoors", "outdoor", "nature",
                     "renewable energy", "wildlife"],
     "Environmental and outdoor jobs include environmental scientists and technicians, conservation "
     "scientists, park rangers, foresters, wildlife biologists, sustainability coordinators, solar and wind "
     "technicians, landscapers, and farm managers. Many start with a degree in environmental science or "
     "biology, or with a seasonal job at a park, farm or conservation group."),
    ("creative", ["creative", "arts", "art", "artistic", "design", "media", "film", "entertainment",
                  "writing", "journalism", "writer", "writers", "photography", "photographer", "drawing", "artist",
                  "artists"],
     "Creative jobs include graphic designer, illustrator, photographer, videographer and film editor, writer "
     "and editor, journalist, animator, interior designer, musician, actor and art director. Most creative "
     "roles hire on the strength of a portfolio, so a body of work from freelance or personal projects counts "
     "as much as a degree."),
    ("marketing", ["marketing", "advertising", "public relations", "social media"],
     "Marketing jobs include marketing coordinator and manager, social media manager, content writer and "
     "copywriter, SEO and digital ads specialist, email marketing specialist, brand manager, market research "
     "analyst and public relations specialist. Coordinator and social media roles are common starting "
     "points, and free certificates like Google Ads or HubSpot help you stand out."),
    ("sales", ["sales", "selling"],
     "Sales jobs include retail sales associate, inside sales or sales development representative (SDR), "
     "account executive, account manager, outside or field sales rep, real estate agent and sales manager. "
     "Pay often mixes a base salary with commission, and SDR roles are a common way into higher-paying "
     "business-to-business sales."),
    ("manufacturing", ["manufacturing", "factory", "factories", "production line"],
     "Manufacturing jobs include production workers and machine operators, assemblers, quality control "
     "inspectors, maintenance technicians, CNC machinists, welders, forklift drivers, and line supervisors and "
     "plant managers. Many entry-level roles train you on the job, and machinists and maintenance techs often "
     "add a community college certificate."),
    ("fashion_beauty", ["fashion", "clothing industry", "beauty", "cosmetics", "salon", "salons"],
     "Fashion and beauty jobs include fashion designer, pattern maker, buyer and merchandiser, stylist, retail "
     "sales and store manager, fashion marketing and PR, plus hairstylist, barber, makeup artist, esthetician "
     "and nail technician. Beauty roles need a state cosmetology or esthetics license, which takes several "
     "months to about a year of school."),
    ("sports_fitness", ["sports", "sport", "fitness", "athletics", "gym", "gyms"],
     "Sports and fitness jobs include coach, personal trainer, group fitness instructor, athletic trainer, "
     "physical education teacher, sports physical therapist, referee or umpire, sports journalist, and sports "
     "marketing or team operations roles. Personal trainers usually need a certification such as NASM, ACE "
     "or ACSM, and athletic trainers need a degree and a state license."),
    ("music", ["music", "musician", "musicians", "music industry"],
     "Music jobs include performing musician or session player, music teacher or private instructor, composer "
     "and songwriter, music producer, sound or recording engineer, live sound and stage crew, music therapist, "
     "and industry roles like artist manager and booking agent. Many musicians combine teaching, gigs and "
     "studio work rather than holding one full-time job."),
    ("animals", ["with animals", "working with animals", "animal care", "veterinary", "vet", "zoo", "zoos",
                 "love animals", "animal lover", "like animals", "with pets", "pet care", "pet industry"],
     "Jobs working with animals include veterinarian, vet tech or vet assistant, dog groomer, dog trainer, pet "
     "sitter and dog walker, shelter or kennel worker, zookeeper, wildlife rehabilitator, marine biologist, "
     "and farm or stable hand. Volunteering at a shelter is a good first step, and vet techs need a two-year "
     "degree and a credential."),
    ("travel", ["travel", "traveling", "travelling", "see the world", "abroad", "overseas"],
     "Jobs that involve a lot of travel include flight attendant and pilot, travel nurse, cruise ship crew, tour "
     "guide, travel writer or photographer, management consultant, field sales rep, and teaching English abroad "
     "with a TEFL certificate. Fully remote jobs also let you work from almost anywhere with good Wi-Fi."),
    ("flexible", ["flexible hours", "flexible schedule", "flexibility", "set my own hours", "own hours",
                  "own schedule"],
     "Jobs with flexible hours include freelance writing, design or programming, rideshare and delivery driving, "
     "tutoring, real estate agent, pet sitting, virtual assistant, and nursing with 12-hour shifts. Freelance and "
     "gig work give you the most control, while shift jobs let you work fewer, longer days."),
    ("helping", ["help people", "helping people", "help others", "helping others", "make a difference",
                 "meaningful", "give back"],
     "Careers built around helping people include nurse, teacher, social worker, counselor or therapist, physical "
     "or occupational therapist, paramedic, firefighter, nonprofit program coordinator and home health aide. "
     "Volunteering in a hospital, school or shelter is a quick way to see which one fits you."),
    ("math", ["math", "maths", "mathematics", "numbers", "statistics"],
     "Careers that use math every day include accountant, actuary, data analyst or data scientist, engineer, "
     "financial analyst, statistician, economist, software developer and math teacher. Actuaries and data "
     "scientists are among the best paid, and most of these start with a bachelor's in math, statistics, finance "
     "or engineering."),
    ("people", ["people person", "outgoing", "extrovert", "extroverted", "working with people", "with people",
                "social person", "talking to people"],
     "If you're a people person, look at sales and account management, teaching, nursing, human resources and "
     "recruiting, hospitality and event planning, public relations, real estate, and customer success roles. They "
     "reward listening, energy and building relationships, and many pay more as your network grows."),
    ("psychology", ["psychology"],
     "A psychology degree leads to roles like counselor or therapist (with a master's), psychologist (with a "
     "doctorate), school counselor, social worker, behavioral technician, HR specialist, market or UX researcher, "
     "and case manager. With a bachelor's alone, people often go into HR, social services, research assistant or "
     "marketing roles."),
    ("humanities", ["history degree", "english degree", "humanities", "liberal arts", "philosophy",
                    "communications degree", "history major", "english major"],
     "Humanities degrees like history, English or philosophy lead to teaching, writing and editing, journalism, "
     "law (with law school), librarian and archivist roles, museum work, marketing and communications, HR, and "
     "policy or research jobs. Employers value the writing, research and critical thinking, so put those first "
     "on your resume."),
    ("gaming", ["video game", "video games", "gaming", "game industry", "games industry", "game development",
                "esports"],
     "Video game jobs include game programmer, game designer and level designer, 2D and 3D artist or animator, QA "
     "tester, sound designer, producer, writer and community manager, plus esports roles like coach or caster. "
     "Most studios hire from portfolios, so finishing small games of your own is the best way in."),
    ("real_estate", ["real estate", "property management"],
     "Real estate jobs include real estate agent or broker, property manager, leasing consultant, appraiser, home "
     "inspector, mortgage loan officer, title and escrow officer, and real estate developer. Agents need a state "
     "license, which takes a pre-licensing course and an exam."),
    ("childcare", ["childcare", "child care", "with kids", "with children", "working with kids",
                   "working with children"],
     "Jobs working with children include teacher or teaching assistant, preschool or daycare teacher, nanny or "
     "babysitter, camp counselor, pediatric nurse, child psychologist, school counselor, speech therapist, "
     "children's librarian and youth coach. Most childcare jobs need a background check and CPR and first aid "
     "training."),
    ("hr", ["human resources", "hr"],
     "HR jobs include HR assistant or coordinator, recruiter or talent acquisition specialist, HR generalist, "
     "benefits and payroll specialist, training and development specialist, HR business partner and HR manager. "
     "Many people start as HR assistants or recruiters, and the SHRM-CP or PHR certification helps you move up."),
]

ENTRIES = [
    {"id": "work.jobs.%s" % key, "any": ASK, "also": [words], "not": NOT_FIELD, "answers": [answer]}
    for key, words, answer in FIELDS
] + [
    {"id": "work.jobs.%s_options" % key, "any": OPTION_ASK, "also": [words, JOB_NOUN],
     "not": NOT_FIELD + NOT_OPTIONS, "answers": [answer]}
    for key, words, answer in FIELDS
] + [
    {"id": "work.jobs.%s_list" % key, "any": LIST_ASK,
     "also": [[w + suffix for w in words + LIST_EXTRA.get(key, [])
               for suffix in (" jobs", " careers", " positions", " roles")]],
     "not": NOT_FIELD + NOT_OPTIONS, "answers": [answer]}
    for key, words, answer in FIELDS
]

ENTRIES += [
    {"id": "work.jobs.categories",
     "any": ASK_STRONG,
     "not": NOT_FIELD + ["industry", "field", "sector", "at home", "dog", "dogs", "animals", "animal", "bees",
                         "ants", "insects", "cell", "cells", "body", "organs", "robot", "robots", "medieval",
                         "ancient", "history", "historical", "century", "colonial", "teen", "teens",
                         "teenager", "teenagers", "students", "summer", "degree", "introvert", "introverts"],
     "answers": ["Most jobs fall into a handful of broad fields: healthcare (nurses, medical assistants), "
                 "technology (developers, IT support), education (teachers, tutors), business and finance "
                 "(accountants, marketing, HR), skilled trades (electricians, plumbers), sales and customer "
                 "service, hospitality, and creative work (design, writing). Which of those sounds closest to "
                 "your interests or skills?"]},
    {"id": "work.skills.tech",
     "any": SKILL_ASK, "also": [["tech", "technology", "software", "it industry", "it job", "it jobs", "in it",
                                 "programming", "coding", "computer", "computers", "developer", "cybersecurity"]],
     "answers": ["Most tech jobs ask for one programming language (Python or JavaScript are good first picks), SQL for "
                 "working with data, comfort with Git and cloud basics like AWS, and solid troubleshooting. Just as "
                 "important are clear communication and teamwork, and a portfolio of projects shows all of it better "
                 "than a list."]},
    {"id": "work.skills.healthcare",
     "any": SKILL_ASK, "also": [["healthcare", "health care", "medical", "nursing", "hospital", "clinic"]],
     "answers": ["Healthcare jobs need clinical knowledge for the role, accuracy with details like medication and "
                 "records, and CPR/BLS certification, plus empathy, calm under pressure and clear communication with "
                 "patients and teammates. Comfort with electronic health record systems such as Epic helps too."]},
    {"id": "work.skills.marketing",
     "any": SKILL_ASK, "also": [["marketing", "advertising", "social media", "digital marketing"]],
     "answers": ["Marketing jobs call for strong writing, a feel for your audience, and data skills like Google "
                 "Analytics and A/B testing, plus hands-on tools such as Canva, Meta and Google Ads, email platforms "
                 "and basic SEO. A small portfolio of campaigns or posts you created proves it."]},
    {"id": "work.skills.customer_facing",
     "any": SKILL_ASK, "also": [["retail", "customer service", "hospitality", "restaurant", "store", "sales",
                                 "call center"]],
     "answers": ["Customer-facing jobs reward friendly communication, patience with difficult customers, problem "
                 "solving, reliability and teamwork, plus basics like handling a register or a point-of-sale system "
                 "and knowing the products. In sales, add listening, persuasion and following up."]},
    {"id": "work.skills.finance",
     "any": SKILL_ASK, "also": [["finance", "financial", "accounting", "banking", "bank"]],
     "answers": ["Finance and accounting jobs need strong Excel (formulas, pivot tables, modeling), accuracy, an "
                 "understanding of financial statements, and software like QuickBooks, plus clear communication to "
                 "explain the numbers. Many roles value the CPA or CFA later on."]},
    {"id": "work.skills.trades",
     "any": SKILL_ASK, "also": [["trades", "trade", "construction", "electrician", "plumber", "plumbing",
                                 "carpentry", "welding", "mechanic", "hvac"]],
     "answers": ["The trades need practical math (measurements, angles, load calculations), reading blueprints, safe "
                 "use of tools, physical stamina and careful problem solving, plus reliability and good communication "
                 "with customers. Most of it is learned on the job in an apprenticeship."]},
    {"id": "work.jobs.in_demand",
     "any": ["in demand jobs", "jobs in demand", "in demand careers", "careers in demand", "in demand fields",
             "jobs with a future", "careers with a future", "future proof", "fastest growing jobs",
             "fastest growing careers", "growing fields", "growing careers", "growing industries",
             "most needed jobs", "jobs with good prospects", "jobs that will always be needed",
             "high demand jobs", "jobs in high demand", "careers in high demand"],
     "answers": ["Fields with strong, steady demand include healthcare (registered nurses, nurse practitioners, "
                 "home health aides, medical assistants), technology (software developers, data analysts, "
                 "cybersecurity specialists), skilled trades (electricians, plumbers, HVAC techs), and renewable "
                 "energy (solar installers, wind turbine technicians). The US Bureau of Labor Statistics' "
                 "Occupational Outlook Handbook lists growth rates for hundreds of jobs."]},
    {"id": "work.jobs.high_paying",
     "any": ["high paying", "highest paying", "best paying", "well paying", "pay well", "pays well",
             "pay the most", "pays the most", "well paid", "highest salary", "highest salaries", "high salary",
             "lucrative"],
     "also": [["job", "jobs", "career", "careers", "field", "fields", "profession", "professions",
               "occupation", "occupations"]],
     "not": ["side hustle", "side hustles", "teen", "teens", "teenager", "student", "students",
             "without a degree", "no degree", "without college"],
     "answers": ["The highest-paying careers are mostly in medicine (surgeons, anesthesiologists, physicians, "
                 "dentists, pharmacists), law, engineering and tech (software engineers, data scientists, IT "
                 "managers), finance, and aviation (airline pilots). Without a four-year degree, skilled trades "
                 "like electrician, elevator mechanic and plumber, plus dental hygienist and air traffic "
                 "controller, pay well too."]},
    {"id": "work.jobs.no_degree",
     "any": ["without a degree", "no degree", "without college", "without a college degree",
             "do not need a degree", "does not need a degree", "without going to college", "no college",
             "without a four year degree", "without a bachelor"],
     "also": [["job", "jobs", "career", "careers", "work", "occupation", "occupations", "profession"]],
     "answers": ["Good careers without a four-year degree include skilled trades (electrician, plumber, HVAC "
                 "technician, welder) through paid apprenticeships, healthcare roles like dental hygienist, "
                 "radiologic technologist, LPN and medical assistant from 1- to 2-year programs, plus truck "
                 "driver, real estate agent, web developer, IT support and sales. Many of these pay $50,000 or "
                 "more with experience."]},
    {"id": "work.jobs.introverts",
     "any": ["introvert", "introverts", "introverted", "shy person", "not a people person"],
     "also": [["job", "jobs", "career", "careers", "work", "occupation", "occupations", "profession"]],
     "answers": ["Jobs that suit introverts usually involve focused, independent work: software developer, data "
                 "analyst, accountant, writer or editor, graphic designer, lab technician, librarian, researcher, "
                 "and skilled trades like electrician. Remote roles help too, since most of the communication "
                 "happens in writing."]},
]
