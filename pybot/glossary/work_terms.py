"""Workplace terms: pay and benefits, hiring and leaving, unions, meetings and kinds of employment
("what is a sabbatical?", "what does at-will employment mean?", "my offer mentions a signing
bonus, what's that?"). Each definition answers in its first sentence and adds one concrete example
or number. Schedule terms (shifts, flextime, on call) are in work_schedules.py, parental leave in
family.py and job titles in jobs.py; how-to advice on these topics is in pybot/knowledge/work/."""

# Words that put an ambiguous term ("union", "strike", "bonus", "cobra") in a job setting.
_WORK = ["work", "working", "job", "jobs", "employer", "employers", "employee", "employees", "workers", "worker",
         "workplace", "company", "boss", "manager", "career", "coworkers", "staff", "hr", "salary", "pay", "paid",
         "paycheck", "office", "hired", "quit", "quitting"]

TERMS = [
    # Schedules and ways of working
    {"term": "hot desking", "aka": ["hot desk", "hot desks", "desk sharing", "hoteling", "desk hoteling"],
     "def": "Hot desking means nobody has an assigned desk: you take any free desk each day, often booking it "
            "in an app, and keep your things in a locker. Companies use it to save space when many people work "
            "hybrid or remote."},
    {"term": "nine to five", "aka": ["9 to 5", "nine to five job", "9 to 5 job", "nine to fiver"],
     "def": "A nine-to-five is a standard full-time job worked roughly 9 a.m. to 5 p.m., Monday to Friday, about "
            "40 hours a week. People also use it to mean any steady salaried job, as opposed to freelancing or "
            "shift work."},
    {"term": "day job",
     "def": "A day job is the regular job that pays your bills while you pursue something else on the side, like "
            "acting, music or a small business. 'Don't quit your day job' is a joking way of saying a hobby isn't "
            "paying yet."},
    {"term": "moonlighting", "aka": ["moonlighter", "moonlighters"],
          "def": "Moonlighting means working a second job in the evenings or on weekends on top of your main one, like "
            "an accountant who also drives for Uber. Check your contract first, since some employers limit it, "
            "especially work for a competitor."},
    {"term": "contract job", "aka": ["contract position", "contract role", "contract work", "contract jobs",
                                     "contract employee", "contract worker"],
     "def": "A contract job is work for a set period or project, like six months building a company's website, "
            "that ends when the contract does unless it's renewed. Contract roles often pay a higher hourly rate "
            "but usually come without benefits or paid time off."},
    {"term": "independent contractor", "aka": ["independent contractors", "1099 contractor", "self employed contractor",
                                               "freelance contractor"],
     "def": "An independent contractor is self-employed and works for clients under a contract rather than as an "
            "employee, like a freelance designer or a rideshare driver. You set your own hours and methods, but you "
            "pay your own taxes and get no employer benefits; in the US clients report your pay on a 1099."},
    {"term": "contractor", "sense": ["working", "employee", "employees", "1099", "w2", "taxes", "benefits",
                                     "staff", "company", "hired", "job", "jobs", "agency", "freelance"],
     "def": "Working as a contractor means you're hired for a project or set period instead of as a regular "
            "employee, either self-employed or through an agency. You often earn a higher hourly rate, but you "
            "usually get no benefits or paid time off, and as an independent contractor you handle your own "
            "taxes."},
    {"term": "temp to hire", "aka": ["temp to perm", "contract to hire", "temp to hire job", "temp to hire position"],
     "def": "A temp-to-hire job starts as a temporary position, often through a staffing agency, for a trial of "
            "about three to six months, after which the company can hire you permanently. It lets both sides test "
            "the fit before committing."},
    {"term": "salaried employee", "aka": ["salaried job", "salaried position", "salaried worker", "salaried role",
                                          "salary job", "salaried"],
     "def": "A salaried employee earns a fixed yearly amount, like $60,000 paid in equal installments, however many "
            "hours they work in a given week, and usually gets benefits. In the US many salaried staff are exempt "
            "from overtime pay."},
    {"term": "hourly employee", "aka": ["hourly job", "hourly worker", "hourly position", "hourly role",
                                        "hourly pay"],
     "def": "An hourly employee is paid for each hour worked, like $18 an hour, so a longer week means a bigger "
            "paycheck. In the US hours over 40 a week must be paid at one and a half times the usual rate."},
    {"term": "exempt employee", "aka": ["exempt employees", "exempt status", "exempt position", "exempt job",
                                        "exempt and non exempt", "non exempt employee", "non exempt",
                                        "exempt vs non exempt", "exempt worker"],
     "def": "An exempt employee is a salaried worker who is exempt from US overtime rules, so there's no "
            "time-and-a-half for hours over 40; most managers and professionals are exempt. Non-exempt employees, "
            "usually hourly, must be paid overtime."},
    {"term": "at will employment", "aka": ["at will", "employment at will", "at will employee", "at will job",
                                           "at will state"],
     "def": "At-will employment, the rule in every US state except Montana, means you or your employer can end "
            "the job at any time, for any legal reason or none, without notice. It still doesn't allow firing "
            "someone for discrimination or for reporting a problem."},

    # Pay, benefits and leave
    {"term": "hazard pay", "aka": ["danger pay", "hazardous duty pay", "hazard bonus"],
     "def": "Hazard pay is extra money for work that involves danger or serious hardship, like firefighting or "
            "handling toxic chemicals. US federal employees, for example, can get up to 25 percent extra for "
            "hazardous duty."},
    {"term": "per diem", "aka": ["per diem pay", "per diem allowance", "per diem job", "per diem rate"],
     "def": "Per diem is Latin for 'per day'. At work it usually means a daily allowance for meals and expenses "
            "when you travel for your job, like $60 a day, or a per diem job where you're paid by the day and "
            "called in as needed, common for nurses."},
    {"term": "signing bonus", "aka": ["sign on bonus", "hiring bonus", "signing bonuses", "sign on bonuses"],
     "def": "A signing bonus is a one-time payment a company offers to get you to accept a job, often a few "
            "thousand dollars, paid with an early paycheck. Many come with a clawback, so you repay it if you "
            "leave within a year."},
    {"term": "bonus", "sense": _WORK + ["annual", "yearly", "performance", "holiday", "christmas", "raise", "referral"],
     "def": "A work bonus is extra pay on top of your regular wage, usually for good performance, hitting company "
            "targets or the holidays, often paid once a year as a lump sum, like 5 to 10 percent of salary. "
            "Signing and referral bonuses are common too."},
    {"term": "commission", "sense": ["sales", "salary", "job", "jobs", "pay", "paid", "earn", "base", "selling",
                                     "salesperson", "realtor", "agent", "agents", "work"],
     "def": "A commission is pay based on what you sell, usually a percentage of each sale, like a real estate "
            "agent earning a share of the sale price. Many sales jobs pay a base salary plus commission, while "
            "commission-only jobs pay nothing unless you sell."},
    {"term": "cost of living adjustment", "aka": ["cola", "cost of living raise", "cost of living increase",
                                                  "cost of living adjustments"],
     # Only "cola" needs these; the long names are unique.
     "sense": ["pay", "salary", "raise", "inflation", "wages", "wage", "benefits", "pension", "social", "security",
               "work", "job", "employer", "union"],
     "def": "A cost-of-living adjustment (COLA) is a pay or benefit increase meant to keep up with inflation, "
            "usually a few percent a year, so your money buys about the same as before. Social Security gets one "
            "every year, and it isn't a reward for performance, so a merit raise comes on top."},
    {"term": "living wage", "aka": ["living wages"],
     "def": "A living wage is the hourly pay a worker needs to cover basics like rent, food, transport and "
            "childcare where they live, which is usually well above the legal minimum wage. MIT's Living Wage "
            "Calculator estimates it for every US county."},
    {"term": "stock options", "aka": ["employee stock options", "stock option", "equity compensation"],
     "def": "Stock options give an employee the right to buy company shares later at a fixed price set now, "
            "usually after a vesting period of about four years. If the share price rises above that price, you "
            "can buy low and profit; they're common at startups and tech companies."},
    {"term": "vesting", "aka": ["vesting schedule", "vesting period", "vested", "fully vested"],
     "def": "Vesting means you earn full ownership of a benefit, like stock options or your employer's 401(k) "
            "match, gradually over time. A typical schedule is four years with a one-year cliff, so you get "
            "nothing if you leave in year one and the rest builds up monthly after that."},
    {"term": "payroll", "aka": ["payroll department"],
     "def": "Payroll is how a company pays its employees: working out each person's wages, taking out taxes and "
            "deductions, and sending paychecks or direct deposits every week, two weeks or month. A payroll team "
            "or a service like ADP or Gusto handles it."},
    {"term": "w 2", "aka": ["w2", "w 2 form", "w2 form", "form w 2", "form w2"],
     "def": "A W-2 is the US tax form your employer must send you by January 31 each year, showing what you "
            "earned and how much federal, state, Social Security and Medicare tax was withheld. You need it to file "
            "your tax return."},
    {"term": "1099", "aka": ["1099 form", "form 1099", "1099 nec", "1099 job", "1099 employee", "1099 worker"],
     "def": "A 1099 is the US tax form that reports pay you earned as a freelancer or independent contractor "
            "instead of an employee. No tax is taken out, so you pay income and self-employment tax yourself, "
            "usually in quarterly estimated payments."},
    {"term": "workers compensation", "aka": ["workers comp", "worker compensation", "workman comp", "workmans comp",
                                             "workers compensation insurance", "workman compensation",
                                             "workmens comp", "workman's comp", "worker's comp",
                                             "workmen's comp", "workman's compensation", "worker's compensation"],
     "def": "Workers' compensation is insurance your employer carries that pays your medical bills and part of "
            "your lost wages, often about two-thirds, if you're hurt or get sick because of your job. Report any "
            "injury to your supervisor right away, since there are deadlines."},
    {"term": "unemployment benefits", "aka": ["unemployment insurance", "unemployment benefit", "unemployment pay",
                                              "unemployment checks", "unemployment compensation"],
     "def": "Unemployment benefits are weekly payments for people who lose their job through no fault of their "
            "own, like a layoff, while they look for work. In the US you apply through your state's unemployment "
            "office, and payments usually replace about 40 to 50 percent of your old wages for up to 26 weeks."},
    {"term": "sabbatical", "aka": ["sabbaticals", "sabbatical leave", "career break"],
     "def": "A sabbatical is an extended break from work, from a month to a year, taken to rest, travel, study or "
            "work on a personal project while keeping your job. It's traditional for professors, and some "
            "companies offer a paid one after five to seven years of service."},
    {"term": "hsa", "aka": ["health savings account", "health savings accounts"],
     "def": "A health savings account (HSA) lets you save money tax-free for medical costs if you have a "
            "high-deductible health plan. You and your employer can add a few thousand dollars a year, the money "
            "rolls over every year, and it can even be invested."},
    {"term": "fsa", "aka": ["flexible spending account", "flexible spending accounts"],
     "def": "A flexible spending account (FSA) is a work benefit that lets you set aside part of your paycheck "
            "before tax for medical costs like copays, glasses or prescriptions, up to about $3,300 a year. Most of "
            "it must be used by the end of the plan year, or you lose it."},
    {"term": "cobra", "aka": ["cobra coverage", "cobra insurance", "cobra health insurance", "cobra plan",
                           "cobra benefits", "cobra continuation coverage"],
     "sense": ["insurance", "health", "coverage", "benefits", "quit", "plan", "job", "employer",
                                "work", "premium", "premiums"],
     "def": "COBRA is a US law that lets you keep your employer's health insurance, usually for 18 months, after "
            "you leave or lose your job. You pay the full premium yourself plus up to 2 percent, often several "
            "hundred dollars a month, and you have 60 days to sign up."},
    {"term": "open enrollment", "aka": ["open enrollment period", "benefits enrollment"],
     "def": "Open enrollment is the yearly window, usually a few weeks in the fall, when you can sign up for or "
            "change your health insurance and other work benefits. Outside it you can only change plans after a "
            "life event like marriage, a move or a new baby."},
    {"term": "stipend", "aka": ["stipends"],
     "def": "A stipend is a fixed sum paid to cover living costs rather than a full wage, common for interns, "
            "graduate students, volunteers and trainees, like $500 a month for a summer internship. It usually "
            "isn't tied to the hours you work."},

    # Hiring, leaving and moving up
    {"term": "job description", "aka": ["job descriptions", "position description", "role description"],
     "def": "A job description explains a role: its title, main duties, required skills and qualifications, who "
            "it reports to, and often the pay range and location. Employers use it in job ads, and it's what you "
            "tailor your resume and cover letter to."},
    {"term": "job posting", "aka": ["job listing", "job ad", "job advert", "job advertisement", "job postings",
                                    "job listings", "job opening", "job openings"],
     "def": "A job posting is the ad an employer publishes to fill an opening, listing the title, duties, "
            "qualifications, location and often pay, on sites like Indeed and LinkedIn or the company's careers "
            "page. Many get dozens of applicants in the first week, so apply early."},
    {"term": "job shadowing", "aka": ["job shadow", "job shadows", "shadow day", "job shadowing day",
                                      "shadowing a job", "work shadowing"],
     "def": "Job shadowing means following someone through their workday to see what their job is really like, "
            "usually for a few hours or a day, watching their tasks and asking questions. It's a great way for "
            "students or career changers to test a field before committing."},
    {"term": "externship", "aka": ["externships"],
     "def": "An externship is a short, usually unpaid placement, from a day to a few weeks, where you observe "
            "professionals at work rather than doing the job as an intern would. Medical, law and veterinary "
            "students often do them."},
    {"term": "co op program", "aka": ["co op job", "co op placement", "cooperative education", "co op internship",
                                      "co op programs"],
     "def": "A co-op program lets college students alternate semesters of study with full-time paid work in their "
            "field, so you can graduate with a year or more of experience. Northeastern, Drexel and the University "
            "of Waterloo are known for them."},
    {"term": "background check", "aka": ["background checks", "employment background check",
                                         "pre employment screening"],
     "def": "A background check is a screening employers run before hiring you, usually after an offer, covering "
            "criminal records, past jobs and education and sometimes credit or driving history. It typically takes "
            "three to five business days, and in the US they need your written permission."},
    {"term": "reference check", "aka": ["reference checks", "job references", "professional references",
                                        "work references", "employment references"],
     "def": "A reference check is when an employer contacts the people you've listed, usually two or three former "
            "managers or colleagues, to ask about your work and reliability. It's often the last step before an "
            "offer, so give your references a heads-up."},
    {"term": "applicant tracking system", "aka": ["ats", "applicant tracking systems", "applicant tracking software"],
     "def": "An applicant tracking system (ATS) is software like Workday or Greenhouse that companies use to "
            "collect and sort job applications, often scanning resumes for keywords from the job ad. Use a simple "
            "format and the posting's own wording so yours gets through."},
    {"term": "headhunter", "aka": ["headhunters", "executive recruiter", "executive search"],
     "def": "A headhunter is a recruiter a company pays to find and approach candidates for hard-to-fill or "
            "senior roles, often people who aren't job hunting. The company pays the fee, usually 20 to 25 percent "
            "of the first year's salary, so it's free for you."},
    {"term": "career fair", "aka": ["career fairs", "job fair", "job fairs", "career expo", "hiring fair",
                                    "hiring event"],
     "def": "A career fair, or job fair, is an event where many employers set up booths to meet job seekers, "
            "collect resumes and sometimes interview on the spot, often at colleges, convention centers or online. "
            "Bring copies of your resume and a 30-second introduction."},
    {"term": "relocation package", "aka": ["relocation assistance", "relocation bonus", "relocation benefits"],
     "def": "A relocation package is help an employer gives you to move for a job, like paying for movers, travel "
            "and a month or so of temporary housing, sometimes as a lump sum. It's often negotiable, so ask what's "
            "included before you accept."},
    {"term": "counteroffer", "aka": ["counter offer", "counteroffers", "counter offers"],
     "def": "A counteroffer is a new offer in response to someone else's: when you resign, your employer may "
            "counter with more pay to keep you, and when you get a job offer, your counteroffer asks for a higher "
            "salary or better terms. Back it with market pay data."},
    {"term": "notice period", "aka": ["two weeks notice", "giving notice", "notice periods", "two week notice"],
     "def": "A notice period is the time between telling your employer you're leaving and your last day. In the "
            "US two weeks is the custom, while in the UK and Europe contracts often require one to three months, "
            "so check yours before you resign."},
    {"term": "exit interview", "aka": ["exit interviews"],
     "def": "An exit interview is a meeting with HR or a manager when you leave a job, where they ask why you're "
            "going and what the company could do better. Be honest but constructive, since you may want a "
            "reference later."},
    {"term": "furlough", "aka": ["furloughs", "furloughed"],
     "def": "A furlough is a temporary unpaid leave an employer imposes, usually to save money in a slump, where "
            "you keep your job but stop working, or work fewer days, for a set time. Unlike a layoff, you're "
            "expected back, and in the US you can often claim unemployment meanwhile."},
    {"term": "layoff", "aka": ["layoffs", "lay off", "lay offs", "being laid off"],
     "def": "A layoff is when an employer ends your job for business reasons, like cutting costs or closing a "
            "department, rather than because of your performance. In the US laid-off workers can usually claim "
            "unemployment benefits, and some get severance pay."},
    {"term": "downsizing", "aka": ["corporate downsizing", "rightsizing"],
     "def": "Downsizing is when a company permanently shrinks its workforce to cut costs, through layoffs, early "
            "retirement offers or not replacing people who leave. It usually follows falling sales, a merger or "
            "new automation."},
    {"term": "performance improvement plan", "aka": ["performance improvement plans", "performance plan"],
     "def": "A performance improvement plan (PIP) is a formal written plan from your manager listing where your "
            "work falls short, specific goals and a deadline, usually 30 to 90 days. It's a serious warning that "
            "can end in dismissal, so ask for weekly check-ins and track your progress in writing."},
    {"term": "lateral move", "aka": ["lateral transfer", "sideways move", "lateral career move", "lateral moves"],
     "def": "A lateral move is a job change at about the same level and pay, often to another team or department, "
            "like going from sales to a marketing coordinator role. It builds new skills and contacts that can set "
            "you up for a bigger promotion later."},
    {"term": "demotion", "aka": ["demotions", "demoted"],
     "def": "A demotion is a move to a lower job, with less responsibility and often less pay, because of "
            "performance or a restructuring. Some people ask for one to get a better work-life balance or to leave "
            "a management role they didn't enjoy."},
    {"term": "corporate ladder", "aka": ["career ladder", "climbing the corporate ladder", "climbing the ladder",
                                         "company ladder"],
     "def": "The corporate ladder is the chain of jobs inside a company, from entry level through supervisor, "
            "manager and director up to executive, that people climb through promotions. 'Climbing the ladder' "
            "means moving up it over a career."},
    {"term": "employment gap", "aka": ["gap in employment", "resume gap", "career gap", "employment gaps",
                                       "work gap"],
     "def": "An employment gap is a stretch of months or years without a job between positions on your resume, "
            "for reasons like caring for family, health, study or a layoff. They're common, and a brief honest "
            "line such as 'took a year to care for a parent' is all most employers need."},
    {"term": "tenure",
     # Plain: education_school.py has a sensed entry that wins when school words appear.
     "def": "Tenure means how long you've held a job, like a five-year tenure at a company, and in teaching it's "
            "a permanent post that makes a professor or teacher hard to dismiss without cause, usually granted "
            "after about six years."},
    {"term": "seniority",
     "def": "Seniority is how long you've worked at a company or in a role compared with others. It often decides "
            "pay steps, vacation days, shift choice and who is laid off last, especially in union and government "
            "jobs."},
    {"term": "middle management", "aka": ["middle manager", "middle managers"],
     "def": "Middle management is the layer of managers between frontline supervisors and top executives, like "
            "department heads and regional managers. They turn leadership's plans into day-to-day work and look "
            "after the teams doing it."},
    {"term": "white collar job", "aka": ["white collar", "white collar work", "white collar worker",
                                         "white collar jobs", "white collar workers"],
     "def": "A white-collar job is office, professional or managerial work done mostly at a desk, like accounting, "
            "law, marketing or IT. The name comes from the white dress shirts office workers once wore, in contrast "
            "with blue-collar manual work."},
    {"term": "blue collar job", "aka": ["blue collar", "blue collar work", "blue collar worker", "blue collar jobs",
                                        "blue collar workers"],
     "def": "A blue-collar job is manual or skilled hands-on work, like construction, factory work, mechanics, "
            "plumbing or electrical work, usually paid by the hour. The name comes from the sturdy blue work shirts "
            "these workers often wore."},
    {"term": "skilled trades", "aka": ["skilled trade", "the trades"],
     "def": "Skilled trades are hands-on jobs that take special training, usually an apprenticeship or trade "
            "school instead of a four-year degree, like electrician, plumber, welder, carpenter or HVAC technician. "
            "Many pay well and are in high demand."},

    # Unions and workplace rights
    {"term": "labor union", "aka": ["labour union", "trade union", "labor unions", "trade unions", "workers union",
                                    "labour unions"],
     "def": "A labor union is a group of workers who negotiate with their employer as one, over pay, hours, "
            "benefits and safety, which is called collective bargaining. Members pay dues, and the union backs them "
            "in disputes; teachers, nurses and auto workers are often unionized."},
    {"term": "union", "aka": ["unions"], "sense": _WORK + ["join", "joining", "dues", "labor", "labour",
                                                           "unionize", "unionized", "bargaining"],
     "def": "A union, or labor union, is a group of workers who negotiate with their employer as one, over pay, "
            "hours, benefits and safety. Members pay dues, usually 1 to 2 percent of pay, and the union backs them "
            "in disputes and bargains a contract every few years."},
    {"term": "collective bargaining", "aka": ["collective bargaining agreement", "union contract"],
     "def": "Collective bargaining is when a union negotiates with an employer on behalf of all its workers over "
            "wages, hours, benefits and working conditions. The deal they reach is a written contract, often "
            "lasting three to five years."},
    {"term": "labor strike", "aka": ["workers strike", "union strike", "going on strike", "on strike",
                                     "general strike"],
     "def": "A strike is when workers, usually organized by a union, stop working together to pressure their "
            "employer over pay, benefits or conditions, often picketing outside. In 2023, for example, Hollywood "
            "writers and actors went on strike for months."},
    {"term": "strike", "sense": ["workers", "union", "unions", "employees", "labor", "labour", "picket", "employer",
                                 "wages", "staff", "teachers", "nurses"],
     "def": "A strike is when workers, usually organized by a union, stop working together to pressure their "
            "employer over pay, benefits or conditions, often picketing outside. In 2023, for example, Hollywood "
            "writers and actors went on strike for months."},
    {"term": "glass ceiling",
     "def": "The glass ceiling is an invisible barrier that keeps women and minorities from rising to top jobs "
            "even when they're qualified, through things like biased promotions and a lack of sponsors. For "
            "example, only about one in ten Fortune 500 CEOs is a woman."},
    {"term": "work visa", "aka": ["work permit", "working visa", "employment visa", "work visas", "work permits"],
     "def": "A work visa is a government's permission for a foreigner to take a job in that country, usually tied "
            "to a job offer and a sponsoring employer, like the H-1B in the US or the Skilled Worker visa in the "
            "UK. The employer typically starts the application."},

    # Meetings and goals
    {"term": "stand up meeting", "aka": ["standup meeting", "daily standup", "daily stand up", "daily scrum",
                                         "standup meetings", "stand up meetings"],
     "def": "A stand-up meeting is a short daily team check-in, usually 15 minutes or less, where each person "
            "says what they did yesterday, what they're doing today and anything blocking them. It comes from agile "
            "software teams and is kept short enough to stand through."},
    {"term": "all hands meeting", "aka": ["all hands", "all hands meetings", "company wide meeting"],
     "def": "An all-hands meeting gathers the whole company, in person or online, for updates on results, plans "
            "and big news, usually monthly or quarterly with time for questions. Some companies call it a town "
            "hall."},
    {"term": "360 review", "aka": ["360 degree feedback", "360 feedback", "360 degree review", "360 evaluation",
                                   "360 reviews", "360 performance review"],
     "def": "A 360 review gathers feedback on you from all around: your manager, peers, the people who report to "
            "you and sometimes clients, usually in anonymous surveys, plus your own self-review. It gives a fuller "
            "picture than your manager's view alone."},
    {"term": "okr", "aka": ["okrs", "objectives and key results"],
     "def": "OKRs (objectives and key results) are a goal-setting method: the objective says what you want to "
            "achieve, like 'make onboarding faster', and two to five key results measure it, like 'cut setup from "
            "five days to two'. Google made them famous, and teams usually set them each quarter."},
    {"term": "expense report", "aka": ["expense reports", "expense claim", "expense claims", "expenses report"],
     "def": "An expense report is how you get paid back for money you spent for work, like travel, client meals "
            "or supplies, listing each cost with its receipt. Most companies use apps like Concur or Expensify and "
            "want it filed within about 30 days."},
]
