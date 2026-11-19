"""Finding and reaching the people who represent you: "How can I find out who my city council
representatives are?", "Who is my congressman?", "How do I contact my senator?", and whether
council meetings are open to the public. People ask these after a first question about local
government or a community problem, where the plain reading fell back or gave a civics
definition. What a council does and how to take part are in community_life.py; writing to a
council member is school.community.contact_council (everyday_people.py)."""

_OFFICIAL = ["representative", "representatives", "congressman", "congresswoman", "congressmen", "congresswomen",
             "congressperson", "member of congress", "senator", "senators", "state senator*", "council member*",
             "councilmember*", "councilman", "councilwoman", "councilor*", "councillor*", "alderman", "aldermen",
             "alderperson", "legislator*", "assemblyman", "assemblywoman", "assembly member*", "elected official*",
             "my rep", "my reps"]
# Representatives that are not elected: sales and service reps, union and student reps, agents.
_NOT_ELECTED = ["sales rep*", "sales representative*", "customer service", "customer rep*", "service rep*",
                "account rep*", "insurance", "bank", "union rep*", "student council", "class representative*",
                "student representative*", "real estate", "agent", "agents", "salary", "become a", "run for",
                "running for", "how many", "how long", "term", "terms", "what does a", "what do", "difference",
                "history", "first", "oldest", "youngest", "famous"]

ENTRIES = [
    {"id": "civic.officials.find_mine",
     "any": _OFFICIAL,
     "also": [["who is my", "who are my", "who my", "who is our", "who are our", "who our", "find out who",
               "find my", "find our", "look up", "lookup", "how do i find", "how can i find", "how do i know who",
               "how can i know who", "how do i figure out who", "who represents", "represents me", "represent me",
               "represents us", "represent us", "my district", "which district"]],
     "not": _NOT_ELECTED,
     "weight": 0.1,
     "answers": ["Enter your home address at usa.gov/elected-officials: it lists everyone who represents you, from "
                 "your two US senators and your House member down to your governor and state legislators, with "
                 "links to their sites. For city council, your city's website has a council district map or an "
                 "address lookup, and the city clerk's office can tell you over the phone."],
     "ask": ""},
    {"id": "civic.officials.contact",
     "any": [w for w in _OFFICIAL if not w.startswith(("council", "alder"))],
     "also": [["contact", "reach", "call", "email", "e mail", "write to", "write a letter", "send a letter",
               "get in touch", "talk to", "speak to", "message", "phone"]],
     "not": _NOT_ELECTED + ["city council", "town council", "council"],
     "weight": 0.1,
     "answers": ["Calling the local district office is the quickest way to be heard: the number is on the "
                 "official's website (house.gov or senate.gov for Congress, your state legislature's site for state "
                 "lawmakers) or at usa.gov/elected-officials. Give your name and ZIP code so staff know you're a "
                 "constituent, name the bill or issue, and say what you want them to do; messages through the "
                 "website's contact form are logged the same way."],
     "ask": ""},
    {"id": "civic.council.meetings_open",
     "any": ["council meeting*", "city council", "town council", "town hall meeting*", "school board meeting*",
             "county board meeting*", "board of supervisors", "public meeting*", "commission meeting*"],
     "also": [["open to the public", "open to everyone", "open to anyone", "public", "can anyone", "anyone can",
               "can i attend", "can i go", "can we attend", "can we go", "allowed to attend", "allowed to go",
               "allowed to speak", "can i speak", "can i watch", "watch online", "livestream*", "sit in"],
              ["are", "is", "can", "do", "does", "allowed"]],
     "not": ["student council", "work meeting", "zoom", "wear", "outfit", "minutes template", "run for", "become"],
     "answers": ["Yes, almost always: open-meeting laws require city council and school board meetings to be "
                 "public, and most set aside time for public comment, usually two or three minutes a speaker after "
                 "you sign up. The schedule and agenda are on the city's website, and many cities livestream the "
                 "meetings and post the recordings."],
     "ask": ""},
]
