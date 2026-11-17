"""Work: professional relationships. Vendors and suppliers, clients and customers, customer
service skills, communication in a team, with coworkers and with a manager, and building good
work relationships. Also two everyday communication asks: writing a professional email and
speaking up in meetings.

Prompts read "I'm having trouble with <who> ... <ask>?", so each entry needs the person (an
`also` group) and the problem or ask. Family, school and sports teams are kept out with `not`
lists; arguments, credit-stealing, gossip and bad bosses are in conflict.py, feedback in
feedback.py."""

from ._people import BOSS, COWORKER, FAMILY, NOT_PERSONAL, SCHOOL, TEAM, WORK

VENDOR = ["vendor*", "supplier*", "subcontractor*", "contractor*", "freelancer*", "outside agency", "our agency",
          "third party", "third parties", "partner company", "partner companies", "manufacturer*", "distributor*",
          "wholesaler*"]
LATE = ["deadline*", "late", "delay*", "behind schedule", "on time", "not delivering", "not delivered", "slow",
        "timeline*", "overdue", "unreliable", "keep pushing back", "keeps pushing back", "missed", "missing",
        "keeps missing", "late deliveries", "late delivery", "not meeting", "fall behind", "falling behind"]
NOT_HOME_JOB = ["kitchen", "bathroom", "remodel*", "renovat*", "my house", "my home", "roof*", "wedding",
                "pool", "landscap*", "plumber*", "electrician*", "painter*", "deck", "basement"]
CLIENT = ["client*", "customer*", "account manager", "my accounts"]
DIFFICULT = ["difficult", "angry", "rude", "demanding", "upset", "unhappy", "irate", "complain*", "yell*",
             "frustrated", "disrespectful", "unreasonable", "hard to deal with", "hard to work with",
             "aggressive", "abusive", "hostile", "impossible", "never happy", "nightmare", "entitled", "mean to me",
             "screamed", "shouting", "shouted"]
COMMUNICATE = ["communicat*", "talk to", "talking to", "get through to", "on the same page", "understand each other",
               "keep each other informed", "share information", "sharing information", "miscommunicat*",
               "misunderstand*"]

ENTRIES = [
    # ---- vendors and suppliers
    {"id": "work.vendor.missed_deadlines",
     "any": VENDOR,
     "also": [LATE],
     "not": NOT_HOME_JOB + ["package", "parcel", "amazon order", "my order"],
     "answers": ["Talk to them directly first: ask what's causing the delays and agree on a realistic revised "
                 "schedule with written milestones and a short weekly check-in. Keep a record of each missed "
                 "date, use the penalty or exit terms in your contract if it continues, and line up a backup "
                 "supplier so one vendor can't hold your whole project up. "
                 "Is this a one-off slip or a pattern?"]},
    {"id": "work.vendor.relationship",
     "any": VENDOR,
     "also": [["relationship*", "work with", "working with", "manage", "managing", "management", "deal with",
               "dealing with", "communicat*", "negotiat*", "tips", "advice", "trust", "better", "issues", "problems",
               "trouble", "handle", "choose", "choosing", "pick", "evaluate"]],
     "not": NOT_HOME_JOB + ["package", "parcel"],
     "weight": -0.05,
     "answers": ["Treat key vendors like partners: put expectations in writing (prices, delivery dates, quality "
                 "standards), name one contact on each side, and hold short regular check-ins. Pay on time and "
                 "share your forecasts early so they can plan; reliable, easy customers usually get priority when "
                 "supplies or schedules get tight, and comparing two or three quotes keeps prices honest. "
                 "What do they supply for you?"]},

    # ---- clients and customers
    {"id": "work.client.difficult",
     "any": DIFFICULT,
     "also": [CLIENT],
     "not": ["customer service number", "customer service line", "call customer service", "contact customer service",
             "refund", "my order", "complain to", "complaint to", "file a complaint", "the store", "a store",
             "restaurant", "waiter", "airline", "keeps changing", "changes their mind", "changing their mind",
             "scope creep"],
     "answers": ["Stay calm and let them finish, then acknowledge the problem in their terms ('So the delivery "
                 "was late twice, and that set you back'). Focus on what you can do, offer a clear next step or "
                 "two options, confirm it in writing and follow through. If they turn abusive, it's fine to set a "
                 "limit or bring in your manager. "
                 "What is the client unhappy about?"]},
    {"id": "work.client.scope_changes",
     "any": ["keeps changing", "keep changing", "changes their mind", "changing their mind", "change their mind",
             "changed their mind", "scope creep", "keeps adding", "keep adding", "extra requests", "more revisions",
             "endless revisions", "too many revisions", "changing requirements", "changes the requirements",
             "changing the requirements", "changes the brief", "free work", "out of scope", "outside the scope",
             "extra work", "additional work", "outside the agreement", "beyond the agreement", "outside our agreement",
             "not in the contract", "not in our contract", "beyond what we agreed", "more than we agreed",
             "not what we agreed", "unpaid extras", "push back", "original agreement", "our agreement"],
     "also": [CLIENT],
     "answers": ["Agree the scope, price and deadline in writing before you start, then treat every change as a "
                 "new request: 'Happy to add that; it adds two days and $300, shall I go ahead?' Capping the "
                 "number of revisions in the contract and keeping a short change log keeps things friendly while "
                 "protecting your time. "
                 "Do you have the original scope in writing?"]},
    {"id": "work.client.relationship",
     "any": ["relationship*", "rapport", "trust", "loyal*", "retain*", "keep my clients", "keep clients",
             "keeping clients", "happy", "satisf*", "impress*", "win over", "communicat*", "check in", "follow up"],
     "also": [["client*", "my customers", "our customers", "regular customers", "key accounts", "accounts"]],
     "not": DIFFICULT + ["keeps changing", "changes their mind", "scope creep", "refund", "my order", "customer service"],
     "answers": ["Be reliable and easy to reach: reply within a business day, set clear expectations at the start, "
                 "and send short updates before they have to ask. Listen for what they really need, flag problems "
                 "early with a fix ready, and check in after the work is done; clients stay for trust and "
                 "responsiveness more than for price. "
                 "What kind of clients do you work with?"]},
    {"id": "work.customer_service.skills",
     "any": ["customer service", "customer care", "customer experience", "serving customers", "service skills",
             "helping customers", "dealing with customers", "deal with customers", "customer facing",
             "customer satisfaction", "serve customers", "treat customers", "treating customers"],
     "also": [["improve*", "better", "skill*", "good", "great", "excellent", "key", "important", "tips", "advice",
               "provide", "providing", "give", "giving", "deliver*", "offer", "offering", "job", "at work",
               "employee*", "staff", "rep", "reps", "representative*", "agent*", "performance", "how do i", "how can i"]],
     "not": ["call customer service", "contact customer service", "customer service number", "customer service line",
             "phone number", "complain*", "complaint*", "refund*", "my order", "terrible customer service",
             "bad customer service", "poor customer service", "rude customer service", "amazon", "airline*",
             "bank", "careers", "career in", "jobs in", "job in", "become a", "resume*", "interview*"],
     "answers": ["Great customer service comes down to listening fully, staying calm and friendly, and owning the "
                 "problem until it's solved. Greet people quickly, use their name, explain what you can do rather "
                 "than what you can't, and follow up when you promise to; a complaint handled well often builds "
                 "more loyalty than a smooth sale. "
                 "What kind of customers do you deal with most?"]},

    # ---- team, coworkers and manager
    {"id": "work.team.communication",
     "any": COMMUNICATE + ["not on the same page", "nobody knows", "no one knows", "out of the loop", "kept in the dark"],
     "also": [TEAM + ["team", "teams", "my group", "our group", "team lead*", "team leader*"]],
     "not": NOT_PERSONAL + ["difficult client*", "customer*", "family"],
     "weight": 0.15,  # the sports module answers a bare "my team" ask as coaching at 0.70
     "answers": ["Start with clarity: agree as a team on goals, who owns each task and the deadlines, and keep them "
                 "where everyone can see, like a shared board in Trello or Asana. Add a short weekly check-in for "
                 "progress and blockers, confirm decisions in writing, and if one person seems frustrated, talk "
                 "with them one-on-one early. "
                 "Is your team in one office or remote?"]},
    {"id": "work.coworkers.communication",
     "any": COMMUNICATE + ["communication skill*", "listening skill*", "active listening", "listen better",
                           "better listener", "get my point across", "express myself"],
     "also": [WORK],
     "not": NOT_PERSONAL + ["client*", "customer*", "boss*", "manager*", "supervisor*", "my team", "our team",
                            "team members", "the team", "family"],
     "weight": -0.02,
     "answers": ["The habit that helps most is active listening: give people your full attention, let them "
                 "finish, and repeat back the key point ('So you need the figures by Thursday?'). Keep your own "
                 "messages short with the ask up front, use chat for quick things and a call or face-to-face for "
                 "anything sensitive, and confirm decisions in writing. "
                 "Is it one coworker or the team in general?"]},
    {"id": "work.manager.communication",
     "any": COMMUNICATE + ["relationship with my", "get along with my", "getting along with my", "get along with",
                           "getting along with", "work with my", "working with my",
                           "work better with", "manage up", "managing up", "keep my boss", "keep my manager",
                           "unclear instructions", "vague instructions", "clear instructions", "expectations"],
     "also": [BOSS],
     "not": NOT_PERSONAL + ["micromanag*", "toxic", "bully*", "harass*", "yell*", "rude", "mean", "hates me",
                            "raise", "salary", "pay", "promotion", "day off", "time off", "vacation", "quit",
                            "resign*", "notice", "property manager", "landlord", "store manager", "hotel",
                            "restaurant", "customer*", "client*", "i am a manager", "i am a new manager",
                            "as a manager", "new manager", "new boss", "new supervisor", "boss is new", "manager is new",
                            "my employees", "my staff", "my team"],
     "answers": ["Ask your manager how they like updates, whether quick messages, email or a weekly one-on-one, "
                 "and send a short weekly summary: what's done, what's next and where you need help. When "
                 "instructions are vague, repeat them back with the deadline and priority, and bring problems "
                 "with a suggested fix; it builds trust fast. "
                 "How does your manager usually prefer to communicate?"]},
    {"id": "work.coworkers.relationships",
     "any": ["relationship*", "rapport", "get to know", "bond with", "bonding with", "connect with", "connecting with",
             "friends with", "make friends", "making friends", "closer to", "get along better", "fit in",
             "socialize", "socialise", "network with", "networking with", "build trust", "building trust"],
     "also": [COWORKER + TEAM + ["at work", "in the office", "at my job", "at my new job", "workplace*"]],
     "not": FAMILY + ["school", "student*", "classmate*", "sport", "sports", "teammate*", "coach",
                           "client*", "customer*", "vendor*", "supplier*", "boss*", "manager*", "supervisor*",
                           "romantic", "dating", "date a", "crush", "first day", "first week"],
     "answers": ["Small, regular contact builds work relationships: say hello, remember what people tell you "
                 "about their weekend or family, join coffee breaks and team lunches, and ask colleagues for "
                 "their advice. Be reliable, offer help when you can and give credit in public; people warm "
                 "quickly to coworkers who make their day easier. "
                 "Are you fairly new on the team?"]},

    # ---- everyday communication at work
    {"id": "work.communication.email",
     "any": ["professional email*", "email to my boss", "email my boss", "email to my manager", "email my manager",
             "email to a client", "email a client", "email to my client*", "email etiquette", "write an email",
             "writing an email", "write a good email", "write better emails", "write emails", "writing emails",
             "business email*", "formal email*", "email to my coworker*", "email to a coworker", "email to a colleague",
             "emails at work", "work email etiquette", "sign off an email", "end an email", "start an email",
             "begin an email", "subject line*", "emails clearer", "emails shorter",
             "shorter emails", "clearer emails", "concise emails", "emails more concise", "emails are too long",
             "emails too long", "long emails", "wordy emails", "emails are confusing", "emails to the point"],
     "not": NOT_PERSONAL + ["keep up with", "keeping up with", "overload", "overwhelm*", "hundreds of", "flood*",
                            "at night", "after hours", "weekend*", "vacation", "evening*", "checking", "too many emails",
                            "inbox", "spam", "hacked", "password", "cover letter*", "thank you email", "resign*",
                            "notice", "interview*", "teacher", "professor"],
     "weight": 0.05,
     "answers": ["Use a clear subject line ('Budget review: approval needed by Friday'), put your main point or "
                 "request in the first two lines, and keep the rest to a few short sentences or bullets. Open with "
                 "'Hi Sarah,' sign off with 'Thanks,' and your name, and reread it once for tone and typos before you "
                 "hit send. "
                 "What's the email about?"]},
    {"id": "work.communication.speak_up",
     "any": ["speak up", "speaking up", "voice my opinion*", "voice my ideas", "share my ideas", "sharing my ideas",
             "contribute in meetings", "contributing in meetings", "participate in meetings", "participating in meetings",
             "talk in meetings", "talking in meetings", "say anything in meetings", "quiet in meetings",
             "too shy to speak", "nervous to speak", "get heard", "be heard", "speak in meetings", "speaking in meetings"],
     "also": [["meeting*", "at work", "my job", "workplace*", "office", "boss*", "manager*", "coworker*", "colleague*",
               "my team", "for work", "my work"]],
     "not": NOT_PERSONAL + ["class", "classroom", "lecture", "seminar", "public speaking", "speech", "presentation*",
                            "hearing", "deaf", "family"],
     "weight": 0.05,
     "answers": ["Prepare one point or question before each meeting and say it in the first 10 minutes; the longer "
                 "you wait, the harder it gets. Building on someone else's idea ('To add to Sam's point...') is an "
                 "easy way in, and if you get talked over, a calm 'I'd like to finish my thought' works. "
                 "Are these big meetings or small team ones?"]},
    {"id": "work.manager.new_boss",
     "any": ["new boss", "new manager", "new supervisor", "new team lead*", "boss is new", "manager is new",
             "changed managers", "different manager now", "got a new boss", "got a new manager"],
     "also": [["get along", "getting along", "relationship", "adjust*", "work with", "working with", "impress",
               "good impression", "trouble", "different", "style", "clash*", "expectations", "tips", "advice", "how do i",
               "how can i", "what should i do", "first meeting", "introduce myself"]],
     "not": NOT_PERSONAL + ["i am a new manager", "i am the new manager", "as a new manager", "i am a new supervisor",
                            "i am the new boss", "promoted", "my team", "my employees", "my staff", "my reports",
                            "first time manager", "new manager tips"],
     "weight": 0.1,
     "answers": ["Ask for a short one-on-one early to learn how they like to work: their top priorities, how often they "
                 "want updates and what success looks like in your role. Adapt to their style for a few weeks, deliver "
                 "a couple of quick wins, and raise differences calmly with a suggested fix; most new-boss friction is "
                 "mismatched expectations. What feels hardest so far?"]},
    {"id": "work.communication.professionalism",
     "any": ["professional at work", "stay professional", "staying professional", "be professional", "being professional",
             "more professional", "professionalism", "professional behavior", "professional behaviour",
             "workplace etiquette", "office etiquette", "work etiquette", "etiquette at work", "etiquette in the office"],
     "not": NOT_PERSONAL + ["email*", "dress*", "wear", "attire", "outfit*", "clothes", "headshot*", "photo*",
                            "linkedin", "resume*", "profile", "cleaning", "organizer", "open office", "open plan"],
     "weight": 0.05,
     "answers": ["Professionalism mostly means being reliable and respectful: arrive on time, meet deadlines, dress for "
                 "your workplace and keep messages clear and polite. Stay calm in disagreements, keep gossip and "
                 "personal drama out of the office, and own your mistakes quickly. Is there a particular situation "
                 "you're thinking about?"]},
    {"id": "work.communication.email_overload",
     "any": ["too many emails", "keep up with email*", "keeping up with email*", "keep up with my email*",
             "keeping up with my email*", "email overload", "overflowing inbox", "inbox zero", "hundreds of emails",
             "drowning in email*", "manage my email*", "managing my email*", "manage my inbox", "managing my inbox",
             "inbox is overflowing", "inbox is out of control", "flooded with emails", "so many emails"],
     "not": NOT_PERSONAL + ["spam", "hacked", "phishing", "password", "newsletter* i want", "after hours", "at night"],
     "weight": 0.1,
     "answers": ["Check email at set times, like three times a day, instead of all day, and handle each message once: "
                 "reply if it takes under two minutes, file it, or move it to your task list. Unsubscribe from "
                 "newsletters, set filters that sort messages automatically and turn off notifications; clearing to "
                 "inbox zero once a week stops the pile-up. Roughly how many emails do you get a day?"]},
    {"id": "work.business_partner",
     "any": ["business partner*", "co founder*", "cofounder*", "my partner in the business", "partner in my business"],
     "also": [["disagree*", "conflict*", "argu*", "fight*", "trouble", "problems", "issues", "not getting along",
               "do not get along", "tension", "falling out", "split", "relationship", "communicat*", "work with",
               "working with", "not pulling", "lazy", "different vision", "on the same page"]],
     "not": FAMILY,
     "weight": 0.15,
     "answers": ["Plan a calm conversation about the business, not personalities: agree on shared goals first, then write "
                 "down who decides what, how you'll break ties and how money is handled. A standing weekly partner "
                 "meeting helps a lot, and if you're stuck, a neutral mediator or an updated partnership agreement can "
                 "save the business. What do you disagree about most?"]},
    {"id": "work.mentor.relationship",
     "any": ["mentor", "mentors", "my mentor", "mentorship", "mentoring"],
     "also": [["relationship", "build", "make the most", "get the most", "most out of", "what to ask", "questions to ask",
               "meet with", "meeting with", "first meeting", "thank", "keep in touch", "how often", "what should we talk",
               "talk about", "good mentee", "better mentee"]],
     "not": FAMILY + SCHOOL + ["find a mentor", "finding a mentor", "get a mentor", "where can i find", "be a mentor",
                               "become a mentor", "being a mentor", "mentor someone", "mentoring someone", "my mentee",
                               "mentor program at my company", "start a mentoring"],
     "weight": 0.1,
     "answers": ["Come to each meeting with one or two specific questions or a decision you're weighing, and follow up "
                 "afterward on what you tried and how it went; mentors love seeing their advice used. Keep meetings "
                 "short and regular, like 30 minutes a month, respect their time and offer help back where you can. "
                 "What would you most like their guidance on?"]},
    {"id": "work.former_colleagues",
     "any": ["stay in touch", "keep in touch", "staying in touch", "keeping in touch", "stay connected", "keep up with",
             "reconnect with", "reach out to", "reaching out to"],
     "also": [["former colleague*", "former coworker*", "former co worker*", "old colleague*", "old coworker*",
               "ex colleague*", "ex coworker*", "former boss", "old boss", "former manager", "previous job",
               "old job", "after leaving", "after i leave", "when i leave my job", "past coworkers", "past colleagues"]],
     "not": FAMILY + SCHOOL + ["ex boyfriend", "ex girlfriend", "ex husband", "ex wife"],
     "weight": 0.1,
     "answers": ["Connect on LinkedIn before you leave, then send a short note every few months: congratulate them on a "
                 "new role, share an article they'd like or suggest a quick coffee. Remembering a detail, like a project "
                 "they cared about, keeps it personal, and offering help or introductions makes it two-way. Who are you "
                 "hoping to stay close to?"]},
    {"id": "work.remote.time_zones",
     "any": ["time zone*", "timezone*", "different time zones", "across time zones"],
     "also": [["my team", "our team", "remote team", "the team", "team members", "coworker*", "colleague*", "clients",
               "meeting*", "work across", "working across", "global team", "international team", "offshore",
               "distributed team", "at work", "my job", "my manager", "my boss"]],
     "not": FAMILY + SCHOOL + ["jet lag", "flight", "travel*", "trip", "vacation", "how many time zones",
                               "how do time zones", "what time is it"],
     "weight": 0.15,
     "answers": ["Agree on a few overlap hours for live meetings and rotate the inconvenient slots so the same people "
                 "don't always stay late. Do most work asynchronously: clear written updates in Slack or email, recorded "
                 "key meetings and decisions kept in a shared doc, so nobody wakes up blocked. How many hours apart is "
                 "your team?"]},
]
