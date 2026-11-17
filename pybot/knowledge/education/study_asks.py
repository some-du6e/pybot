"""Study asks the topic fallbacks used to win with the wrong tips: staying focused while reading
(it got workday productivity) and a pile of homework due tonight (it got the work-and-school
balance answer, which asks about job shifts)."""

from .words import MY_KID

_READ_FOCUS = ["focus", "focused", "focusing", "concentrate", "concentrating", "concentration", "attention",
               "distracted", "distraction*", "zone out", "zoning out", "mind wanders", "mind wandering",
               "remember", "retain", "retaining", "forget", "absorb", "sink in", "understand", "engaged"]
_TEXTBOOK = ["textbook", "textbooks", "reading assignment*", "assigned reading", "reading for school",
             "reading for class", "school reading", "class reading", "course reading", "readings for class",
             "chapters for class"]
_HOMEWORK_PILE = ["lot of homework", "lots of homework", "so much homework", "too much homework", "tons of homework",
                  "loads of homework", "pile of homework", "mountain of homework", "homework tonight",
                  "homework due", "homework to do", "homework to finish", "lot of assignments", "lots of assignments",
                  "so many assignments", "too many assignments", "assignments due"]

_READ_ANSWER = ("Read with a question in mind: skim the headings and summary first and turn them into questions, then "
                "read to answer them. Keep a pencil in hand for short margin notes, and stop after each section to sum "
                "it up from memory in a sentence. Reading in 20 to 30-minute bursts with your phone in another room "
                "keeps your focus from drifting.")

ENTRIES = [
    {"id": "education.reading.active",
     "any": ["active reading", "actively read", "read actively", "reading actively", "focus while reading",
             "focused while reading", "focus when reading", "focused when reading", "focus during reading",
             "concentrate while reading", "concentrate when reading", "concentrating while reading",
             "concentrating when reading", "focus on reading", "focus on my reading", "concentrate on reading",
             "concentrate on my reading", "remember what i read", "retain what i read", "remembering what i read",
             "retaining what i read", "forget what i read", "zone out while reading", "zone out when reading",
             "distracted while reading", "distracted when reading", "mind wanders when i read",
             "mind wanders while reading", "engaged while reading", "engage with what i read"],
     "not": MY_KID + ["my students", "speed reading", "read faster", "reading faster", "book club"],
     "answers": [_READ_ANSWER],
     "ask": "What subject is the reading for?"},
    {"id": "education.reading.textbook_focus",
     "any": _TEXTBOOK,
     "also": [_READ_FOCUS],
     "not": MY_KID + ["my students", "buy", "cheap", "rent", "sell", "where can i get"],
     "answers": [_READ_ANSWER],
     "ask": "What subject is the reading for?"},
    {"id": "education.homework.pile_tonight",
     "any": _HOMEWORK_PILE,
     "also": [["overwhelmed", "overwhelming", "stressed", "stress", "stressing", "panic*", "manage my time",
               "time management", "manage time", "managing my time", "plan my time", "where to start",
               "where do i start", "where to begin", "where do i begin", "get it all done", "get everything done",
               "get it done", "finish it all", "finish everything", "break it down", "prioritize"]],
     "not": MY_KID + ["my students", "assign homework", "assigning homework", "should i give", "how much homework should"],
     "answers": ["Make a quick list of everything due, with the earliest deadline first, and guess how long each piece "
                 "will take. Then work in 25-minute blocks with 5-minute breaks and your phone in another room, "
                 "starting with one quick task to get moving. If it truly won't all fit tonight, email your teacher "
                 "early instead of staying up all night."],
     "ask": "What's due first?"},
]
