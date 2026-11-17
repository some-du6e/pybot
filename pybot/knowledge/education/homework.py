"""Homework from the parent's side (task #202): how much is normal for a grade, homework that takes
all evening, tears and meltdowns, math taught differently from how the parent learned it, whether
to check a teen's homework, a daily routine, refusal, and forgotten or missing assignments. The
general "help my child with homework" answer is family.parenting.homework; a student's own
homework load is the edu.homework and edu.overwhelmed fallback topics."""

import re

from .words import MY_KID
from ..family.words import KIDS

_HW = ["homework", "schoolwork", "school work", "assignments", "assignment", "worksheets", "worksheet"]
_PARENT = MY_KID + ["parent", "parents", "mom", "dad", "mother", "father"]
_GRADERS = KIDS + ["grader", "graders", "kindergartner", "kindergartners", "kindergarten", "elementary",
                   "middle school", "middle schooler", "middle schoolers", "high school", "high schooler",
                   "high schoolers", "first grade", "second grade", "third grade", "fourth grade", "fifth grade",
                   "sixth grade", "grade school", "primary school"]

_ORDINALS = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
             "ninth": 9, "tenth": 10, "eleventh": 11, "twelfth": 12}
_GRADE = re.compile(r"\b(\d{1,2})(?:st|nd|rd|th)? grade|\b(first|second|third|fourth|fifth|sixth|seventh|eighth|"
                    r"ninth|tenth|eleventh|twelfth) grade|\bgrade (\d{1,2})\b")
_AGE = re.compile(r"\b(\d{1,2}) years? old\b")
_SUFFIX = {1: "st", 2: "nd", 3: "rd"}


def _grade(turn):
    """The school grade the message is about (0 for kindergarten), or None."""
    text = turn.text
    m = _GRADE.search(text)
    if m:
        n = int(m.group(1) or m.group(3)) if (m.group(1) or m.group(3)) else _ORDINALS[m.group(2)]
        return n if 1 <= n <= 12 else None
    if turn.has_any(("kindergarten", "kindergartner", "kindergartener")):
        return 0
    m = _AGE.search(text)
    if m and 5 <= int(m.group(1)) <= 17:
        return int(m.group(1)) - 5
    return None


def _how_much(turn, ctx):
    n = _grade(turn)
    if n == 0:
        return ("Very little: most kindergartens send home no homework or just a few minutes of practice, and "
                "reading together for 10 to 20 minutes a day does more good than worksheets. If your child is "
                "getting much more than that, it's fair to ask the teacher what it's for.")
    if n is not None:
        name = "%d%s grader" % (n, "th" if 10 <= n % 100 <= 20 else _SUFFIX.get(n % 10, "th"))
        mins = n * 10
        amount = "%d minutes" % mins if mins < 60 else ("about an hour" if mins == 60 else
                                                        "%d to %d minutes" % (mins - 10, mins + 10))
        if mins >= 100:
            amount = "up to about two hours"
        return ("The usual guideline is the \"10-minute rule\": about 10 minutes a night per grade, so %s for a %s, "
                "plus some time for reading. If the work regularly takes much longer than that, mention it to the "
                "teacher, since it tells them the assignments may need adjusting." % (amount, name))
    return ("A common guideline is the \"10-minute rule\": about 10 minutes a night per grade, so roughly 20 "
            "minutes in 2nd grade, 40 in 4th, an hour in 6th and up to about two hours in high school, with "
            "kindergartners needing little beyond reading together. If your child regularly needs much longer, "
            "tell the teacher.")


def _too_long(turn, ctx):
    if any(turn.has(w) for w in _PARENT):
        return ("Sit nearby for one session to see where the time goes: distractions, getting stuck, or redoing "
                "work to make it perfect. Set a fixed start time with the phone and TV off, break the work into "
                "short timed chunks with breaks, and agree on a stopping time. If it still regularly runs far past "
                "about 10 minutes per grade, tell the teacher: they can often trim it, and long struggles can point "
                "to a learning issue worth checking.")
    return ("Time yourself for a night to see where it goes: phone checks and switching between tasks usually eat "
            "the most. Put your phone in another room, do one subject at a time in 25-minute blocks, start with the "
            "hardest while you're fresh, and ask the teacher early when you're stuck instead of staring at one "
            "problem for an hour.")


def _check(turn, ctx):
    teen = turn.has_any(("teen", "teens", "teenager", "teenagers", "high school", "high schooler", "middle school",
                         "middle schooler", "teen's", "teenager's", "freshman", "sophomore", "junior", "senior"))
    n = _grade(turn)
    if teen or (n is not None and n >= 7):
        return ("For a teen, usually not every night: checking everything keeps them from learning to manage it "
                "themselves. Look at the school's online grade portal once a week, ask what's due over dinner, and "
                "offer a once-over when they ask. Step in more closely only if grades slip or assignments go "
                "missing, then ease off again as they get back on track.")
    return ("Yes, a quick look each night helps at this age: check that everything is finished and packed, and if "
            "something's wrong, point to the problem to re-check rather than fixing it yourself. Letting the "
            "teacher see their real mistakes shows what to reteach, and as they get older you can check less "
            "often.")


ENTRIES = [
    {"id": "education.homework.how_much",
     "any": ["how much homework", "how many hours of homework", "how many minutes of homework",
             "how long should homework", "how long should my child spend on homework", "amount of homework",
             "too much homework", "normal amount of homework", "much homework is", "much homework should",
             "time on homework", "spend on homework", "spending on homework", "hours of homework",
             "minutes of homework", "how long should homework take", "how long should they spend",
             "hour of homework", "an hour of homework", "is that too much", "is this too much", "is it too much",
             "too much for a"],
     "also": [_GRADERS + ["student", "students"], _HW],
     "not": ["i have too much homework", "i have so much homework", "i get too much homework", "college",
             "university", "my students", "my class", "as a teacher", "i am a teacher"],
     "answers": [_how_much],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.homework.takes_too_long",
     "any": ["takes hours", "take hours", "taking hours", "takes forever", "taking forever", "takes so long",
             "taking so long", "takes too long", "taking too long", "all night", "all evening", "hours every night",
             "hours to finish", "hours on homework", "hours doing homework", "so long to finish",
             "too long to finish", "forever to finish", "dawdl*", "drags on", "slow at", "takes ages",
             "taking ages", "hours and hours", "three hours", "four hours", "3 hours", "4 hours",
             "takes me forever", "takes me hours", "takes me so long", "takes me too long", "takes me ages",
             "take me forever", "take me hours", "take me so long", "takes him forever", "takes her forever",
             "takes him hours", "takes her hours", "takes them forever", "takes them hours"],
     "also": [_HW],
     "not": ["my students", "my class", "as a teacher", "i am a teacher"],
     "answers": [_too_long],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.homework.tears",
     "any": ["cries", "crying", "cry", "tears", "meltdown*", "melt down", "melts down", "tantrum*", "breaks down",
             "frustrated", "frustration", "gets upset", "upset", "angry", "screams", "screaming", "freaks out",
             "falls apart", "shuts down", "gives up"],
     "also": [_HW, KIDS],
     "not": ["my students", "as a teacher", "i am a teacher"],
     "answers": ["Stop for a few minutes when the tears start: a snack, a drink or a quick walk resets things "
                 "better than pushing through. Then restart with one easy problem to rebuild confidence, break the "
                 "rest into small pieces, and stay calm and nearby without taking over. If it happens most nights, "
                 "ask the teacher whether the work is pitched right; frequent meltdowns can also mean tiredness or "
                 "a learning difficulty."],
     "weight": 0.05,
     "ask": "What grade is your child in?"},
    {"id": "education.homework.new_math",
     "any": ["different from how i learned", "different from the way i learned", "different than how i learned",
             "different than the way i learned", "different from when i was", "different than when i was",
             "not how i learned", "not the way i learned", "the way i learned", "how i learned it",
             "how i was taught", "the way i was taught", "new math", "common core", "new method", "new methods",
             "new way of doing", "the way they teach", "how they teach", "teach it differently",
             "taught differently", "do it differently", "a different method", "a different way"],
     "also": [["math", "maths", "homework", "multiplication", "division", "subtraction", "addition", "fractions",
               "long division", "arithmetic", "algebra"]],
     "not": ["my students", "as a teacher", "i am a teacher", "i teach"],
     "answers": ["Ask your child to show you how the teacher explained it first, since teaching it back helps them "
                 "and shows you the method. Check the class website or the textbook's parent pages, ask the teacher "
                 "for a worked example, and look the topic up on Khan Academy, which teaches today's methods in "
                 "short videos. It's fine to show your way too, as long as they know the teacher may want theirs."],
     "weight": 0.1,
     "ask": "What grade is your child in?"},
    {"id": "education.homework.check",
     "any": ["check", "checking", "checks", "look over", "looking over", "go over", "going over",
             "correcting", "monitor", "monitoring", "keep track of", "stay on top of", "micromanag*",
             "nag", "nagging", "hover", "hovering", "proofread"],
     "also": [_HW, KIDS],
     "not": ["my students", "as a teacher", "i am a teacher", "check in with the teacher", "spell check",
             "check out", "check my answer", "check my answers", "check my work", "can you check",
             "could you check", "please check"],
     "answers": [_check],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.homework.routine",
     "any": ["homework routine", "homework routines", "homework schedule", "homework time", "homework habits",
             "homework habit", "homework station", "homework space", "homework area", "homework spot",
             "homework rules", "after school routine", "after school schedule", "routine for homework",
             "schedule for homework", "place to do homework", "time to do homework", "set up homework"],
     "also": [_GRADERS + ["family", "household", "student", "students"]],
     "not": ["my students", "as a teacher", "i am a teacher"],
     "answers": ["Keep it the same every day: a snack and a short break after school, then homework at the same "
                 "time and place, like the kitchen table, with supplies ready and screens off. Start with the "
                 "hardest task while they're fresh, use a timer for 15 to 20-minute stretches with short breaks, "
                 "and finish by packing the bag for tomorrow. Younger kids do best with you nearby."],
     "weight": 0.05},
    {"id": "education.homework.refuses",
     "any": ["refuses to do", "refusing to do", "refuse to do", "refuses", "refusing", "will not do",
             "does not want to do", "do not want to do", "hates doing", "hates homework", "hate homework",
             "fights me", "fight about", "fights about", "fight over", "fights over", "battle over",
             "battle every night", "a battle", "a fight", "argue about", "arguing about", "argues about",
             "avoids", "puts off", "never does", "not doing his homework", "not doing her homework",
             "not doing their homework", "not doing homework", "does not do", "will not start", "won't start",
             "unmotivated", "not motivated", "no motivation"],
     "also": [_HW, KIDS],
     "not": ["my students", "as a teacher", "i am a teacher", "forgets", "forgot", "turn in", "turning in",
             "hand in", "handing in", "missing assignments", "lies about", "lying about", "lied about"],
     "answers": ["First find out why: work that's too hard, tiredness, or something going on at school can all look "
                 "like refusal. Keep a set homework time with screens and play as the reward afterward, offer small "
                 "choices like which subject first or where to sit, and stay calm instead of arguing. If it keeps "
                 "happening, talk with the teacher, who can say whether the work is too hard and back you up at "
                 "school."],
     "weight": 0.1,
     "ask": "What grade is your child in?"},
    {"id": "education.homework.missing",
     "any": ["forgets to turn in", "forgets to hand in", "forgot to turn in", "not turning in", "not handing in",
             "does not turn in", "does not hand in", "never turns in", "missing assignments", "missing homework",
             "missing work", "lies about", "lying about", "lied about", "says he has no homework",
             "says she has no homework", "says they have no homework", "forgets his homework",
             "forgets her homework", "forgets their homework", "forgets homework", "leaves his homework",
             "leaves her homework", "loses his homework", "loses her homework", "zeros", "late work"],
     "also": [_HW + ["zeros", "late work"], KIDS],
     "not": ["my students", "as a teacher", "i am a teacher"],
     "answers": ["Check the school's online portal or class page together each evening, have them write every "
                 "assignment in a planner, and give finished work one folder that goes straight into the backpack. "
                 "Ask the teacher to email you about missing work for a few weeks, and keep consequences small and "
                 "consistent rather than big and rare. If it keeps happening, ask the school about help with "
                 "organization, which some kids need taught."],
     "weight": 0.1,
     "ask": "What grade is your child in?"},
]
