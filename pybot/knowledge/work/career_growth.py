"""Work: growing a career and shaping how you work. Personal branding, career coaches, networking
at events, going back to school as a working adult, internships, and choosing how much to work:
overtime, seasonal jobs, part-time pros and cons, a four-day week, a freelancer's own schedule.

Finding a mentor, LinkedIn profiles and general networking are in job_search.py and careers.py;
schedule facts (what full-time means, flexible setups) are in schedules.py."""

from ._people import FAMILY, SCHOOL, SPORT

WORTH = ["worth it", "worth the", "should i", "good idea", "pros and cons", "pros", "cons", "advantages",
         "disadvantages", "benefits", "downsides", "drawbacks", "is it okay", "is it ok", "is it bad", "too much"]

ENTRIES = [
    {"id": "work.career.personal_brand",
     "any": ["personal brand*", "brand myself", "branding myself", "professional brand", "professional image",
             "online presence", "professional reputation", "known in my field", "known in my industry",
             "thought leader*", "build my reputation"],
     "not": FAMILY + ["business logo", "my bakery", "my shop", "my store", "my product*", "my company's brand",
                      "clothing brand", "fashion brand", "influencer", "followers", "business", "restaurant", "website",
                      "my brand's", "etsy", "small business", "business's", "company's", "shop's", "store's"],
     "weight": 0.05,
     "answers": ["Decide what you want to be known for in one sentence, then show it consistently: a clear LinkedIn "
                 "headline and photo, a short summary of your results, and a post or comment on your field every "
                 "week or two. Offline, deliver reliably, speak up at meetings or events and help people generously; "
                 "reputation travels faster than any profile. What field are you in?"]},
    {"id": "work.career.coach",
     "any": ["career coach*", "career counselor*", "career counsellor*", "career advisor*", "career adviser*",
             "job coach*", "career coaching", "career counseling", "career counselling"],
     "not": FAMILY + ["become a career coach", "becoming a career coach", "school counselor", "guidance counselor"],
     "weight": 0.2,  # "counselor" also picks the mental-health topic
     "answers": ["A career coach helps you plan your next move: clarifying goals, sharpening your resume and interview "
                 "answers, and keeping you on track through a job search or career change. It's most worth it when "
                 "you're stuck on a big decision; most charge about $100 to $300 a session, and your college's career "
                 "office or a mentor can be free alternatives. What would you want help with?"]},
    {"id": "work.career.networking_events",
     "any": ["networking event*", "network at", "networking at", "conference*", "trade show*", "industry event*",
             "meetup*", "mixer*", "professional event*", "work event*", "business event*"],
     "also": [["network*", "meet people", "meeting people", "make connections", "making connections", "talk to people",
               "talking to people", "introduce myself", "make contacts", "small talk", "what do i say", "what should i say",
               "approach people", "work the room", "tips", "advice"]],
     "not": FAMILY + SCHOOL + ["parent teacher", "conference call*", "video conference*", "press conference",
                               "job fair", "career fair", "wifi", "router", "home network", "social network*",
                               "present at", "presenting at", "presentation*", "speak at", "speaking at", "give a talk",
                               "giving a talk", "poster", "pack", "packing", "wear", "outfit"],
     "weight": 0.1,
     "answers": ["Set a small goal, like three real conversations, and arrive early when groups are smaller and easier "
                 "to join. Open with an easy question ('What brings you here?' or 'What did you think of the last "
                 "talk?'), listen more than you pitch, and connect on LinkedIn within a day with a note about what "
                 "you discussed. Is it an event in your own field?"]},
    {"id": "work.career.continuing_education",
     "any": ["continuing education", "go back to school", "going back to school", "back to school as an adult",
             "return to school", "returning to school", "further education", "adult education", "night classes",
             "evening classes", "part time degree", "online degree", "degree while working", "study while working",
             "studying while working", "school while working", "classes while working", "mba", "master's degree",
             "masters degree", "graduate degree"],
     "also": [["career", "job", "at work", "for work", "full time", "working adult*", "advance", "promotion", "raise",
               "employer", "adults", "adult",
               "worth it", "options", "at my age", "in my 30s", "in my 40s", "in my 50s", "while working"]],
     "not": FAMILY + ["my son", "my daughter", "my kid", "kids", "back to school shopping", "back to school supplies",
                      "school supplies", "first day of school", "high school student", "teacher"],
     "weight": 0.1,
     "answers": ["It pays off most when it's tied to a specific goal, like a license, a promotion or a career change, "
                 "and many employers help through tuition reimbursement, so ask HR first. Options that fit around a "
                 "job include online certificates on Coursera or edX, community college evening or online classes, "
                 "professional certifications and part-time online degrees. What field are you thinking about?"]},
    {"id": "work.career.internship_tips",
     "any": ["intern", "interns", "internship", "internships", "co op", "work placement"],
     "also": [["good impression", "impress", "stand out", "succeed", "do well", "make the most", "most out of",
               "tips", "advice", "expect", "first day", "get hired", "full time offer", "return offer", "job offer",
               "turn it into", "how should i act", "what should i do"]],
     "not": FAMILY + ["find an internship", "finding an internship", "get an internship", "getting an internship",
                      "apply for", "applying for", "land an internship", "unpaid", "paid internship*",
                      "hire an intern", "hiring an intern", "my intern", "our intern*", "interns at my", "interview*",
                      "resume*", "cover letter*", "wear", "dress"],
     "weight": 0.1,
     "answers": ["Treat it like a real job: show up a little early, take notes, meet your deadlines and ask questions "
                 "once you've tried to work things out yourself. Ask for feedback halfway through, meet people beyond "
                 "your team with short coffee chats, and keep a list of what you worked on for your resume; that's how "
                 "internships turn into job offers. What field is your internship in?"]},
    {"id": "work.schedule.overtime_worth",
     "any": ["overtime", "extra hours", "extra shifts", "work more hours", "working more hours", "longer hours"],
     "also": [WORTH],
     "not": SPORT + FAMILY + ["how is overtime paid", "overtime pay rules", "overtime law*", "time and a half mean"],
     "weight": 0.1,
     "answers": ["It can be worth it in short bursts, especially if you're hourly and get time and a half, but regular "
                 "overtime adds up to tiredness, more mistakes and less life outside work. Decide what the extra money "
                 "or goodwill is for, set a weekly limit, and watch for poor sleep or irritability. Are you paid "
                 "hourly or salaried?"]},
    {"id": "work.jobs.seasonal",
     "any": ["seasonal job*", "seasonal work", "seasonal employment", "seasonal position*", "holiday job*",
             "christmas job*", "winter job*", "holiday season job*", "temporary holiday work", "seasonal hiring"],
     "not": SCHOOL + ["summer job*", "teen*", "student*"],
     "weight": 0.2,  # "holiday" and "winter" also pick travel entries
     "answers": ["Popular seasonal jobs are holiday retail and warehouse work, delivery driving, ski resort and "
                 "mountain jobs in winter, summer camp counselor, lifeguard, park and tourism roles, farm and harvest "
                 "work, and tax-season preparer. Big retailers and shippers like Amazon, UPS and Target start hiring "
                 "for the holidays in September or October. Which season are you looking at?"]},
    {"id": "work.schedule.part_time_pros_cons",
     "any": ["part time", "working part time", "go part time", "going part time", "part time job", "part time work"],
     "also": [WORTH],
     "not": SCHOOL + ["student*", "teen*", "how many hours", "what counts as", "what is considered", "full time vs",
                      "versus full time", "or full time", "and full time", "get benefits", "offer benefits",
                      "have benefits", "health insurance", "benefits like", "eligible", "qualify", "pto", "401k"],
     "weight": 0.1,
     "answers": ["Part-time work gives you more free time and flexibility for family, study or a side project, and "
                 "less risk of burnout. The trade-offs are lower pay, often fewer benefits like health insurance or "
                 "paid time off, and sometimes slower promotion. Is it to make room for something else, like study "
                 "or family?"]},
    {"id": "work.schedule.part_time_benefits",
     "any": ["part time", "part timer*", "part time job*", "part time work", "part time employee*"],
     "also": [["benefits", "health insurance", "insurance", "paid time off", "pto", "401k", "retirement plan*",
               "sick leave", "sick days", "vacation days", "paid vacation", "perks"]],
     "not": SCHOOL + ["student*", "teen*", "pros and cons", "advantages", "disadvantages", "benefits of working part",
                      "benefits of part", "downsides", "worth it"],
     "weight": 0.15,
     "answers": ["Some do, but usually fewer than full-time jobs: in the US, larger employers only have to offer health "
                 "insurance to people averaging 30 or more hours a week, so part-timers often get paid sick leave or a "
                 "401(k) at most. Companies like Starbucks, Costco and UPS are known for benefits that include "
                 "part-time staff. What kind of part-time work are you looking at?"]},
    {"id": "work.schedule.four_day_week",
     "any": ["four day work week", "four day week", "4 day work week", "4 day week", "four day workweek",
             "4 day workweek", "compressed work week", "compressed workweek", "compressed schedule", "four 10 hour days",
             "4 10 hour days", "four tens", "32 hour week", "32 hour work week"],
     "not": FAMILY + SCHOOL,
     "weight": 0.15,
     "answers": ["A four-day week usually means either four 10-hour days (a compressed week) or a true 32-hour week. "
                 "Trials in the UK and elsewhere found less burnout, better sleep and similar output, plus a full extra "
                 "day for errands and family; the downsides are long days and harder coverage for customer-facing "
                 "teams. Is your employer offering it?"]},
    {"id": "work.schedule.freelance_hours",
     "any": ["set my own schedule", "set my own hours", "my own schedule", "my own hours", "own boss", "schedule my day",
             "structure my day", "structure my week", "manage my time", "plan my week", "routine"],
     "also": [["freelanc*", "self employed", "contractor", "gig work", "gig worker", "my own business",
               "work for myself", "working for myself", "solopreneur", "consultant", "consulting"]],
     "not": FAMILY + SCHOOL + ["taxes", "tax", "insurance", "rates", "charge", "pricing", "find clients", "get clients"],
     "weight": 0.1,
     "answers": ["Treat it like a job with flexible edges: pick core hours when clients can reach you, block your most "
                 "focused time for paid work, and batch admin like invoicing and email into one or two slots a week. "
                 "Track your hours for a month to see where the time goes, and keep a firm end time so work doesn't "
                 "swallow your evenings. What kind of freelance work do you do?"]},
]
