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
             "summer vacation", "summer holidays", "this summer"],
     "also": [_PARENT, ["learn", "learning", "reading", "academic", "academics", "educational", "skills", "behind",
                        "forget", "forgetting", "sharp", "math", "school"]],
     "not": ["camp near", "babysitter", "nanny", "daycare"],
     "answers": ["Keep it light and regular: 20 minutes of reading a day, with your library's summer reading "
                 "challenge, plus everyday math like cooking, shopping and board games. Museums, nature walks and a "
                 "summer camp add hands-on learning, and a workbook or Khan Academy a few times a week keeps skills "
                 "fresh without it feeling like school."]},
]
