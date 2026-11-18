"""One part of a job or a credential that the field rows skip: whether factory work is monotonous, the CAPM
for beginners, how long CompTIA A+ takes, where certifications go on a resume, non-profit benefits, moving
from a big company to a startup, and how servers keep orders straight."""

FACTORY = ["factory", "factories", "manufacturing", "assembly line*", "production line*", "warehouse", "warehouses",
           "plant job*", "line work", "packing line*"]
NONPROFIT = ["nonprofit", "nonprofits", "non profit", "non profits", "charity", "charities", "ngo", "ngos",
             "501c3", "501 c 3"]
SERVER = ["server", "servers", "waiter", "waiters", "waitress", "waitresses", "waiting tables", "wait tables",
          "waiting on tables", "serving tables", "restaurant job", "diner", "front of house"]

ENTRIES = [
    {"id": "work.manufacturing.repetitive",
     "any": ["boring", "bored", "monotonous", "repetitive", "same thing all day", "same thing every day",
             "same task all day", "same motion*", "mind numbing", "dull"],
     "also": [FACTORY],
     "not": ["factory reset", "boredom at home", "kids", "toddler"],
     "ask": "What kind of factory job are you looking at?",
     "answers": ["Some are: assembly and packing lines repeat the same few motions all shift, which some people find "
                 "calming and others find dull. Machine operator, maintenance, quality inspection and CNC jobs vary "
                 "more from day to day, and many plants rotate stations every few hours to cut strain and boredom. "
                 "Ask in the interview whether they rotate tasks and how people move up."]},
    {"id": "work.cert.capm",
     "any": ["capm", "certified associate in project management"],
     # "Is it worth it" asks only, and never the finance CAPM (capital asset pricing model)
     "also": [["worth", "should i", "useful", "good idea", "help me", "beginner*", "entry level", "no experience",
               "never managed", "start with", "starting out", "or the pmp", "or pmp", "vs", "versus", "instead"]],
     "not": ["capital asset", "asset pricing", "finance class", "beta", "stock*", "portfolio*", "expected return*",
             "cost of equity", "risk free", "market risk"],
     "ask": "Have you led any projects yet, even informally?",
     "answers": ["It can be if you have little or no project experience: the CAPM needs no work history, just 23 hours "
                 "of project management training, and the exam costs $225 for PMI members or $300 otherwise. It shows "
                 "you know the basics and the vocabulary, but employers value the PMP far more, so treat the CAPM as a "
                 "stepping stone and aim for the PMP once you have about three years of leading projects."]},
    {"id": "work.cert.comptia_a_plus_time",
     "any": ["comptia a", "a plus cert*", "a+ cert*", "comptia a+", "a plus exam*", "a+ exam*"],
     "also": [["how long", "how much time", "how many weeks", "how many months", "how many hours", "how fast",
               "how quickly", "study time", "to study", "hard", "difficult", "pass"]],
     "not": ["security", "network", "cloud", "linux", "cysa", "pentest", "project", "comptia a good",
             "comptia a worth"],
     "ask": "Have you worked with computers or IT support before?",
     "answers": ["Most people take two to three months at 5 to 10 hours of study a week, or a few weeks if they "
                 "already fix computers. A+ is two exams, Core 1 and Core 2, each about $250 with up to 90 questions "
                 "in 90 minutes, and Professor Messer's free videos plus practice tests are the usual route. It's the "
                 "standard first certification for help desk and IT support jobs."]},
    {"id": "work.cert.on_resume",
     "any": ["certification*", "certificate*", "certs", "credential*", "licenses and certifications"],
     "also": [["resume", "cv", "linkedin", "my profile"],
              ["where do i", "where should i", "where to", "where on", "how do i list", "how should i list",
               "how to list", "list them", "format", "which section", "own section", "put them", "or resume"]],
     "not": ["birth certificate*", "gift certificate*", "cover letter"],
     "ask": "Which certification are you adding?",
     "answers": ["Both: give current, relevant ones their own 'Certifications' section on your resume with the full "
                 "name, the issuer and the year, like 'Project Management Professional (PMP), PMI, 2024', and name "
                 "the key one in your summary if the job asks for it. On LinkedIn, add them under Licenses & "
                 "Certifications so recruiters' searches find you, and leave off expired or unrelated ones."]},
    {"id": "work.nonprofit.benefits",
     "any": ["benefits", "health insurance", "retirement plan*", "403b", "403 b", "pto", "paid time off",
             "vacation days", "perks", "loan forgiveness", "pslf"],
     "also": [NONPROFIT],
     "not": ["donat*", "tax deduct*", "volunteer benefits", "benefits of volunteering", "start a nonprofit",
             "starting a nonprofit", "start a charity", "benefit concert*", "fundraiser*"],
     "ask": "What kind of non-profit are you looking at?",
     "answers": ["Often better than people expect: larger non-profits, hospitals and universities usually offer health "
                 "insurance, generous paid time off and a 403(b) retirement plan, sometimes with a match, while small "
                 "charities may offer less. In the US, working full time for a 501(c)(3) also qualifies you for "
                 "Public Service Loan Forgiveness, which cancels remaining federal student loans after 10 years of "
                 "payments."]},
    {"id": "work.environment.big_to_startup",
     "any": ["startup", "startups", "start up company", "start up"],
     "also": [["big company", "large company", "big corporation", "large corporation", "corporate", "big firm",
               "big companies", "fortune 500", "years at a", "after years", "coming from"],
              ["expect", "adjust", "prepare", "different", "difference", "culture", "like working", "transition",
               "fit in", "succeed"]],
     "not": ["start up my own", "start my own", "starting my own", "my own startup", "founder", "investor*",
             "funding", "pitch", "startup costs"],
     "ask": "What role are you joining as?",
     "answers": ["Expect fewer rules and more ownership: roles are broad, priorities can shift week to week, and "
                 "there's rarely a process waiting for you, so you'll be trusted to figure things out and ship fast. "
                 "Get clear early on what success looks like in your first 90 days, ask questions freely, and expect "
                 "less formal training and promotion structure but far more visibility for your work."]},
    {"id": "work.server.remember_orders",
     "any": ["remember orders", "remembering orders", "remember the orders", "memorize orders", "memorizing orders",
             "keep track of orders", "keep orders straight", "forget orders", "forgetting orders", "mix up orders",
             "mixing up orders", "remember who ordered", "remember tables", "keep track of my tables",
             "keep track of tables"],
     "also": [SERVER + ["tables", "restaurant", "order"]],
     "ask": "How many tables do you usually have at once?",
     "answers": ["Use seat numbers: give every seat at a table a fixed number, starting from the chair nearest a "
                 "landmark like the window, and note each order by seat so food goes to the right person. Write "
                 "orders down until it's second nature, since most diners prefer that to a mix-up, repeat each order "
                 "back, and group your trips by table so one pass covers drinks, checks and clearing."]},
]
