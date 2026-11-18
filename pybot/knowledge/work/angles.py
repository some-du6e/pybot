"""Work: more angles of the everyday work topics (task #611). Twins ask one specific thing inside a topic
the plain prompt only names: questioning the numbers in a meeting, where to walk on a break with no park,
moving from full-time to part-time hours, a first retail job, what park and ride parking costs, what to
wear in a lab, quiet people in meetings, factory safety, the mid-afternoon dip, getting a manager to
notice your work, healthcare jobs away from patients or around school hours, red flags in an interview,
coworking prices, a first mentor meeting, telling burnout from tiredness, remote loneliness, a bad
review, how far back a resume goes, two part-time jobs, career quizzes and walking-commute shoes.

Each entry pairs the aspect words (`any`) with the topic (`also`), so an aspect alone ("how much does
it cost", "is it dangerous", "what should I wear") never fires without its topic."""

from ._people import BOSS, FAMILY, FRIENDS, SCHOOL, SPORT, WORK
from .aspects import RETAIL
from .breaks import BREAK, NOT_BREAK

DATA = ["data", "numbers", "statistic*", "stats", "figures", "metrics", "chart", "charts", "graph", "graphs",
        "dashboard*", "survey results", "percentages", "kpi", "kpis", "spreadsheet numbers"]
JOB = ["job", "jobs", "work", "working", "career", "careers", "role", "roles", "position", "positions", "worker*",
       "employee*", "shift", "shifts", "hire", "hires", "hiring", "employ*", "options"]
HEALTHCARE = ["healthcare", "health care", "medical", "hospital", "hospitals", "clinic", "clinics", "health field",
              "medical field", "health industry", "health sector"]
PARK_RIDE = ["park and ride", "park and rides", "park n ride", "park ride", "park and ride lot*"]
LAB = ["lab", "labs", "laboratory", "laboratories", "lab tech*", "lab technician*", "lab assistant*", "chemistry lab",
       "research lab", "science lab"]
NOT_LAB = ["dog", "dogs", "puppy", "labrador*", "black lab", "yellow lab", "chocolate lab", "lab mix", "lab grown",
           "lab results", "lab test*", "blood test*", "blood work", "costume", "halloween", "computer lab",
           "walk my lab", "walking my lab", "walk our lab", "for my lab", "my lab is", "my lab gets"]
MEETING = ["meeting", "meetings", "standup", "standups", "stand up", "stand ups", "team call", "team calls", "discussion*",
           "brainstorm*", "huddle*"]
REMOTE = ["remote", "remotely", "work from home", "working from home", "wfh", "home office", "telecommut*"]
BURNOUT = ["burnout", "burned out", "burnt out", "burning out", "burn out"]
RESUME = ["my resume", "a resume", "the resume", "your resume", "resumes", "my cv", "a cv", "work history",
          "employment history", "job history"]
MENTOR = ["mentor", "mentors", "my mentor", "a mentor", "new mentor", "mentorship", "mentoring"]
COWORKING = ["coworking", "co working", "coworking space*", "co working space*", "shared office*",
             "shared workspace*", "hot desk*", "hot desking", "wework", "regus"]
FACTORY = ["factory", "factories", "manufacturing", "manufacturing plant*", "processing plant*", "assembly line*",
           "production line*", "warehouse", "warehouses", "machine operator*", "cnc"]

ENTRIES = [
    {"id": "work.data.question_numbers",
     "any": ["face value", "question the numbers", "questioning the numbers", "question numbers", "questioning numbers",
             "question the data", "questioning the data", "question data", "questioning data", "challenge the numbers",
             "challenge the data", "challenging the numbers", "challenging the data", "push back on the numbers",
             "poke holes", "trust the numbers", "trust the data", "skeptical", "sceptical", "misleading",
             "cherry pick*", "bad data", "sanity check*", "interpret data", "interpreting data", "interpret the data",
             "make sense of the data", "make sense of data", "data literacy", "data literate", "evaluate data",
             "evaluating data", "evaluate the numbers", "think critically about", "critical about"],
     "also": [DATA],
     "not": ["phone number*", "lottery", "my data plan", "data plan", "data usage", "data breach*"],
     "ask": "What kind of numbers do you see most often?",
     "answers": ["Before you accept a number, ask how it was measured and from whom, how big the sample was and over "
                 "what period, and what it's being compared with: a 40% jump means little without the starting "
                 "point. Look for what the chart leaves out, and remember that two things rising together doesn't "
                 "prove one caused the other. Asking 'how was this measured?' in a meeting is normal, not rude."]},
    {"id": "work.break.walk_where",
     "any": ["where can i walk", "where can i go for a walk", "where can i go walking", "where to walk",
             "where should i walk", "where could i walk", "places to walk", "place to walk", "somewhere to walk",
             "where can i go", "where to go", "where should i go", "no parks", "no park", "no green space*",
             "no trees", "no nature", "concrete jungle", "downtown", "city center", "city centre", "busy street*",
             "busy area", "busy city", "urban", "walking route*", "walk route*", "route", "routes"],
     "also": [BREAK, ["walk", "walks", "walking", "stroll*"]],
     "not": NOT_BREAK + FAMILY + ["dog", "dogs", "walk to work", "walking to work", "walk my dog"],
     "weight": 0.1,
     "ask": "Does your building have stairs you could use on rainy days?",
     "answers": ["Walk a brisk loop around the block or two, using quieter side streets, or head five minutes to a "
                 "plaza, a waterfront or a coffee shop and back. When the sidewalks are packed or it's raining, stay "
                 "inside: a mall concourse, a skyway or atrium, or your building's stairwells, which work your legs "
                 "harder in less time."]},
    {"id": "work.schedule.switch_to_part_time",
     "any": ["switch to part time", "switch from full time to part time", "switching to part time", "go part time",
             "going part time", "move to part time", "moving to part time", "moved to part time", "drop to part time",
             "dropping to part time", "change to part time", "changing to part time", "from full time to part time",
             "become part time", "put me on part time", "cut my hours", "cutting my hours", "cut back my hours",
             "reduce my hours", "reducing my hours", "reduced hours", "fewer hours", "keep my benefits",
             "still get benefits", "still get my benefits", "still have benefits", "still have my benefits",
             "lose my benefits", "losing my benefits", "keep benefits", "lose benefits",
             "keep my health insurance", "lose my health insurance"],
     "also": [["benefit", "benefits", "health insurance", "insurance", "medical", "dental", "pto", "paid time off",
               "401k", "401 k", "retirement", "pension", "vacation", "sick days", "sick leave"],
              ["part time", "fewer hours", "less hours", "reduced hours", "cut my hours", "cutting my hours",
               "reduce my hours", "hours cut", "hours reduced", "cut back my hours"]],
     "not": ["looking for a part time", "find a part time", "finding a part time", "student", "students"],
     "weight": 0.05,
     "ask": "How many hours a week are they offering you?",
     "answers": ["Not always: in the US, large employers only have to offer health coverage to people averaging 30 or "
                 "more hours a week, and many draw their own line at 20 or 25. Dropping under it can end your "
                 "insurance, cut your paid leave and stop 401(k) matching, so get the new terms from HR in writing "
                 "before you say yes. If coverage stops, COBRA or a marketplace plan can bridge the gap."]},
    {"id": "work.retail.first_job",
     "any": ["no experience", "without experience", "never worked", "never had a job", "first job", "first real job",
             "easiest", "easy to get", "easiest to get", "hire teens", "hires teens", "hire teenagers", "hire at 16",
             "hire at 17", "hires at 16", "hires at 17", "16 year old*", "17 year old*", "i am 16", "i am 17",
             "teenager*", "entry level", "beginner*"],
     "also": [RETAIL + ["retail job*", "store job*", "work in a store", "work at a store", "working in a store",
                        "working at a store", "work in retail", "working in retail"], JOB],
     "not": ["manager", "management", "supervisor"],
     "ask": "Is there a store near you that you'd like to work at?",
     "answers": ["Go for the roles stores hire in bulk: checkout, shelf stocking, bagging groceries or collecting carts, "
                 "and fitting-room or floor work at clothing shops. Supermarkets, Target and Walmart often take "
                 "16-year-olds, and most stores staff up for the holidays in September and October, so apply then "
                 "and offer weekend availability."]},
    {"id": "work.commute.park_and_ride_cost",
     "any": ["pay for parking", "pay to park", "pay for the parking", "parking fee*", "parking cost*", "cost to park",
             "free", "cost", "costs", "fee", "fees", "charge", "charges", "how much", "price", "pay", "expensive",
             "cheap", "cheaper"],
     "also": [PARK_RIDE],
     "ask": "Which transit system would you be using?",
     "answers": ["Usually little or nothing: most suburban lots run by a transit agency cost nothing to use, while busy "
                 "ones near city rail stations may charge a few dollars a day or save spaces for monthly permit "
                 "holders. Some only let you park free once you tap a fare card, so look up your lot on the agency's "
                 "site or app, which shows the fee and whether you pay by app or at a machine."]},
    {"id": "work.lab.what_to_wear",
     "any": ["what to wear", "what should i wear", "what do i wear", "what do you wear", "wear to", "wear in",
             "dress code", "dress for", "how should i dress", "how to dress", "clothes", "clothing", "outfit*",
             "shoes"],
     "also": [LAB],
     "not": NOT_LAB,
     "ask": "What kind of lab will you be working in?",
     "answers": ["Closed-toe shoes and long pants or a long skirt are the rule in almost every lab, plus no loose "
                 "sleeves, scarves or dangling jewelry, and long hair tied back. Cotton is safer than synthetics, which "
                 "can melt, and the lab usually provides the coat, safety glasses and gloves. Skip your nicest "
                 "clothes: stains and spills happen."]},
    {"id": "work.meetings.quiet_people",
     "any": ["dominates", "dominate", "dominating", "talks over", "talk over", "quiet people", "quieter people",
             "quiet ones", "quieter ones", "quiet team members", "quieter team members", "introverts", "never speak",
             "never speaks", "never talk", "never talks", "never say anything", "everyone to contribute",
             "everyone to speak", "everyone to participate", "get everyone", "hear from everyone",
             "same people talk", "same few people", "get people to participate", "get them to participate",
             "more participation"],
     "also": [MEETING],
     "not": SCHOOL + FAMILY + SPORT,
     "weight": 0.1,
     "ask": "Are you the one running these meetings?",
     "answers": ["Change the format so talking time is shared: send the agenda a day ahead and ask for one idea from "
                 "each person, go round the table on key questions, and invite quieter people by name, with a "
                 "heads-up beforehand. Collecting ideas in a shared doc or chat first stops the loudest voice setting "
                 "the direction, and a quiet word with the dominant person helps: 'You've got great ideas; help me "
                 "draw the others out.'"]},
    {"id": "work.manufacturing.safety",
     "any": ["dangerous", "danger", "safe", "safety", "unsafe", "risky", "risks", "injury", "injuries", "injured",
             "get hurt", "accident*", "hazard*"],
     "also": [FACTORY, JOB],
     "not": ["food safety", "product safety", "toy", "toys", "baby", "car seat*", "factory reset", "factory settings",
             "pets", "dog", "cat",
             # safety gear people wear on the floor is a tech ask (tech_uses.wearables.manufacturing)
             "wearable", "wearables", "smart glasses", "exoskeleton*"],
     "ask": "What kind of factory job are you looking at?",
     "answers": ["It can be, but most modern plants are fairly safe if you follow the rules: US manufacturing reports "
                 "about 3 injuries per 100 workers a year. The main risks are moving machinery, forklifts, lifting "
                 "strains, noise and repetitive motions, so good employers train you, supply safety glasses, "
                 "steel-toe boots and hearing protection, and lock machines out before anyone fixes them. Ask about "
                 "their safety record in the interview."]},
    {"id": "work.energy.afternoon_dip",
     "any": ["afternoon slump", "afternoon crash", "afternoon dip", "post lunch", "after lunch", "2pm", "2 pm", "3pm",
             "3 pm", "mid afternoon", "midafternoon", "in the afternoon", "every afternoon", "by the afternoon",
             "afternoons", "coffee or", "or coffee", "instead of coffee"],
     "also": [["sleepy", "tired", "drowsy", "exhausted", "drained", "crash", "slump", "dip", "fall asleep",
               "nod off", "nodding off", "wake up", "waking up", "stay awake", "alert", "sluggish", "groggy",
               "low energy", "no energy"],
              ["work", "at work", "office", "desk", "job", "shift", "meeting*", "workday", "work day", "my break"]],
     "not": FAMILY + SCHOOL + ["baby", "toddler", "nap schedule", "night shift*"],
     "weight": 0.05,
     "ask": "What do you usually have for lunch?",
     "answers": ["That mid-afternoon dip is normal: your body clock dips after lunch, and a heavy, sugary lunch or a "
                 "short night makes it deeper. A brisk 10-minute walk outside often perks you up as well as coffee "
                 "and won't touch your sleep; if you'd rather have coffee, have it by about 2 p.m., since caffeine "
                 "lasts around 5 hours. A lighter lunch with protein and a glass of water help too."]},
    {"id": "work.visibility.get_noticed",
     "any": ["notice my work", "notice the work", "notice what i do", "notices my work", "never noticed",
             "never notices", "never notice", "does not notice", "do not notice", "notice me",
             "get noticed", "getting noticed", "recognize my work", "recognise my work", "see my work", "sees my work",
             "see the work", "visibility", "more visible", "know what i do", "knows what i do", "aware of my work",
             "stand out", "invisible", "overlooked", "unnoticed", "goes unnoticed", "go unnoticed"],
     "also": [BOSS + ["leadership", "higher ups", "upper management", "senior leaders", "management"]],
     "not": FAMILY + FRIENDS + SCHOOL + SPORT + ["crush", "dating", "resume", "linkedin", "recruiter*"],
     "weight": 0.05,
     "ask": "Do you have regular one-on-ones with your manager?",
     "answers": ["Make your work easy to see: send your manager a short weekly note with what you finished, what's next "
                 "and any blockers, and bring one concrete win with a number to each one-on-one ('cut the backlog "
                 "from 40 tickets to 12'). Volunteer for projects your manager cares about, credit teammates in "
                 "public, and ask directly what would make the biggest difference this quarter."]},
    {"id": "work.healthcare.no_patients",
     "any": ["no patients", "not with patients", "without patients", "without patient contact", "no patient contact",
             "away from patients", "behind the scenes", "deal with patients", "dealing with patients",
             "patient contact", "work with patients", "working with patients", "direct patient care", "non clinical",
             "nonclinical", "not clinical", "desk job*", "office job*"],
     "also": [HEALTHCARE, JOB],
     "not": ["be patient", "being patient", "patient with"],
     "weight": 0.1,
     "ask": "Are you more drawn to lab work, data or running things behind the scenes?",
     "answers": ["Plenty: medical billing and coding, health information technician, medical lab technician, pharmacy "
                 "work behind the counter, biomedical equipment technician, health IT and hospital administration all "
                 "keep you in healthcare with little or no patient contact. Billing, coding and health IT can often "
                 "be done from home, and many need only a certificate or an associate degree."]},
    {"id": "work.healthcare.family_hours",
     "any": ["school hours", "kids school", "kids' school", "single mom", "single mother", "single dad",
             "single parent", "working mom", "working parent", "family friendly", "no nights", "no night shifts",
             "no weekends", "daytime hours", "day shift*", "monday to friday", "regular hours", "around my kids",
             "with my kids", "fit my kids", "while my kids"],
     "also": [HEALTHCARE + ["nursing", "nurse", "nurses"], JOB],
     "not": ["nursing home", "nursing my baby", "breastfeeding", "nursing a baby", "spend time", "spend more time",
             "quality time", "bond", "bonding", "see my kids"],
     "weight": 0.1,
     "ask": "Do you already have any healthcare training?",
     "answers": ["Look at outpatient and school-based roles, which keep daytime weekday hours: school nurse, dental "
                 "hygienist or assistant, medical assistant in a clinic or doctor's office, physical therapist "
                 "assistant, and medical billing and coding, which can often be done from home. Nurses can also pick "
                 "per diem (PRN) shifts and choose their own days, while hospital floor jobs usually mean nights, "
                 "weekends and 12-hour shifts."]},
    {"id": "work.interview.culture_red_flags",
     "any": ["toxic", "red flag*", "warning sign*", "bad culture", "company culture", "work culture",
             "workplace culture", "team culture", "good place to work", "bad place to work", "high turnover"],
     "also": [["interview", "interviews", "interviewing", "interviewer*", "job offer", "an offer", "before i accept",
               "before accepting", "hiring manager", "applying", "new job"]],
     "not": ["pop culture", "toxic relationship", "toxic friend*", "toxic family", "toxic parent*", "chemical*",
             "toxic to"],
     "weight": 0.1,
     "ask": "What kind of company are you interviewing with?",
     "answers": ["Ask questions that make them describe real behavior: why the role is open, how long the last person "
                 "stayed, what a typical week's hours look like, and how the team handled its last big mistake. Vague "
                 "answers, interviewers who seem rushed or nervous about their boss, pressure to accept fast and lots "
                 "of recent departures on LinkedIn are red flags, and Glassdoor reviews from the last year fill in "
                 "the rest."]},
    {"id": "work.coworking.cost",
     "any": ["how much", "cost", "costs", "price", "prices", "pricing", "expensive", "cheap", "cheaper", "afford*",
             "worth it", "worth the money", "day pass*", "membership*", "per month", "a month", "monthly", "fee",
             "fees", "budget"],
     "also": [COWORKING],
     "weight": 0.1,
     "ask": "Would you go in a few days a week or every day?",
     "answers": ["In most US cities a day pass runs about $20 to $50, a hot desk (any free seat) $100 to $400 a month "
                 "and a dedicated desk or small private office more, with New York and San Francisco at the top of "
                 "the range. Many spaces offer a free trial day or a cheaper part-time plan for a few days a month, "
                 "so try two or three before you commit."]},
    {"id": "work.mentor.first_meeting",
     "any": ["first meeting", "first chat", "first conversation", "first session", "first coffee", "first call",
             "what should i ask", "what to ask", "questions to ask", "what do i ask", "what do we talk about",
             "what to talk about", "how to prepare", "how do i prepare", "how should i prepare", "prepare for"],
     "also": [MENTOR],
     "not": FAMILY + ["find a mentor", "finding a mentor", "get a mentor", "be a mentor", "become a mentor",
                      "being a mentor", "mentor someone", "mentoring someone", "my mentee", "new mentee"],
     "weight": 0.15,
     "ask": "What's the main thing you'd like their help with?",
     "answers": ["Come with one or two goals and a short summary of where you are, then ask about their path: how they "
                 "got where they are, what they wish they'd known at your stage, and how they'd tackle a challenge "
                 "you're facing right now. Agree on how often to meet and how they like to be contacted, and send a "
                 "thank-you afterward with one thing you'll act on."]},
    {"id": "work.burnout.signs",
     "any": ["signs of burnout", "sign of burnout", "burnout signs", "symptoms of burnout", "burnout symptoms",
             "am i burned out", "am i burnt out", "just tired", "or just tired", "tired or", "how do i know if",
             "how do i tell", "how can i tell", "how to tell", "know if i am", "difference between", "signs",
             "symptoms"],
     "also": [BURNOUT],
     "weight": 0.05,
     "ask": "How long have you been feeling this way?",
     "answers": ["Tiredness lifts after a good weekend or a few early nights; burnout doesn't. The three classic signs "
                 "are exhaustion that rest won't fix, feeling cynical or detached from work you used to care about, "
                 "and feeling that nothing you do makes a difference. If that has lasted for weeks, the fix is less "
                 "load and more support, not just more sleep."]},
    {"id": "work.remote.loneliness",
     "any": ["lonely", "loneliness", "isolated", "isolation", "isolating", "alone all day", "miss people",
             "miss my coworkers", "miss the office", "no one to talk to", "cabin fever", "disconnected"],
     "also": [REMOTE],
     "weight": 0.1,
     "ask": "Does your team ever meet in person?",
     "answers": ["Build people back into your week on purpose: a standing video coffee with a coworker or two, a day a "
                 "week at a coworking space, library or cafe, and a lunch or walk with a friend on home days. Turn "
                 "the camera on for team calls, join an online community for your field, and plan an evening class "
                 "or sport so your social life isn't all screens."]},
    {"id": "work.review.bad_review",
     "any": ["bad review", "bad performance review", "negative review", "poor review", "bad evaluation",
             "negative evaluation", "poor evaluation", "bad appraisal", "low rating", "bad rating",
             "below expectations", "needs improvement", "performance improvement plan", "put on a pip"],
     "also": [["performance", "review", "appraisal", "evaluation", "manager", "boss", "work", "job", "rating"]],
     "not": FAMILY + SCHOOL + ["son's", "daughter's", "teacher*", "report card*", "grades", "yelp", "google review*",
             "restaurant", "product", "amazon", "customer review*",
             "online review*",
             "my business", "my shop", "my store", "airbnb", "app", "book", "movie", "hotel"],
     "weight": 0.1,
     "ask": "Did the review surprise you, or had your manager raised these points before?",
     "answers": ["Give yourself a day to cool off, then ask your manager for a follow-up meeting: which examples drove "
                 "the rating, what good would look like by the next review, and how they'd like you to check in. "
                 "Write that down as a plan with dates and send short monthly updates on what you've improved. If "
                 "it's a formal improvement plan, take it seriously, and quietly refresh your resume too."]},
    {"id": "work.resume.how_far_back",
     "any": ["how far back", "go back", "first jobs", "old jobs", "older jobs", "early jobs", "earlier jobs",
             "every job", "all my jobs", "jobs from", "10 years ago", "15 years ago", "20 years ago", "ten years ago",
             "twenty years ago", "years ago", "high school job*", "irrelevant jobs", "unrelated jobs",
             "old experience", "older experience", "after ten years", "after 10 years", "after 20 years"],
     "also": [RESUME],
     "weight": 0.1,
     "ask": "What kind of role are you applying for?",
     "answers": ["Cover the last 10 to 15 years in detail and shrink or cut anything older or unrelated: early jobs can "
                 "go on one 'Earlier experience' line without dates, or come off entirely. Keep an old job only if it "
                 "shows a skill or industry the new role wants, and leave off old graduation dates if you're worried "
                 "about age bias."]},
    {"id": "work.schedule.two_part_time_jobs",
     "any": ["two part time jobs", "2 part time jobs", "two part time", "multiple part time jobs",
             "several part time jobs", "second part time job", "juggle two jobs", "juggling two jobs", "work two jobs",
             "working two jobs", "two jobs instead"],
     "also": [["full time", "one job", "a single job", "good idea", "worth it", "better", "instead", "pros and cons",
               "manage", "balance", "handle", "schedule", "smart"]],
     "not": ["two jobs offers", "between two jobs", "two job offers", "choose between"],
     "weight": 0.1,
     "ask": "Are the two jobs in the same field?",
     "answers": ["It can work, but it usually costs more than it looks: two part-time jobs rarely come with health "
                 "insurance or paid time off, and you'll juggle two schedules, two commutes and two managers who each "
                 "want flexibility. It pays off when the hours are fixed and never clash, or when one job builds "
                 "skills for where you want to go, so compare the total pay after travel with one full-time job and "
                 "its benefits."]},
    {"id": "work.career.quizzes",
     "any": ["career quiz*", "career test*", "career assessment*", "aptitude test*", "personality test*",
             "personality quiz*", "myers briggs", "mbti", "16 personalities", "16personalities", "strengthsfinder",
             "cliftonstrengths", "holland code*", "interest profiler", "online quiz*", "these quizzes",
             "those quizzes"],
     "also": [["career", "careers", "job", "jobs", "work", "path", "field", "profession"]],
     "weight": 0.1,
     "ask": "What have the quizzes suggested so far?",
     "answers": ["They're useful as a starting point, not a verdict. Free tools like the O*NET Interest Profiler, "
                 "built on Holland's six interest types, give you a shortlist of fields, while personality tests like "
                 "Myers-Briggs are fun but weak at predicting job fit. Pick two or three suggestions and test them: "
                 "talk to people who do the work, shadow someone for a day or take a short course."]},
    {"id": "work.commute.walking_shoes",
     "any": ["what shoes", "which shoes", "shoes", "sneakers", "trainers", "footwear", "work shoes", "change of shoes",
             "change shoes", "carry my", "backpack", "what to wear", "what should i wear", "blisters"],
     "also": [["walk", "walking", "walks"], ["to work", "to the office", "to my office", "into work", "commute",
                                             "commuting", "to my job"]],
     "not": FAMILY + ["hike", "hiking", "dog", "dogs"],
     "weight": 0.1,
     "ask": "How long is the walk?",
     "answers": ["Walk in supportive walking or running shoes and keep your work shoes at the office, or carry them in a "
                 "backpack, which is easier on your shoulders than a tote. Moisture-wicking socks prevent blisters "
                 "over a few miles, and break in new shoes on shorter walks first."]},
    {"id": "work.communication.active_listening",
     "any": ["active listening", "actively listen", "better listener", "listen better", "listening skill*",
             "good listener", "be a good listener", "listen more", "really listen", "stop interrupting",
             "interrupt people", "interrupting people"],
     "also": [WORK + MEETING + ["team", "clients", "customers"]],
     "not": FAMILY + FRIENDS + SCHOOL + SPORT,
     "weight": 0.05,
     "ask": "Is there one meeting where you'd like to try this first?",
     "answers": ["Give the speaker your full attention: laptop closed, phone away, and no planning your reply while "
                 "they talk. Let them finish, then sum up what you heard in a sentence ('So the main worry is the "
                 "deadline, not the budget?') and ask one follow-up question before you add your view. Brief notes "
                 "help you keep track and show you're listening."]},
    {"id": "work.parent.guilt",
     "any": ["guilty", "guilt", "feel bad", "feel terrible", "miss out", "missing out", "miss their", "missing their",
             "miss my kids", "missing my kids", "miss events", "missing events", "school events", "school plays",
             "recitals", "milestones", "bedtime", "bedtimes", "working parents cope", "working parents manage",
             "working parents do it", "other working parents"],
     "also": [["kid", "kids", "child", "children", "son", "daughter", "sons", "daughters", "my family", "son's",
               "daughter's", "kid's", "kids'", "child's", "children's"],
              ["work", "working", "job", "long hours", "office", "career", "shifts", "overtime", "work trips",
               "travel for work", "working parent*", "working mom*", "working dad*"]],
     "not": ["kids work", "child labor", "their job", "his job", "her job", "homework", "chores"],
     "weight": 0.1,
     "ask": "How old are your kids?",
     "answers": ["Most working parents feel this, and kids remember whether you were really there more than how often. "
                 "Ask each child which one or two events matter most and put those in your calendar like meetings, "
                 "then ask about leaving early on those days. When you can't go, a video call or a proper chat "
                 "afterward about how it went shows them you care."]},
]
