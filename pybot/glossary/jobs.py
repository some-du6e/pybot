"""Job titles: "what is a paralegal?", "what does a project manager do?". Each definition says
what the job involves and one concrete fact about getting into it (training, license, typical path).
How to become one of these is in pybot/knowledge/work/become.py."""

TERMS = [
    {"term": "paralegal", "aka": ["legal assistant"],
     "def": "A paralegal supports lawyers by researching laws and past cases, drafting documents like contracts and "
            "court filings, and organizing case files. Most have a paralegal certificate or an associate degree."},
    {"term": "project manager",
     "def": "A project manager plans a project and keeps it on track: setting the scope, schedule and budget, "
            "assigning work, tracking progress and handling risks so it finishes on time. Many hold the PMP "
            "certification."},
    {"term": "product manager",
     "def": "A product manager decides what a product, such as an app, should do next: talking to customers, "
            "setting priorities and working with engineers and designers to ship features. It's a common, well-paid "
            "role in tech."},
    {"term": "data analyst",
     "def": "A data analyst collects and cleans data, then uses tools like Excel, SQL and Tableau to find trends and "
            "answer business questions, such as which products sell best. Many start with a degree or a data "
            "analytics certificate."},
    {"term": "ux designer", "aka": ["user experience designer", "ux ui designer", "ui ux designer"],
     "def": "A UX designer makes apps and websites easy to use: researching what users need, sketching wireframes, "
            "building prototypes in tools like Figma and testing them with real people. A strong portfolio matters "
            "more than a degree."},
    {"term": "software engineer", "aka": ["software developer"],
     "def": "A software engineer designs, writes and tests the code behind apps, websites and systems, usually in a "
            "team using languages like Python, Java or JavaScript. Many have a computer science degree, but "
            "bootcamp grads with good portfolios get hired too."},
    {"term": "systems administrator", "aka": ["sysadmin", "system administrator"],
     "def": "A systems administrator keeps an organization's computers, servers and networks running: installing "
            "updates, managing user accounts, backing up data and fixing outages. Certifications like CompTIA "
            "Server+ or Microsoft's are common."},
    {"term": "help desk technician", "aka": ["it support specialist", "help desk analyst", "it technician"],
     "def": "A help desk technician solves everyday tech problems for staff or customers, like password resets, "
            "printer issues and setting up laptops, by phone, chat or in person. It's a classic entry-level IT job, "
            "often reached with CompTIA A+."},
    {"term": "cybersecurity analyst", "aka": ["security analyst", "information security analyst"],
     "def": "A cybersecurity analyst protects an organization's systems and data: monitoring for attacks, "
            "investigating alerts, fixing vulnerabilities and training staff to spot phishing. Security+ is a "
            "common first certification."},
    {"term": "business analyst",
     "def": "A business analyst studies how a company works, gathers requirements from teams and recommends changes "
            "to processes or software, acting as a bridge between business staff and IT. Strong Excel, SQL and "
            "communication skills help."},
    {"term": "accountant",
     "def": "An accountant prepares and checks financial records, tax returns and reports for people or businesses, "
            "making sure the numbers are accurate and legal. Most have a bachelor's in accounting, and many become "
            "CPAs."},
    {"term": "bookkeeper",
     "def": "A bookkeeper records a business's day-to-day money: entering sales and expenses, paying bills, sending "
            "invoices and reconciling bank accounts, often in software like QuickBooks. A certificate or on-the-job "
            "training is usually enough."},
    {"term": "actuary",
     "def": "An actuary uses math and statistics to measure financial risk, mostly for insurance companies and "
            "pension plans, for example setting what a car insurance policy should cost. It takes a series of "
            "professional exams and pays very well."},
    {"term": "auditor",
     "def": "An auditor checks an organization's financial records and processes to make sure they're accurate, "
            "follow the law and aren't hiding fraud. External auditors work for accounting firms, internal "
            "auditors for the company itself."},
    {"term": "financial analyst",
     "def": "A financial analyst studies financial data, market trends and company results to help businesses or "
            "investors decide where to put money, often building forecasts in Excel. Many later pursue the CFA."},
    {"term": "financial advisor", "aka": ["financial adviser", "financial planner"],
     "def": "A financial advisor helps people plan their money: budgeting, saving for retirement, investing and "
            "insurance. Look for a fiduciary, such as a Certified Financial Planner (CFP), who must act in your best "
            "interest."},
    {"term": "loan officer",
     "def": "A loan officer helps people and businesses apply for loans like mortgages or car loans, checks their "
            "income and credit, and recommends whether the lender should approve them. Mortgage loan officers need "
            "an NMLS license."},
    {"term": "underwriter",
     "def": "An underwriter decides whether an insurance company or lender should take on a risk, such as a policy "
            "or a mortgage, and on what terms, by reviewing applications, credit and other data."},
    {"term": "claims adjuster", "aka": ["insurance adjuster"],
     "def": "A claims adjuster investigates insurance claims after events like car accidents or storm damage, "
            "inspecting the damage and deciding how much the insurer should pay. Most states require a license."},
    {"term": "recruiter", "aka": ["talent acquisition specialist"],
     "def": "A recruiter finds and screens candidates for job openings: writing job posts, searching LinkedIn, "
            "doing first interviews and guiding people through offers. Some work in-house for one company, others "
            "for agencies."},
    {"term": "hr generalist", "aka": ["human resources generalist"],
     "def": "An HR generalist handles a bit of everything in human resources: hiring and onboarding, benefits, "
            "payroll questions, employee concerns and company policies. It's a common step up from HR assistant."},
    {"term": "management consultant",
     "def": "A management consultant is hired by companies to solve business problems, such as cutting costs, "
            "entering a new market or reorganizing a team, by analyzing data and recommending changes. Big firms "
            "include McKinsey, BCG and Bain."},
    {"term": "operations manager",
     "def": "An operations manager makes sure a business runs smoothly day to day: managing staff, schedules, "
            "budgets, supplies and processes so products or services are delivered efficiently."},
    {"term": "logistics coordinator",
     "def": "A logistics coordinator organizes how goods move: booking shipments, tracking deliveries, working "
            "with carriers and warehouses and fixing delays. It's a common entry point into supply chain careers."},
    {"term": "administrative assistant", "aka": ["admin assistant", "office assistant"],
     "def": "An administrative assistant keeps an office running: answering calls and emails, scheduling meetings, "
            "managing files and supplies, and supporting managers. Strong organization and Microsoft Office or "
            "Google Workspace skills matter most."},
    {"term": "executive assistant",
     "def": "An executive assistant supports a senior leader such as a CEO, managing their calendar, travel, email "
            "and meetings and often handling confidential projects. It usually takes several years of admin "
            "experience."},
    {"term": "receptionist",
     "def": "A receptionist is the first person visitors and callers reach: greeting people, answering phones, "
            "booking appointments and directing questions, in offices, clinics, salons and hotels."},
    {"term": "office manager",
     "def": "An office manager runs the practical side of an office: supplies, equipment, vendors, budgets, "
            "scheduling and often some HR and bookkeeping, so everyone else can do their jobs."},
    {"term": "customer service representative", "aka": ["customer service rep", "customer service agent"],
     "def": "A customer service representative helps customers by phone, chat or email: answering questions, "
            "fixing problems with orders or accounts and handling complaints. Many roles train you on the job and "
            "can be remote."},
    {"term": "account manager",
     "def": "An account manager looks after a company's existing clients, keeping them happy, solving problems and "
            "finding chances to sell them more. Pay often includes a bonus or commission."},
    {"term": "account executive",
     "def": "An account executive is a salesperson who wins new clients, usually in business-to-business sales: "
            "running demos, negotiating deals and closing contracts, with pay split between salary and commission."},
    {"term": "sales associate", "aka": ["retail associate", "retail sales associate"],
     "def": "A sales associate helps shoppers in a store: answering questions, recommending products, running the "
            "register and keeping shelves stocked and tidy. It's a common first job with flexible shifts."},
    {"term": "sales representative", "aka": ["sales rep"],
     "def": "A sales representative sells a company's products or services, finding leads, pitching to customers "
            "and closing deals, either in person in a territory or by phone and video. Pay is often base plus "
            "commission."},
    {"term": "marketing coordinator",
     "def": "A marketing coordinator supports campaigns day to day: scheduling social posts and emails, updating the "
            "website, organizing events and tracking results. It's a typical entry-level marketing job."},
    {"term": "social media manager",
     "def": "A social media manager runs a brand's accounts on platforms like Instagram, TikTok and LinkedIn: "
            "planning and creating posts, replying to followers and tracking what performs best."},
    {"term": "copywriter",
     "def": "A copywriter writes the words that sell, such as ads, product descriptions, emails, web pages and "
            "slogans, working for agencies, brands or as a freelancer. A portfolio of samples gets you hired."},
    {"term": "graphic designer",
     "def": "A graphic designer creates visuals such as logos, posters, packaging, social media graphics and "
            "websites, using tools like Adobe Illustrator, Photoshop and Figma. Clients hire based on your "
            "portfolio."},
    {"term": "physician assistant", "aka": ["physician associate"],
     "def": "A physician assistant (PA) examines patients, diagnoses illnesses, orders tests and prescribes "
            "medicine as part of a team with doctors. PAs complete a master's program of about 27 months and pass a "
            "national exam."},
    {"term": "nurse practitioner",
     "def": "A nurse practitioner (NP) is a registered nurse with a master's or doctorate who can diagnose, treat "
            "and prescribe, often working as a primary care provider and, in many states, without a doctor's "
            "supervision."},
    {"term": "medical assistant",
     "def": "A medical assistant works in clinics and doctor's offices taking vital signs, preparing patients for "
            "exams, drawing blood and handling scheduling and records. Training usually takes about 9 months to "
            "2 years."},
    {"term": "phlebotomist",
     "def": "A phlebotomist draws blood for tests, donations and transfusions in hospitals, labs and blood banks, "
            "and labels and tracks the samples. Training programs usually take a few weeks to a few months."},
    {"term": "pharmacy technician", "aka": ["pharmacy tech"],
     "def": "A pharmacy technician helps pharmacists fill prescriptions: counting and labeling medicine, managing "
            "stock, processing insurance and serving customers. Most get certified through the PTCB exam."},
    {"term": "occupational therapist",
     "def": "An occupational therapist helps people recover or keep the skills for daily life, like dressing, "
            "cooking or working, after an injury, illness or disability. It requires a master's or doctorate and a "
            "license."},
    {"term": "speech therapist", "aka": ["speech language pathologist", "speech pathologist"],
     "def": "A speech therapist, or speech-language pathologist, helps children and adults with speech, language, "
            "stuttering, voice and swallowing problems. It requires a master's degree and a license."},
    {"term": "dental hygienist",
     "def": "A dental hygienist cleans teeth, takes X-rays, checks for gum disease and teaches patients how to care "
            "for their teeth, working alongside a dentist. It takes an associate degree and a license."},
    {"term": "home health aide",
     "def": "A home health aide cares for older, ill or disabled people in their own homes, helping with bathing, "
            "dressing, meals, medication reminders and light housework. Training often takes about 75 hours."},
    {"term": "paramedic",
     "def": "A paramedic gives advanced emergency medical care on the way to the hospital, such as giving "
            "medications, starting IVs and managing airways, and trains well beyond an EMT, typically one to two "
            "years."},
    {"term": "social worker",
     "def": "A social worker helps people cope with problems like poverty, abuse, illness or family crises, "
            "connecting them with services and, in clinical roles, providing counseling. It takes a BSW or MSW "
            "degree."},
    {"term": "case manager",
     "def": "A case manager coordinates care and services for a client, such as a patient, a person leaving prison "
            "or a family in need, by assessing needs, making a plan and following up. Many are nurses or social "
            "workers."},
    {"term": "school counselor", "aka": ["guidance counselor"],
     "def": "A school counselor helps students with academic planning, college and career choices, and social or "
            "emotional problems. Most US states require a master's in school counseling and a certification."},
    {"term": "teaching assistant", "aka": ["teacher's aide", "teachers aide", "paraprofessional", "teacher aide"],
     "def": "A teaching assistant supports a classroom teacher by working with small groups, helping students who "
            "need extra attention, preparing materials and supervising. Requirements range from a high school "
            "diploma to an associate degree."},
    {"term": "substitute teacher",
     "def": "A substitute teacher takes over a class when the regular teacher is away, following their lesson plans "
            "and managing the classroom for a day or longer. Many districts require some college or a bachelor's "
            "degree plus a permit."},
    {"term": "librarian",
     "def": "A librarian helps people find information and books, runs programs like story time and research help, "
            "and manages a library's collection. Most librarian jobs require a master's in library science."},
    {"term": "electrician",
     "def": "An electrician installs, repairs and maintains wiring, outlets, lighting and electrical panels in homes "
            "and businesses. Most train through a four- to five-year apprenticeship and need a state license."},
    {"term": "plumber",
     "def": "A plumber installs and repairs pipes, fixtures and appliances that carry water and gas, from leaky "
            "faucets to water heaters. Most train through a paid apprenticeship of four to five years and need a "
            "license."},
    {"term": "welder",
     "def": "A welder joins metal parts using heat, with methods like MIG, TIG and stick welding, in construction, "
            "manufacturing, shipbuilding and repair work. Training usually takes several months to two years."},
    {"term": "machinist",
     "def": "A machinist makes precise metal or plastic parts using lathes, mills and computer-controlled (CNC) "
            "machines, working from blueprints. Many learn through apprenticeships or community college programs."},
    {"term": "hvac technician", "aka": ["hvac tech"],
     "def": "An HVAC technician installs and repairs heating, ventilation and air conditioning systems such as "
            "furnaces, heat pumps and AC units. They need EPA 608 certification to handle refrigerants."},
    {"term": "real estate agent", "aka": ["realtor"],
     "def": "A real estate agent helps people buy, sell or rent homes: pricing properties, listing and showing them, "
            "and negotiating offers, usually paid by commission. Agents need a state license."},
    {"term": "property manager",
     "def": "A property manager runs rental buildings for owners: finding tenants, collecting rent, arranging "
            "repairs and handling complaints. Many states require a real estate license for the role."},
    {"term": "event planner",
     "def": "An event planner organizes weddings, conferences, parties and other events: setting budgets, booking "
            "venues and vendors, planning schedules and running the day itself."},
    {"term": "sous chef",
     "def": "A sous chef is the second-in-command in a restaurant kitchen, running the line, training cooks and "
            "taking over when the head chef is away. Most work their way up from line cook."},
    {"term": "line cook",
     "def": "A line cook prepares dishes at one station in a restaurant kitchen, such as the grill, fryer or saute "
            "station, during service. It's the usual starting point for becoming a chef."},
    {"term": "barista",
     "def": "A barista makes and serves coffee drinks like espresso, lattes and cappuccinos, takes orders and keeps "
            "the cafe clean. Most coffee shops train new baristas on the job."},
    {"term": "concierge",
     "def": "A concierge helps guests in a hotel or residential building, booking restaurants, tours and transport, "
            "giving local tips and handling special requests."},
    {"term": "flight attendant",
     "def": "A flight attendant keeps passengers safe and comfortable on a plane: giving safety briefings, handling "
            "emergencies and serving food and drinks. Airlines train new hires for about three to eight weeks."},
    {"term": "air traffic controller",
     "def": "An air traffic controller directs planes on the ground and in the air, keeping them safely apart and "
            "on schedule, from towers and radar centers. In the US, the FAA trains and hires them."},
    {"term": "nanny",
     "def": "A nanny cares for a family's children, usually in their home on a regular schedule, handling meals, "
            "school runs, play and sometimes homework help. Many families ask for CPR and first aid training."},
    {"term": "translator",
     "def": "A translator turns written text from one language into another, while an interpreter does the same "
            "with speech in real time, for example in courts, hospitals or meetings. Both need fluency in at least "
            "two languages."},
    {"term": "ceo", "aka": ["chief executive officer"],
     "def": "A CEO, or chief executive officer, is the top leader of a company, responsible for its overall strategy "
            "and major decisions and accountable to the board of directors."},
]
