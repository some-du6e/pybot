"""Work: more angles of the everyday work topics, second batch (task #611): a firm email to a late supplier,
where to find real remote listings, how many hours is too many, a first IT certification, evenings after a
9-to-5, how early to reach an interview, working from a cafe, a career-change resume, mentor or sponsor,
unemployment after an hours cut, a partner when you work long hours, sick days, healthcare jobs with short
training or top pay without medical school, telling a boss you're burned out, sore feet from standing
shifts, giving your availability, moving up in a store, when park and ride lots fill and when to drop a
client.

As in angles.py, each entry pairs the aspect words (`any`) with the topic (`also`)."""

from ._people import BOSS, FAMILY, SCHOOL
from .angles import BURNOUT, HEALTHCARE, JOB, MENTOR, PARK_RIDE, RESUME
from .aspects import RETAIL

VENDOR = ["vendor", "vendors", "supplier", "suppliers", "contractor", "contractors", "subcontractor*", "manufacturer"]
LATE = ["deadline*", "late", "delay*", "missing", "missed", "behind", "delivery dates", "due dates", "on time"]
PARTNER = ["see my wife", "see my husband", "see my partner", "my wife", "my husband", "my partner", "my spouse",
           "my girlfriend", "my boyfriend", "relationship", "marriage", "date night", "date nights"]
LONG_HOURS = ["long hours", "work a lot", "working a lot", "work late", "working late", "overtime", "busy job",
              "demanding job", "work schedule", "night shifts", "work travel", "travel for work", "working too much",
              "work too much", "60 hour", "50 hour", "70 hour", "hour weeks"]
HOURS_CUT = ["hours cut", "hours were cut", "hours got cut", "cut my hours", "cut hours", "reduced hours", "fewer hours",
             "reduced my hours", "hours reduced", "less hours", "hours were reduced", "hours got reduced"]
STANDING = ["feet hurt", "my feet hurt", "sore feet", "feet ache", "aching feet", "foot pain", "feet are killing me",
            "standing all day", "on my feet all day", "standing for hours", "stand all day", "legs hurt", "sore legs",
            "legs ache", "feet and legs", "on my feet"]
STANDING_JOB = ["shift", "shifts", "work", "job", "cashier", "cashiers", "retail", "server", "waitress", "waiter",
                "nurse", "nursing", "warehouse", "kitchen", "barista", "register", "on the job"]

ENTRIES = [
    {"id": "work.vendor.firm_email",
     "any": ["email", "e mail", "write", "letter", "message", "word it", "phrase it", "firm but polite", "firm",
             "polite", "politely"],
     "also": [VENDOR, LATE],
     "not": FAMILY + ["package", "parcel", "amazon", "my order", "tracking"],
     "weight": 0.1,
     "ask": "Is this the first time you've raised it with them?",
     "answers": ["Keep it short and factual: name the missed dates and what they cost you ('The May 3 and May 10 "
                 "shipments arrived a week late, which pushed back our launch'), ask what's causing it, and request "
                 "a recovery plan with firm dates by a set day. Close on the relationship ('We'd like to keep working "
                 "together, so I need these dates to hold') and bring up the contract terms only if it keeps "
                 "happening."]},
    {"id": "work.remote.find_listings",
     "any": ["where do i find", "where can i find", "where to find", "where to look", "where should i look",
             "where do i look", "find legit", "legit", "legitimate", "real remote jobs", "job boards", "job board",
             "websites", "website", "sites", "listings", "scam", "scams", "fake"],
     "also": [["remote job*", "remote work", "work from home job*", "wfh job*", "remote position*", "remote role*",
               "work remotely", "remote"], ["job", "jobs", "work", "position*", "role*", "listings", "openings"]],
     "not": ["remote control", "tv remote", "car remote"],
     "weight": 0.1,
     "ask": "What kind of work are you hoping to do remotely?",
     "answers": ["Use boards built for remote work, like We Work Remotely, Remote OK, Remotive and FlexJobs (paid, but "
                 "every listing is screened), plus the remote filter on LinkedIn and Indeed. Real employers never ask "
                 "you to pay for training or equipment, to cash a check for them or to interview only by text, so "
                 "skip any listing that does."]},
    {"id": "work.hours.too_many",
     "any": ["too much", "too many hours", "too many", "too long", "how many hours is too", "is that too much",
             "overworking", "overworked", "healthy", "unhealthy", "normal", "sustainable", "bad for me"],
     "also": [["hours a week", "hours per week", "hour weeks", "hour week", "hours a day", "50 hours", "55 hours",
               "60 hours", "70 hours", "long hours", "working hours", "hour work week*", "hour workweek*"], JOB],
     "not": SCHOOL + ["sleep", "screen time", "gaming", "video games", "study", "studying", "exercise", "workout*",
                      "work out", "working out", "works out",
                      "gym", "running", "volunteer*", "my kids", "my teen"],
     "weight": 0.05,
     "ask": "Is this a busy stretch or every week?",
     "answers": ["Past about 50 hours a week, most people's output per hour drops sharply, and a WHO and ILO study found "
                 "that working 55 or more raises the risk of stroke by about a third compared with 35 to 40. A short "
                 "crunch is fine, but if it's every week, talk to your manager about priorities or help before it "
                 "turns into burnout."]},
    {"id": "work.cert.it_beginner",
     "any": ["beginner*", "total beginner", "start with", "first certification", "first cert", "entry level",
             "no experience", "get into it", "getting into it", "break into it", "start in it", "starting in it",
             "career in it", "it support", "help desk", "which certification", "what certification",
             "best certification"],
     "also": [["certification*", "certificate*", "cert", "certs", "comptia"],
              ["it support", "career in it", "it jobs", "it job", "into it", "in it", "it field", "it career", "tech",
               "technology", "computer*", "cybersecurity", "cyber security", "networking", "help desk"]],
     "not": ["teaching certificate", "nursing", "medical", "first aid", "cpr"],
     "weight": 0.1,
     "ask": "Are you aiming for help desk work first, or something like cybersecurity?",
     "answers": ["Start with the CompTIA A+, the standard first cert for help desk and IT support jobs (two exams, "
                 "usually two or three months of study), or the cheaper Google IT Support certificate on Coursera for "
                 "a gentler start. After a year in a first job, Network+ and then Security+ open doors to networking "
                 "and cybersecurity, and AWS Cloud Practitioner is a good first cloud cert."]},
    {"id": "work.evenings.after_work",
     "any": ["after work", "in the evenings", "evenings", "evening", "after my shift", "after i get home",
             "when i get home", "time after work", "most of my time", "too tired to do anything",
             "no energy after work", "too tired after work", "weeknights"],
     "also": [["9 to 5", "nine to five", "work", "job", "office", "shift", "full time"],
              ["tired", "exhausted", "drained", "no energy", "make the most", "do something", "productive", "hobbies",
               "wasted", "waste", "nothing left"]],
     "not": ["kids", "children", "my son", "my daughter", "wife", "husband", "partner", "baby", "dog", "puppy",
             "cook", "cooking", "dinner", "dinners", "meal*", "recipe*", "food", "sleep", "insomnia",
             "fall asleep"],
     "ask": "What would you like to fit into your evenings?",
     "answers": ["Give yourself 20 to 30 minutes to decompress first, like a walk, a shower or a snack, then do one "
                 "small planned thing rather than a big list: a short workout, a hobby, cooking or calling a friend. "
                 "Decide it the night before so you aren't choosing while tired, and save bigger projects for one "
                 "or two set evenings a week."]},
    {"id": "work.interview.arrive_early",
     "any": ["how early", "arrive early", "too early", "get there early", "show up early", "arrive", "arrival",
             "be late", "running late", "log on", "log in early"],
     "also": [["interview", "interviews", "job interview*"]],
     "weight": 0.15,
     "ask": "Is the interview in person or on video?",
     "answers": ["Aim to walk in 10 to 15 minutes early: much earlier can put the interviewer on the spot, so if you "
                 "arrive sooner, wait nearby or in your car. Plan the route the day before with a buffer for traffic "
                 "and parking, and if you're running late, call before the start time. For a video interview, log on "
                 "5 minutes early to test sound and camera."]},
    {"id": "work.remote.cafe_etiquette",
     "any": ["etiquette", "okay to", "ok to", "rude", "allowed", "how long can i", "all day", "rules", "polite",
             "camp out", "how much should i buy", "buy something"],
     "also": [["coffee shop*", "cafe", "cafes", "coffeehouse*", "starbucks"],
              ["work from", "working from", "work in", "working in", "laptop", "remote work", "study", "studying"]],
     "not": ["barista*", "hiring", "hire", "apply", "teen", "pay", "paid", "shift", "shifts"],
     "weight": 0.1,
     "ask": "Are you working from cafes most days or now and then?",
     "answers": ["It's fine if you act like a paying customer: buy something every couple of hours, skip the big "
                 "table at the lunch rush and give up the outlet seat when it gets busy. Take calls outside or keep "
                 "them short with earbuds, keep your things to one seat, and tip if you stay a long time. Quiet "
                 "weekday mornings and mid-afternoons are the best times to settle in."]},
    {"id": "work.resume.career_change",
     "any": ["career change", "career changer", "changing careers", "change careers", "switching careers",
             "switch careers", "new field", "new industry", "different field", "different industry", "career switch",
             "career pivot", "pivot*", "transferable skills"],
     "also": [RESUME],
     "weight": 0.1,
     "ask": "Which field are you moving into?",
     "answers": ["Lead with a short summary that names the new role and your bridge to it ('Retail manager moving into "
                 "HR, with six years of hiring and training staff'), then a skills section near the top. Under each "
                 "past job, keep the bullets that use those transferable skills, with numbers, and add any courses, "
                 "certificates or volunteer work in the new field."]},
    {"id": "work.mentor.vs_sponsor",
     "any": ["sponsor", "sponsors", "sponsorship"],
     "also": [MENTOR],
     "not": ["visa", "event sponsor*", "corporate sponsor*", "sponsor a child", "sponsor child", "aa sponsor",
             "12 step", "sobriety", "recovery"],
     "answers": ["A mentor advises you: they share experience, help you think through problems and give feedback, "
                 "usually in private. A sponsor is a senior person who spends their influence on you, putting your "
                 "name forward for promotions and big projects in rooms you're not in. You can ask for mentoring, but "
                 "sponsorship is usually earned by strong, visible work for someone senior."]},
    {"id": "work.unemployment.hours_cut",
     "any": ["unemployment", "unemployment benefits", "partial unemployment", "jobless benefits",
             "file for unemployment", "claim unemployment"],
     "also": [HOURS_CUT + ["part time"]],
     "ask": "Which state are you in?",
     "answers": ["Often, yes: most US states pay partial unemployment when your hours are cut and your weekly pay drops "
                 "below your benefit amount, minus part of what you still earn. Apply with your state's unemployment "
                 "office right away, since claims usually start from the week you file, and report your earnings "
                 "each week. Some states also run work-sharing programs that cut hours instead of jobs."]},
    {"id": "work.balance.partner_time",
     "any": PARTNER + ["quality time", "together", "barely see"],
     "also": [PARTNER, LONG_HOURS],
     "not": ["coworker*", "colleague*", "boss", "client*", "business partner*"],
     "weight": 0.05,
     "ask": "Do your days off overlap at all?",
     "answers": ["Protect a little time on purpose: one standing date night a week, even an hour at home with phones "
                 "away, plus 10 or 15 minutes a day to really talk about each other's day. Share your calendar so "
                 "they know which weeks are heavy, and make the days off count. Small things, like a text at lunch or "
                 "taking a chore off their plate, keep you close when time is short."]},
    {"id": "work.time_off.sick_days",
     "any": ["sick days", "sick day", "sick leave", "paid sick", "sick time"],
     "also": [["how many", "usually get", "typical", "normal", "average", "standard", "how much", "entitled",
               "required", "do i get", "should i get"]],
     "not": SCHOOL + ["kids", "my child", "calling in sick", "call in sick", "doctor's note", "doctor note"],
     "weight": 0.1,
     "answers": ["In the US there's no federal rule, so it depends on your state and employer: private-sector workers "
                 "with paid sick leave average about 7 days a year, and many states, including California and New "
                 "York, now require at least 5. Some companies fold sick days into one pot of PTO instead, and your "
                 "offer letter or employee handbook will list yours."]},
    {"id": "work.healthcare.quick_training",
     "any": ["under a year", "less than a year", "few months", "a few weeks", "fastest", "quickest",
             "short program*", "short training", "train quickly", "train fast", "quick training",
             "certificate program*", "without a degree", "no degree", "6 months", "six months", "shortest",
             "least training", "least school*"],
     "also": [HEALTHCARE + ["nursing", "nurse", "nurses"], JOB + ["train", "training", "certified",
                                                                   "certification"]],
     "not": ["nursing home", "breastfeeding", "first aid kit"],
     "weight": 0.1,
     "ask": "Do you want to work with patients, or behind the scenes?",
     "answers": ["Several take a year or less: certified nursing assistant (CNA, about 4 to 12 weeks), phlebotomy "
                 "technician (a few months), EMT (about one semester), pharmacy technician and medical assistant "
                 "(roughly 6 to 12 months) and medical billing and coding (around 9 months). Community colleges and "
                 "hospitals run most of these programs, and many employers help pay for them."]},
    {"id": "work.healthcare.top_pay_no_md",
     "any": ["highest paying", "high paying", "best paying", "pay the most", "pays the most", "well paid",
             "good money", "highest salary", "top paying", "make the most money", "most money"],
     "also": [HEALTHCARE + ["nursing", "nurse"],
              ["without medical school", "no medical school", "without med school", "no med school",
               "do not need medical school", "do not need med school", "not need medical school", "not a doctor",
               "without being a doctor", "without becoming a doctor", "other than doctor", "besides doctor",
               "besides being a doctor", "without an md"]],
     "weight": 0.1,
     "answers": ["Nurse anesthetist tops the list at about $200,000 a year in the US, followed by pharmacist, "
                 "physician assistant and nurse practitioner at roughly $125,000 to $135,000. With a two-year degree, "
                 "radiation therapists, nuclear medicine technologists and dental hygienists earn about $85,000 to "
                 "$100,000."]},
    {"id": "work.burnout.tell_boss",
     "any": ["tell my boss", "tell my manager", "talk to my boss", "talk to my manager", "bring it up", "bring up",
             "raise it", "raise this", "admit", "say to my boss", "tell my supervisor", "talk to my supervisor",
             "without looking weak", "look weak", "without sounding weak"],
     "also": [BURNOUT + ["overwhelmed", "overworked", "exhausted", "too much work", "workload"]],
     "not": FAMILY,
     "weight": 0.1,
     "ask": "Does your manager know how much is on your plate right now?",
     "answers": ["Frame it around the work, not just how you feel: 'I've been at full stretch for months and my work "
                 "is starting to slip; can we look at priorities together?' Bring a short list of what's on your "
                 "plate and suggest what could wait, move or get help. Raising it early is what strong employees do, "
                 "and most managers would much rather hear it now than after a mistake or a resignation."]},
    {"id": "work.standing.sore_feet",
     "any": STANDING,
     "also": [STANDING_JOB],
     "not": ["running", "marathon", "hike", "hiking", "wedding", "dance", "dancing", "pregnan*", "plantar"],
     "weight": 0.1,
     "ask": "Do you have to wear a particular kind of shoe for work?",
     "answers": ["Start with the shoes: cushioned, supportive work or running shoes with good insoles, replaced every "
                 "six months or so. Compression socks help with swelling, an anti-fatigue mat at your station makes a "
                 "big difference (ask your manager for one), and shifting your weight and stretching your calves in "
                 "quiet moments takes the pressure off. At home, put your feet up and roll them over a frozen water "
                 "bottle."]},
    {"id": "work.part_time.availability",
     "any": ["availability", "when i can work", "what days i can work", "which days i can work", "around my classes",
             "around school", "tell my boss when", "set my hours", "pick my shifts", "schedule my shifts",
             "how many hours i want"],
     "also": [BOSS + ["part time", "first job", "new job", "shift", "shifts", "schedule"]],
     "ask": "Are you fitting the job around school?",
     "answers": ["Give your manager your availability in writing before the first schedule is made: the days and hours "
                 "you can work, regular conflicts like classes or practice, and the most hours you want each week. Be "
                 "honest and specific, since adding shifts later is much easier than dropping ones you agreed to, and "
                 "ask how far ahead schedules are posted and how to request time off."]},
    {"id": "work.retail.move_up",
     "any": ["move up", "moving up", "get promoted", "promoted", "become a supervisor",
             "become a manager", "supervisor", "shift lead", "shift supervisor", "key holder", "keyholder",
             "assistant manager", "store manager", "management", "next step"],
     "also": [RETAIL + ["retail", "the store", "my store", "in a store"]],
     "not": ["tips", "tipping", "sale", "discount*", "complain*", "refund*"],
     "weight": 0.1,
     "ask": "Does your store have shift lead or key holder roles?",
     "answers": ["Tell your manager you want to move up and ask what the next step needs, usually key holder or shift "
                 "lead. Then show it: be reliable and on time, learn opening, closing and cash handling, help train "
                 "new hires and volunteer for inventory or the jobs nobody wants. Most stores promote from within, so "
                 "six months to a year of that often earns the first step."]},
    {"id": "work.park_ride.when_full",
     "any": ["fill up", "fills up", "full", "what time", "how early", "find a spot", "find a space", "get a spot",
             "get a space", "no spots", "spaces left", "spots left", "busy", "reserve"],
     "also": [PARK_RIDE],
     "ask": "Which line do you take?",
     "answers": ["Busy park and ride lots on weekday commuter lines often fill by about 7 to 8 a.m., so arriving by 7 "
                 "usually gets you a spot. Many transit agencies show live space counts in their app, some let you "
                 "reserve a space for a small fee, and a lot one stop farther out often has room later in the "
                 "morning."]},
    {"id": "work.client.when_to_drop",
     "any": ["stop working with", "stop working for", "fire a client", "fire the client", "fire this client",
             "drop a client", "drop the client", "drop this client", "let go of a client", "let a client go",
             "end the relationship", "end things with", "walk away", "part ways", "not worth it", "cut ties",
             "when is it okay to stop"],
     "also": [["client", "clients", "customer", "customers"]],
     "not": FAMILY + ["friend", "therapist", "doctor"],
     "weight": 0.1,
     "ask": "Is this a freelance client or one at your company?",
     "answers": ["When a client costs more than they pay: constant scope fights, late payments, rudeness to you or your "
                 "team, or work that keeps you from better clients. Finish the current job or give notice as your "
                 "contract says, keep it short and polite ('I'm not the right fit for your next project'), and "
                 "suggest someone else if you can. Raising your rates first is a gentler test."]},
]
