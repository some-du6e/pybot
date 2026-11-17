"""Work: feedback. Giving constructive feedback, taking criticism or a bad review well, asking
for feedback, and a manager dealing with an employee who is underperforming.

"Feedback" alone also means product reviews and customer surveys, so each entry needs a work
person or a giving/taking verb; performance-review preparation ("what should I bring to my
review") stays in pay.py."""

from ._people import BOSS, COWORKER, FAMILY, SCHOOL, TEAM

FEEDBACK = ["feedback", "criticism", "critique*", "constructive comments"]
GIVE = ["give", "giving", "gave", "provide", "providing", "offer", "offering", "deliver*", "share", "sharing",
        "tell", "telling", "point out", "bring up", "address"]
NOT_PRODUCT = ["product*", "customer feedback", "customer survey*", "survey*", "review on", "online review*",
               "yelp", "google review*", "amazon", "website", "app", "restaurant", "hotel", "teacher", "essay",
               "writing group", "my writing", "my art", "my drawing", "piano", "my singing", "dog", "cat", "puppy"]
EMPLOYEE = ["my employee*", "an employee", "one of my employees", "my staff", "a staff member", "my direct report*",
            "my report", "someone on my team", "a team member", "one of my team", "team member", "my team",
            "my intern", "new hire", "my assistant", "underperform*", "i manage", "as a manager", "i am a manager",
            "i am a new manager", "i supervise", "as a supervisor", "as a team lead"]
# The message is from the manager's side ("one of my employees..."), not the employee's.
MANAGER_SIDE = ["my employee*", "one of my employees", "my staff", "my direct report*", "i manage", "as a manager",
                "i am a manager", "i am a new manager", "i supervise", "as a supervisor", "as a team lead"]

ENTRIES = [
    {"id": "work.feedback.give",
     "any": GIVE,
     "also": [FEEDBACK + ["constructive", "how they are doing", "what they did wrong", "they did wrong",
                          "they are doing wrong"],
              COWORKER + TEAM + BOSS + ["employee*", "staff", "at work", "workplace*", "intern*", "someone",
                                        "a peer", "my peers", "people", "others", "colleague"]],
     "not": NOT_PRODUCT + FAMILY + SCHOOL + ["coach", "players", "athlete*"],
     "answers": ["Use the SBI model: describe the Situation, the specific Behavior and its Impact ('In Tuesday's "
                 "client call, you interrupted twice and she seemed frustrated'). Do it privately and soon, ask for "
                 "their view, agree on one next step, and give praise just as specifically, and more often than "
                 "criticism. "
                 "What's the feedback about?"]},
    {"id": "work.feedback.receive",
     "any": ["negative feedback", "critical feedback", "harsh feedback", "tough feedback", "bad feedback",
             "constructive criticism", "criticism", "criticized", "criticised", "criticizes me", "criticises me",
             "handle feedback", "handling feedback", "take feedback", "taking feedback", "accept feedback",
             "accepting feedback", "receive feedback", "receiving feedback", "react to feedback",
             "respond to feedback", "responding to feedback", "bad performance review", "bad review",
             "poor review", "negative review", "poor performance review", "negative performance review",
             "written up", "got written up", "performance improvement plan", "put on a pip", "on a pip"],
     "also": [BOSS + COWORKER + ["at work", "workplace*", "my job", "my review", "performance", "my work",
                                 "for work", "job", "pip", "written up", "professional*"]],
     "not": NOT_PRODUCT + FAMILY + SCHOOL + MANAGER_SIDE + ["give", "giving", "how do i deliver", "deliver"],
     "answers": ["Listen without defending yourself, thank them, and ask for a concrete example and what good "
                 "would look like. Give yourself a day to cool off, separate the useful part from the delivery, "
                 "then come back with a short plan; checking in a few weeks later shows you took it seriously. "
                 "What was the feedback about?"]},
    {"id": "work.feedback.ask",
     "any": ["ask for feedback", "asking for feedback", "ask my boss for feedback", "ask my manager for feedback",
             "get feedback", "getting feedback", "get more feedback", "request feedback", "requesting feedback",
             "ask for input", "how am i doing", "how i am doing", "where i stand", "what i could do better",
             "what i can improve", "never gives feedback", "no feedback", "does not give feedback",
             "never get feedback", "solicit feedback"],
     "also": [BOSS + COWORKER + TEAM + ["at work", "workplace*", "my job", "my work", "job", "one on one*",
                                        "performance"]],
     "not": NOT_PRODUCT + FAMILY + SCHOOL,
     "answers": ["Ask specific questions instead of 'Any feedback?': try 'What's one thing I could do better in "
                 "client meetings?' or 'What should I keep doing?'. Asking regularly, at the end of projects or in "
                 "one-on-ones, makes honest answers easier, and thanking people for criticism keeps it coming. "
                 "Do you have regular one-on-ones with your manager?"]},
    {"id": "work.feedback.underperformer",
     "any": ["underperform*", "not performing", "poor performance", "performance issue*", "performance problem*",
             "not meeting expectations", "falling behind", "keeps missing deadlines", "misses deadlines",
             "missing deadlines", "keeps making mistakes", "makes a lot of mistakes", "lazy", "not doing their job",
             "not doing his job", "not doing her job", "bad review", "negative review", "bad performance review",
             "tough conversation", "difficult conversation", "hard conversation", "tough feedback",
             "negative feedback", "constructive feedback", "always late", "keeps showing up late",
             "shows up late", "attitude problem", "slacking"],
     "also": [EMPLOYEE],
     "not": FAMILY + SCHOOL + ["coach", "players"],
     "weight": 0.05,
     "answers": ["Prepare specific examples and the standard you expect, then talk privately and early, not as a "
                 "surprise at review time. Describe the gap, ask what's getting in the way, agree on two or three "
                 "concrete goals with dates and the support you'll give, and follow up regularly in writing. "
                 "Have you already talked with them about it?"]},
]
