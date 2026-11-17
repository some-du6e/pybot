"""Parents' school worries: a child struggling at school, motivating a child to study, choosing
a school and summer learning. Kids' homework, reading and starting school are in family/parenting.py."""

from .words import MY_KID

_PARENT = MY_KID + ["parent", "parents", "mom", "dad", "mother", "father"]

ENTRIES = [
    {"id": "education.parents.struggling",
     "any": ["struggling in school", "struggling at school", "struggles in school", "struggles at school",
             "struggling with school", "falling behind", "behind in school", "bad grades", "failing",
             "grades are slipping", "grades slipping", "grades are dropping", "grades dropping", "grades have dropped",
             "doing poorly", "not doing well in school", "not doing well at school", "hates school",
             "does not like school", "trouble in school", "trouble at school", "difficulty in school",
             "poor grades", "low grades"],
     "also": [_PARENT],
     "not": ["homework", "reading", "bully*", "bullied", "friends", "lonely", "teacher here", "i am a teacher",
             "my students"],
     "answers": ["Start by talking with your child and their teacher to pin down the cause: one subject, a learning "
                 "or attention difficulty, vision or hearing, friendships, or too little sleep. Then set a regular "
                 "homework time and place, check in on assignments weekly, praise effort over grades, and ask the "
                 "school about tutoring or an evaluation if a learning issue might be involved. Which subjects are hardest for them right now?"]},
    {"id": "education.parents.motivate",
     "any": ["motivate", "motivated", "motivating", "get him to study", "get her to study", "get them to study",
             "make him study", "make her study", "will not study", "refuses to study", "does not want to study",
             "does not care about school", "does not care about grades", "not interested in school", "lazy"],
     "also": [_PARENT, ["study", "studying", "school", "schoolwork", "grades", "learn", "learning", "exams",
                        "tests", "classes"]],
     "not": ["homework", "reading", "read", "exercise", "sports", "chores", "clean", "teacher here",
             "i am a teacher", "my students"],
     "answers": ["Give them more ownership: let them choose when and where they study within limits, help break big "
                 "tasks into small steps, and connect school to goals they care about. Praise effort and progress "
                 "rather than grades, keep phones out of the room during study time, and talk to the teacher if the "
                 "change is sudden, since it can signal a struggle with the material or with friends. How old is your child?"]},
    {"id": "education.parents.adhd",
     "any": ["adhd", "attention deficit", "attention problems", "trouble focusing", "can not focus",
             "can not sit still", "easily distracted"],
     "also": [_PARENT, ["homework", "schoolwork", "school", "study", "studying", "class", "grades", "teacher"]],
     "not": ["teacher here", "i am a teacher", "my students"],
     "answers": ["Break homework into short chunks with a timer and a movement break between them, set up a quiet spot "
                 "with only what's needed on the desk, and use a simple checklist they tick off. Ask the school about "
                 "a 504 plan or IEP for accommodations like extra time, seating near the teacher or a daily "
                 "home-school check-in."]},
    {"id": "education.parents.gifted",
     "any": ["gifted", "advanced for", "ahead of", "bored in school", "bored at school", "not challenged",
             "keep them challenged", "keep him challenged", "keep her challenged", "too easy"],
     "also": [_PARENT],
     "not": ["gift", "gifts", "present", "presents", "teacher here", "i am a teacher", "my students"],
     "answers": ["Go deeper rather than piling on more of the same: projects on their own interests, books above their "
                 "grade, puzzles and strategy games, and clubs or contests like math circles, science olympiad or "
                 "coding. Ask the school about its gifted program or moving up a grade in one subject, and find a "
                 "mentor who shares their passion."]},
    {"id": "education.parents.test_prep",
     "any": ["standardized test", "standardized tests", "state test", "state tests", "state testing",
             "standardized testing", "test prep", "prepare for tests", "prepare for the test", "end of year tests"],
     "also": [_PARENT],
     "not": ["teacher here", "i am a teacher", "my students", "sat", "act", "the sat", "the act"],
     "answers": ["Keep it low-key: try the sample questions on your state's or the test's website so the format feels "
                 "familiar, read together every day, and practice simple strategies like reading every answer choice "
                 "and skipping hard questions to come back to. The week of the test, protect sleep and breakfast and "
                 "praise effort over scores."]},
    {"id": "education.parents.talk_to_teacher",
     "any": ["talk to my child's teacher", "talk to my son's teacher", "talk to my daughter's teacher",
             "talk to his teacher", "talk to her teacher", "talk to the teacher", "talk to their teacher",
             "speak to my child's teacher", "speak to my son's teacher", "speak to my daughter's teacher",
             "speak to the teacher", "approach the teacher", "approach my child's teacher", "complain to the teacher",
             "problem with the teacher", "problem with my child's teacher", "problem with his teacher",
             "problem with her teacher", "issue with the teacher"],
     "answers": ["Email to ask for a short meeting rather than raising it at pickup, and open with the goal you share: "
                 "your child doing well. Describe specific situations calmly, ask what the teacher sees in class, and "
                 "agree on one or two next steps and a date to check in. If nothing changes, the counselor or "
                 "principal is the next step."]},
    {"id": "education.parents.learn_to_read",
     "any": ["start reading", "learn to read", "learning to read", "learn how to read", "start learning to read",
             "teach my child to read", "teach my son to read", "teach my daughter to read", "teach them to read",
             "teach him to read", "teach her to read", "ready to read"],
     "also": [_PARENT + ["toddler", "preschooler", "kindergartener", "year old"]],
     "not": ["read more", "love reading", "reluctant reader", "hates reading", "teacher here", "my students"],
     "answers": ["Most children learn to read between about 5 and 7, and there's a wide normal range. Pre-reading "
                 "skills start much earlier: read aloud every day from babyhood, play rhyming games, and around 3 or 4 "
                 "point out letters and their sounds. A phonics app like Duolingo ABC or Starfall helps once they "
                 "show interest, without pushing."]},
    {"id": "education.parents.choose_school",
     "any": ["choose a school", "choosing a school", "pick a school", "picking a school", "right school",
             "choose between schools", "deciding between schools", "which school", "best school", "good school",
             "school for my", "find a school", "finding a school", "new school for"],
     "also": [_PARENT],
     "not": ["college", "university", "driving school", "dance school", "music school", "cooking school",
             "dog", "puppy"],
     "answers": ["Visit the schools you're considering on a normal school day and look at class sizes, how they "
                 "teach reading and math, how they handle behavior, and extras like arts, sports and after-school "
                 "care. Ask other parents what they like and don't, check your state's school report card, and weigh "
                 "the commute; a good fit for your child beats a high ranking."]},
    {"id": "education.parents.summer_learning",
     "any": ["summer slide", "summer learning", "over the summer", "during the summer", "summer break",
             "summer vacation", "summer holidays", "this summer", "for the summer", "off for the summer",
             "summer activities", "summer months"],
     "also": [_PARENT, ["learn", "learning", "reading", "academic", "academics", "educational", "skills", "behind",
                        "forget", "forgetting", "sharp", "math", "school"]],
     "not": ["camp near", "babysitter", "nanny", "daycare"],
     "answers": ["Keep it light and regular: 20 minutes of reading a day, with your library's summer reading "
                 "challenge, plus everyday math like cooking, shopping and board games. Museums, nature walks and a "
                 "summer camp add hands-on learning, and a workbook or Khan Academy a few times a week keeps skills "
                 "fresh without it feeling like school."]},
]
