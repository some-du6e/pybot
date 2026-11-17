"""Work schedule terms (pybot/glossary/work_schedules.py): definition asks get the term, advice asks
about the same schedules keep their knowledge entries. All messages are invented."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=6).respond(msg).note


class WorkScheduleTermsTest(unittest.TestCase):
    CASES = [
        ("What is flextime?", "glossary.def:flextime"),
        ("What does job sharing mean?", "glossary.def:job sharing"),
        ("Can you explain what a split shift is?", "glossary.def:split shift"),
        ("What's a 9/80 schedule?", "glossary.def:9/80 schedule"),
        ("What is a hybrid work schedule?", "glossary.def:hybrid work"),
    ]
    NEAR_MISSES = [
        "I work the graveyard shift and can't sleep during the day. Any tips?",
        "How much overtime can my boss make me work?",
        "How do I ask my manager for flextime?",
    ]

    def test_terms(self):
        for msg, want in self.CASES:
            self.assertEqual(note(msg), want, msg)

    def test_advice_asks_keep_their_entries(self):
        for msg in self.NEAR_MISSES:
            self.assertFalse(note(msg).startswith("glossary."), msg)


if __name__ == "__main__":
    unittest.main()
