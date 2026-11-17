"""Work: raises, promotions, benefits, paid time off, and leaving a job.

"raise" is usually a verb (raise kids, raise money), so only noun phrases trigger the raise
entry. "promotion" can mean marketing, so the promotion entry needs a job context and excludes
promo codes and promoting a business. "benefits of walking to work" is not about job benefits."""

ENTRIES = [
    {"id": "work.pay.raise",
     "any": ["a raise", "pay raise", "salary raise", "salary increase", "pay increase", "pay rise", "raise in pay",
             "raise in salary", "ask for more money", "asking for more money", "get paid more", "higher salary",
             "higher pay", "more pay", "wage increase", "cost of living raise", "merit increase"],
     "not": ["raise kids", "raise children", "raise money", "raise a puppy", "fundraiser", "fundraising",
             "raise awareness", "raise chickens", "raised bed", "raised beds", "garden", "negotiate", "negotiating",
             "job offer"],
     "answers": ["Look up what your role pays locally on Glassdoor, Payscale or LinkedIn Salary, then ask your manager "
                 "for a meeting, ideally after a big win or a few weeks before reviews. Bring a short list of results "
                 "with numbers, ask for a specific figure (3 to 5% is typical, 10% or more if your job has grown), "
                 "and if the answer is no, ask what it would take and when you can revisit it."]},
    {"id": "work.pay.promotion",
     "any": ["promotion", "promotions", "promoted", "promote me", "get promoted", "be promoted"],
     "also": [["job", "work", "boss", "manager", "career", "position", "role", "company", "earn", "deserve",
               "ask for", "get a", "get promoted", "be promoted", "next level", "senior", "supervisor", "team lead",
               "management", "coworker", "coworkers", "colleague", "employee", "employees", "passed over",
               "got promoted", "how do i", "how can i"]],
     "not": ["sales promotion", "promotion code", "promo", "promotional", "advertising", "advertise", "marketing",
             "my business", "my bakery", "my shop", "my store", "my event", "my band", "my book", "self promotion",
             "promote my", "health promotion", "chess", "pawn", "relegation", "league", "soccer", "football",
             "congratulations"],
     "answers": ["Make your work visible and ask for it directly: tell your manager you want to grow into the next role "
                 "and ask what you'd need to show to get there, then check in on that every few months. Take on work "
                 "at the next level, like leading a project or training new people, and keep a list of results you "
                 "can point to at review time."]},
    {"id": "work.pay.benefits",
     "any": ["benefits package", "benefit package", "employee benefits", "job benefits", "employment benefits",
             "work benefits", "company benefits", "fringe benefits", "job perks", "work perks", "employee perks",
             "benefits should i look for", "benefits to look for", "benefits does the job", "benefits do employers"],
     "answers": ["Beyond salary, the benefits that matter most are health insurance (check the premium and "
                 "deductible), a retirement plan with an employer match like a 401(k), and paid time off. Other "
                 "perks worth comparing are remote or flexible hours, parental leave, tuition help and bonuses."]},
    {"id": "work.pay.retirement_match",
     "any": ["401k", "401 k", "403b", "403 b", "employer match", "retirement plan", "company match"],
     "also": [["job", "employer", "work", "company", "match", "matching", "contribute", "contribution", "sign up",
               "enroll", "should i"]],
     "answers": ["If your employer offers a 401(k) match, contribute at least enough to get the full match, since it's "
                 "free money; a common formula is 50% of what you put in, up to 6% of your salary. A low-cost "
                 "target-date fund is a simple default if you don't want to pick investments, and raising your "
                 "contribution by 1% a year adds up."]},
    {"id": "work.pay.vacation_days",
     "any": ["vacation days", "paid vacation", "paid time off", "pto", "vacation time", "annual leave",
             "holiday allowance", "days off a year", "vacation a year", "how many vacation", "how much vacation",
             "how much pto", "weeks of vacation", "days of vacation", "paid holidays"],
     "weight": 0.05,
     "also": [["how many", "how much", "typical", "average", "normal", "standard", "usually get", "entitled",
               "most people get", "do people get", "should i get"]],
     "answers": ["In the US, most full-time employees get about 10 to 15 paid vacation days a year at first, rising "
                 "with seniority, plus around 6 to 11 paid holidays, though no law requires paid vacation. The EU "
                 "guarantees at least four weeks of paid leave, and the UK 5.6 weeks including bank holidays."]},
    {"id": "work.pay.ask_time_off",
     "any": ["time off", "day off", "days off", "vacation days", "pto", "paid time off", "vacation time",
             "a vacation", "leave of absence", "personal day"],
     "also": [["ask", "asking", "request", "requesting", "approve", "approved", "approval"],
              ["work", "job", "boss", "manager", "employer", "supervisor", "pto", "paid time off", "vacation days"]],
     "not": ["kids", "school", "teacher", "college", "how many", "typical", "average", "resume", "cv", "gap"],
     "answers": ["Ask as early as you can, a few weeks ahead for a vacation, and check your team's calendar first. "
                 "Put the request in writing or in your HR system with the exact dates, mention how your work will be "
                 "covered while you're out, and avoid the team's busiest weeks when possible."]},
    {"id": "work.pay.paycheck",
     "any": ["paycheck", "paychecks", "pay stub", "paystub", "pay stubs", "payslip", "pay slip", "take home pay",
             "net pay", "gross pay", "withholding", "w 4", "w4"],
     "also": [["deduction", "deductions", "taken out", "taxes", "tax", "smaller", "less than", "lower", "why",
               "what is", "understand", "read", "mean", "gross", "net", "difference"]],
     "answers": ["Gross pay is what you earn before deductions, and net or take-home pay is what lands in your account. "
                 "In the US the usual deductions are federal and state income tax, Social Security (6.2%) and "
                 "Medicare (1.45%), plus health insurance premiums and retirement contributions like a 401(k); your "
                 "W-4 form sets how much income tax is withheld."]},
    {"id": "work.pay.performance_review",
     "any": ["performance review", "performance reviews", "annual review", "performance evaluation",
             "performance appraisal", "self evaluation", "self review", "self assessment", "yearly review",
             "review with my boss", "review with my manager", "end of year review"],
     "also": [["prepare", "preparing", "prep", "ready", "tips", "how do i", "how should i", "what should i", "write",
               "writing", "go well", "nervous", "say", "bring", "coming up", "next week", "tomorrow"]],
     "answers": ["Before the meeting, list your main results since the last review, with numbers where you can, plus "
                 "one or two things you'd like to improve or learn. Reread last year's goals, bring questions about "
                 "what success looks like next year, and if you're hoping for a raise or promotion, say so clearly "
                 "and ask what it would take."]},
    {"id": "work.leave.resign",
     "any": ["quit my job", "quitting my job", "quit a job", "quit your job", "resign", "resigning", "resignation",
             "two weeks notice", "2 weeks notice", "put in my notice", "hand in my notice", "give notice",
             "giving notice", "give my notice", "leave my job", "leaving my job", "leave a job", "leaving a job",
             "resignation letter", "letter of resignation", "quit politely", "tell my boss i am leaving",
             "tell my boss i am quitting"],
     "not": ["should i quit", "should i leave", "thinking about quitting", "thinking of quitting", "want to quit",
             "hate my job", "considering quitting", "smoking", "smoke", "sugar", "caffeine", "drinking"],
     "answers": ["Tell your manager first, in person or on a call, then follow up with a short resignation letter "
                 "that gives your last day, usually two weeks out, and thanks them for the opportunity. Offer to help "
                 "hand over your work, stay positive through your last weeks, and ideally have your next job lined up "
                 "before you go."]},
    {"id": "work.leave.should_i_quit",
     "any": ["should i quit", "should i leave my job", "thinking about quitting", "thinking of quitting",
             "want to quit my job", "hate my job", "considering quitting", "time to quit", "time to leave my job",
             "quit my job", "quitting my job", "leave my job", "leaving my job"],
     "also": [["should i", "thinking", "considering", "want to", "hate", "unhappy", "miserable", "time to", "worth",
               "good idea", "bad idea"]],
     "not": ["smoking", "smoke", "sugar", "caffeine", "drinking", "how do i resign", "two weeks notice",
             "resignation letter"],
     "answers": ["Before deciding, pin down what's wrong: the work itself, your manager, the pay, or burnout, since "
                 "some of those can be fixed with a frank talk, a transfer or some time off. If it's the job itself, "
                 "start looking while you're still employed, save three to six months of expenses if you can, and "
                 "leave on good terms."]},
]
