"""Sleep asks that name something no row triggers on, after a context sentence that names a row
(pybot/modules/sleep_aspects.py, SCORE_LAST and keyed cells): "My legs twitch all night. Is it genetic?".
Plus conditions told by their symptoms, asks that compare groups ("Do women need more sleep than men?"),
choices a keyed cell answers, and nap hours that are not a night's sleep. Invented messages, never dev
prompts."""

import unittest

from pybot.core.types import Context
from pybot.modules import enough, sleep_aspects
from pybot.understanding.normalize import make_turn

EXPECT = [
    # the context row answers an ask that names something new
    ("My legs feel jumpy every night when I get into bed. Could an iron deficiency be behind it?",
     "sleep.restless_legs:keyed", "iron"),
    ("My calves get this itchy, crawly feeling at bedtime. Is it hereditary?", "sleep.restless_legs:", "restless legs"),
    ("I've been popping Unisom almost every night. Is it bad to depend on it for months?", "sleep.pills:",
     "long-term"),
    ("My sleep schedule fell apart during vacation. How long will it take to get it back on track?",
     "sleep.schedule:amount", "weeks"),
    ("Daylight saving time wrecks my sleep every spring. How do I get through it quicker?", "sleep.seasons:keyed",
     "15 minutes"),
    ("My mom is in menopause and sleeps terribly. Is that common?", "sleep.hormones:", "menopause"),
    # conditions told by their symptoms
    ("Sometimes I wake up and I'm frozen in bed for a few seconds. What's happening to me?", "sleep.parasomnia:keyed",
     "sleep paralysis"),
    ("My roommate nods off in the middle of conversations. Could it be narcolepsy?", "sleep.narcolepsy:yes",
     "narcolepsy"),
    ("I dozed for an hour and napped right through my break, and woke up worse. Why does that happen?",
     "sleep.naps:", "deep sleep"),
    ("How do I get to sleep in June when it's still light outside at 10pm?", "sleep.light:", "blackout"),
    # comparisons between groups are claims, not choices
    ("Do men need less sleep than women?", "sleep.sex_differences:", "7 to 9 hours"),
    ("Do people in their seventies need less sleep than younger adults?", "sleep.age:keyed", "7 to 8 hours"),
    # timing asks with their own cells
    ("How long should a bedtime wind-down routine last?", "sleep.routine:amount", "30 to 60 minutes"),
    ("My uncle insists an hour of sleep before midnight counts as two. Is that true?", "sleep.midnight_myth:",
     "first few hours"),
    # choices that a keyed cell answers
    ("Is it better to wake up to a song or a buzzing alarm?", "sleep.morning:keyed", "beep"),
    ("A friend takes CBD gummies to fall asleep. Do they really work?", "sleep.natural_remedies:keyed", "CBD"),
]


def _propose(module, msg):
    """The module's own candidate (or None): only the sleep modules load, so the file stays fast under load
    (30 full-bot replies went over the gate's 120 s test limit)."""
    found = module.propose(make_turn(msg), Context(1, {}, []))
    return found[0] if found else None


class SleepLastResortTest(unittest.TestCase):
    def test_rows_and_cells(self):
        for msg, note, word in EXPECT:
            c = _propose(sleep_aspects.MODULE, msg)
            self.assertIsNotNone(c, msg)
            self.assertTrue(c.note.startswith(note), "%s -> %s" % (msg, c.note))
            self.assertIn(word, c.text, msg)
            self.assertLess(len(c.text), 450, msg)

    def test_scores(self):
        # a keyed cell that fits the user's situation answers at the context score, other cells at SCORE_LAST
        c = _propose(sleep_aspects.MODULE,
                     "Daylight saving time wrecks my sleep every spring. How do I get through it quicker?")
        self.assertEqual(c.score, sleep_aspects.SCORE_CONTEXT)
        c = _propose(sleep_aspects.MODULE, "My legs get jumpy every night in bed. Will it go away on its own?")
        self.assertEqual(c.score, sleep_aspects.SCORE_LAST)

    def test_nap_hours_are_not_night_sleep(self):
        c = _propose(enough.MODULE, "I'm 72 and I nap for two hours after lunch. Is that too much?")
        self.assertTrue(c is None or "less than the 7" not in c.text)

    def test_near_misses(self):
        # a real choice with no cell for it stays with other modules: the named row's advice at most, below
        # every topical answer (#826)
        c = _propose(sleep_aspects.MODULE, "Should I nap or meditate on my lunch break?")
        self.assertTrue(c is None or c.score <= sleep_aspects.SCORE_LAST, c)
        # an amount the context row has no cell for gets no wrong amount
        c = _propose(sleep_aspects.MODULE, "My legs feel twitchy at night. How many hours a week should I work?")
        self.assertTrue(c is None or ":amount" not in c.note)
        # "pay back" is not back sleeping
        c = _propose(sleep_aspects.MODULE, "Can sleeping in on Sunday pay back my sleep debt?")
        self.assertTrue(c is None or "spine" not in c.text)


if __name__ == "__main__":
    unittest.main()
