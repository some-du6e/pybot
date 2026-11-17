"""Talking and listening at home: the whole family, and parents with their kids.

Without these, "How can my family communicate better?" went to the school entry on communication
skills (main points, clear emails). Teens who pull away belong to `family.parenting.teen_distance`,
family meetings to `family.household.meeting`, fights to the sibling and conflict entries.
"""

from .words import KIDS

_NOT_HOME = ["coworker*", "co worker*", "colleague*", "boss", "manager", "team", "teams", "teammate*", "workplace",
             "at work", "employee*", "client*", "customer*", "classmate*", "teacher*", "professor*", "dog", "dogs",
             "puppy", "cat", "cats", "pet", "pets", "communication style*", "communication skills"]

ENTRIES = [
    {"id": "family.communication.home",
     "any": ["communicat*", "talk more", "talk to each other", "talking to each other", "talk openly", "open up more",
             "listen to each other", "listening to each other", "understand each other", "argue less",
             "fewer arguments", "on the same page", "talk things out", "talk things through", "express our feelings",
             "share our feelings", "talk about feelings", "talk about our feelings", "keep talking"],
     "also": [["family", "families", "family's", "household", "at home", "family members", "my parents and i",
               "me and my parents", "my family and i", "me and my family"]],
     "not": _NOT_HOME + ["sibling*", "brother*", "sister*", "in law", "in laws", "grandparent*", "grandma*",
                         "grandpa*", "stepkid*", "stepchild*", "deaf", "sign language", "autis*", "nonverbal"],
     "answers": ["Make regular, screen-free time to talk, like dinners together a few nights a week and a short "
                 "weekly family meeting to plan and sort out problems. When someone shares, listen to understand "
                 "instead of jumping in to fix or judge, repeat back what you heard, and use 'I feel...' statements "
                 "rather than blame. Car rides and walks side by side make harder talks easier."],
     "ask": "Is it with one person in particular, or the whole family?"},
    {"id": "family.communication.kids",
     "any": ["communicat*", "conversation*", "better listener", "good listener", "active listening",
             "listening skills", "listen to my", "listening to my", "listen better", "really listen",
             "talk to my kids more", "talk with my kids more", "get my kids to talk", "get my son to talk",
             "get my daughter to talk", "get my child to talk", "get them to talk", "tell me about their day",
             "tell me about his day", "tell me about her day", "how was school"],
     "also": [KIDS],
     "not": _NOT_HOME + ["baby", "babies", "newborn*", "infant*", "speech", "speech delay", "nonverbal", "autis*",
                         "divorce*", "separat*", "died", "death", "passed away", "sex", "puberty", "period",
                         "periods", "adopted", "adoption", "therap*", "doctor", "school counselor", "shy",
                         "friend", "friends", "make conversation", "making conversation", "strangers", "social skills",
                         "public speaking", "skills", "teach my", "teaching my", "teach them", "teach kids"],
     "answers": ["Put your phone down and get on their level, ask open questions like 'What was the best part of "
                 "your day?' instead of 'How was school?', and listen without jumping in to fix, lecture or judge. "
                 "Naming their feeling ('That sounds really frustrating') shows you get it and keeps them talking. "
                 "Kids often open up most at bedtime, over a snack or side by side in the car."],
     "ask": "What's the hardest thing to talk about with them right now?"},
    {"id": "family.communication.grades",
     "any": ["grades", "bad grade*", "failing", "failed a test", "failed my", "report card", "test score*",
             "bad mark*", "low grade*"],
     "also": [["tell my parents", "talk to my parents", "talking to my parents", "telling my parents", "tell my mom",
               "tell my dad", "tell my mum", "talk to my mom", "talk to my dad", "my parents will"]],
     "answers": ["Tell them yourself before they find out, at a calm moment, and be honest about what happened. Bring "
                 "a plan: which subjects slipped, what you'll change, like a study schedule, extra help from the "
                 "teacher or a tutor, and what support you'd like from them. Parents usually take a plan much better "
                 "than excuses."],
     "ask": ""},
]
