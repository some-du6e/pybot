"""Shared word lists for the workplace-skills files (relationships, conflict, feedback, soft
skills, stress, balance, breaks). No ENTRIES here.

A people-at-work word is the usual `also` gate: the ask ("communicate", "deal with", "stress")
also fits family, school and sports, so an entry needs a work word and `not` lists keep out
messages about a partner, a child, a class or a sports team. Bare "work" is never a gate word:
"how does it work" and "work on my serve" are not about a job."""

COWORKER = ["coworker*", "co worker*", "colleague*", "workmate*", "officemate*", "office mate*",
            "people at work", "people i work with", "someone at work", "someone i work with", "guy at work",
            "woman at work", "girl at work", "people in my office", "person at work"]
BOSS = ["boss*", "manager*", "supervisor*", "team lead*", "line manager*", "my superior*"]
TEAM = ["my team", "our team", "the team", "my team's", "our team's", "the team's", "team at work", "work team",
        "team members", "team member", "my department", "our department", "my staff", "my employees",
        "my direct reports", "my reports"]
WORK = ["at work", "for work", "my work", "our work", "work environment", "work setting", "work related",
        "in the workplace", "workplace*", "work place", "job", "jobs", "my job", "office", "company", "career*",
        "professional*", "employer*", "employee*", "business", "workday", "workdays", "work day", "work week",
        "workweek", "shift", "shifts", "9 to 5", "nine to five", "coworker*", "co worker*", "colleague*",
        "boss*", "manager*", "supervisor*", "work hours", "working hours", "work schedule", "work life",
        "work and", "from work", "after work", "before work", "to work", "working full time", "full time job",
        "working long hours", "work long hours", "my workload", "workload"]

# Home, school and sports contexts that share the asks.
FAMILY = ["wife", "husband", "spouse", "my partner", "boyfriend", "girlfriend", "fiance", "fiancee", "son",
          "daughter", "kid", "kids", "child", "children", "teen", "teens", "teenager*", "toddler*", "baby",
          "my parents", "my mom", "my dad", "my mother", "my father", "brother", "sister", "sibling*", "in laws",
          "in law", "roommate*", "neighbor*", "neighbour*"]
FRIENDS = ["my friend", "my friends", "best friend", "friendship"]
SCHOOL = ["school", "classmate*", "my class", "in class", "homework", "group project*", "professor*", "student*",
          "college", "university", "semester", "exam", "exams", "studying", "my teacher"]
SPORT = ["coach", "coaches", "my coach", "game", "games", "season", "players", "teammate*", "league", "tournament*",
         "sport", "sports", "soccer", "football", "basketball", "baseball", "hockey", "volleyball", "softball",
         "rugby", "cricket", "swim team", "band", "choir", "orchestra"]
NOT_PERSONAL = FAMILY + FRIENDS + SCHOOL + SPORT

# Words that make an ask a "how do I get better at it" ask.
IMPROVE = ["improve*", "better", "develop*", "build*", "boost*", "strengthen*", "work on", "practice*", "practise*",
           "focus on", "learn", "learning", "tips", "advice", "ways to", "way to", "how can i", "how do i",
           "how to", "sharpen*", "enhance*", "grow", "growing", "become more", "be more", "get good at",
           "suggestions", "where do i start", "where should i start", "most important thing", "key thing"]
