"""Education and work terms: study techniques, learning platforms, school and exams,
job search, workplace skills and money basics."""

TERMS = [
    # study techniques
    {"term": "elaborative rehearsal",
     "def": "Elaborative rehearsal is a memory technique where you link new information to things you already know, "
            "instead of just repeating it. Asking yourself why something is true, putting it in your own words or "
            "tying a date to a story you remember makes it stick far better than rote repetition."},
    {"term": "maintenance rehearsal", "aka": ["rote rehearsal", "rote learning", "rote memorization"],
     "def": "Maintenance (rote) rehearsal is memorizing by simple repetition, like saying a phone number over and "
            "over. It holds information briefly, but linking ideas to what you already know lasts much longer."},
    {"term": "spaced repetition",
     "def": "Spaced repetition means reviewing material at growing intervals, like after one day, three days, a week "
            "and then a month, right before you'd forget it. Flashcard apps like Anki and Quizlet schedule this for "
            "you, and it beats cramming for long-term memory."},
    {"term": "active recall", "aka": ["retrieval practice"],
     "def": "Active recall means testing yourself by pulling information out of your memory, with flashcards, practice "
            "questions or explaining a topic with your notes closed, instead of just rereading. It's one of the most "
            "effective study methods there is."},
    {"term": "pomodoro technique", "aka": ["pomodoro method", "pomodoro"],
     "def": "The Pomodoro Technique is a time-management method: work with full focus for 25 minutes, take a 5-minute "
            "break, and after four rounds take a longer 15 to 30 minute break. Francesco Cirillo named it after his "
            "tomato-shaped kitchen timer."},
    {"term": "feynman technique",
     "def": "The Feynman Technique is a way to learn something deeply by explaining it in simple words, as if teaching "
            "a child, then going back to fill the gaps wherever you get stuck. It's named after physicist Richard "
            "Feynman."},
    {"term": "sq3r", "aka": ["sq3r method", "sq3r technique", "sq3r reading method"],
     "def": "SQ3R stands for Survey, Question, Read, Recite, Review, a five-step reading method. Skim the chapter "
            "first, turn headings into questions, read to answer them, recite the answers from memory, then review "
            "everything at the end."},
    {"term": "interleaving", "aka": ["interleaved practice"],
     "def": "Interleaving is mixing different topics or types of problems in one study session, instead of doing all "
            "of one kind before moving on. It feels harder but helps you learn to tell problems apart and remember "
            "them longer."},
    {"term": "mnemonic", "aka": ["mnemonic device", "mnemonics"],
     "def": "A mnemonic is a memory trick, like a phrase, rhyme or acronym, that helps you remember information. "
            "\"My Very Educated Mother Just Served Us Nachos\" gives the order of the planets, and ROY G BIV the "
            "colors of the rainbow."},
    {"term": "memory palace", "aka": ["method of loci", "mind palace"],
     "def": "A memory palace (the method of loci) is a technique where you picture a familiar place, like your home, "
            "and place things you need to remember at spots along a route through it. Walking the route in your mind "
            "brings them back in order."},
    {"term": "chunking",
     "def": "Chunking is grouping information into smaller, meaningful units so it's easier to remember, like recalling "
            "a phone number as 555-867-5309 instead of ten separate digits."},
    {"term": "mind map", "aka": ["mind mapping", "concept map"],
     "def": "A mind map is a diagram with the main topic in the center and related ideas branching out, using "
            "keywords, colors and pictures. It's useful for brainstorming, planning essays and seeing how ideas "
            "connect."},
    {"term": "cornell notes", "aka": ["cornell note taking", "cornell method", "cornell note taking method"],
     "def": "Cornell notes divide a page into three parts: a wide column for notes during class, a narrow left column "
            "for questions and keywords added afterward, and a summary box at the bottom. Covering the notes and "
            "answering the cue questions doubles as review."},
    {"term": "flashcards", "aka": ["flashcard", "flash cards", "flash card"], "no_plural": True,
     "def": "Flashcards are cards with a question or term on one side and the answer on the other, used to test "
            "yourself. Saying the answer before you flip, and reviewing the hard ones more often, makes them work "
            "best; Anki and Quizlet are popular apps."},
    {"term": "growth mindset",
     "def": "A growth mindset is the belief that your abilities can improve with effort, good strategies and help from "
            "others, rather than being fixed. Psychologist Carol Dweck found it helps people keep going after "
            "mistakes; saying \"I can't do this yet\" is the idea in a nutshell."},
    {"term": "fixed mindset",
     "def": "A fixed mindset is the belief that intelligence and talent are set at birth and can't really change. It "
            "makes people avoid challenges and give up after setbacks; the opposite is a growth mindset."},
    {"term": "learning style", "aka": ["learning styles"],
     "def": "Learning styles are the idea that people learn best in one mode, visual, auditory, reading or "
            "kinesthetic. Research hasn't backed matching teaching to a style, but mixing words, pictures and hands-on "
            "practice helps everyone."},
    {"term": "critical thinking",
     "def": "Critical thinking is analyzing information carefully before you believe it: asking where it comes from, "
            "what the evidence is, what's missing and whether other explanations fit. Practice by listening to other "
            "viewpoints and listing two or three options before you decide."},
    {"term": "procrastination",
     "def": "Procrastination is putting off tasks you know you should do, usually because they feel boring, hard or "
            "stressful. Breaking work into tiny first steps and setting a timer for 10 minutes are simple ways to get "
            "started."},
    # learning platforms
    {"term": "duolingo",
     "def": "Duolingo is a free language-learning app with short, game-like lessons for over 40 languages, including "
            "Spanish, French, Japanese and Korean. Streaks, points and reminders keep you practicing a few minutes a "
            "day, and a paid Super plan removes ads."},
    {"term": "khan academy",
     "def": "Khan Academy is a free nonprofit learning website with video lessons and practice exercises in math, "
            "science, history, economics, coding and test prep, from kindergarten to college level. Salman Khan "
            "started it in 2008 by making math videos for his cousin."},
    {"term": "coursera",
     "def": "Coursera is an online learning platform offering courses, certificates and even degrees from "
            "universities and companies like Stanford, Yale and Google. Many courses can be audited for free, with a "
            "fee for certificates."},
    {"term": "edx",
     "def": "edX is an online learning platform founded by Harvard and MIT in 2012, offering university courses in "
            "subjects like computer science, business and engineering. Many can be audited free."},
    {"term": "udemy",
     "def": "Udemy is an online marketplace with hundreds of thousands of video courses taught by independent "
            "instructors, on everything from coding and design to cooking and guitar. Courses are bought one at a "
            "time and frequently go on sale."},
    {"term": "skillshare",
     "def": "Skillshare is a subscription learning platform focused on creative and practical skills, like "
            "illustration, photography, video editing and freelancing, taught through short project-based classes."},
    {"term": "babbel",
     "def": "Babbel is a paid language-learning app focused on practical conversation, with short lessons built around "
            "real-life dialogues and grammar tips, in 14 languages."},
    # Not plain "learn": wanting to learn more about the Rosetta Stone means the museum slab.
    {"term": "rosetta stone", "sense": ["language", "languages", "learning", "app", "software", "spanish",
                                        "french", "italian", "german", "japanese", "course", "lessons",
                                        "subscription", "fluent", "duolingo", "babbel"],
     "def": "Rosetta Stone is a language-learning program that teaches through immersion, using pictures and audio in "
            "the target language without translation, with speech recognition to practice pronunciation."},
    {"term": "rosetta stone", "sense": ["egypt", "egyptian", "hieroglyphs", "hieroglyphics", "ancient", "museum",
                                        "history", "discovered", "found", "british", "greek", "slab", "carved",
                                        "decree", "scripts", "champollion", "napoleon", "deciphered", "decoded",
                                        "information", "significance", "artifact", "artefact"],
     "def": "The Rosetta Stone is a stone slab carved in 196 BC with the same decree in three scripts: hieroglyphs, "
            "Demotic and Greek. Found in 1799, it let scholars decode Egyptian hieroglyphs, and it's in the British "
            "Museum."},
    {"term": "quizlet",
     "def": "Quizlet is a study app and website for making and sharing digital flashcards, with games, practice tests "
            "and spaced review modes."},
    {"term": "anki",
     "def": "Anki is a free flashcard app that uses spaced repetition: it shows each card right before you're likely "
            "to forget it, so you remember more in less time. It's hugely popular for languages and medical school."},
    {"term": "mooc", "aka": ["massive open online course", "moocs"],
     "def": "A MOOC (massive open online course) is a free or low-cost online course open to anyone, often from a "
            "university, offered on platforms like Coursera, edX and FutureLearn."},
    {"term": "online learning", "aka": ["e learning", "elearning", "distance learning", "remote learning"],
     "def": "Online learning means taking classes or courses over the internet, through video lessons, live virtual "
            "classes and online assignments, on platforms like Coursera, Khan Academy or a school's own system. It's "
            "flexible but takes self-discipline."},
    {"term": "online learning platform", "aka": ["online learning platforms", "e learning platform",
                                                 "learning platform"], "no_plural": True,
     "def": "An online learning platform is a website or app that offers courses and lessons over the internet. Khan "
            "Academy (free, school subjects), Coursera and edX (university courses), Udemy and Skillshare (practical "
            "skills) and Duolingo (languages) are popular ones."},
    # school and exams
    {"term": "stem", "aka": ["steam", "stem education", "steam education", "stem learning", "steam learning",
                         "stem subjects", "stem field"],
     "sense": ["science", "technology", "engineering", "math", "maths", "school", "education", "subjects",
               "careers", "girls", "students", "kids", "class"],
     "def": "STEM stands for science, technology, engineering and mathematics. STEM education focuses on hands-on "
            "problem solving in these subjects; STEAM adds the arts."},
    {"term": "gpa", "aka": ["grade point average"],
     "def": "A GPA (grade point average) is the average of your course grades on a scale, usually 0 to 4.0 in the US, "
            "where an A is 4, a B is 3, and so on. Colleges and some employers look at it."},
    {"term": "sat", "aka": ["sat test", "sat exam"],
     "def": "The SAT is a standardized test many US colleges use in admissions, covering reading, writing and math, "
            "scored from 400 to 1600. It's now taken digitally and lasts about two hours and 15 minutes."},
    {"term": "act test", "aka": ["act exam"],
     "def": "The ACT is a US college admissions test covering English, math and reading, with science optional, "
            "scored from 1 to 36. Colleges accept it or the SAT equally."},
    {"term": "ap classes", "aka": ["ap class", "advanced placement", "ap courses", "ap course"], "no_plural": True,
     "def": "AP (Advanced Placement) classes are college-level courses taken in US high schools, ending in an exam "
            "scored 1 to 5. A score of 3 or more can earn college credit at many universities."},
    {"term": "ib", "aka": ["international baccalaureate", "ib program", "ib diploma"],
     "def": "The International Baccalaureate (IB) is a demanding two-year high school program recognized worldwide, "
            "with six subjects, an extended essay, a critical thinking course and community service."},
    {"term": "homeschooling", "aka": ["homeschool", "home schooling", "home education"],
     "def": "Homeschooling is educating children at home, usually by parents, instead of at a school. Families can "
            "tailor the pace and curriculum, often joining co-ops for group classes and activities."},
    {"term": "curriculum",
     "def": "A curriculum is the planned set of subjects, lessons and skills a school or course teaches, including what "
            "students should learn and how they'll be assessed."},
    {"term": "syllabus",
     "def": "A syllabus is the outline of a course: the topics covered, reading list, assignments, due dates, grading "
            "and the teacher's policies. Reading it at the start saves surprises later."},
    {"term": "scholarship",
     "def": "A scholarship is money awarded to help pay for education that, unlike a loan, doesn't have to be paid "
            "back. They're given for grades, sports, talents, financial need or community service."},
    {"term": "financial aid",
     "def": "Financial aid is help paying for college, including grants and scholarships (which you don't repay), work-"
            "study jobs and student loans. In the US, filling out the FAFSA form is the first step."},
    {"term": "student loan", "aka": ["student loans"],
     "def": "A student loan is money borrowed to pay for education that must be repaid with interest, usually starting "
            "after you graduate. In the US, federal loans have lower rates and more flexible repayment than private "
            "ones."},
    {"term": "bachelor's degree", "aka": ["bachelors degree", "undergraduate degree", "bachelor degree"],
     "def": "A bachelor's degree is an undergraduate college degree that usually takes four years in the US (three in "
            "the UK), like a BA or BS. It's the standard entry requirement for many professional jobs."},
    {"term": "master's degree", "aka": ["masters degree", "master degree"],
     "def": "A master's degree is a graduate degree earned after a bachelor's, usually taking one to two years, like an "
            "MA, MS or MBA. It gives deeper expertise in a field."},
    {"term": "phd", "aka": ["doctorate", "doctoral degree"],
     "def": "A PhD (Doctor of Philosophy) is the highest academic degree, earned by doing years of original research "
            "and writing a dissertation, usually taking four to seven years after a bachelor's."},
    {"term": "community college",
     "def": "A community college is a public two-year college offering associate degrees, job training and courses you "
            "can transfer to a four-year university, usually at a much lower cost."},
    {"term": "trade school", "aka": ["vocational school"],
     "def": "A trade school (vocational school) teaches hands-on skills for a specific job, like electrician, plumber, "
            "welder, chef or dental hygienist, usually in months to two years."},
    {"term": "gap year",
     "def": "A gap year is a year off between high school and college, or before starting a career, spent working, "
            "traveling, volunteering or exploring interests."},
    {"term": "extracurricular activities", "aka": ["extracurricular activity", "extracurriculars",
                                                   "extracurricular"], "no_plural": True,
     "def": "Extracurricular activities are things students do outside regular classes, like sports, music, drama, "
            "debate, clubs and volunteering. They build skills and friendships and help college applications."},
    {"term": "standardized test", "aka": ["standardized tests", "standardised test"], "no_plural": True,
     "def": "A standardized test is an exam given and scored the same way for everyone, so results can be compared, "
            "like the SAT, ACT or state tests in school."},
    {"term": "plagiarism",
     "def": "Plagiarism is presenting someone else's words or ideas as your own without credit, like copying text from "
            "a website into an essay. Avoid it by quoting, paraphrasing in your own words and citing your sources."},
    {"term": "citation", "aka": ["citing sources"],
     "def": "A citation is a reference that credits where information came from, like a book, article or website, "
            "using a style such as APA or MLA. It lets readers check your sources and avoids plagiarism."},
    {"term": "bibliography", "aka": ["works cited"],
     "def": "A bibliography is the list of sources, like books, articles and websites, you used for a piece of work, "
            "placed at the end in a set citation style such as MLA or APA."},
    # job search
    {"term": "resume", "aka": ["résumé", "cv", "curriculum vitae"],
     "def": "A resume (or CV) is a short document summarizing your work experience, education and skills for job "
            "applications. Keep it to one or two pages, list recent jobs first, and use bullet points with "
            "measurable results, like \"cut wait times by 20%.\""},
    {"term": "cover letter",
     "def": "A cover letter is a one-page letter sent with your resume that explains why you want the job and why "
            "you're a good fit. Tailor it to each role: name the company, link two or three of your achievements to "
            "the job, and keep it under 400 words."},
    {"term": "linkedin",
     "def": "LinkedIn is a professional networking site where you post an online resume, connect with colleagues and "
            "recruiters, follow companies and find job listings. A clear photo, a specific headline and a short "
            "summary make your profile stand out."},
    {"term": "networking", "sense": ["job", "jobs", "career", "careers", "professional", "work", "events", "contacts",
                                     "connections", "business", "linkedin", "industry"],
     "def": "Networking means building relationships with people in your field who can share advice, information and "
            "job leads. Most jobs are filled through connections, so coffee chats, industry events and LinkedIn "
            "messages really pay off."},
    {"term": "job interview", "aka": ["interview"],
     "sense": ["job", "jobs", "employer", "hiring", "work", "career", "position", "company", "manager", "resume"],
     "def": "A job interview is a conversation where an employer asks about your experience and skills to decide "
            "whether to hire you. Research the company, prepare examples using the STAR method, and have a couple of "
            "questions ready to ask."},
    {"term": "star method", "aka": ["star technique", "star"],
     "sense": ["interview", "interviews", "job", "questions", "answer", "answers", "behavioral", "example"],
     "def": "The STAR method is a way to answer interview questions with a clear story: Situation (the context), Task "
            "(what you had to do), Action (what you did) and Result (the outcome, ideally with a number)."},
    {"term": "behavioral interview", "aka": ["behavioural interview", "behavioral questions"],
     "def": "A behavioral interview asks about how you handled real situations in the past, like \"Tell me about a "
            "time you dealt with a difficult customer,\" on the idea that past behavior predicts future behavior. "
            "Answer with the STAR method."},
    {"term": "elevator pitch",
     "def": "An elevator pitch is a 30-second introduction of yourself or an idea, short enough to deliver during an "
            "elevator ride: who you are, what you do and what you're looking for."},
    {"term": "internship",
     "def": "An internship is a short-term job, often for students or recent graduates, to gain work experience in a "
            "field. They can be paid or unpaid, and many lead to full-time offers."},
    {"term": "apprenticeship",
     "def": "An apprenticeship is a paid job that combines on-the-job training with classroom learning, usually for a "
            "skilled trade like electrician or plumber, and it leads to a recognized qualification."},
    {"term": "freelancing", "aka": ["freelance", "freelancer", "freelance work"],
     "def": "Freelancing means working for yourself and selling your services to different clients by project, instead "
            "of being employed by one company. Writers, designers and developers often freelance through sites like "
            "Upwork and Fiverr."},
    {"term": "gig economy", "aka": ["gig work", "gig job", "gig jobs"],
     "def": "The gig economy is work made up of short-term, flexible jobs, usually through apps, like driving for Uber, "
            "delivering for DoorDash or freelancing on Fiverr. It offers flexibility but usually no benefits like "
            "health insurance or paid leave."},
    {"term": "remote work", "aka": ["working remotely", "work from home", "working from home", "telecommuting",
                                    "remote job", "remote jobs"],
     "def": "Remote work means doing your job from outside the office, usually from home, using tools like video calls, "
            "Slack and shared documents. It saves commuting time; a dedicated workspace and set hours help keep work "
            "and home separate."},
    {"term": "hybrid work", "aka": ["hybrid working", "hybrid schedule", "hybrid job", "hybrid work schedule"],
     "def": "Hybrid work splits the week between the office and working remotely, often two or three office days. It "
            "mixes face-to-face collaboration with the flexibility of working from home."},
    {"term": "full time job", "aka": ["full time", "full-time", "full time work"],
     "def": "A full-time job is usually 35 to 40 hours a week, often Monday to Friday, around 9 to 5, and normally "
            "comes with benefits like paid vacation and health insurance."},
    {"term": "part time job", "aka": ["part time", "part-time", "part time work"],
     "def": "A part-time job has fewer hours than full-time, usually under 30 to 35 hours a week, with more flexible "
            "schedules but often fewer benefits."},
    {"term": "onboarding", "aka": ["onboarding process", "employee onboarding", "new hire onboarding"],
     "def": "Onboarding is the process of welcoming and training a new employee: paperwork, meeting the team, learning "
            "the tools and getting up to speed, often over the first few weeks or months."},
    {"term": "probation period", "aka": ["probationary period"],
     "def": "A probation period is a trial stretch at the start of a new job, often three to six months, when you and "
            "your employer check that the role is a good fit."},
    {"term": "salary", "sense": ["job", "pay", "paid", "work", "annual", "hourly", "wage", "income", "employer",
                                 "career", "negotiate"],
     "def": "A salary is a fixed amount of pay for a job, usually quoted per year and paid monthly or every two weeks, "
            "unlike hourly wages that depend on hours worked."},
    {"term": "minimum wage",
     "def": "The minimum wage is the lowest hourly pay employers are legally allowed to pay workers. In the US the "
            "federal minimum is $7.25 an hour, but many states and cities set higher rates."},
    {"term": "401k", "aka": ["401 k", "401(k)"],
     "def": "A 401(k) is a US workplace retirement savings plan where part of your paycheck goes into investments "
            "before tax. Many employers match some of what you put in, which is essentially free money, so contribute "
            "at least enough to get the full match."},
    {"term": "pension", "aka": ["pension plan"],
     "def": "A pension is a retirement plan that pays you regular income after you stop working, funded by you, your "
            "employer or the government during your working years."},
    # workplace skills
    {"term": "soft skills", "aka": ["soft skill", "people skills", "interpersonal skills"], "no_plural": True,
     "def": "Soft skills are personal and social abilities that help you work well with others, like communication, "
            "teamwork, adaptability, problem solving and time management. Employers often value them as much as "
            "technical skills."},
    {"term": "hard skills", "aka": ["hard skill", "technical skills"], "no_plural": True,
     "def": "Hard skills are specific, teachable abilities you can measure or show, like coding, accounting, speaking "
            "Spanish or using Excel. They're usually learned through training or practice."},
    {"term": "transferable skills", "aka": ["transferable skill"], "no_plural": True,
     "def": "Transferable skills are abilities you can carry from one job or field to another, like communication, "
            "leadership, organization and problem solving. They're key when changing careers."},
    {"term": "adaptability",
     "def": "Adaptability at work means adjusting quickly and positively to change, like new tools, shifting "
            "priorities, a reorganized team or an unexpected problem. To build it, volunteer for a new project or "
            "learn a new tool before you need it, and when plans change, ask why and look for the next step."},
    {"term": "emotional intelligence", "aka": ["eq", "emotional quotient"],
     "def": "Emotional intelligence (EQ) is the ability to recognize and manage your own emotions and understand other "
            "people's. It helps with teamwork, leadership and handling conflict calmly; a simple way to practice is "
            "pausing to name what you feel before you react."},
    {"term": "time management",
     "def": "Time management is planning and controlling how you spend your hours so the important things get done. "
            "Prioritizing with a to-do list, blocking time in your calendar and tackling the hardest task first are "
            "simple ways to start."},
    {"term": "work life balance", "aka": ["work-life balance"],
     "def": "Work-life balance is having enough time and energy for both your job and your personal life: family, "
            "friends, health and hobbies. Set work hours, take your breaks and vacation, and turn off notifications "
            "after hours."},
    {"term": "teamwork",
     "def": "Teamwork is people working together toward a shared goal, combining their skills, communicating openly and "
            "supporting each other. Clear roles and regular check-ins keep a team on track."},
    {"term": "leadership",
     "def": "Leadership is guiding and motivating people toward a goal. Good leaders set a clear direction, listen, "
            "give credit, make decisions and lead by example; leading a small project or mentoring a newer "
            "colleague is a good way to practice."},
    {"term": "micromanagement", "aka": ["micromanaging", "micromanager"],
     "def": "Micromanagement is when a manager controls every small detail of their team's work instead of trusting "
            "them. It hurts morale; agreeing on goals and regular check-ins can ease it."},
    {"term": "impostor syndrome", "aka": ["imposter syndrome"],
     "def": "Impostor syndrome is the feeling that you don't deserve your success and will be exposed as a fraud, even "
            "when you're clearly capable. It's very common; listing your real achievements and talking about it with "
            "people you trust helps."},
    {"term": "kpi", "aka": ["key performance indicator", "key performance indicators", "kpis"],
     "def": "A KPI (key performance indicator) is a measurable number a business or team uses to track progress "
            "toward a goal, like monthly sales, customer satisfaction scores or website sign-ups."},
    {"term": "performance review", "aka": ["performance appraisal", "annual review"],
     "def": "A performance review is a regular meeting, often yearly, where your manager evaluates your work, discusses "
            "achievements and areas to improve, and sets goals. Keep a list of your wins through the year to bring "
            "along."},
    {"term": "smart goals", "aka": ["smart goal"], "no_plural": True,
     "def": "SMART goals are Specific, Measurable, Achievable, Relevant and Time-bound. \"Run a 5K in under 30 minutes "
            "by June\" is a SMART goal; \"get fit\" isn't."},
    {"term": "entrepreneur", "aka": ["entrepreneurship"],
     "def": "An entrepreneur is someone who starts and runs their own business, taking on the financial risk in hopes "
            "of profit. Entrepreneurship is the process of spotting an opportunity and building a company around "
            "it."},
    {"term": "startup", "aka": ["start up", "start-up"],
     "def": "A startup is a young company, usually built around a new product or idea and aiming to grow fast, often "
            "funded by investors. Airbnb and Uber began as startups."},
    # money basics
    {"term": "budget", "sense": ["money", "spending", "spend", "save", "saving", "income", "expenses", "monthly",
                                 "finances", "plan", "budgeting", "bills"],
     "def": "A budget is a plan for how you'll spend and save your money each month. A popular starting point is the "
            "50/30/20 rule: 50% of take-home pay for needs, 30% for wants and 20% for savings and debt."},
    {"term": "50/30/20 rule", "aka": ["50 30 20 rule", "50 30 20 budget"],
     "def": "The 50/30/20 rule is a simple budgeting guide: put 50% of your after-tax income toward needs (rent, "
            "groceries, bills), 30% toward wants (eating out, hobbies) and 20% toward savings and paying off debt."},
    {"term": "emergency fund",
     "def": "An emergency fund is money set aside for unexpected costs, like a job loss, car repair or medical bill. "
            "A common goal is three to six months of essential expenses in a separate savings account."},
    {"term": "credit score",
     "def": "A credit score is a three-digit number, usually 300 to 850 in the US, that shows lenders how reliably you "
            "repay debt. Paying bills on time and keeping credit card balances under about 30% of your limit raise "
            "it."},
    {"term": "interest rate", "aka": ["interest"],
     "sense": ["loan", "loans", "bank", "savings", "credit", "money", "mortgage", "rate", "debt", "pay", "account"],
     "def": "An interest rate is the percentage a lender charges for borrowing money, or a bank pays you for saving it, "
            "usually per year. A 5% rate on a $1,000 loan costs about $50 a year."},
    {"term": "compound interest",
     "def": "Compound interest is interest earned on both your original money and the interest it has already earned, "
            "so savings grow faster over time. $1,000 at 5% a year becomes about $1,630 after 10 years."},
    {"term": "mortgage",
     "def": "A mortgage is a loan used to buy a home, paid back monthly with interest over a long term, usually 15 to "
            "30 years. The home itself is the security, so the lender can take it if you stop paying."},
    {"term": "inflation",
     "def": "Inflation is the general rise in prices over time, which means the same money buys less. At 3% inflation, "
            "something costing $100 today costs about $103 a year from now."},
    {"term": "stock", "aka": ["stocks", "shares", "share"],
     "sense": ["market", "invest", "investing", "investment", "company", "companies", "buy", "money", "price",
               "exchange", "portfolio"],
     "def": "A stock (or share) is a small piece of ownership in a company. If the company does well, the stock's value "
            "usually rises, and some pay dividends; prices go up and down, so investors usually hold for years."},
    {"term": "index fund",
     "def": "An index fund is an investment that buys all the stocks in a market index, like the S&P 500, so you own a "
            "small slice of hundreds of companies. Low fees and built-in diversification make it a popular choice "
            "for beginners."},
    {"term": "buy now pay later", "aka": ["bnpl", "buy now, pay later"],
     "def": "Buy now, pay later (BNPL) lets you split a purchase into installments, often four payments over six weeks, "
            "through services like Klarna, Afterpay or Affirm. It's interest-free if you pay on time, but late fees "
            "and overspending are the risks."},
    {"term": "envelope method", "aka": ["envelope system", "envelope budgeting", "envelope budget",
                                        "cash envelope method", "cash envelope system", "cash envelopes",
                                        "envelope method of budgeting"],
     "def": "The envelope method is a budgeting system where you put each month's cash for a spending category, like "
            "groceries, gas or eating out, into its own labeled envelope, and when an envelope is empty you stop "
            "spending on that category until next month. Apps like Goodbudget do the same thing digitally."},
    {"term": "fixed and variable expenses", "aka": ["fixed vs variable expenses", "fixed versus variable expenses",
                                                    "fixed expenses and variable expenses",
                                                    "variable and fixed expenses"],
     "def": "Fixed expenses cost the same every month, like rent, insurance, a car payment or a phone plan, while "
            "variable expenses change from month to month, like groceries, gas, utilities, eating out and "
            "entertainment. A budget covers the fixed bills first, then sets limits for the variable ones."},
    {"term": "fixed expenses", "aka": ["fixed expense", "fixed bills"],
     "def": "Fixed expenses are costs that stay the same every month, like rent or a mortgage, insurance, loan "
            "payments and subscriptions. They're the first lines in a budget because you can't easily skip them."},
    {"term": "variable expenses", "aka": ["variable expense"],
     "def": "Variable expenses are costs that change from month to month, like groceries, gas, utilities, eating out "
            "and entertainment. They're where most budgets find savings, by setting a monthly limit for each."},
    {"term": "cashback", "aka": ["cash back"],
     "def": "Cashback is a reward that returns a percentage of what you spend, usually 1 to 5%, through credit cards, "
            "shopping apps or store programs."},
    {"term": "debit card",
     "def": "A debit card takes money straight from your bank account when you pay, so you can only spend what you "
            "have. A credit card instead borrows money you pay back later."},
    {"term": "credit card",
     "def": "A credit card lets you borrow money up to a limit to pay for things, then pay it back later. Paying the "
            "full balance each month avoids interest, which is often 20% or more a year, and builds your credit "
            "score."},

    {"term": "differentiated instruction", "aka": ["differentiated learning", "differentiated teaching"],
     "def": "Differentiated instruction means a teacher adjusts content, activities and assessments to fit students' "
            "different readiness, interests and learning needs, instead of teaching everyone the same way. Examples "
            "include tiered assignments, flexible small groups and letting students choose how to show what they "
            "learned."},
    {"term": "project based learning", "aka": ["project-based learning", "pbl"],
     "def": "Project-based learning is teaching through extended, hands-on projects that tackle a real question or "
            "problem, like designing a school garden, so students learn content and skills such as research and "
            "teamwork along the way."},
    {"term": "flipped classroom",
     "def": "A flipped classroom swaps the usual order: students watch short lecture videos or read at home, then use "
            "class time for practice, projects and discussion with the teacher's help. It frees lessons for active "
            "learning and one-on-one support, though it only works if students do the prep."},
    {"term": "montessori", "aka": ["montessori school", "montessori method"],
     "def": "Montessori is an education approach created by Maria Montessori in Italy in 1907, where children learn "
            "through hands-on materials, choose their own activities and work at their own pace in mixed-age "
            "classrooms."},
    {"term": "iep", "aka": ["individualized education program", "individualised education plan"],
     "def": "An IEP (Individualized Education Program) is a legal plan in US public schools for a student with a "
            "disability, setting out their goals and the special services and accommodations they'll get. A 504 plan "
            "gives accommodations, like extra test time, without specialized instruction."},
    {"term": "ged", "aka": ["ged test", "general educational development"],
     "def": "The GED is a set of four tests (math, reading and writing, science and social studies) that adults who "
            "didn't finish high school can take to earn a high school equivalency credential."},
    {"term": "valedictorian",
     "def": "The valedictorian is the student with the top academic record in a graduating class, who usually gives a "
            "speech at graduation; the salutatorian is second."},
    {"term": "salutatorian",
     "def": "The salutatorian is the student with the second-highest academic record in a graduating class, just "
            "behind the valedictorian. They traditionally give the opening speech, the 'salutation', while the "
            "valedictorian gives the farewell."},
    {"term": "dean's list", "aka": ["deans list"],
     "def": "The dean's list is an academic honor at colleges for students who earn a high GPA in a term, often 3.5 or "
            "above, while taking a full course load."},
    {"term": "office hours",
     "def": "Office hours are set times when a professor or teacher is available to meet students, answer questions "
            "and go over material. Going early in the term is one of the best ways to improve your grades."},
    {"term": "semester", "aka": ["trimester", "quarter system"],
     "def": "A semester is half of a school year, usually about 15 to 18 weeks. Some schools use trimesters (three "
            "terms) or quarters (four terms) instead."},
    {"term": "major", "sense": ["college", "university", "degree", "study", "studying", "minor", "school",
                                "choose", "choosing", "student"],
     "def": "In college, your major is your main field of study, like biology or business, which makes up a large "
            "share of your courses; a minor is a smaller second focus."},
    {"term": "rubric",
     "def": "A rubric is a scoring guide that lists what an assignment will be graded on and describes what each "
            "level of quality looks like, so students know exactly what's expected."},
    {"term": "tutoring", "aka": ["tutor"],
     "def": "Tutoring is one-on-one or small-group teaching outside class, from a teacher, peer or professional, to "
            "help a student understand material, catch up or prepare for tests."},
    {"term": "study group",
     "def": "A study group is a small group of classmates who meet to review material, quiz each other and work "
            "through problems together. Three to five people with a set agenda works best."},
    {"term": "side hustle",
     "def": "A side hustle is a way of earning extra money alongside your main job, like freelancing, tutoring, "
            "selling crafts online, pet sitting or driving for a delivery app."},
    {"term": "passive income",
     "def": "Passive income is money that keeps coming in with little ongoing effort once set up, like rent from a "
            "property, dividends from investments or royalties from a book."},
    {"term": "pto", "aka": ["paid time off"],
     "def": "PTO (paid time off) is time away from work that you're still paid for, covering vacation, personal days "
            "and sometimes sick days, usually earned as you work."},
    {"term": "severance", "aka": ["severance pay", "severance package"],
     "def": "Severance is pay and benefits an employer gives when it lets you go, often a week or two of salary for "
            "each year worked, sometimes in exchange for signing a release."},
    {"term": "non compete", "aka": ["non-compete", "non compete agreement", "noncompete"],
     "def": "A non-compete agreement is a contract clause that stops you from working for a competitor or starting a "
            "rival business for a set time and area after leaving a job. How enforceable it is depends on where you "
            "live."},
    {"term": "mentor", "aka": ["mentorship", "mentoring"],
     "def": "A mentor is a more experienced person who guides you in your career or studies, sharing advice, feedback "
            "and connections. Many workplaces run mentorship programs, or you can simply ask someone you admire for "
            "a coffee chat."},
    {"term": "upskilling", "aka": ["reskilling"],
     "def": "Upskilling is learning new skills to get better at your current job, like a marketer learning data "
            "analysis; reskilling is learning skills for a different job altogether."},
    {"term": "professional development",
     "def": "Professional development is ongoing learning to grow in your career: courses, certifications, "
            "conferences, workshops, mentoring and new projects. Many employers pay for some of it."},
    {"term": "professional certification", "aka": ["professional certifications", "certification",
                                                   "certifications"], "no_plural": True,
     "def": "A professional certification is a credential showing you've met a standard in a field, earned by passing "
            "an exam or completing training, like PMP for project managers, CPA for accountants or CompTIA for IT. "
            "It can boost your resume and pay."},
    {"term": "quiet quitting",
     "def": "Quiet quitting means doing only what your job requires and no more, without staying late or taking on "
            "extra work, often as a response to burnout."},
    {"term": "coworking space", "aka": ["co working space", "coworking"],
     "def": "A coworking space is a shared office where freelancers, remote workers and small teams rent a desk or room "
            "by the day or month, with Wi-Fi, meeting rooms and coffee included."},
    {"term": "agile", "aka": ["agile methodology", "scrum"],
     "sense": ["project", "projects", "team", "teams", "software", "work", "management", "sprint", "sprints",
               "methodology", "development"],
     "def": "Agile is a way of managing projects, especially in software, by working in short cycles called sprints, "
            "delivering small pieces often and adjusting based on feedback. Scrum is a popular agile framework with "
            "daily stand-up meetings."},
    {"term": "human resources", "aka": ["hr", "hr department"],
     "def": "Human resources (HR) is the department that handles a company's people: hiring, onboarding, pay and "
            "benefits, training, workplace policies and employee concerns."},
    {"term": "job offer", "aka": ["offer letter"],
     "def": "A job offer is an employer's formal invitation to hire you, setting out the role, pay, benefits and start "
            "date. It's normal to ask for a day or two to decide and to negotiate salary politely."},
    {"term": "health insurance",
     "def": "Health insurance is a plan that helps pay medical costs in exchange for a monthly premium. Key terms are "
            "the deductible (what you pay before coverage kicks in), copays and the out-of-pocket maximum."},
    {"term": "deductible",
     "def": "A deductible is the amount you pay yourself each year before your insurance starts paying. With a $1,000 "
            "deductible, you cover the first $1,000 of costs; higher deductibles usually mean lower premiums."},
    {"term": "renters insurance", "aka": ["renter's insurance", "renters' insurance", "tenant insurance"],
     "def": "Renters insurance covers your belongings against theft, fire and water damage in a rented home, plus "
            "liability if someone is hurt there. It usually costs about $15 to $30 a month."},
    {"term": "security deposit", "aka": ["rental deposit", "damage deposit"],
     "def": "A security deposit is money a renter pays the landlord upfront, often one month's rent, held against "
            "unpaid rent or damage and returned when you move out. Photograph the place on move-in day."},
    {"term": "down payment", "aka": ["deposit on a house"],
     "def": "A down payment is the upfront share of a home's price paid in cash, with the rest covered by a mortgage. "
            "Twenty percent avoids mortgage insurance, but many loans allow 3 to 5%."},
]
