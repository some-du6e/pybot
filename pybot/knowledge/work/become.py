"""Work: how to become a nurse, teacher, electrician, pilot... (training, degrees, exams, years).

Triggers are built from each job title: "become a X", "becoming an X", "be a X", "train to be a X",
"study to be a X", "does a X need", "do Xs need", "X training", plus extras like "law school".
Present-tense forms ("I work as a nurse") are left out on purpose: that person already has the job.
Service asks ("does a vet need to see my dog") are not career asks, so there is no "does a X need".
A longer title wins over a shorter one inside it ("become a nurse practitioner" over "become a nurse")
because the knowledge module prefers the longer matched phrase."""

_FORMS = ("become {a} {t}", "becoming {a} {t}", "be {a} {t}", "train to be {a} {t}", "training to be {a} {t}",
          "study to be {a} {t}", "studying to be {a} {t}", "qualify as {a} {t}", "requirements to be {a} {t}")
# Plural asks about qualifications only: "do plumbers need" alone also matches "do plumbers need to fix this".
_PLURAL = ("degree do {t}s need", "education do {t}s need", "qualifications do {t}s need", "training do {t}s need",
           "school do {t}s need", "license do {t}s need", "do {t}s need a degree", "do {t}s need a license")
_NOT = ["used to be", "costume", "halloween", "dress up", "dressed up", "pretend", "role play", "minecraft", "sims",
        "for a day", "do not want to be", "not want to become", "without becoming", "besides", "other than",
        "instead of", "rather than"]


def _triggers(titles, extra):
    out = []
    for t in titles:
        for a in ("a", "an"):
            out.extend(f.format(a=a, t=t) for f in _FORMS)
        out.extend(f.format(t=t) for f in _PLURAL)
        out.append("%s training" % t)
    return out + list(extra)


def _job(key, titles, answer, extra=()):
    return {"id": "work.become." + key, "any": _triggers(titles, extra), "not": _NOT, "answers": [answer]}


ENTRIES = [
    _job("nurse", ["nurse", "registered nurse", "rn"],
         "To become a registered nurse (RN), complete an associate degree in nursing (about 2 years) or a bachelor's "
         "(BSN, 4 years), then pass the NCLEX-RN licensing exam. Quicker ways into the field are a CNA certificate, "
         "which takes a few weeks, or a one-year LPN program.",
         ["nursing school", "nursing degree", "nursing program", "get into nursing", "career in nursing"]),
    _job("nurse_practitioner", ["nurse practitioner", "np"],
         "Nurse practitioners are registered nurses who go on to a master's (MSN) or doctorate (DNP) in a specialty "
         "like family practice, usually two to four years after a BSN and some RN experience, then pass a national NP "
         "certification exam. They can diagnose, treat and prescribe, and in many states practice independently."),
    _job("cna", ["cna", "nursing assistant", "certified nursing assistant"],
         "CNA training takes about 4 to 12 weeks at a community college, the Red Cross or a nursing home, with at "
         "least 75 hours of instruction including supervised clinical practice. Then you pass your state's "
         "competency exam and are listed on the state nurse aide registry."),
    _job("doctor", ["doctor", "physician", "surgeon", "pediatrician", "medical doctor"],
         "Becoming a doctor in the US takes a four-year bachelor's degree with pre-med science courses, a good MCAT "
         "score, four years of medical school, and then three to seven years of residency, so roughly 11 to 15 years "
         "after high school. Along the way you pass the USMLE licensing exams.",
         ["medical school", "med school", "go to medical school"]),
    _job("dentist", ["dentist"],
         "Dentists complete a bachelor's degree with science prerequisites, take the DAT, then finish four years of "
         "dental school for a DDS or DMD and pass the national board and state clinical exams. Specialties like "
         "orthodontics take two or three more years of residency.",
         ["dental school"]),
    _job("dental_hygienist", ["dental hygienist", "hygienist"],
         "Complete an accredited dental hygiene program, usually an associate degree of about two to three years, then "
         "pass the national board exam and a clinical exam to get your state license. It's one of the best-paid "
         "healthcare jobs you can reach without a four-year degree."),
    _job("pharmacist", ["pharmacist"],
         "Pharmacists need a four-year Doctor of Pharmacy (PharmD) degree, which usually follows two to four years of "
         "college prerequisites, then the NAPLEX licensing exam and a state law exam. A pharmacy technician "
         "certificate is a much quicker way to start working in a pharmacy.",
         ["pharmacy school"]),
    _job("pharmacy_tech", ["pharmacy technician", "pharmacy tech"],
         "Pharmacy technicians usually complete a training program of a few months to a year, or learn on the job, then "
         "pass the PTCB or ExCPT exam to become certified; most states also require registration. It's a common first "
         "step for people thinking about pharmacy school."),
    _job("medical_assistant", ["medical assistant"],
         "Medical assistant programs at community colleges and trade schools take about 9 months for a certificate or "
         "2 years for an associate degree. Certification such as the CMA or RMA isn't always required, but most "
         "employers prefer it."),
    _job("physical_therapist", ["physical therapist", "physiotherapist"],
         "In the US you need a bachelor's degree with science prerequisites, then a three-year Doctor of Physical "
         "Therapy (DPT) program, and a pass on the national licensing exam (NPTE). Physical therapist assistants need "
         "only a two-year associate degree."),
    _job("therapist", ["therapist", "counselor", "counsellor", "mental health counselor", "psychologist"],
         "A licensed therapist or counselor usually needs a master's degree in counseling, social work or marriage and "
         "family therapy (about two years), then around two years of supervised practice and a state license. "
         "Psychologists go further with a PhD or PsyD, which takes five to seven years after a bachelor's."),
    _job("social_worker", ["social worker"],
         "Entry-level social work jobs need a bachelor's in social work (BSW), while clinical roles like therapy need a "
         "master's (MSW), about two years, plus supervised experience and a state license (LCSW). Volunteering at a "
         "shelter, school or community group is a good start."),
    _job("emt_paramedic", ["emt", "paramedic"],
         "An EMT course takes about 120 to 150 hours, often one semester at a community college, followed by the NREMT "
         "exam and a state license. Paramedics train further, typically one to two years and over 1,000 hours, "
         "usually after working as an EMT."),
    _job("vet", ["vet", "veterinarian", "veterinary doctor"],
         "Becoming a veterinarian takes a bachelor's degree with biology and chemistry courses, plenty of hands-on hours "
         "with animals, then four years of veterinary school for a DVM degree and the NAVLE licensing exam. If you want "
         "to work with animals sooner, a vet tech program takes about two years.",
         ["vet school", "veterinary school"]),
    _job("vet_tech", ["vet tech", "veterinary technician", "vet technician"],
         "Vet techs complete a two-year associate degree accredited by the AVMA, then pass the Veterinary Technician "
         "National Exam (VTNE) to become credentialed. Vet assistants need less training, often on the job or through "
         "a short certificate."),
    _job("teacher", ["teacher", "school teacher", "elementary teacher", "high school teacher", "math teacher",
                     "english teacher", "science teacher", "elementary school teacher"],
         "You'll need a bachelor's degree, often in education or the subject you want to teach, a semester of student "
         "teaching, and a state teaching license, which usually means passing exams like the Praxis. If you already "
         "have a degree, an alternative certification program can get you into a classroom in about a year.",
         ["teaching license", "teaching credential", "get into teaching", "career in teaching"]),
    _job("preschool_teacher", ["preschool teacher", "daycare teacher", "kindergarten teacher"],
         "Many preschools ask for at least a Child Development Associate (CDA) credential, which takes 120 hours of "
         "training plus classroom experience, and some want an associate or bachelor's in early childhood education. "
         "Public pre-K and kindergarten usually need a bachelor's and a teaching license."),
    _job("librarian", ["librarian"],
         "Most librarian jobs require a master's degree in library science (MLS or MLIS) from an ALA-accredited program, "
         "which takes about two years. School librarians often need a teaching certificate too, and library assistant "
         "jobs are a good way in before the degree."),
    _job("lawyer", ["lawyer", "attorney"],
         "In the US you need a four-year bachelor's degree in any subject, a good LSAT score, a three-year Juris Doctor "
         "(JD) from law school, and a pass on your state's bar exam. Internships at law firms or courts during school "
         "help a lot with getting hired.",
         ["law school", "go to law school", "pass the bar", "bar exam"]),
    _job("paralegal", ["paralegal", "legal assistant"],
         "Most paralegals complete a paralegal certificate (a few months to a year) or an associate degree in paralegal "
         "studies; people with a bachelor's in another field often take a certificate program. Voluntary credentials "
         "like NALA's Certified Paralegal exam help you stand out."),
    _job("police", ["police officer", "cop", "police detective", "detective"],
         "Requirements vary by department, but you usually need to be at least 21 with a high school diploma (some want "
         "college credits), a clean record and a driver's license, and pass written, physical and background checks. "
         "Recruits then complete a police academy of about six months, followed by field training.",
         ["police academy", "join the police"]),
    _job("firefighter", ["firefighter", "fire fighter", "fireman"],
         "Most departments want you to be 18 or 21 with a high school diploma, an EMT certification and a driver's "
         "license, then pass a written exam and the CPAT physical test. Once hired, you'll complete a fire academy of "
         "about three to six months; volunteering with a local department is a good way to get experience first.",
         ["fire academy"]),
    _job("electrician", ["electrician"],
         "Most electricians start with a paid apprenticeship of four to five years, often through a union (IBEW) or a "
         "contractor association, combining classroom hours with on-the-job training; some take a trade school "
         "program first. Then you pass your state's journeyman license exam, and later a master electrician license."),
    _job("plumber", ["plumber"],
         "Plumbers usually train through a four- to five-year paid apprenticeship with a union or contractor, sometimes "
         "after a short trade school course, then pass a state exam to become a licensed journeyman plumber. With more "
         "experience you can earn a master plumber license and run your own business."),
    _job("hvac", ["hvac technician", "hvac tech"],
         "Most HVAC techs complete a 6-month to 2-year program at a trade school or community college, or a 3- to 5-year "
         "apprenticeship, then earn EPA Section 608 certification to handle refrigerants. Many states also require a "
         "license for independent work."),
    _job("welder", ["welder"],
         "Welders usually train at a trade school or community college for about 7 months to 2 years, learning MIG, TIG "
         "and stick welding, then earn certifications like the American Welding Society's Certified Welder. "
         "Apprenticeships and on-the-job training are also common."),
    _job("carpenter", ["carpenter"],
         "Most carpenters learn through a three- to four-year apprenticeship with a union or contractor, or start as a "
         "helper on a construction crew; a short trade school course gives you a head start. You'll learn framing, "
         "finishing and reading blueprints, and some states require a license for contracting work."),
    _job("mechanic", ["mechanic", "auto mechanic", "car mechanic", "automotive technician"],
         "Most auto mechanics complete a 6-month to 2-year automotive technology program at a trade school or community "
         "college, then gain experience in a shop and earn ASE certifications. Some start as lube or tire techs and "
         "learn on the job."),
    _job("truck_driver", ["truck driver", "trucker", "commercial driver"],
         "You need a commercial driver's license (CDL): be at least 18 (21 to drive between states), finish entry-level "
         "driver training at a CDL school (often three to seven weeks), and pass the written and road tests plus a DOT "
         "medical exam. Some trucking companies pay for training if you agree to drive for them.",
         ["get a cdl", "get my cdl", "cdl training", "commercial driver's license", "commercial drivers license"]),
    _job("pilot", ["pilot", "airline pilot", "commercial pilot"],
         "Start with a private pilot license, then add an instrument rating and a commercial pilot license at a flight "
         "school, which usually takes one to two years. US airline jobs require an ATP certificate with 1,500 flight "
         "hours (fewer with some degrees or military training), so many pilots build hours as flight instructors.",
         ["flight school", "pilot license", "pilot's license", "pilots license"]),
    _job("flight_attendant", ["flight attendant", "air hostess", "cabin crew", "stewardess"],
         "Airlines usually want a high school diploma, customer service experience, a clean background check and to "
         "meet height or reach requirements. Once hired, you'll complete the airline's training of about three to "
         "eight weeks and earn an FAA Certificate of Demonstrated Proficiency."),
    _job("chef", ["chef", "cook", "line cook", "pastry chef"],
         "Many chefs start as prep or line cooks and work their way up, while others go to culinary school for one to "
         "two years first. Either way, years of kitchen experience matter most, moving from line cook to sous chef to "
         "head chef, and a food handler or ServSafe certificate is usually required.",
         ["culinary school"]),
    _job("software_developer", ["software developer", "software engineer", "programmer", "web developer", "developer",
                                "coder", "app developer"],
         "Pick one language to start, like Python or JavaScript, and learn it through free courses such as "
         "freeCodeCamp or The Odin Project, a coding bootcamp, or a computer science degree. Build three or four real "
         "projects for a portfolio on GitHub and apply for junior developer roles or internships; employers care most "
         "about what you can build.",
         ["get into coding", "get into programming", "coding bootcamp"]),
    _job("data_analyst", ["data analyst", "data scientist"],
         "Learn Excel, SQL and a visualization tool like Tableau or Power BI, plus some Python or R; a degree helps, but "
         "a certificate like Google Data Analytics works for many entry-level roles. Build two or three portfolio "
         "projects on real public datasets and look for junior analyst or reporting roles."),
    _job("graphic_designer", ["graphic designer", "ux designer", "web designer", "ui designer"],
         "Learn the core tools (Figma, or Adobe Photoshop, Illustrator and InDesign) through a degree, a certificate or "
         "online courses, and study layout, typography and color. Then build a portfolio of 8 to 12 strong projects, "
         "including made-up briefs or work for local businesses, since clients hire from the portfolio."),
    _job("fashion_designer", ["fashion designer"],
         "Most fashion designers study fashion design for two to four years to learn sketching, pattern making, sewing "
         "and textiles, then build a portfolio and start as an assistant designer or intern. Design competitions and "
         "selling your own pieces online are good ways to get noticed."),
    _job("interior_designer", ["interior designer"],
         "Interior designers usually earn an associate or bachelor's degree in interior design, learn software like "
         "AutoCAD and SketchUp, and build a portfolio. Some states require a license, which means passing the NCIDQ "
         "exam after a few years of work experience."),
    _job("architect", ["architect"],
         "In the US you need a professional architecture degree (a five-year B.Arch or a master's), about three years "
         "of supervised work through NCARB's AXP program, and a pass on the six-part Architect Registration Examination "
         "(ARE) to get licensed."),
    _job("engineer", ["engineer", "civil engineer", "mechanical engineer", "electrical engineer", "chemical engineer",
                      "aerospace engineer", "biomedical engineer"],
         "Earn a bachelor's degree from an ABET-accredited engineering program in a branch like civil, mechanical, "
         "electrical or chemical, and do internships during school. Many engineers later pass the FE exam and, after "
         "about four years of experience, the PE exam to become licensed Professional Engineers."),
    _job("accountant", ["accountant", "cpa", "certified public accountant"],
         "Start with a bachelor's degree in accounting. Becoming a CPA also takes extra credits (150 hours in most "
         "states, though some now accept 120 plus more experience), one to two years of work under a CPA, and a pass "
         "on the four-part CPA exam; many people work as staff accountants while they finish."),
    _job("real_estate_agent", ["real estate agent", "realtor", "real estate broker"],
         "Take your state's pre-licensing course (roughly 60 to 180 hours depending on the state), pass the state real "
         "estate exam, and join a licensed brokerage that will sponsor you. To call yourself a Realtor, you also join "
         "the National Association of Realtors.",
         ["real estate license", "get into real estate"]),
    _job("personal_trainer", ["personal trainer", "fitness trainer", "fitness instructor"],
         "Get a nationally accredited certification such as NASM, ACE, ACSM or NSCA (most take three to six months of "
         "study) plus CPR and AED certification. Many trainers start at a gym to build clients and experience before "
         "going independent."),
    _job("hairstylist", ["hairstylist", "hair stylist", "hairdresser", "cosmetologist", "barber", "makeup artist",
                         "esthetician", "nail technician"],
         "Finish a state-approved cosmetology program, usually about 1,000 to 1,600 hours (roughly 9 to 15 months), then "
         "pass your state's written and practical licensing exams. Barbers and estheticians follow a similar path "
         "with their own programs, and social media helps build a client list once you're licensed.",
         ["cosmetology school", "beauty school", "barber school"]),
    _job("photographer", ["photographer", "wedding photographer"],
         "Learn exposure, lighting and editing through classes or online courses, then practice constantly and build a "
         "portfolio in the niche you want, such as weddings, portraits or products. Many photographers start by second "
         "shooting for an established pro, then use a website and Instagram to find clients."),
    _job("translator", ["translator", "interpreter"],
         "You need near-native fluency in at least two languages, usually backed by a degree, and many translators earn "
         "a credential like the American Translators Association certification or a court or medical interpreter "
         "certificate. Specializing in legal, medical or technical work helps you find steady clients."),
    _job("event_planner", ["event planner", "wedding planner"],
         "No license is required: many event planners start in hospitality or catering or as an assistant to a planner, "
         "and some take a degree or certificate in event management. A portfolio of events, even friends' parties or "
         "volunteer fundraisers, and the CMP certification later on help you win clients."),
    _job("game_developer", ["game developer", "game designer", "video game designer", "video game developer"],
         "Learn a game engine like Unity (C#) or Unreal (C++) and finish small, complete games, for example at game "
         "jams, to build a portfolio; a computer science or game design degree helps but isn't required. Studios hire "
         "for specific roles like programmer, artist or designer, so aim your portfolio at one."),
    _job("actor", ["actor", "actress"],
         "Take acting classes or a drama program, perform as much as you can in school, community theater and student "
         "films, and get professional headshots and a reel. Then audition through casting sites like Backstage and, "
         "once you have credits, find an agent; most actors keep a flexible day job early on."),
    _job("writer", ["writer", "author", "novelist", "published author"],
         "Write regularly, read widely in the genre you love, and finish pieces rather than polishing one forever. Share "
         "work through a blog, writing groups or contests; for books, query literary agents with a polished manuscript "
         "or self-publish, and for paid writing, a portfolio of samples gets you freelance or content jobs."),
    {"id": "work.become.military",
     "any": ["join the army", "join the military", "join the navy", "join the air force", "join the marines",
             "join the coast guard", "enlist in the army", "enlist in the military", "become a soldier", "be a soldier", "joining the army",
             "joining the military", "joining the navy", "joining the air force", "joining the marines"],
     "answers": ["Talk to a recruiter for the branch you want. You'll need to be at least 17 (with parental consent) and "
                 "under the branch's age limit, which ranges from about 28 to 42, have a high school diploma or GED, and "
                 "pass the ASVAB aptitude test, a medical exam and a background check; basic training then lasts about "
                 "7 to 13 weeks."]},
]
