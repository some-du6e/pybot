"""Grades and tests (task #202): a class you failed or are failing, preparing for the TOEFL or IELTS,
and how many times you can retake the SAT, ACT, GRE, GMAT or MCAT. A failed test is
education.class.failed_test (class_life.py); raising grades and GPA is education.study.grades."""

from .words import MY_KID, TEST

_SUBJECTS = ["class", "classes", "course", "courses", "subject", "subjects", "math", "maths", "chemistry", "biology",
             "physics", "english", "history", "calculus", "algebra", "geometry", "statistics", "spanish", "french",
             "economics", "accounting", "anatomy", "semester", "module", "unit", "college class", "a class",
             "my class"]

_FAILING_NOW = ("Talk to your teacher or professor this week: ask exactly where you're losing points, what it would "
                "take to pass, and whether there's extra credit or a retake. Then go to every class, use office "
                "hours or tutoring, and spend the most time on the work worth the most points. In college, if passing "
                "is out of reach, check the withdrawal deadline so a W replaces an F.")
_FAILED = ("It's fixable. Check your school's retake policy, since at many high schools and colleges retaking the "
           "class replaces the F or averages it out in your GPA. Work out what went wrong, like missed work, test "
           "scores or too heavy a schedule, ask your counselor or advisor when to retake it, and use tutoring from "
           "the first week next time. One failed class rarely derails college or a degree.")


def _failed(turn, ctx):
    if turn.has_any(("failing", "flunking", "about to fail", "going to fail", "might fail", "close to failing")):
        return _FAILING_NOW
    return _FAILED


_RETAKES = (
    (("the act", "act test", "act exam", "act score", "act scores", "act again", "act twice", "act more"),
     "Up to 12 times: the ACT is offered about seven times a year in the US, and most students take it two or three "
     "times, starting in spring of junior year. Many colleges superscore, combining your best section scores, so a "
     "retake rarely hurts."),
    (("gre",),
     "Once every 21 days, and up to five times in any 12-month period. ScoreSelect lets you send only the scores you "
     "want, so retaking carries little risk; most people who retake improve a few points."),
    (("gmat",),
     "Up to five times in any 12-month period and eight times in total, with at least 16 days between attempts. "
     "Schools usually look at your best score, so a retake after more practice is common."),
    (("mcat",),
     "Up to three times in one testing year, four times over two consecutive years and seven times in a lifetime, "
     "and every attempt is reported to medical schools. Most advisers suggest retaking only when practice tests "
     "show a clear improvement."),
    (("sat", "sats", "psat"),
     "As many times as you like: the SAT is offered about seven times a year, and most students take it two or "
     "three times, usually in spring of junior year and again in the fall of senior year. Many colleges superscore, "
     "combining your best section scores, so a retake rarely hurts."),
)


def _retake(turn, ctx):
    for names, text in _RETAKES:
        if turn.has_any(names):
            return text
    return _RETAKES[-1][1]


_ENGLISH_TEST = ("Take an official practice test first to find your weakest section, then practice a little every "
                 "day with the official materials. Time yourself, since pacing is the main challenge, practice "
                 "speaking answers out loud on a timer, and learn a simple structure for each writing task. Listening "
                 "to English podcasts, lectures and news every day helps both listening and speaking.")

ENTRIES = [
    {"id": "education.grades.failed_class",
     "any": ["failed", "failing", "flunked", "flunking", "an f in", "got an f", "about to fail", "going to fail",
             "might fail", "close to failing"],
     "also": [_SUBJECTS],
     "not": MY_KID + TEST + ["driving", "driver's", "my students", "as a teacher", "i am a teacher", "failing grade",
                             "failed out", "flunked out", "class action", "failed business", "failing marriage"],
     "answers": [_failed],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.exams.english_tests",
     "any": ["toefl", "ielts", "duolingo english test", "cambridge english", "english proficiency test",
             "english language test", "pte academic", "cambridge exam", "the pte"],
     "also": [["tips", "tip", "advice", "prepare", "preparing", "preparation", "study", "studying", "pass", "score",
               "improve", "ready", "next week", "next month", "taking", "practice", "how do i", "how can i",
               "how should i", "best way", "nervous", "help"]],
     "not": ["what is the toefl", "what is toefl", "what is the ielts", "what is ielts", "difference", "or the"],
     "answers": [_ENGLISH_TEST],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.exams.retakes",
     "any": ["how many times can you take", "how many times can i take", "how many times should i take",
             "how many times should you take", "how many times can you retake", "how many times can i retake",
             "times can you take", "times can i take", "times should i take", "times can you retake",
             "retake the sat", "retake the act", "retaking the sat", "retaking the act", "take the sat again",
             "take the act again", "retake the gre", "retake the gmat", "retake the mcat", "retake it",
             "take it again", "retake", "retakes", "retaking", "limit on how many times"],
     "also": [["sat", "sats", "the act", "act test", "act exam", "act score", "act scores", "act again", "act twice",
               "psat", "gre", "gmat", "mcat"]],
     "answers": [_retake],
     "weight": 0.1,
     "ask": ""},
    {"id": "education.exams.sleep_before",
     "any": ["sleep the night before", "sleep before an exam", "sleep before a test", "sleep before my exam",
             "sleep before my test", "sleep before the exam", "sleep before the test", "sleep before exams",
             "sleep before finals", "hours of sleep", "how much sleep", "how many hours should i sleep",
             "how many hours of sleep", "how long should i sleep", "sleep before the sat", "sleep before the act",
             "go to bed early", "what time should i go to bed", "when should i go to bed", "nap before"],
     "also": [TEST + ["sat", "sats", "act", "studying", "study", "exam day", "test day"]],
     "not": MY_KID + ["baby", "toddler", "newborn", "sleep study", "drug test", "blood test"],
     "answers": ["Aim for a full night, about 7 to 9 hours, or 8 to 10 for teens, since sleep is when your brain "
                 "locks in what you studied, and an all-nighter usually costs more points than the extra review "
                 "gains. Stop studying an hour before bed, keep your usual bedtime, and do a light review over "
                 "breakfast instead."],
     "weight": 0.1,
     "ask": ""},
]
