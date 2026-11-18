"""Work: everyday situations people ask about mid-job. Arriving sweaty after walking or cycling in,
adapting to a new system or reorganization, guilt about taking time off, learning Excel fast, asking
to stay remote, noise while trying to focus, kids interrupting calls at home, ending a mentorship,
the downsides of four 10-hour days, low energy through the workweek, whether lunch breaks are paid,
PMP study time, a supplier raising prices, healthcare jobs without blood, a restaurant rush and
angry callers.

Each entry pairs the situation with a work setting (`also`), so the same words about home, school or
the gym stay with their own areas."""

from ._people import FAMILY, SCHOOL, WORK

JOB_NOUN = ["job", "jobs", "career", "careers", "role", "roles", "position", "positions", "work in", "working in",
            "field"]

ENTRIES = [
    {"id": "work.commute.sweat",
     "any": ["sweaty", "sweat", "sweating", "sweats", "freshen up", "arrive fresh", "stay fresh", "look fresh"],
     "also": [["walk to work", "walking to work", "walk to the office", "walking to the office", "bike to work",
               "biking to work", "cycle to work", "cycling to work", "ride to work", "riding to work", "commute",
               "commuting", "walk there", "walking there", "bike there", "ride there", "office", "meeting",
               "meetings", "workplace", "at work"]],
     "not": ["gym", "workout", "night sweats", "hot flash*", "fever", "interview*", "nervous", "anxiety", "anxious",
             "palms", "armpit surgery"],
     "answers": ["Walk at an easy pace, especially for the last 10 minutes, wear a breathable or moisture-wicking "
                 "layer and carry your work top in a bag to change into when you arrive. Keep a small kit at your "
                 "desk with deodorant, face wipes, a spare shirt and a little towel, and in hot weather leave five "
                 "minutes early so you can cool down before your first meeting."]},
    {"id": "work.change.adapt",
     "any": ["adapt*", "adjust to", "adjusting to", "get used to", "getting used to", "keep up", "keeping up",
             "get comfortable", "getting comfortable", "learning curve", "struggling with the new", "cope", "coping",
             "deal with", "dealing with", "handle", "handling", "navigate", "navigating", "get through",
             "all the change", "all the changes", "so much change", "these changes", "the changes"],
     "also": [["new software", "new system", "new systems", "new tool", "new tools", "new platform", "new program",
               "new process", "new processes", "new technology", "switched to", "changed to", "change at work",
               "changes at work", "big change", "big changes", "constant change", "reorganization", "reorganizing",
               "reorg", "restructur*", "merger", "rollout", "rolled out", "new workflow", "new crm", "new erp",
               "new app", "new apps", "new procedures", "new policy", "new policies", "new way of working",
               "new ways of working"],
              WORK + ["team", "my team", "our team"]],
     "not": FAMILY + SCHOOL + ["new city", "new country", "time zone", "jet lag", "diet", "contact lenses",
                               "glasses", "retirement", "puppy", "kitten", "new phone", "new laptop"],
     "answers": ["Give it a little focused time each day, like 20 minutes to learn the new system, starting with the "
                 "handful of tasks you do most, and keep a cheat sheet of the steps and shortcuts. Ask the colleague "
                 "who picked it up fastest, or use the built-in tutorials, as soon as you're stuck, and expect to "
                 "feel slower for a few weeks; that dip is normal and passes."]},
    {"id": "work.time_off.guilt",
     "any": ["guilty", "guilt", "feel bad", "feeling bad", "selfish", "afraid to take", "scared to take",
             "nervous to take", "bad about taking", "feel guilty", "feeling guilty", "guilty taking",
             "guilty about taking", "guilty for taking", "guilty leaving", "guilty about leaving", "guilt about",
             "guilt over"],
     "also": [["vacation", "vacations", "time off", "day off", "days off", "pto", "holiday", "holidays", "sick day",
               "sick days", "leave"],
              WORK + ["team", "my team", "the team", "our team"]],
     "not": ["kids", "children", "baby", "dog", "dogs", "cat", "pet", "pets", "diet", "eating", "food", "spending",
             "money", "budget", "school", "homework", "boyfriend", "girlfriend"],
     "answers": ["Time off is part of your pay, and rested people do better work, so taking it is part of doing the "
                 "job well; most teams cope fine for a week or two. Book the dates well ahead, tell your manager and "
                 "team early, leave a short handover note saying who covers what, and set an out-of-office reply so "
                 "you can actually switch off."]},
    {"id": "work.skills.excel",
     "any": ["excel", "spreadsheet", "spreadsheets", "google sheets", "learn excel", "learning excel", "excel fast",
             "excel quickly", "get good at excel", "better at excel", "excel skills", "excel formulas", "pivot table*",
             "vlookup", "xlookup", "excel basics", "excel course*", "with excel", "at excel", "in excel", "use excel",
             "using excel", "make spreadsheets", "making spreadsheets", "build spreadsheets"],
     "also": [["learn", "learning", "get good", "get better", "improve", "quickly", "fast", "faster", "beginner",
               "clueless", "basics", "teach myself", "self taught", "course", "courses", "master", "skills",
               "tutorial*", "practice"]],
     "not": ["excel at", "excel in", "excelling", "budget template", "budget spreadsheet", "meal plan", "wedding"],
     "answers": ["Learn the few things that cover most office work: sorting and filtering, SUM, AVERAGE and IF "
                 "formulas, XLOOKUP or VLOOKUP, PivotTables and simple charts. Microsoft's free Excel training, "
                 "ExcelJet and YouTube channels like Leila Gharani teach these well, and 20 minutes a day on a real "
                 "spreadsheet from your job will make you comfortable within a couple of weeks."]},
    {"id": "work.remote.stay_remote",
     "any": ["stay remote", "staying remote", "remain remote", "keep working remotely", "keep working from home",
             "continue working from home", "continue working remotely", "keep my remote", "back in the office",
             "back to the office", "return to office", "return to the office", "returning to the office", "rto",
             "come back to the office", "go back to the office", "coming back to the office"],
     "also": [["ask", "asking", "convince", "negotiate", "request", "case", "push back", "argue", "keep", "stay",
               "want to", "rather", "do not want", "avoid"]],
     "answers": ["Build your case on results: list what you've delivered while remote, with numbers where you can, "
                 "and how quickly you respond to your team. Then ask what the office days are meant to fix, like "
                 "collaboration or training, and offer a specific alternative, such as staying remote with in-person "
                 "days for key meetings or a three-month trial, and get the outcome in writing."]},
    {"id": "work.focus.noise",
     "any": ["focus", "focused", "concentrate", "concentrating", "concentration", "productive", "deep work",
             "can not focus", "can not concentrate", "hard to focus", "hard to concentrate", "stay focused",
             "staying focused", "get work done", "think straight", "staying focused when", "stay focused when",
             "focus when", "focused when", "focus while", "focused while", "focus with", "focused with"],
     "also": [["noisy", "noise", "loud", "too loud", "so loud", "distracting", "people talking", "taking calls",
               "phone calls", "chatter", "conversations around me", "background noise"],
              WORK + ["coworking", "co working", "cubicle", "desk", "workspace", "open office", "open plan"]],
     "not": ["neighbor*", "neighbour*", "apartment", "bedroom", "sleep*", "baby", "kids", "children", "dog", "dogs",
             "barking", "tinnitus", "car", "engine", "fridge", "fan noise", "class", "classroom", "study", "studying",
             "homework", "exam"],
     "answers": ["Noise-canceling headphones with brown noise or instrumental music help the most, and most offices "
                 "and coworking spaces have quiet rooms or phone booths you can book for focused work. Sit away from "
                 "the kitchen and the busiest call areas, save your hardest tasks for quieter hours like early "
                 "morning, and use the noisy stretches for email and easy tasks."]},
    {"id": "work.remote.kids",
     "any": ["kids", "children", "child", "toddler", "toddlers", "son", "daughter", "little ones"],
     "also": [["video call", "video calls", "zoom", "teams call", "meetings", "calls", "conference call",
               "conference calls", "interrupt", "interrupting", "interruptions", "barge in", "barging in"],
              ["work from home", "working from home", "work remotely", "working remotely", "remote work",
               "home office", "wfh", "while i work", "while i am working"]],
     "answers": ["Give them a clear signal, like a sign on the door or a red and green card, and line up calls with "
                 "nap time, school hours or a special activity box they only get while you're on a call. Wear a "
                 "headset and keep mute handy, tell your team kids might pop in now and then, and for long or "
                 "important calls swap childcare with a partner, a sitter or a neighbor."]},
    {"id": "work.mentor.end",
     "any": ["end it", "end the", "end our", "end things", "end a mentorship", "ending it", "ending the", "ending our",
             "ending a", "outgrown", "outgrow", "wind down", "step back", "stop meeting", "move on from",
             "part ways", "break up with"],
     "also": [["mentor", "mentors", "mentorship", "mentoring", "mentee", "my mentee"]],
     "answers": ["Thank them specifically for what you've learned, then suggest a lighter rhythm rather than a hard "
                 "stop: 'Our monthly chats have helped me so much; could we switch to checking in every few months?' "
                 "Most mentors are glad to see you grow, and keeping in touch now and then keeps the door open."]},
    {"id": "work.schedule.four_tens_downsides",
     "any": ["4 10 schedule", "4 10s", "4 10 shifts", "four 10 hour days", "four ten hour days", "10 hour days",
             "ten hour days", "10 hour shifts", "ten hour shifts", "four tens", "compressed schedule",
             "compressed workweek", "compressed work week", "9 80 schedule"],
     "also": [["downside*", "cons", "drawback*", "disadvantage*", "watch out", "negative*", "worth it",
               "pros and cons", "good idea", "bad idea", "should i", "risks", "problems"]],
     "answers": ["The big one is long days: 10 hours plus your commute leaves little time for errands, exercise or "
                 "school pickup on workdays, and tiredness often builds by the fourth day. Appointments and childcare "
                 "can be harder to fit, and your team needs a plan for coverage on your day off. Guard the day off, "
                 "keep the same sleep schedule, and try it for a month before you commit."]},
    {"id": "work.energy.workweek",
     "any": ["exhausted", "tired", "drained", "worn out", "wiped out", "no energy", "low energy", "energy up",
             "keep my energy", "more energy", "afternoon slump", "afternoon crash", "crash in the afternoon",
             "run down", "fatigue", "fatigued", "sluggish", "mid afternoon", "by mid afternoon", "sleep and diet",
             "diet and sleep", "tired at work", "exhausted at work", "drained at work", "energy at work",
             "energy through"],
     "also": [WORK + ["by friday", "workweek", "work week"]],
     # Break asks ("tired at work, what are good break activities?") belong to breaks.py.
     # Recovering after a shift, and night shifts, belong to the sleep areas.
     "not": ["break", "breaks", "after my shift", "after my shifts", "after shifts", "after a shift", "after work",
             "night shift", "night shifts", "newborn", "pregnan*", "anemi*", "thyroid", "covid", "toddler", "baby", "workout", "gym", "run",
             "running", "training for", "marathon"] + FAMILY,
     "answers": ["Protect your sleep first: the same bedtime and wake time all week, Friday included, and 7 to 9 "
                 "hours a night. Eat a breakfast and lunch with protein and fiber instead of sugary snacks, drink "
                 "water, get outside for daylight at lunch, and stand up or walk for a few minutes every hour. Keep "
                 "weeknights low-key at first; most people adjust to a full-time schedule within a month or two."]},
    {"id": "work.breaks.lunch_paid",
     "any": ["lunch break", "lunch breaks", "meal break", "meal breaks", "lunch hour", "break time", "breaks",
             "usually paid", "paid lunch", "unpaid lunch", "paid break", "paid breaks", "unpaid break",
             "unpaid breaks", "paid for lunch", "paid for breaks", "paid for my lunch", "actual hours", "my hours",
             "paid hours", "hours i work", "real hours", "how many hours"],
     # The ask is often a trailing reason ("Are breaks paid? I'm working out my real hours."), so hours phrases
     # touch it; the lunch group keeps them from firing on pay asks with no break in them.
     "also": [["paid", "unpaid", "get paid", "paid for", "pay for", "on the clock", "count toward", "counts toward",
               "count as", "included in my hours"],
              ["lunch", "lunches", "lunch break*", "lunch hour", "meal break*", "break", "breaks", "break time"]],
     "answers": ["Usually not: in the US a meal break of 30 minutes or more when you're fully off duty is normally "
                 "unpaid, while short rest breaks of 5 to 20 minutes are paid if your employer gives them. So a 9 to "
                 "5:30 day with an unpaid half-hour lunch is 8 paid hours. Rules vary by state and country, so check "
                 "your offer letter or ask HR."]},
    {"id": "work.cert.pmp_hours",
     "any": ["pmp", "pmp exam", "pmp certification", "pmp test", "study for the pmp", "pass the pmp", "pmp prep",
             "pmp study", "prepare for the pmp", "preparing for the pmp", "studying for the pmp", "the pmp",
             "for the pmp", "like the pmp"],
     "also": [["hours", "how long", "study", "studying", "prepare", "preparing", "prep", "time", "weeks", "months",
               "hard", "difficult", "pass"]],
     "answers": ["Most people study about 60 to 120 hours for the PMP, often 5 to 10 hours a week over two to three "
                 "months, after the 35 hours of project management training PMI requires before you can apply. A "
                 "prep course or book plus plenty of full-length practice exams is the usual route, and scoring 70 to "
                 "80 percent on practice tests is a good sign you're ready."]},
    {"id": "work.vendor.price_increase",
     "any": ["raising prices", "raising their prices", "raise prices", "raise their prices", "raising its prices",
             "price increase", "price increases", "price hike", "price hikes", "increase prices", "increasing prices",
             "increasing their prices", "higher prices", "rate increase", "raising rates", "raising their rates"],
     "also": [["supplier", "suppliers", "vendor", "vendors", "distributor", "distributors", "wholesaler",
               "wholesalers", "manufacturer"],
              ["negotiat*", "push back", "pushback", "lower", "reduce", "bring down", "talk down", "respond", "response",
               "handle", "deal with", "what should i do", "what can i do", "what do i do", "how do i", "how should i",
               "how can i", "advice", "tips", "approach", "accept", "counter"]],
     "answers": ["Ask them to explain the increase in writing, and get quotes from one or two other suppliers so you "
                 "know the going rate. Then negotiate on more than price: offer a longer contract, larger or steadier "
                 "orders, or faster payment in exchange for a smaller rise, or ask to phase it in over two quarters. "
                 "Keep it friendly and factual; most suppliers would rather meet you halfway than lose a reliable "
                 "customer."]},
    {"id": "work.jobs.healthcare_no_blood",
     "any": ["blood", "needles", "needle", "squeamish", "gore", "bodily fluids", "faint", "sight of blood",
             "see blood", "seeing blood", "afraid of blood", "hate blood", "scared of blood", "fear of blood",
             "no blood", "around blood"],
     "not": ["bad blood"],
     "also": [["healthcare", "health care", "medical", "medicine", "hospital", "nursing", "clinic"], JOB_NOUN],
     "answers": ["Plenty of healthcare jobs involve no blood at all: medical billing and coding, health information "
                 "technician, medical receptionist or office manager, pharmacy technician, physical or occupational "
                 "therapy aide, radiology tech, dietitian, speech-language pathologist, mental health counselor, or "
                 "health IT. Billing and coding or pharmacy tech certificates take a year or less."]},
    {"id": "work.restaurant.rush",
     "any": ["lunch rush", "dinner rush", "breakfast rush", "brunch rush", "the rush", "busy shift", "busy shifts",
             "slammed", "in the weeds", "overwhelm*", "stay calm", "staying calm", "so many tables",
             "too many tables"],
     "also": [["server", "waiter", "waitress", "waiting tables", "wait tables", "waiting on tables", "diner",
               "bartender", "barista", "line cook", "busser", "hostess", "restaurant job", "serving tables"]],
     "not": ["eat at", "eating at", "dinner at", "reservation", "order food", "as a customer"],
     "answers": ["Write every order down and read it back, never walk the floor empty-handed, and greet new tables "
                 "right away, even with 'I'll be right with you'. Work in a set order (greet, drinks, take orders, "
                 "run food, check back, clear) and ask a coworker for help before you're buried. A slow breath "
                 "between tables helps, and most new servers find the rush gets easier within a few weeks."]},
    {"id": "work.customer_service.angry_callers",
     "any": ["angry caller*", "angry customer*", "rude customer*", "upset customer*", "irate", "yelling customer*",
             "customers yell", "callers yell", "difficult customer*", "difficult caller*", "abusive caller*",
             "screaming customer*", "customers who yell", "people yelling at me"],
     "also": [["calm", "handle", "deal", "rattle*", "stress*", "upset", "cope", "respond", "manage", "shake",
               "personally", "stay"]],
     "answers": ["Let them vent without interrupting, then repeat back what you heard and acknowledge it: 'I'm sorry "
                 "this happened, let's sort it out.' Keep your voice slow and low, talk about what you can do rather "
                 "than what you can't, and end with a clear next step. The anger is about the problem, not you, so "
                 "take a slow breath or a short pause between tough calls."]},
    {"id": "work.boundaries.boss_after_hours",
     "any": ["after hours", "late at night", "at night", "on weekends", "weekends", "evenings", "off hours",
             "outside work hours", "outside of work hours", "outside working hours", "my day off", "days off",
             "on vacation", "texting me", "texts me", "messaging me", "calling me", "calls me", "emails me"],
     "also": [["boss*", "manager*", "supervisor*", "team lead*"],
              ["tell", "say", "politely", "ask", "let him know", "let her know", "let them know", "boundary",
               "boundaries", "stop", "not reply", "not respond", "reply", "respond", "answer"]],
     "not": FAMILY + ["ex", "my ex"],
     "answers": ["Raise it once, calmly, in a quick chat rather than in a late-night reply: 'I want to be fully "
                 "focused during the day, so I switch my phone off after 7; if something's truly urgent, please "
                 "call.' Then follow through by replying first thing the next morning, and agree together on what "
                 "counts as urgent. Most bosses simply haven't thought about it and respect a clear, friendly "
                 "boundary."]},
    {"id": "work.careers.too_old_to_switch",
     "any": ["too old", "at 30", "at 35", "at 40", "at 45", "at 50", "at 55", "in my 30s", "in my 40s", "in my 50s",
             "in my thirties", "in my forties", "in my fifties", "is it realistic", "realistic to", "too late",
             "late to switch", "late to change", "my age", "at my age"],
     "also": [["change careers", "career change", "switch careers", "switching careers", "change my career",
               "changing careers", "new career", "switch into", "switching into", "break into", "start over",
               "start a new career", "switch fields", "change fields"]],
     "not": ["college", "university", "school", "degree", "kids", "baby", "marathon", "learn piano",
             "learn guitar", "instrument"],
     "answers": ["Yes, it's very realistic: plenty of people change careers in their 30s, 40s and beyond, and "
                 "employers value the work habits and people skills you already have. Pick a target role that uses "
                 "your experience, like a manager moving into project management, operations or customer success, "
                 "fill the gaps with a certificate or short course, and try a small project or freelance gig before "
                 "you leap."]},
    {"id": "work.jobs.cnc_operator",
     "any": ["cnc", "cnc machine", "cnc operator", "cnc machinist", "cnc machine operator", "machine operator",
             "machinist"],
     "also": [["involve", "involves", "day to day", "do all day", "what does", "what do", "duties",
               "responsibilities", "expect", "typical day", "what is it like", "role", "job", "doing all day",
               "be doing", "will i do", "what will i"]],
     "not": ["machine learning", "slot machine", "washing machine", "coffee machine", "sewing machine"],
     "answers": ["A CNC machine operator runs computer-controlled machines that cut, drill and shape metal or plastic "
                 "parts. A typical day means loading material, starting and watching programmed runs, measuring "
                 "finished parts with calipers and gauges to check they're within tolerance, swapping worn tools and "
                 "keeping the machine clean. Most learn on the job, and many move up to setup or CNC programmer "
                 "roles."]},
]
