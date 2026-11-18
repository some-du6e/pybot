"""Work: rules and rights around a job. How much notice to give, what to do if you might be fired,
harassment and discrimination at work, planning parental leave, health insurance through an
employer, staying safe at work, and asking about benefits with an offer. Resigning itself is in
pay.py and losing a job in job_search.py; definitions of these terms are glossary entries
(pybot/glossary/work_terms.py)."""

from ._people import FAMILY, SCHOOL, WORK

JOB = ["job", "jobs", "employer", "employers", "company", "boss", "manager", "work", "workplace", "hr", "office",
       "position", "role", "offer"]
QUIT = ["quit", "quitting", "resign", "resigning", "resignation", "leave my job", "leaving my job", "leave the job",
        "leave a job", "leaving a job", "leave my position", "new job", "move on", "two weeks"]

ENTRIES = [
    {"id": "work.rights.notice",
     "any": ["how much notice", "notice should i give", "notice do i give", "notice do i need", "notice do i have to",
             "notice is required", "notice is needed", "notice is standard", "notice is normal", "enough notice",
             "how far in advance", "how far ahead", "how many weeks notice", "how much warning", "notice period",
             "without notice", "without giving notice"],
     "also": [QUIT + ["employer", "boss", "manager"]],
     "not": ["landlord", "lease", "rent", "tenant", "apartment", "school", "teacher", "flight", "book", "booking",
             "reservation", "party", "wedding", "invite", "invitation"],
     "answers": ["Two weeks is the standard in the US, given in writing after you tell your manager, while in the "
                 "UK and much of Europe your contract usually sets it, often one to three months. Senior roles and "
                 "jobs that are hard to cover often get three or four weeks. Most US jobs are at will, so it isn't a "
                 "legal must, but quitting without notice can cost you a good reference."]},
    {"id": "work.rights.might_be_fired",
     "any": ["get fired", "getting fired", "be fired", "being fired", "fire me", "firing me", "get let go",
             "getting let go", "be let go", "being let go", "terminated", "termination", "worried about losing",
             "afraid of losing", "scared of losing", "fear of losing", "might lose my job", "could lose my job",
             "going to lose my job", "about to lose my job", "job is at risk", "job security"],
     "also": [JOB + ["fired", "if", "afraid", "worried", "scared", "think", "what happens", "what should i do",
                     "what do i do"]],
     "not": ["laid off", "lost my job", "got fired", "was fired", "been fired", "pregnancy", "contract with",
             "lease", "phone plan", "gym membership", "my files", "all my files", "my photos", "all my photos",
             "my pictures", "my data", "my documents", "laptop dies", "computer dies", "phone dies",
             "hard drive"] + FAMILY,
     "answers": ["If you sense your job is at risk, ask your manager directly where you stand and what would need "
                 "to change, and meanwhile update your resume, build up some savings and quietly reconnect with your "
                 "network. If you are let go, ask for the reason, your final paycheck date, any severance and when "
                 "your health coverage ends, and apply for unemployment right away; being let go for performance "
                 "rather than misconduct usually still qualifies."]},
    {"id": "work.rights.fired_for_reason",
     "any": ["fire me for", "fired for", "fire someone for", "fire an employee for", "fire you for", "get fired for",
             "be fired for", "legal to fire", "allowed to fire", "can they fire", "can my boss fire",
             "can my employer fire", "can my manager fire", "can my company fire", "can you get fired",
             "can i be fired", "can i get fired", "wrongful termination", "wrongfully terminated",
             "wrongfully fired", "unfairly fired", "unfair dismissal"],
     "not": ["got fired for", "was fired for"] + FAMILY,
     "answers": ["In the US most jobs are at will, so an employer can fire you for almost any reason, but not an "
                 "illegal one: discrimination over race, sex, age, religion, disability or pregnancy, punishing you for "
                 "reporting a problem, or for taking protected leave like FMLA or sick days your state guarantees. If "
                 "you think that's what happened, write down the dates and details and contact your state labor "
                 "department or the EEOC."]},
    {"id": "work.rights.harassment",
     "any": ["harass*", "hostile work environment", "discriminat*", "inappropriate comments", "inappropriate comment",
             "inappropriate touching", "touched me", "unwanted advances", "sexual comments", "racist comments",
             "sexist comments", "retaliat*"],
     "also": [WORK],
     "not": SCHOOL + ["online", "on social media", "neighbor", "neighbour", "ex", "my ex", "phone calls",
                      "debt collector*", "telemarketer*", "spam"],
     "answers": ["Write down every incident as it happens, with the date, what was said or done and who saw it, and "
                 "save any messages. Report it in writing to HR or a manager you trust, following your company's "
                 "policy. If nothing changes, in the US you can file a charge with the EEOC, usually within 180 days, "
                 "and the law bars your employer from punishing you for reporting it."]},
    {"id": "work.rights.parental_leave_plan",
     "any": ["maternity leave", "paternity leave", "parental leave", "family leave", "fmla", "going on leave",
             "baby leave"],
     "not": ["what is maternity leave", "what is paternity leave", "what is parental leave", "what is fmla"],
     "answers": ["Check your company's leave policy and whether you qualify for the FMLA, which gives up to 12 weeks "
                 "of unpaid, job-protected leave in the US, plus any paid leave your state or employer offers. Tell "
                 "your manager and HR in writing at least 30 days ahead, write a handover note for your work, and "
                 "agree on how much contact you want while you're off and how your return will look, such as a "
                 "gradual start."],
     "ask": "When is your leave due to start?"},
    {"id": "work.rights.employer_health_insurance",
     "any": ["health insurance", "health plan", "health plans", "medical insurance", "health coverage",
             "health benefits", "dental insurance", "vision insurance", "insurance plan", "insurance plans",
             "choose a plan", "pick a plan", "choose a health", "pick a health", "employer health",
             "employer insurance", "through my employer", "through work", "through my job", "company insurance",
             "company health", "employer plan", "employer plans"],
     "also": [["employer", "employers", "my job", "through work", "through my job", "at work", "work offers",
               "new job", "job offers", "benefits package", "open enrollment", "my company", "workplace", "hr",
               "employee", "employees", "work benefits"]],
     "not": ["pet", "pets", "dog", "dogs", "cat", "cats", "travel insurance", "car insurance", "my insurance card",
             "in network doctor", "find a doctor"],
     "answers": ["You can usually join your employer's plan within 30 days of starting, or each year during open "
                 "enrollment in the fall. Compare plans on the monthly premium, the deductible, the out-of-pocket "
                 "maximum and whether your doctors are in network: an HMO is cheaper but needs referrals, a PPO costs "
                 "more but is more flexible, and a high-deductible plan lets you save tax-free in an HSA."]},
    {"id": "work.rights.safety",
     "any": ["workplace safety", "safety at work", "safety in the workplace", "work safety", "job safety",
             "safe at work", "safety rules", "safety tips", "safety procedures", "safety protocols", "osha",
             "unsafe at work", "unsafe working conditions", "stay safe", "staying safe", "be safe"],
     # Not the WORK list: its "to work" would take commute safety ("carpooling to work").
     "also": [["at work", "in the workplace", "workplace*", "work place", "on the job", "job site", "jobsite",
               "my job", "warehouse", "factory", "construction site", "osha", "office", "employer*", "coworker*",
               "shift", "shifts", "work environment"]],
     "not": FAMILY + SCHOOL + ["home", "house", "kitchen", "pool", "beach", "hiking", "camping", "travel", "trip",
                               "car seat", "driving", "online", "internet", "password", "bike", "biking", "cycling",
                               "commute", "commuting", "walk", "walking", "run", "running", "hurt", "injured",
                               "injury", "carpool*", "car pool*", "rideshare", "ride share", "uber", "lyft"],
     "answers": ["Learn the emergency exits and evacuation plan, wear the protective gear the job calls for, keep "
                 "walkways clear and lift with your legs, and never run equipment you haven't been trained on. "
                 "Report hazards and any injury to your supervisor right away, even small ones; in the US, OSHA "
                 "gives you the right to a safe workplace and to report problems without being punished."]},
    {"id": "work.rights.injured",
     "any": ["hurt at work", "injured at work", "injury at work", "work injury", "workplace injury", "work injuries",
             "workplace injuries", "accident at work", "hurt on the job", "injured on the job", "got hurt",
             "got injured", "was injured", "was hurt", "hurt myself", "injured myself"],
     "also": [WORK + ["on the job"]],
     "not": FAMILY + SCHOOL + ["gym", "workout", "working out", "sports", "game", "practice", "running", "hiking"],
     "answers": ["Get medical care first, then report the injury to your supervisor in writing right away, since "
                 "states set deadlines that can be as short as a few days. Ask your employer to file a workers' "
                 "compensation claim, which covers your medical bills and part of your lost wages, and keep copies of "
                 "every report, bill and doctor's note."]},
    {"id": "work.rights.benefits_to_ask",
     "any": ["benefits should i ask", "benefits to ask", "what benefits", "which benefits", "benefits should i",
             "benefits do i", "ask about benefits", "benefits to expect", "benefits should i expect",
             "benefits to negotiate", "negotiate benefits", "standard benefits", "typical benefits"],
     "also": [WORK + ["offer", "job offer", "position", "role", "hr", "interview", "hired"]],
     "not": ["benefits of", "health benefits of", "yoga", "exercise", "meditation", "tea", "diet", "food", "sleep",
             "supplement*", "vitamin*"] + FAMILY,
     "answers": ["Ask about health insurance (what the plan costs you each month and its deductible), retirement "
                 "savings and the employer match, paid time off, holidays and sick leave, and when benefits start, "
                 "since some begin only after 30 to 90 days. Also worth asking: parental leave, remote or flexible "
                 "work, training or tuition help, and any bonus."]},
]
