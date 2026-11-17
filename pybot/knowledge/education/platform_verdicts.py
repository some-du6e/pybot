"""Is it worth it? Verdicts on learning platforms and apps: what each is best for, roughly what it
costs and its main catch. Each entry needs the platform's name and a verdict word ("worth it", "any
good", "good for", "should I use", "cost"), so a passing mention stays with other entries. "What is X"
and "have you heard of X" stay with the glossary (0.78), and "X or Y" with the compare tables."""

import re

VERDICT = ["worth it", "worth the money", "worth the price", "worth paying", "worth paying for", "worth the cost",
           "worth", "any good", "is it good", "good for", "legit", "legitimate", "really work", "does it work",
           "effective", "recommend it", "would you recommend", "do you recommend", "should i use", "should i try",
           "should i get", "should i buy", "should i pay", "should i sign up", "pros and cons", "what do you think",
           "thoughts on", "your opinion", "is it free", "how much does", "how much is", "cost", "costs", "price",
           "subscription", "good enough", "best for", "is good", "a good way", "a good place", "helpful", "useful",
           "a good", "good app", "good site", "good website", "good choice", "good option", "free", "really free"]
_NOT = ["difference", "differences", "versus", "vs", "compared", "better than"]


def _verdict(eid, names, answer, ask="", extra_not=(), extra_also=None):
    # +0.03 (0.60) puts a name-plus-verdict match over an entry that matched one phrase of the ask
    # ("become fluent", 0.59) but under lists that already name the platform ("Is Duolingo a good
    # option?" -> the language apps list, 0.67), glossary definitions and compare pairs (0.78+).
    also = [VERDICT] + ([extra_also] if extra_also else [])
    return {"id": "education.verdict." + eid, "any": names, "also": also, "not": _NOT + list(extra_not),
            "answers": [answer], "ask": ask, "weight": 0.03}


# Brilliant and Prodigy are everyday words too ("a brilliant idea", "a child prodigy", the band).
_LEARNING = ["app", "apps", "math", "maths", "logic", "learning", "learn", "course", "courses", "subscription",
             "premium", "science", "coding", "puzzles", "game", "kid", "kids", "child", "son", "daughter", "school",
             "grade", "student", "students", "study", "studying"]


_KID = ("son", "daughter", "child", "kid", "kids", "children", "grader", "graders", "grade", "elementary",
        "primary school", "middle school", "year old", "years old", "my boy", "my girl", "student", "students")
_GRADE = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th) grade\b|\bgrade (\d{1,2})\b|\b(\d{1,2})(?:st|nd|rd|th) grader")


def _khan(turn, ctx):
    padded = " %s " % turn.text
    if not any(" %s " % w in padded for w in _KID):
        return ("Yes, and it's completely free: it's one of the best places to learn or review math from arithmetic "
                "to calculus, plus science, economics, grammar and official SAT prep, with videos and practice that "
                "adapt to you. Adults use it a lot to fill gaps before college classes or a career change.")
    m = _GRADE.search(turn.text)
    num = next((g for g in m.groups() if g), None) if m else None
    course = "the grade %s math course" % num if num else "the math course for their grade"
    return ("Yes, it's free and organized by school grade, so a child can open %s and work through one unit at a "
            "time, with short videos, practice questions that give hints, and mastery points for progress. Link a "
            "parent account to see what they've done, and for ages 2 to 8, Khan Academy Kids is a separate free "
            "app with games and stories." % course)


ENTRIES = [
    _verdict("coursera", ["coursera", "coursera plus"],
             "Yes, if you want structured courses from real universities and companies: most can be audited free, "
             "and paid certificates run about $39 to $79 a month, or $399 a year for Coursera Plus. Its Google, IBM "
             "and Meta career certificates are respected starter credentials, though employers still care most "
             "about projects you can show.", "What would you like to learn?"),
    _verdict("udemy", ["udemy"],
             "It can be, for cheap practical skills like Excel, coding, design or marketing: courses often sell for "
             "$10 to $20 in its frequent sales and you keep them for life. Quality varies because anyone can teach, "
             "so check the rating, recent reviews and preview videos first, and don't expect employers to value the "
             "certificates much.", "What skill are you after?"),
    _verdict("edx", ["edx"],
             "Yes, for university-level learning: you can audit most courses from Harvard, MIT and others free, "
             "including CS50, watching the lectures and doing the practice. The catch is that graded assignments "
             "and the verified certificate cost extra, roughly $50 to $300, and audit access can end after the "
             "course's set length. It's strongest for academic subjects and programs like MicroMasters.",
             "What subject are you interested in?"),
    _verdict("futurelearn", ["futurelearn", "future learn"],
             "Partly: most FutureLearn courses can be joined free for a limited time, usually the length of the "
             "course plus a couple of weeks, with the videos, articles and discussions included. Keeping access, "
             "doing the tests and getting a certificate mean paying, either a one-off upgrade per course or an "
             "Unlimited subscription of roughly $250 to $300 a year. Courses come from universities such as Leeds, "
             "Glasgow and King's College London and take a few hours a week.", "What would you like to learn?"),
    _verdict("skillshare", ["skillshare"],
             "It's worth it if you'll take several classes: for about $14 a month billed yearly, after a free trial, "
             "you get thousands of short project-based classes in illustration, photography, video editing, design "
             "and crafts. It's light on career credentials, so for job skills look at Coursera or LinkedIn "
             "Learning.", "What would you like to make?"),
    _verdict("linkedin_learning", ["linkedin learning", "lynda"],
             "Often yes, especially because many public libraries and employers give it to you free: it has short, "
             "polished courses from vetted instructors on Excel, project management, design software, coding and "
             "leadership, and certificates show on your LinkedIn profile. Otherwise it's about $20 to $40 a month "
             "after a free trial.", "Is it for your current job or a career change?"),
    _verdict("codecademy", ["codecademy", "code academy"],
             "It's a good start: you write real code in the browser from the first lesson, with paths for Python, "
             "JavaScript, SQL and web development. The free tier covers the basics, and the paid plans (about $15 to "
             "$35 a month) add projects, quizzes and career paths. Try free options like freeCodeCamp and CS50 "
             "too.", "Which language do you want to learn?"),
    _verdict("freecodecamp", ["freecodecamp", "free code camp"],
             "Yes, and it's completely free: its self-paced curriculum takes you from HTML and CSS to JavaScript, "
             "Python and more through hundreds of hands-on exercises, and you earn certifications by building "
             "projects. It's mostly text, so pair it with YouTube videos if you like to watch first.",
             "What do you want to build?"),
    _verdict("masterclass", ["masterclass", "master class"],
             "It's worth it for inspiration more than step-by-step skills: about $10 to $20 a month billed yearly "
             "gets you beautifully filmed classes from stars like Gordon Ramsay on cooking or Margaret Atwood on "
             "writing, full of stories and mindset tips. For hands-on practice, Skillshare, Udemy or a local class "
             "teaches more.", "Which class caught your eye?",
             ["piano master class", "violin master class", "music master class"]),
    _verdict("duolingo", ["duolingo", "super duolingo", "duolingo plus"],
             "Yes, as a free daily habit: short game-like lessons build vocabulary and basic grammar in 40-plus "
             "languages, and streaks keep you coming back. On its own it won't make you conversational, so add "
             "listening, like podcasts and shows, and real speaking with a tutor or language partner. Super removes "
             "ads for about $7 a month billed yearly.", "Which language are you learning?",
             ["duolingo abc", "duolingo math", "duolingo music"]),
    _verdict("babbel", ["babbel"],
             "It's worth it if you want practical conversation and clear grammar: lessons are built around real "
             "dialogues in 14 languages, with review and speech recognition, for about $7 to $18 a month depending "
             "on the plan. It's more structured than Duolingo, but you'll still need to speak with real people to "
             "get fluent.", "Which language are you learning?"),
    _verdict("rosetta_stone", ["rosetta stone"],
             "It's decent but pricey: immersion lessons teach only in the new language, with pictures, audio and "
             "good pronunciation feedback, and the lifetime plan often goes on sale for about $150 to $200. Many "
             "learners find it slow on grammar and conversation, so a cheaper app like Babbel or Duolingo plus a "
             "tutor can do more.", "Which language are you learning?",
             ["museum", "egypt", "hieroglyph*"]),
    _verdict("khan_academy", ["khan academy"], _khan, "What subject are you working on?", ["khan academy kids"]),
    _verdict("khan_academy_kids", ["khan academy kids"],
             "Yes, and it's completely free with no ads or subscriptions: kids 2 to 8 get games, books and videos "
             "for early reading, writing, math and social skills, following a learning path that adapts to them. "
             "It's often recommended over paid apps like ABCmouse for the same age group.", "How old is your child?"),
    _verdict("brilliant", ["brilliant", "brilliant org", "brilliant app"],
             "It's worth it if you like learning by solving: interactive puzzles teach math, logic, science, data "
             "and coding concepts step by step in a few minutes a day. It costs about $12 to $25 a month after a "
             "free trial, and it builds intuition rather than test prep.", "What would you like to get better at?",
             ["brilliant idea", "brilliant student", "brilliant mind", "brilliant teacher", "so brilliant",
              "he is brilliant", "she is brilliant", "they are brilliant", "you are brilliant", "it is brilliant",
              "that is brilliant", "was brilliant", "brilliant at", "brilliant kid", "brilliant child"], _LEARNING),
    _verdict("quizlet", ["quizlet", "quizlet plus"],
             "Yes for flashcards: you can make or borrow sets in seconds and study with games and practice tests, "
             "which suits vocabulary and definitions. The free version has ads and limits some study modes, and "
             "Quizlet Plus is about $36 a year. For long-term memory, Anki's spaced repetition is free and "
             "stronger.", "What are you studying?"),
    _verdict("anki", ["anki"],
             "Yes for serious memorizing: it's free on computers and Android (a one-time $25 on iPhone) and uses "
             "spaced repetition to show each card just before you'd forget it, which is why medical students and "
             "language learners swear by it. The setup is clunky, so start with a shared deck.",
             "What are you memorizing?"),
    _verdict("abcmouse", ["abcmouse", "abc mouse"],
             "Many families find it worth it for ages 2 to 8: thousands of games, songs, books and puzzles follow a "
             "step-by-step path in reading, math and science, for about $13 a month or $60 a year. Khan Academy "
             "Kids covers much of the same ground free, so try that first and compare.", "How old is your child?"),
    _verdict("prodigy", ["prodigy", "prodigy math"],
             "Yes, for math practice kids actually want to do: the core game for grades 1 to 8 is free, and kids "
             "answer curriculum questions to win battles. The paid membership mostly adds in-game extras like pets "
             "and gear, so the free version is enough for learning.", "What grade is your child in?",
             ["child prodigy", "a prodigy", "musical prodigy", "band", "album", "song", "songs", "concert"],
             _LEARNING),
    _verdict("outschool", ["outschool"],
             "It's worth it for a child with a specific interest: live small-group classes on video for ages 3 to "
             "18, from Minecraft coding to Spanish to Harry Potter book clubs, usually $10 to $25 a session. Quality "
             "varies by teacher, so read reviews and try a one-time class first.", "What is your child into?"),
    _verdict("grammarly", ["grammarly"],
             "It's worth it for catching typos, grammar slips and unclear sentences in emails and essays, and the "
             "free version covers most basics. The paid plan (about $12 to $30 a month) adds tone and rewriting "
             "suggestions; check whether your school allows its AI writing features in assignments.",
             "Is it for school or work?"),
]
