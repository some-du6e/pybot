"""Exams: test nerves, cramming, preparing for a test in a given subject or format, and the
standardized and graduate admissions tests. What the tests are lives in the glossary."""

from .words import HOWTO, TEST

_PREP = HOWTO + ["study", "studying", "prepare", "preparing", "prep", "get ready", "revise", "revising", "review",
                 "reviewing", "pass", "ace", "do well", "do better", "score", "practice"]
_NERVES = ["nervous", "anxious", "anxiety", "scared", "panic", "panicking", "stressed", "stress", "freak out",
           "worried", "nerves", "dread",
           # a test already failed is education.class.failed_test
           "failed", "bombed", "flunked", "got an f", "did badly", "did poorly", "did terribly"]


def _by_words(table, default):
    def answer(turn, ctx):
        for words, text in table:
            if any(turn.has(w) for w in words):
                return text
        return default
    return answer


_ADMISSION_TESTS = (
    (("gre",),
     "Start with the official material from ETS: the free POWERPREP practice tests and The Official Guide to the "
     "GRE General Test. Manhattan Prep's 5 lb. Book of GRE Practice Problems and Magoosh's online course are "
     "popular for extra practice. Most people study for one to three months and take a timed practice test every "
     "couple of weeks."),
    (("gmat",),
     "Start with the GMAT Official Guide and the free official practice exams on mba.com, then add a course like "
     "Target Test Prep or Manhattan Prep if you want structure. Most people study for two to three months, and "
     "full timed practice tests are the best way to track progress."),
    (("lsat",),
     "LSAC's LawHub has free official practice tests, and its paid Advantage plan unlocks dozens more. Pair it "
     "with 7Sage or The LSAT Trainer book, drill logical reasoning and reading comprehension daily, and plan on "
     "three to six months, with a timed test every week near the end."),
    (("mcat",),
     "The AAMC's official practice exams and question packs are essential, and Khan Academy's free MCAT videos "
     "cover the content. Most students study for three to six months, often with Kaplan or Princeton Review books, "
     "and take a full-length practice test every week or two near the end."),
)

_SAT = ("The best free prep is official: Khan Academy's Official Digital SAT Prep and the full-length practice tests "
        "in the College Board's Bluebook app, which work just like the real adaptive test. Take one timed practice "
        "test to find your weak spots, work on them a few times a week, and retake a full test every couple of "
        "weeks to track your score.")
_ACT = ("Start with the free official practice tests on act.org and take one under timed conditions, since pacing "
        "is the hardest part of the ACT. The Official ACT Prep Guide adds more full tests; then drill your weakest "
        "section a few times a week and retake a full test every couple of weeks to track your score.")


def _sat_or_act(turn, ctx):
    if turn.has("act") and not turn.has("sat"):
        return _ACT
    return _SAT


ENTRIES = [
    {"id": "education.exams.test_anxiety",
     "any": ["test anxiety", "exam anxiety", "exam stress", "test stress", "testing anxiety", "nervous before",
             "nervous about", "anxious before", "anxious about", "freeze up", "freeze during", "go blank",
             "goes blank", "mind goes blank", "blank out", "nerves", "panic", "stressed about", "scared of",
             "worried about", "freak out", "stressed", "stressing", "stressed out", "so stressed", "really stressed",
             "feeling stressed", "anxious", "nervous", "overwhelmed", "dreading"],
     "also": [TEST + ["sat", "sats", "act", "acts", "testing", "test taking", "gre", "mcat", "lsat", "gmat",
                      "bar exam", "boards", "board exam"]],
     "not": ["covid", "pregnancy", "blood test", "medical test", "dna test", "driving test", "driver's test",
             "road test", "my son", "my daughter", "my child", "my kid", "dog", "cat"],
     "answers": ["Test nerves are normal, and practice is the best cure: do timed past papers under test conditions "
                 "so the real thing feels familiar. Sleep instead of cramming the night before, eat breakfast and "
                 "arrive early, and if you freeze, breathe in for 4 counts and out for 6, then start with a question "
                 "you know. When is your next test?"]},
    {"id": "education.exams.cramming",
     "any": ["cram", "cramming", "crammed", "cram session", "all nighter", "all nighters", "pull an all",
             "stay up all night", "stay up late", "staying up late", "night before", "last minute", "the day before"],
     "also": [TEST + ["study", "studying", "revise", "revising", "effective", "work", "works", "good idea",
                      "bad idea", "memory", "remember", "retain", "learning"]],
     "not": ["party", "wedding", "trip", "packing", "pack", "suitcase", "luggage", "bag", "bags", "carry on", "clothes",
             "car", "trunk", "closet", "fridge", "flight", "presentation at work", "at work", "my job", "baby",
             "newborn"],
     "answers": ["Cramming can get you through one test, but you forget most of it within days, and an all-nighter "
                 "hurts recall more than it helps, since sleep is when memories are locked in. If the test is "
                 "tomorrow, spend a few hours on practice questions for the biggest topics, then get at least six to "
                 "seven hours of sleep."]},
    {"id": "education.exams.math_test",
     "any": ["math test", "math tests", "maths test", "maths tests", "math exam", "math exams", "maths exam",
             "math final", "math quiz", "algebra test", "algebra exam", "geometry test", "geometry exam",
             "calculus test", "calculus exam", "statistics exam", "math midterm"],
     "also": [_PREP],
     "not": _NERVES + ["formula*", "formulae"],
     "answers": ["For a math test, do problems rather than reread notes: rework homework and textbook examples "
                 "without looking at the solutions, and redo every question you got wrong until you can do it cold. "
                 "Make a one-page sheet of formulas and key steps, then time yourself on a practice set so the real "
                 "test feels familiar. Which topics will it cover?"]},
    {"id": "education.exams.history_test",
     "any": ["history test", "history tests", "history exam", "history exams", "history final", "history quiz",
             "social studies test", "history midterm"],
     "also": [_PREP],
     "not": _NERVES,
     "answers": ["Build a timeline of the key events with dates, causes and effects, then quiz yourself with "
                 "flashcards on the main people, terms and dates. Practice explaining why each event mattered in two "
                 "or three sentences, since that's what short-answer and essay questions ask, and look over old "
                 "quizzes to see what your teacher likes to ask. What period are you studying?"]},
    {"id": "education.exams.science_test",
     "any": ["science test", "science tests", "science exam", "science exams", "biology test", "biology exam",
             "chemistry test", "chemistry exam", "physics test", "physics exam", "science final", "science quiz",
             "biology final", "chemistry final", "physics final"],
     "also": [_PREP],
     "not": _NERVES,
     "answers": ["Make sure you can explain each key process step by step and draw and label the main diagrams from "
                 "memory. Work through practice questions, especially ones with calculations, use flashcards for "
                 "vocabulary, and go over your old quizzes and labs, since they show what your teacher tends to "
                 "ask. Which science is it?"]},
    {"id": "education.exams.spelling_test",
     "any": ["spelling test", "spelling tests", "spelling quiz", "spelling words", "spelling list"],
     "also": [_PREP + ["remember", "learn", "memorize", "memorise"]],
     "not": _NERVES + ["spelling bee"],
     "answers": ["Use look, say, cover, write, check: look at the word, say it aloud, cover it, write it from memory, "
                 "then check it. Break long words into syllables, notice the tricky part, like the double s in "
                 "'necessary', and practice a few words each day instead of the whole list the night before. How many words are on your list?"]},
    {"id": "education.exams.vocab_test",
     "any": ["vocabulary test", "vocab test", "vocabulary quiz", "vocab quiz", "vocabulary words", "vocab words"],
     "also": [_PREP + ["remember", "learn", "memorize", "memorise"]],
     "not": _NERVES + ["spanish", "french", "german", "japanese", "chinese", "italian", "korean"],
     "answers": ["Make flashcards with the word on one side and the meaning plus your own example sentence on the "
                 "other, quiz yourself in both directions, and give the ones you miss extra rounds. Spreading it over "
                 "a few days and using each word in a sentence or conversation makes them stick."]},
    {"id": "education.exams.multiple_choice",
     "any": ["multiple choice", "multiple-choice"],
     "also": [TEST + ["questions", "question"]],
     "answers": ["Read the question and try to answer it before you look at the options, then cross out the ones you "
                 "know are wrong. Watch for words like 'always', 'never' and 'not', don't change an answer without a "
                 "clear reason, and never leave a question blank unless wrong answers cost points."]},
    {"id": "education.exams.open_book",
     "any": ["open book", "open-book", "open note", "open notes"],
     "also": [TEST],
     "answers": ["Open-book exams still need studying, because there's no time to look everything up. Organize your "
                 "notes with tabs or a one-page index so you know where each topic is, and make sure you understand "
                 "the ideas, since the questions usually ask you to apply them rather than recall them."]},
    {"id": "education.exams.essay_exam",
     "any": ["essay exam", "essay exams", "essay test", "essay tests", "essay questions", "timed essay",
             "timed essays", "in class essay"],
     "also": [_PREP],
     "answers": ["List the likely questions and outline an answer for each, with a thesis and three points backed by "
                 "specific evidence, then practice writing one against the clock. In the exam, spend the first few "
                 "minutes planning, answer the exact question asked, and leave time to reread."]},
    {"id": "education.exams.sat_act",
     "any": ["the sat", "the sats", "sat test", "sat exam", "sat prep", "sat score", "sat scores", "my sat",
             "my sats", "for sat", "digital sat", "psat", "the act", "act test", "act exam", "act prep", "act score",
             "act scores", "my act", "sat and act", "act and sat", "sat or act", "act or sat"],
     "also": [_PREP + ["improve", "raise", "higher", "resources", "books", "book", "materials", "free", "website",
                       "websites", "online"]],
     "not": _NERVES + ["what is the sat", "what is the act"],
     "answers": [_sat_or_act]},
    {"id": "education.exams.admission_tests",
     "any": ["gre", "gmat", "lsat", "mcat", "the gre", "the gmat", "the lsat", "the mcat", "for the gre",
             "for the gmat", "for the lsat", "for the mcat", "gre prep", "gmat prep", "lsat prep", "mcat prep"],
     "also": [_PREP + ["resources", "books", "book", "materials", "course", "courses", "free", "website",
                       "websites", "online", "improve", "raise"]],
     "not": _NERVES,
     "answers": [_by_words(_ADMISSION_TESTS, _ADMISSION_TESTS[0][1])]},
]
