"""Grade-school community asks a definition can't answer: who community helpers are, why
communities have rules, and how to help or start volunteering in your community.

Kinds of community, the city council, public services and jobs like mail carrier are glossary
terms (pybot/glossary/school_extra.py, community_helpers.py); civics_basics.py covers citizens,
voting and government, and health_basics.py says why volunteering matters."""

_FAMILY = ["teen", "teens", "teenager*", "my kid", "my child", "my son", "my daughter", "toddler", "kids",
           "children", "parents"]

ENTRIES = [
    {"id": "school.community.helpers",
     "any": ["community helper", "community helpers", "people who help in the community",
             "people who help our community", "helpers in the community", "helpers in our community",
             "helpers in my community", "people who help us in the community", "jobs that help the community",
             "jobs that help people in the community", "people who help the community"],
     "answers": ["Community helpers are people whose jobs keep a community safe, healthy and running. Firefighters "
                 "and police officers keep us safe, doctors and nurses care for us when we're sick, teachers help us "
                 "learn, mail carriers bring letters and sanitation workers collect trash, and librarians, bus "
                 "drivers and farmers help too."]},
    {"id": "school.community.help_community",
     "any": ["help my community", "help our community", "help the community", "help your community",
             "help in my community", "help out in my community", "give back to my community",
             "give back to the community", "give back to our community", "contribute to my community",
             "contribute to the community", "make a difference in my community", "make my community better",
             "improve my community", "improve our community", "make our community better", "help my neighborhood",
             "help my neighbourhood", "help my town", "help my city", "help people in my community",
             "good member of the community", "good member of my community", "make a difference locally",
             "help their community", "help his community", "help her community", "kids help the community",
             "children help the community"],
     "not": ["business", "marketing", "church", "college application", "resume", "essay", "website", "police",
             "grant*"],
     "answers": ["You can help your community in lots of small ways: volunteer at a food bank, animal shelter or "
                 "library, join a park or beach clean-up, donate clothes and books you've outgrown, and check in on "
                 "elderly neighbors. Shopping at local businesses and going to town events helps too, and sites "
                 "like VolunteerMatch list local volunteer jobs."]},
    {"id": "school.community.start_volunteering",
     "any": ["volunteer", "volunteering", "volunteer work", "volunteer opportunities", "volunteer opportunity",
             "volunteer jobs"],
     "also": [["where", "how do i", "how can i", "how to", "start", "get started", "find", "near me", "looking for",
               "ways to", "opportunit*", "sign up", "get involved", "where should i"]],
     "not": _FAMILY + ["abroad", "overseas", "travel*", "trip", "resume", "cv", "firefighter*", "voluntourism",
                       "why", "benefit*", "college", "university", "scholarship", "hospital volunteer", "event",
                       "events", "recruit*", "manage", "organize", "organise", "my volunteers", "thank"],
     "answers": ["Start with a cause you care about, like hunger, animals, kids or the environment, and look for "
                 "local groups: food banks, animal shelters, libraries, hospitals and senior centers often need help. "
                 "Sites like VolunteerMatch and Idealist list opportunities near you, and a one-off event, like a "
                 "park clean-up, is an easy way to try it before signing up for regular shifts."]},
    {"id": "school.community.why_rules",
     "any": ["rules important", "rules are important", "rules matter", "need rules", "have rules",
             "rules in a community", "rules in the community", "rules in our community", "laws important",
             "laws are important", "need laws", "have laws", "follow rules", "follow the rules", "follow laws",
             "follow the law", "obey the law", "obey laws", "importance of rules", "importance of laws"],
     "also": [["why", "importance", "important", "what would happen", "what happens", "purpose", "point of",
               "reason", "reasons"]],
     "not": _FAMILY + ["game", "games", "sport*", "soccer", "football", "basketball", "chess", "card*", "house rules",
                       "my house", "screen", "grammar", "spelling", "work", "office", "boss", "roommate*", "dating",
                       "relationship", "golf", "tennis"],
     "answers": ["Rules and laws keep people in a community safe and treated fairly. They tell everyone what to "
                 "expect, like stopping at red lights or not taking what isn't yours, protect people and property, "
                 "and give a peaceful way to settle disagreements. Without them, the strongest or loudest people "
                 "would get their way, and everyday things like driving would be dangerous."]},

    {"id": "school.community.know_neighbors",
     "any": ["get to know my neighbors", "get to know my neighbours", "meet my neighbors", "meet my neighbours",
             "know my neighbors", "know my neighbours", "meet the neighbors", "meet the neighbours",
             "make friends with my neighbors", "make friends with neighbors", "befriend my neighbors",
             "introduce myself to my neighbors", "introduce myself to the neighbors", "get to know the neighbors",
             "connect with my neighbors", "get to know your neighbors", "meet new neighbors", "meet my new neighbors"],
     "not": ["noise", "noisy", "loud", "complain*", "dispute", "fence", "tree", "barking", "parking", "party"],
     "answers": ["Start small: say hello and introduce yourself when you see them outside, or knock with a simple treat or "
                 "note if you've just moved in. Chat about easy things like the street, pets or gardens, offer small "
                 "favors, and join local events or a neighborhood group or app like Nextdoor. A casual get-together, "
                 "even coffee on the porch, turns hellos into friendships."]},
    {"id": "school.community.good_community",
     "any": ["makes a good community", "make a good community", "good community", "strong community",
             "makes a community strong", "make a community strong", "healthy community", "great community",
             "makes a community great", "makes a community good"],
     "also": [["what", "how", "makes", "qualities", "characteristics"]],
     "not": ["college", "university", "school district", "where to live", "move to", "moving to", "apartment",
             "real estate", "reddit", "online", "discord", "forum", "game", "app"],
     "answers": ["A good community is one where people feel safe, welcome and connected. It usually has neighbors who "
                 "know and help each other, places to meet like parks, libraries and community centers, good schools "
                 "and services, and people who take part by volunteering, voting and caring for shared spaces. Respect "
                 "for differences keeps it strong."]},
    {"id": "school.community.libraries",
     "any": ["libraries important", "library important", "libraries are important", "importance of libraries",
             "importance of the library", "why do we need libraries", "why have libraries", "libraries matter",
             "libraries still important", "libraries still matter", "benefits of libraries", "benefits of a library",
             "purpose of a library", "purpose of libraries", "public library for", "library is important",
             "libraries do", "library do"],
     "not": ["code", "python", "javascript", "software", "programming", "npm", "java", "photo*", "music library",
             "steam", "game"],
     "answers": ["Libraries give everyone free access to books, e-books, the internet, computers and printers, whatever "
                 "their income. They run story times, homework help, job and language classes and local events, offer a "
                 "quiet place to study, and help people find reliable information, which makes them one of a "
                 "community's most important shared spaces."]},
]
