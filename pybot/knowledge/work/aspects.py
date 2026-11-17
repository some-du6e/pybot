"""Work: second aspects of everyday work topics (task #565). Twins ask a different angle of a topic
than the plain prompt does: what non-profits pay and how to get in, an unpaid client invoice, factory
and retail pay, a typical retail shift, asking a busy coworker for help, weekday time with the kids,
switching off on weekends and vacations, park and ride safety, asking for a compressed week or
part-time hours, two-year healthcare programs and showing adaptability in an interview.

Each entry pairs the aspect words (`any`) with the topic (`also`), so an aspect alone ("how much does
it pay", "is it safe", "how do I ask") never fires without its topic."""

from ._people import BOSS, COWORKER, FAMILY, FRIENDS, SCHOOL, SPORT, TEAM, WORK

NONPROFIT = ["nonprofit", "nonprofits", "non profit", "non profits", "not for profit", "not for profits",
             "charity", "charities", "ngo", "ngos", "third sector", "social sector"]
NOT_GIVING = ["donate", "donating", "donation", "donations", "give to charity", "giving to charity", "tithe*",
              "tax deduct*", "write off", "charity shop*", "thrift", "charity run", "charity race", "charity event*",
              "fundraiser*", "raise money", "raising money", "start a nonprofit", "start a charity", "my own nonprofit"]
JOBWORD = ["job", "jobs", "work", "working", "career", "careers", "role", "roles", "position", "positions", "staff",
           "employee*", "worker*", "sector", "industry", "world", "salary", "salaries", "wage", "wages", "employer*",
           "corporate"]
PAY = ["pay", "pays", "paid", "salary", "salaries", "wage", "wages", "earn", "earns", "earning", "make money",
       "good money", "income", "how much do", "how much does", "how much can", "how much will", "how much would",
       "hourly", "per hour", "pay well", "pays well", "good pay", "well paid", "well paying", "pay less", "pays less",
       "paid less", "lower pay", "pay more", "pays more"]
ASK = ["ask", "asking", "request", "requesting", "propose", "proposing", "pitch", "pitching", "convince", "bring up",
       "bring it up", "approach my boss", "approach my manager", "talk to my boss", "talk to my manager",
       "get approved", "get approval"]
RETAIL = ["retail", "cashier", "cashiers", "sales associate*", "stocker*", "store clerk*", "shop assistant*",
          "grocery store", "supermarket", "sales floor", "department store", "clothing store"]

ENTRIES = [
    {"id": "work.nonprofit.pay",
     "any": PAY,
     "also": [NONPROFIT, JOBWORD],
     "not": NOT_GIVING,
     "ask": "What kind of role are you hoping for?",
     "answers": ["Usually somewhat less than similar corporate jobs, especially at small charities and in business "
                 "roles like marketing, finance and tech, while hospitals, universities and big foundations pay closer "
                 "to market rates. Many make up for it with good benefits, flexible hours and generous time off, and "
                 "in the US, full-time nonprofit work counts toward Public Service Loan Forgiveness on federal student "
                 "loans."]},
    {"id": "work.nonprofit.find",
     "any": ["find a job", "find a nonprofit job", "find nonprofit jobs", "find jobs", "find work", "job listings",
             "job board*", "where to look", "where do i look", "where should i look", "where can i find",
             "where to find", "get a job", "get hired", "get into", "getting into", "break into", "breaking into",
             "land a job", "transition into", "transition to", "move into", "switch into", "make the switch",
             "make the move", "foot in the door"],
     "also": [NONPROFIT],
     "not": NOT_GIVING,
     "ask": "What cause would you most like to work for?",
     "answers": ["Idealist.org is the biggest nonprofit job board, and LinkedIn, Indeed, your state's nonprofit "
                 "association and the career pages of causes you care about list plenty more. Volunteering, or "
                 "joining a committee or board, is the classic way in: it builds contacts and shows commitment. On "
                 "your resume, put your experience in nonprofit terms, like fundraising, outreach, program results "
                 "and doing more with a tight budget."]},
    {"id": "work.nonprofit.skills_fit",
     "any": ["my skills", "my background", "my experience", "transferable", "transfer my skills", "skills transfer",
             "would fit", "fit there", "a good fit", "suit my skills", "use my skills", "what roles", "which roles",
             "kinds of roles", "types of roles", "what role", "which role", "what positions", "which positions",
             "what jobs would", "which jobs would"],
     "also": [NONPROFIT],
     "not": NOT_GIVING,
     "ask": "Which cause interests you most?",
     "answers": ["Most corporate skills have a nonprofit match: marketing and sales fit communications and "
                 "development (fundraising) roles, finance and accounting fit grants management and operations, HR "
                 "fits volunteer coordination, and project managers run programs. Events, social media and data "
                 "skills are in demand too, so search titles like communications manager, development associate, "
                 "program coordinator and outreach coordinator."]},
    {"id": "work.break.real_lunch",
     "any": ["lunch at my desk", "lunch at the desk", "eat at my desk", "eating at my desk", "eat lunch at my desk",
             "eating lunch at my desk", "eat at the desk", "desk lunch*", "working lunch", "work through lunch",
             "working through lunch", "work through my lunch", "working through my lunch", "work through my break*",
             "skip lunch", "skipping lunch", "skip my lunch", "skip my break*", "skipping my break*", "real break",
             "proper break", "actual break", "a real lunch", "actually take my break", "actually take a break",
             "actually take my lunch", "step away from my desk", "get away from my desk", "away from my desk",
             "leave my desk"],
     "also": [WORK + ["desk", "lunch break", "lunch hour", "my break", "working lunch", "work through lunch",
                      "working through lunch", "work through my lunch", "working through my lunch"]],
     "not": ["lose weight", "weight loss", "diet", "dieting", "fasting", "intermittent", "calorie*", "school",
             "student*", "kid", "kids", "child", "children", "toddler*", "homework", "class"],
     "ask": "How long is your lunch break?",
     "answers": ["Get away from your screen for at least 15 or 20 minutes: eat in the break room, on a bench outside "
                 "or at a nearby cafe, and leave work chat and email closed. Block the time on your calendar so "
                 "meetings don't swallow it, and add a short walk if you can; people who take a real break come back "
                 "sharper and less drained for the afternoon."]},
    {"id": "work.client.late_payment",
     "any": ["paid my invoice", "pay my invoice", "pay the invoice", "paid the invoice", "pay their invoice",
             "pay an invoice", "pay invoices", "pay my invoices", "unpaid invoice*", "overdue invoice*",
             "outstanding invoice*", "late payment*", "overdue payment*", "paying late", "pays late", "pay late",
             "pay on time", "pays on time", "has not paid", "have not paid", "have not been paid", "not paid me",
             "will not pay", "refuses to pay", "refusing to pay", "owes me", "owe me", "chase payment",
             "chasing payment", "chase an invoice", "chasing an invoice", "chase invoices", "chasing invoices",
             "get paid on time", "getting paid on time", "payment reminder*", "collect payment", "collecting payment",
             "follow up", "following up", "remind them", "send a reminder", "chase them", "chase it", "nudge them"],
     "also": [["client*", "customer*", "invoice*", "freelanc*", "contractor", "my business", "small business",
               "project", "agency"],
              ["invoice*", "paid", "pay", "pays", "paying", "payment*", "owes", "owe", "overdue", "unpaid"]],
     "not": ["employer", "my boss", "boss", "paycheck*", "salary", "wages", "my job", "landlord", "tenant*",
             "roommate*", "friend", "friends", "family", "brother", "sister", "mom", "dad", "insurance", "refund*",
             "customer service"],
     "ask": "How overdue is the payment?",
     "answers": ["Start friendly: resend the invoice with its number, amount and due date, and ask if anything is "
                 "holding it up, since it's often stuck with the wrong person or missing a purchase order. If a week "
                 "passes, call, then send a firm final notice with a payment deadline and any late fee your contract "
                 "allows. Next time, take a deposit up front and put payment terms like net 30 in writing."]},
    {"id": "work.manufacturing.pay",
     "any": PAY,
     "also": [["manufacturing", "factory", "factories", "assembly line", "assembly lines", "assembler*",
               "production line*", "production worker*", "production job*", "plant job*", "machinist*", "cnc"]],
     "not": ["factory reset", "factory settings", "factory default*", "cheesecake factory", "factory outlet*", "tax",
             "taxes", "invest*", "stock", "stocks", "shares", "cost", "costs", "price", "prices", "buy", "buying",
             "for sale", "rent"],
     "ask": "What kind of manufacturing work are you looking at?",
     "answers": ["Many do, especially skilled roles: in the US, assemblers and production workers usually earn about "
                 "$17 to $22 an hour, while CNC machinists, welders and maintenance technicians often make $22 to $35, "
                 "and overtime and night-shift premiums add more. Union plants and industries like aerospace, "
                 "automotive and pharmaceuticals pay best, and many employers train you on the job."]},
    {"id": "work.retail.pay",
     "any": PAY,
     "also": [RETAIL + ["store job*", "store manager*", "retail manager*"],
              JOBWORD + ["hourly", "an hour", "per hour", "cashier", "cashiers", "sales associate*", "stocker*",
                         "manager*", "store job*"]],
     "not": ["retail price*", "retail value", "pay retail", "msrp", "markup", "mark up", "retail therapy", "discount*",
             "coupon*", "sale price", "cost", "costs", "rent", "lease"],
     "ask": "What kind of store are you thinking of?",
     "answers": ["In the US, most entry-level retail jobs, like cashier, stocker and sales associate, pay about $13 to "
                 "$17 an hour, with big chains like Costco and Target starting nearer $15 to $20, and more in "
                 "high-cost cities. Shift leads and assistant managers earn a few dollars more, and store managers "
                 "often make $50,000 to $70,000 a year, plus bonuses at bigger chains."]},
    {"id": "work.retail.shift",
     "any": ["typical shift", "typical day", "shift look like", "day look like", "shift be like", "day be like",
             "day to day", "daily tasks", "daily duties", "what will i be doing", "what would i be doing",
             "what will i do", "job involve", "involve", "duties", "responsibilities", "expect"],
     "also": [RETAIL,
              ["job", "jobs", "shift", "shifts", "hired", "position", "role", "start", "starting", "working",
               "work at", "work in", "new job", "first job", "employee", "cashier", "sales associate", "stocker"]],
     "not": ["shopping", "buy", "buying", "price", "prices", "return policy", "first day", "manager", "managers",
             "management", "supervisor", "interview*"],
     "ask": "Where will you be working?",
     "answers": ["Most retail shifts run 4 to 8 hours, with a short break on shorter shifts and a meal break on full "
                 "ones. You'll help customers find things, run the register, restock and tidy shelves, handle returns "
                 "and keep the floor clean, and cashiers count their till at the start and end. Expect to be on your "
                 "feet the whole time, so comfortable, supportive shoes make a big difference."]},
    {"id": "work.coworker.ask_help",
     "any": ["ask for help", "asking for help", "ask her for help", "ask him for help", "ask them for help",
             "ask someone for help", "ask for their help", "ask for her help", "ask for his help",
             "help from a coworker", "help from my coworker", "help from a colleague", "help from my colleague",
             "need help from", "without bothering", "without annoying", "without being annoying",
             "without being a bother", "without being a pain", "bother her", "bother him", "bother them",
             "bothering her", "bothering him", "bothering them", "being a bother", "being a burden", "pester*",
             "too many questions"],
     "also": [COWORKER + BOSS + TEAM + ["senior", "at work", "new job", "on the job", "the office", "my office"]],
     "not": FAMILY + FRIENDS + SCHOOL + SPORT + ["therapist", "doctor", "depress*", "mental health", "raise",
                                                 "promotion", "time off", "day off", "vacation", "salary"],
     "ask": "What do you need help with?",
     "answers": ["Make it easy to say yes: ask when they have a moment ('Do you have 10 minutes today or tomorrow to "
                 "look at this with me?'), say exactly what you're stuck on and what you've already tried, and save "
                 "questions up so you ask them in one go. Afterward, thank them, tell them how it turned out and offer "
                 "help with something of theirs; most people like being asked for their expertise."]},
    {"id": "work.family.weekday_time",
     "any": ["barely see my kids", "barely see the kids", "barely see my children", "hardly see my kids",
             "hardly see my children", "rarely see my kids", "never see my kids", "only see my kids",
             "see my kids more", "quality time", "make the most of", "present with my kids",
             "present with my children", "present with them", "more present", "be present", "actually present",
             "distracted with my kids", "distracted around my kids", "distracted when i get home",
             "distracted at home", "connect with my kids", "bond with my kids", "evenings with my kids",
             "weeknight*", "weekday evenings"],
     "also": [["kid", "kids", "child", "children", "son", "daughter", "sons", "daughters", "toddler", "toddlers",
               "little ones"],
              WORK + ["work full time", "full time", "long hours", "commute", "get home", "home from work"]],
     "not": ["vacation ideas", "activities for", "game night", "babysit*", "daycare cost*", "school night*",
             "homework"],
     "ask": "How old are your kids?",
     "answers": ["Leave work behind on the way home: a podcast, a walk around the block or five quiet minutes in "
                 "the car helps you arrive ready for the kids. Keep phones out of reach until they are in bed, and "
                 "guard one daily ritual, like dinner together, bath time or a bedtime story. A focused half hour "
                 "every day means more to children than a long, distracted evening."]},
    {"id": "work.detach.weekend",
     "any": ["stop thinking about work", "stop thinking about my job", "stop thinking about my work",
             "stop thinking about the office", "thinking about work", "thinking about my job", "think about work",
             "worry about work", "worrying about work", "work worries", "work on my mind", "switch off",
             "switching off", "turn off my brain", "unplug", "unplugging", "disconnect", "disconnecting", "detach",
             "detaching", "let go of work", "leave work at work", "leave work behind", "mentally check out", "relax",
             "relaxing", "recharge", "recharging", "enjoy my weekend*", "enjoy my days off", "enjoy my time off",
             "sunday scaries", "sunday dread", "dread monday*", "dreading monday*", "sunday anxiety",
             "sunday night anxiety"],
     "also": [["weekend", "weekends", "days off", "day off", "off days", "saturday", "saturdays", "sunday",
               "sundays"],
              WORK + ["work stress", "about work", "my job"]],
     "not": FAMILY + SCHOOL + ["trip", "vacation", "getaway", "weekend away", "camping"],
     "ask": "What do you usually do on your days off?",
     "answers": ["Close the workweek with a 10-minute shutdown: note what's done and Monday's top three tasks, so your "
                 "brain can let go, then turn off work notifications or sign out of email for the weekend. Fill your "
                 "days off with something absorbing, like sport, a class or friends, since worry fills empty time. If "
                 "one problem keeps looping, write it down with a plan for Monday morning."]},
    {"id": "work.detach.vacation",
     "any": ["check work email", "checking work email", "check my work email", "checking my work email",
             "check email", "checking email", "check my email", "checking my email", "check slack",
             "checking slack", "check messages", "checking messages", "answer emails", "answering emails", "unplug",
             "unplugging", "disconnect", "disconnecting", "switch off", "switching off", "stop working",
             "stop thinking about work", "stay off email", "stay offline", "go offline", "fully off", "truly off"],
     "also": [["vacation", "vacations", "on holiday", "on leave", "pto", "time off", "my trip", "a trip", "the trip"],
              WORK + ["work email", "email", "emails", "slack", "laptop"]],
     "not": SCHOOL + ["homework", "kids are on vacation", "summer vacation", "roaming", "wifi", "wi fi",
                      "data plan", "abroad", "international", "sim card", "esim"],
     "ask": "Where are you heading?",
     "answers": ["Set an out-of-office reply that names a backup contact, hand off open tasks before you go, and log "
                 "out of work email and chat on your phone for the trip. Tell your team how to reach you in a true "
                 "emergency, like a call or text, so you don't feel you have to check. If you must look, pick one "
                 "15-minute slot every few days instead of dipping in all day."]},
    {"id": "work.park_ride.safety",
     "any": ["safe", "safety", "secure", "security", "break in*", "broken into", "stolen", "steal*", "theft",
             "vandal*", "leave my car", "leaving my car", "overnight"],
     "also": [["park and ride", "park n ride", "commuter lot", "commuter lots", "commuter parking",
               "transit parking", "station parking"]],
     "ask": "",
     "answers": ["Generally yes: most park and ride lots are well lit, busy at commute times and watched by cameras or "
                 "patrols, and break-ins are uncommon. Still lock up, keep bags, chargers and valuables out of sight, "
                 "park near the lights or the station entrance, and check the lot's rules, since many don't allow "
                 "overnight parking or limit stays to 24 hours."]},
    {"id": "work.schedule.ask_compressed",
     "any": ASK,
     "also": [["compressed work week", "compressed workweek", "compressed week", "compressed schedule",
               "four day work week", "4 day work week", "four day week", "4 day week", "four day workweek",
               "4 day workweek", "4 10", "four 10 hour", "four ten hour", "9 80", "flexible schedule",
               "flexible hours", "flexible working", "flextime", "flex time", "flexitime", "change my schedule",
               "change my hours", "start earlier", "earlier start", "later start"]],
     "not": ["remote", "remotely", "from home", "wfh", "school", "class", "classes"],
     "weight": 0.12,
     "ask": "What schedule are you hoping for?",
     "answers": ["Put it in writing as a trial: propose the exact schedule (say Monday to Thursday, 7 to 5:30), how "
                 "meetings, deadlines and urgent requests will be covered on your day off, and a three-month trial "
                 "with a check-in. Frame it around the work, like quiet early hours for focused tasks, rather than "
                 "personal reasons, and mention any coworkers or company policy that already allow it."]},
    {"id": "work.schedule.ask_part_time",
     "any": ASK + ["go part time", "going part time", "switch to part time", "switching to part time",
                   "move to part time", "moving to part time", "drop to part time", "cut my hours",
                   "cut back my hours", "reduce my hours", "reducing my hours", "work fewer hours", "work less"],
     "also": [["part time", "fewer hours", "reduced hours", "reduce my hours", "cut my hours", "cut back",
               "three days a week", "four days a week", "3 days a week", "4 days a week", "shorter hours",
               "less hours"],
              BOSS + ["employer", "hr", "my job", "company", "full time job"]],
     "not": ["find a part time job", "looking for a part time job", "get a part time job", "student*", "school",
             "college", "apply", "applying", "interview*"],
     "ask": "How many hours a week are you hoping for?",
     "answers": ["Bring your boss a short written proposal: the hours and days you want, which duties you'd keep, how "
                 "the rest could be covered and a start date, plus an offer to trial it for a couple of months. Before "
                 "you agree, ask HR how fewer hours would change your pay, health insurance, retirement match and paid "
                 "time off, since many benefits stop below about 30 hours a week."]},
    {"id": "work.jobs.healthcare_two_year",
     "any": ["two year degree", "2 year degree", "associate degree", "associates degree", "associate s degree",
             "two year program", "2 year program", "two years of school", "2 years of school", "community college",
             "without a four year degree", "without a 4 year degree", "no four year degree", "no 4 year degree",
             "afford a four year", "afford a 4 year", "without a bachelor*", "no bachelor*", "short program*",
             "quick program*", "certificate program*", "without med school", "without medical school",
             "without going to med school", "without years of school"],
     "also": [["healthcare", "health care", "medical field", "medical", "hospital", "hospitals", "nursing",
               "patients", "clinic", "health field"]],
     "not": ["insurance", "bill", "bills", "pet", "pets", "dog", "cat", "vet"],
     "weight": 0.1,
     "ask": "Do you want to work directly with patients?",
     "answers": ["Good two-year options include registered nurse (an associate degree, then the NCLEX), dental "
                 "hygienist, radiologic or MRI technologist, respiratory therapist, sonographer, physical or "
                 "occupational therapist assistant and surgical technologist; many pay $60,000 to $85,000 in the US. "
                 "Certificate programs of a few months to a year lead to medical assistant, phlebotomist, pharmacy "
                 "technician, EMT and CNA jobs."]},
    {"id": "work.interview.adaptability",
     "any": ["adaptability", "adaptable", "adapt to change", "handle change", "handled change", "deal with change",
             "adapting to change"],
     "also": [["interview", "interviews", "interviewer", "interviewing", "interviewed"]],
     "weight": 0.1,
     "ask": "What role are you interviewing for?",
     "answers": ["Tell one short story in the STAR shape: a real change you faced, like a new system, a sudden deadline "
                 "or a reorganization, what you did to adjust (learned it fast, asked questions, changed your plan) "
                 "and the result, ideally with a number. Close with what you learned, so the interviewer hears that "
                 "you'd handle the next change the same way."]},
]
