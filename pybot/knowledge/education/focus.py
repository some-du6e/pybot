"""Focus while studying (task #202): paying attention in class (a student's or a parent's ask), long
study sessions without boredom, studying when tired, and notes by hand or on a laptop. Phone
distractions, procrastination and motivation are in study_habits.py; note-taking methods are the
edu.notes fallback topic and the glossary."""

from .words import MY_KID

_PARENT = MY_KID + ["parent", "parents", "mom", "dad", "mother", "father", "his teacher", "her teacher"]

_IN_CLASS_ME = ("Sit near the front, away from friends and windows, and keep your phone off and out of sight. Take "
                "notes by hand in your own words, since writing keeps your mind on the lesson, and try to ask or "
                "answer one question each class. Enough sleep and a real breakfast help more than people expect, and "
                "if your mind drifts in every class no matter what, talk to a counselor or doctor about it.")
_IN_CLASS_KID = ("Ask the teacher what they see: when it happens, in which subjects, and whether it's new. At home, "
                 "check the basics, since school-age kids need 9 to 12 hours of sleep, a real breakfast and little "
                 "screen time before bed. If it happens in every subject and at home too, ask the pediatrician or "
                 "school about checking vision, hearing and attention, ADHD included.")


def _in_class(turn, ctx):
    return _IN_CLASS_KID if any(turn.has(w) for w in _PARENT) else _IN_CLASS_ME


ENTRIES = [
    {"id": "education.focus.in_class",
     "any": ["concentrating in class", "concentrate in class", "focus in class", "focusing in class",
             "focused in class", "pay attention in class", "paying attention in class", "attention in class",
             "zone out in class", "zoning out in class", "zones out in class", "distracted in class",
             "daydream in class", "daydreaming in class", "daydreams in class", "focus during class",
             "concentrate during class", "focus during lectures", "focus in lectures", "concentrate in lectures",
             "pay attention in lectures", "paying attention in lectures", "pay attention during lectures",
             "focus at school", "concentrate at school", "pay attention at school", "focus in school",
             "concentrate in school", "pay attention in school", "attention span in class", "mind wanders in class",
             "mind wanders during class", "focus on the teacher", "listen in class", "listening in class",
             "zoning out during lectures", "zone out during lectures", "zoning out in lectures",
             "zone out in lectures", "zoning out during class", "zone out during class", "spacing out in class",
             "spacing out during class", "spacing out during lectures", "zoning out at school",
             "focus in lectures", "focused during lectures", "focused in lectures", "awake in lectures"],
     "not": ["my students", "as a teacher", "i am a teacher", "i teach", "my class"],
     "answers": [_in_class],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.focus.long_sessions",
     "any": ["without getting bored", "without being bored", "study for long hours", "study for hours",
             "studying for hours", "study for long periods", "study longer", "long study sessions",
             "long hours of studying", "study for a long time", "studying for a long time", "get bored studying",
             "get bored while studying", "get bored when i study", "bored when i study", "bored while studying",
             "bored studying", "studying is boring", "studying is so boring", "study is boring", "boring to study",
             "make studying fun", "make studying more fun", "make studying less boring", "make study fun",
             "make studying more interesting", "studying more interesting", "studying more fun",
             "study without getting tired", "long study session", "stay focused for longer",
             "focus for longer", "concentrate for longer", "focus for long periods", "concentrate for long periods"],
     "also": [["study", "studying", "studies", "revision", "revising", "homework", "exam", "exams", "test", "school",
               "class", "focus", "focused", "concentrate"]],
     "not": ["my students", "as a teacher", "i am a teacher", "my son", "my daughter", "my child", "my kid"],
     "answers": ["Don't try to grind for hours straight: work in 45 to 50-minute blocks with 10-minute breaks away "
                 "from your desk, and switch subjects or methods each block, like flashcards, then practice "
                 "problems, then explaining it out loud. Set a small goal for every block, study with a friend now "
                 "and then, and keep water and a snack nearby so you aren't hunting for excuses to stop."],
     "weight": 0.05},
    {"id": "education.focus.tired",
     "any": ["study when i am tired", "study when tired", "studying when tired", "studying when i am tired",
             "study while tired", "studying while tired", "too tired to study", "too tired to do homework",
             "tired to study", "energy to study", "study after work", "studying after work", "study after a long day",
             "studying after a long day", "study after a long shift", "motivated to study when", "study when exhausted",
             "studying when exhausted", "too exhausted to study", "sleepy when i study", "sleepy while studying",
             "tired when i study", "tired while studying", "tired after school"],
     "also": [["study", "studying", "homework", "revision", "exam", "exams", "tired", "exhausted", "sleepy"]],
     "not": ["my students", "as a teacher", "i am a teacher", "my son", "my daughter", "my child", "my kid"],
     "answers": ["Study at your most alert time, since 25 minutes before dinner beats an hour at midnight, and start "
                 "with something easy, like flashcards, to get going. Sit at a desk in bright light rather than in "
                 "bed, drink water and stand up between blocks. If you're tired all the time, sleep is the real fix: "
                 "7 to 9 hours for adults and 8 to 10 for teens, on a regular schedule."],
     "weight": 0.15},
    {"id": "education.notes.hand_or_laptop",
     "any": ["by hand or on a laptop", "by hand or on my laptop", "by hand or on a computer", "by hand or laptop",
             "hand or laptop", "laptop or by hand", "laptop or paper", "paper or laptop", "paper or a laptop",
             "pen and paper or", "handwritten or typed", "typed or handwritten", "type or write", "write or type",
             "typing or writing", "writing or typing", "handwriting or typing", "typing or handwriting",
             "handwritten notes", "typing notes", "typing my notes", "type my notes", "type notes",
             "write notes by hand", "writing notes by hand", "notes by hand", "digital notes", "ipad or paper",
             "tablet or paper", "paper or digital", "digital or paper", "notes on a laptop", "notes on my laptop",
             "notes on a computer", "notes on a tablet", "notes on an ipad", "notes on my ipad", "laptop for notes",
             "ipad for notes", "tablet for notes", "computer for notes"],
     "also": [["notes", "note taking", "notetaking", "note", "lecture", "lectures", "class", "classes", "study",
               "studying", "school", "college"]],
     "answers": ["For learning, writing by hand usually wins: studies find students who handwrite notes understand "
                 "and remember concepts better, because you can't copy every word and have to summarize as you go. "
                 "A laptop is faster and easier to search, so it suits fast lectures full of detail, and a tablet "
                 "with a stylus gives you some of both. Whichever you use, turn off notifications and review your "
                 "notes within a day."],
     "ask": "",
     "weight": 0.1},
]
