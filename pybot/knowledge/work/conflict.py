"""Work: conflict and difficult people. Arguments and tension with a coworker, rude or difficult
coworkers, coworkers who do not pull their weight, someone taking credit for your work, office
gossip, a micromanaging or bad boss, being interrupted or distracted by a chatty coworker, and a
manager settling a conflict between two employees.

Every entry needs a person at work (`also`), and `not` lists keep out family, school and sports
conflicts. A plain "how do I talk to my boss" ask is in relationships.py."""

from ._people import BOSS, COWORKER, FAMILY, NOT_PERSONAL, SCHOOL, TEAM

PEER = COWORKER + TEAM + ["at work", "in the office", "at the office", "workplace*", "my job"]
ANYONE = PEER + BOSS
CONFLICT = ["conflict*", "argument*", "argue*", "arguing", "disagree*", "tension with", "tension between", "tensions",
            "tense", "fight*", "fought", "fell out", "falling out", "do not get along", "not getting along",
            "can not get along", "clash with", "clashing with", "clashed with", "clashes with", "friction",
            "dispute*", "feud*", "bad blood", "beef with", "heated argument*", "heated discussion*", "do not seem to get along", "not seem to get along", "never get along", "never got along",
            "do not really get along", "issues with my coworker*", "issue with my coworker*",
            "problems with my coworker*", "problem with my coworker*", "trouble with my coworker*",
            "issues with a coworker", "problems with a coworker", "issues with my colleague*",
            "problems with my colleague*", "trouble with my colleague*"]
# Said of a person ("my coworker is so rude"), not of a task ("a difficult conversation").
DIFFICULT = ["rude", "mean to me", "is mean", "so mean", "being mean", "annoying", "always negative", "so negative",
             "negativity", "disrespectful", "hostile", "passive aggressive", "condescending", "hard to work with",
             "toxic", "bully*", "bullied", "harass*", "jerk", "unprofessional", "arrogant", "bossy", "know it all",
             "dismissive", "ignores me", "ignoring me", "hates me", "does not like me", "unfriendly", "cold to me",
             "bad attitude", "snaps at me", "belittl*", "insults me", "insulting", "gaslight*", "temper",
             "difficult coworker*", "difficult co worker*", "difficult colleague*", "coworker is difficult",
             "colleague is difficult", "difficult person", "difficult people", "difficult to work with",
             "undermin*", "sabotag*", "under the bus", "backstab*", "talks down to me", "talking down to me",
             "steps on my toes", "stepping on my toes", "makes fun of me", "excludes me", "leaves me out",
             "left out of", "competitive with me", "jealous of me", "lies about me", "spreading lies"]
BAD_BOSS = DIFFICULT + ["yells", "yelled", "yelling", "screams", "screamed", "screaming", "shouts", "shouted",
                        "shouting", "unfair", "unreasonable", "hard to work for", "impossible to please", "picks on me",
                        "plays favorites", "plays favourites", "takes it out on me", "criticizes me", "criticises me",
                        "criticizing me", "never happy", "nothing is good enough", "blames me", "bad boss",
                        "terrible boss", "horrible boss", "awful boss", "difficult boss", "bad manager",
                        "terrible manager", "horrible manager", "awful manager", "difficult manager",
                        "boss is difficult", "manager is difficult", "boss is terrible", "boss is awful",
                        "boss is horrible", "boss is bad", "manager is terrible", "manager is bad"]
SLACKER = ["lazy", "not doing their part", "not doing his part", "not doing her part", "not doing their share",
           "not doing his share", "not doing her share", "does not do their", "does not do his", "does not do her",
           "do not do their", "pull their weight", "pull his weight", "pull her weight", "pulling their weight",
           "pulling his weight", "pulling her weight", "pulls their weight", "pulls his weight", "pulls her weight",
           "pulled their weight", "pulled his weight", "pulled her weight", "slack*", "do all the work", "doing all the work",
           "doing their work", "doing his work", "doing her work", "covering for", "cover for", "picking up the slack",
           "never finish*", "never meets", "misses deadlines", "missing deadlines", "missed deadlines",
           "keeps missing", "always late", "unreliable", "does the bare minimum", "doing the bare minimum",
           "not contributing", "does not contribute", "on their phone all day", "on his phone all day",
           "on her phone all day"]

ENTRIES = [
    {"id": "work.conflict.coworker",
     "any": CONFLICT,
     "also": [PEER],
     "not": NOT_PERSONAL + ["employees", "two of my", "between two", "between my", "my staff", "i manage",
                            "as a manager", "i am a manager", "new manager", "team lead", "conflict resolution"],
     "answers": ["Wait until you're both calm, then talk privately: describe the issue rather than their "
                 "character ('When the slides changed without a heads-up, I had to redo my part'), listen to "
                 "their side and look for a fix you can both live with. Agree on how to handle it next time, "
                 "and if it keeps happening, bring in your manager or HR. "
                 "What was the disagreement about?"]},
    {"id": "work.conflict.between_employees",
     "any": ["two of my", "two employees", "two team members", "two people on my team", "two coworkers",
             "between two", "between my", "between employees", "between team members", "my employees",
             "my staff", "my team", "team members"],
     "also": [CONFLICT + ["do not like each other", "can not stand each other", "will not talk", "not speaking",
                          "drama", "bicker*", "resolve", "mediat*"]],
     "not": NOT_PERSONAL,
     "weight": 0.05,
     "answers": ["Meet each person separately first to hear their side, then bring them together to agree on "
                 "the facts, the shared goal and specific working rules, like who owns what and how they'll "
                 "communicate. Keep it about behaviors and the work, not personalities, write down what you "
                 "agreed and check in after a couple of weeks. "
                 "How long has the tension been going on?"]},
    {"id": "work.conflict.difficult_coworker",
     "any": DIFFICULT,
     "also": [COWORKER + ["someone on my team", "a team member", "one of my teammates", "people at my job"]],
     "not": NOT_PERSONAL + ["client*", "customer*", "boss*", "manager*", "supervisor*", "lazy", "slack*"],
     "answers": ["Stay polite and professional, keep your dealings focused on the work, and don't get pulled into "
                 "arguments. Raise one specific behavior privately and calmly ('When you cut me off in meetings, I "
                 "can't finish my update'), keep brief notes with dates, and go to your manager or HR if it "
                 "continues or turns into bullying. "
                 "What do they do that bothers you most?"]},
    {"id": "work.conflict.not_pulling_weight",
     "any": SLACKER,
     "also": [COWORKER + TEAM + ["someone on my team", "a team member", "one of my teammates", "my partner on",
                                 "my work partner", "at work", "the project", "our project", "work project"]],
     "not": NOT_PERSONAL + ["vendor*", "supplier*", "contractor*", "employee keeps", "my employee", "my employees",
                            "my staff", "my direct report*", "i manage", "as a manager", "i am a manager"],
     "answers": ["Talk to them privately first and ask what's getting in the way; they may be overloaded or "
                 "unclear on priorities. Agree on who owns each task and by when, ideally on a shared board or in "
                 "writing, and if deadlines keep slipping, take the facts and the impact on the project to your "
                 "manager rather than quietly doing their share. "
                 "Have you raised it with them yet?"]},
    {"id": "work.conflict.credit",
     "any": ["take credit", "takes credit", "taking credit", "took credit", "steal* credit", "stole credit",
             "steal* my idea*", "stole my idea*", "credit for my", "credit for our", "claims my work",
             "claimed my work", "claiming my work", "passed off my", "passing off my", "presented my work",
             "presenting my work as", "my ideas as their own", "my idea as their own", "my work as their own",
             "my work as his own", "my work as her own"],
     "not": FAMILY + SCHOOL,
     "answers": ["Make your work visible: send short written updates on what you've done, copy your manager on "
                 "key deliverables, and present your own work in meetings. If it happens again, raise it calmly "
                 "with the coworker ('I noticed the analysis I did was presented as yours'), and if it continues, "
                 "take the facts to your manager. "
                 "Has this happened more than once?"]},
    {"id": "work.conflict.gossip",
     "any": ["gossip*", "rumor*", "rumour*", "office drama", "drama at work", "workplace drama",
             "behind my back", "talks about people", "talk about people", "talking about people"],
     "also": [ANYONE + ["office", "job"]],
     "not": FAMILY + SCHOOL + ["celebrity", "celebrities", "magazine*", "girl*"],
     "answers": ["Don't feed it: change the subject, say something neutral like 'I'd rather not get into that', or "
                 "find a reason to step away. Keep personal details to yourself around the regular gossips, and "
                 "if the talk turns into harassment or targets someone, report it to your manager or HR. "
                 "Is the gossip about you or about others?"]},
    {"id": "work.conflict.office_politics",
     "any": ["office politics", "workplace politics", "politics at work", "political at work", "company politics",
             "corporate politics", "politics in the office", "politics in my office", "cliques at work",
             "office clique*", "work clique*"],
     "not": FAMILY + SCHOOL,
     "weight": 0.05,
     "answers": ["Office politics is mostly about relationships and visibility: stay friendly with people across "
                 "teams, learn who really makes decisions and what they care about, and make your results visible. "
                 "Stay out of gossip and side-taking, keep your word, and don't put anything in writing you "
                 "wouldn't want forwarded. "
                 "Is there a particular situation you're dealing with?"]},
    {"id": "work.manager.disagree",
     "any": ["disagree*", "push back", "pushback", "pushing back", "challenge my", "question my boss",
             "question my manager", "conflict*", "argument*", "argue*", "arguing", "not see eye to eye",
             "do not see eye to eye", "bad decision", "wrong decision", "different opinion*"],
     "also": [BOSS],
     "not": NOT_PERSONAL + ["i am a manager", "as a manager", "new manager", "my employees", "my staff",
                            "between two", "two of my", "landlord", "property manager", "customer*", "client*"],
     "answers": ["Pick a private moment rather than a meeting, start from the goal you share, then lay out your "
                 "concern with facts and an alternative: 'I want this launch to go well too; I'm worried about the "
                 "timeline, could we try X?' If they still decide the other way, accept it gracefully; being "
                 "reasonable earns you more say next time. "
                 "What's the decision you disagree with?"]},
    {"id": "work.conflict.micromanager",
     "any": ["micromanag*", "micro manag*", "checks on me", "checking on me", "checks up on me", "checking up on me",
             "watches my every move", "watching my every move", "breathing down my neck", "looking over my shoulder",
             "control freak", "does not trust me", "doesn't trust me", "second guess*", "every little detail"],
     "also": [BOSS],
     "not": ["what is micromanag*", "what does micromanag*", "i am micromanaging", "am i micromanaging",
             "stop micromanaging my", "my employees", "my staff"],
     "answers": ["Get ahead of them with updates: a short daily or weekly progress note before they ask often eases "
                 "the urge to check in. Then ask directly how they'd like to be kept informed and which decisions "
                 "you can make on your own, and build trust with on-time results before asking for more "
                 "independence. "
                 "How long have you worked with this manager?"]},
    {"id": "work.conflict.bad_boss",
     "any": BAD_BOSS,
     "also": [BOSS],
     "not": NOT_PERSONAL + ["micromanag*", "raise", "salary", "promotion", "day off", "time off", "vacation", "i am a manager",
                            "as a manager", "i am the boss", "be a good boss", "be a better boss", "be a good manager",
                            "be a better manager", "landlord", "property manager", "customer*", "client*"],
     "answers": ["Keep it professional and write down specific incidents with dates. Try one calm, private "
                 "conversation about a concrete behavior and how it affects your work, and ask what they need from "
                 "you. If it's bullying or nothing changes, go to HR or your boss's manager, and it's reasonable "
                 "to start a quiet job search; bad managers are one of the top reasons people leave. "
                 "What has your boss been doing?"]},
    {"id": "work.conflict.interrupting",
     "any": ["interrupt*", "talks over me", "talk over me", "talking over me", "cuts me off", "cut me off",
             "cutting me off", "speaks over me", "speaking over me", "let me finish", "get a word in"],
     "also": [ANYONE + ["meeting*", "office"]],
     "not": FAMILY + SCHOOL + ["internet", "wifi", "wi fi", "sleep", "power", "service", "signal", "stream*",
                               "phone keeps", "notifications", "chatty", "talks too much", "talk too much",
                               "will not stop talking", "keeps distracting"],
     "answers": ["Hold your ground politely in the moment: 'I'd like to finish my point, then I'm keen to hear "
                 "yours.' If it's a pattern, mention it privately and calmly ('I've noticed I often get cut off in "
                 "our meetings'), and ask whoever runs the meeting to go around the table so everyone gets a turn. "
                 "Is it one person or several?"]},
    {"id": "work.conflict.chatty_coworker",
     "any": ["talks too much", "talk too much", "talkative", "chatty", "will not stop talking", "never stops talking",
             "keeps talking", "constantly talking", "chats all day", "chatting all day", "distracts me",
             "keeps distracting me", "distracting me", "stops by my desk", "comes to my desk", "overshar*",
             "talks a lot", "talks my ear off", "chew my ear off"],
     "also": [COWORKER + ["someone on my team", "at work", "in the office", "desk", "cubicle", "office"]],
     "not": FAMILY + SCHOOL + ["phone", "social media", "noise", "music", "kid*"],
     "answers": ["Be friendly but clear: 'I'd love to hear about it at lunch, but I need to focus on this report "
                 "right now.' Headphones, a focus block in your shared calendar and a quick 'Can we catch up at "
                 "3?' signal you're busy without being rude, and most chatty coworkers adjust after a few "
                 "consistent replies. "
                 "Do you sit near them?"]},
]
