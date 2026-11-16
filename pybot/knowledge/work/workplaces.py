"""Work: kinds of workplaces (offices, open plan, coworking, remote, hybrid), remote work
(asking for it, finding remote jobs, working well from home, pros and cons) and office dress codes.

"workspace" also comes up when people organize or decorate a desk, so the workplace-types entry
needs a "types/popular/options" ask and excludes organizing, furniture and culture questions."""

REMOTE = ["work remotely", "working remotely", "remote work", "remote working", "work from home",
          "working from home", "work at home", "working at home", "wfh", "telecommute", "telecommuting",
          "telework", "teleworking", "remote job", "remote jobs", "remote position", "remote positions",
          "remote role", "remote roles", "hybrid work", "hybrid schedule", "hybrid job", "hybrid role",
          "remote option", "remote options", "remote days", "remote day", "work remote", "go remote",
          "home based job", "home based jobs", "jobs from home", "job from home", "do from home",
          "online jobs", "online job", "remote company", "remote companies"]


def _remote(key, also, answer, extra_not=()):
    return {"id": "work.remote." + key, "any": REMOTE, "also": [also],
            "not": ["remote control", "tv remote"] + list(extra_not), "answers": [answer]}


ENTRIES = [
    {"id": "work.workplace.types",
     "any": ["workspace", "workspaces", "work space", "work spaces", "workplace environment", "workplace environments",
             "work environment", "work environments", "working environment", "working environments", "workplace",
             "workplaces", "types of offices", "office types", "office spaces", "office space",
             "office environment", "office environments", "office setups", "work setting", "work settings",
             "places to work", "work setup", "work setups"],
     "also": [["types", "type of", "kinds", "kind of", "popular", "options", "environments", "styles", "examples",
               "workspaces", "which type", "which kind"]],
     "not": ["organize", "organizing", "organise", "declutter", "decluttering", "clean", "cleaning", "tidy",
             "decorate", "decorating", "ergonomic", "chair", "my desk", "standing desk", "lighting", "plants",
             "toxic", "hostile", "harassment", "bullying", "bully", "safety", "safe", "stress", "stressful",
             "inclusive", "diversity", "culture", "productive", "productivity", "focus", "motivated", "benefits",
             "injury", "injuries", "conflict", "conflicts", "communication", "home office", "hazard", "hazards",
             "accident", "accidents", "etiquette", "skills", "skill", "issues", "problems", "challenges", "perks",
             "wellness", "rules", "policies", "policy", "dress code", "attire", "wear", "clothes", "outfit",
             "relationships", "romance", "dating", "friendships", "friends"],
     "answers": ["The main options are traditional offices with private rooms or cubicles, open-plan offices, "
                 "coworking spaces like WeWork or Regus where you rent a desk or small office by the month, and "
                 "remote or hybrid setups that mix home and office days. Coworking suits freelancers and small teams "
                 "who want flexibility and company, while hybrid has become very common for office jobs."]},
    {"id": "work.workplace.coworking",
     "any": ["coworking", "co working", "cowork", "coworking space", "coworking spaces", "shared office",
             "shared offices", "shared workspace", "shared workspaces", "hot desk", "hot desking", "hot desks"],
     "answers": ["A coworking space is a shared office you rent by the day or month, with desks, Wi-Fi, meeting rooms "
                 "and usually coffee, run by chains like WeWork and Regus or by local independents. A flexible hot "
                 "desk is the cheapest option and a dedicated desk or private office costs more, so they suit "
                 "freelancers and remote workers who want structure and company without a long lease."]},
    {"id": "work.workplace.open_office",
     "any": ["open office", "open offices", "open plan", "open plan office", "open floor plan", "open concept office",
             "cubicle", "cubicles"],
     "not": ["decorate", "decorating", "organize", "organizing", "kitchen", "living room", "house", "home"],
     "answers": ["Open-plan offices make quick questions and teamwork easy, but they're noisier and full of "
                 "interruptions, so most people lean on headphones and book quiet rooms for focused work. Cubicles "
                 "and private offices give more privacy and focus but can feel isolating, which is why many "
                 "companies now mix open desks with small meeting rooms and phone booths."]},

    _remote("ask", ["can i", "could i", "can you", "ask", "asking", "request", "requesting", "convince", "allow",
                    "allowed", "let me", "boss", "manager", "employer", "permission", "possible", "negotiate",
                    "proposal", "is it possible"],
            "Often, yes: many employers allow remote or hybrid work, especially for office and computer-based roles. "
            "Check your company's policy first, then make a short case to your manager covering what you'd do from "
            "home, how you'll stay reachable and how results can be measured, and offer a trial of one or two "
            "remote days a week.",
            ["find", "finding", "sites", "websites", "where can i", "types", "kinds", "what jobs", "which jobs"]),
    _remote("find", ["find", "finding", "looking for", "search", "searching", "sites", "websites", "where", "get a",
                     "land", "apply", "types", "kinds", "kind of", "what jobs", "which jobs", "ideas", "popular",
                     "best", "good", "legit", "legitimate", "scam", "scams", "examples", "options", "common",
                     "what are some"],
            "Popular remote jobs include customer service rep, virtual assistant, software developer, online tutor or "
            "teacher, writer or editor, bookkeeper, graphic designer, and data entry or transcription. Look on "
            "FlexJobs, We Work Remotely and Remote.co, or on LinkedIn and Indeed with the remote filter, and steer "
            "clear of listings that ask you to pay upfront.",
            ["tips", "productive", "productivity", "pros", "cons", "advantages", "disadvantages"]),
    _remote("tips", ["tips", "productive", "productivity", "focus", "focused", "motivated", "motivation", "routine",
                     "distraction", "distractions", "distracted", "lonely", "isolated", "isolation",
                     "organized", "discipline", "boundaries", "balance", "advice", "stay on track"],
            "Keep set start and finish times, work from a dedicated spot rather than the couch or bed, and get dressed "
            "as if you were going in. Plan your top three tasks each morning, take a real lunch break away from the "
            "screen, and use a timer, like 50 minutes on and 10 off, to stay focused; a short walk before and after "
            "work can stand in for the commute.",
            ["pros", "cons", "advantages", "disadvantages", "desk", "chair", "monitor", "equipment"]),
    _remote("setup", ["desk", "chair", "setup", "set up", "home office", "monitor", "equipment", "workstation",
                      "ergonomic"],
            "A comfortable home office needs a desk at about elbow height, an adjustable chair with lower-back "
            "support, and a screen at arm's length with the top at eye level; a laptop stand plus a separate keyboard "
            "and mouse does the job. Add good light from the side or front, a headset with a mic for calls, and "
            "reliable Wi-Fi or an Ethernet cable."),
    _remote("pros_cons", ["pros", "cons", "benefits", "advantages", "disadvantages", "downsides", "drawbacks",
                          "better", "good idea", "worth", "is it good", "is remote work"],
            "Remote work saves commuting time and money and gives you more flexibility and focus, but it can get "
            "lonely, blur the line between work and home, and make you less visible to your boss. Hybrid setups, "
            "with a couple of office days a week, are a popular middle ground."),

    {"id": "work.dress.business_casual",
     "any": ["business casual", "smart casual"],
     "answers": ["Business casual is a step down from a suit: for men, chinos or dress trousers with a collared shirt "
                 "or polo, an optional blazer, and loafers or clean leather shoes; for women, trousers, a knee-length "
                 "skirt or a simple dress with a blouse or sweater, and flats or low heels. Skip jeans, T-shirts, "
                 "sneakers and anything ripped unless your office says otherwise."]},
    {"id": "work.dress.business_professional",
     "any": ["business attire", "business professional", "professional attire", "business formal",
             "formal business attire", "office attire", "work attire", "corporate attire", "professional dress"],
     "answers": ["Business professional means a suit in a dark neutral like navy, charcoal or black. For men, a "
                 "matching jacket and trousers, a light dress shirt, a conservative tie, a belt and polished leather "
                 "shoes; for women, a pantsuit or skirt suit, or a tailored dress with a blazer, plus closed-toe pumps "
                 "or flats. Keep colors muted and accessories simple."]},
]
