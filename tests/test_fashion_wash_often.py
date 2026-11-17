"""How often to wash clothes, and washing new clothes before the first wear
(pybot/knowledge/fashion/wash_often.py).

Every message is invented. ROUTES must reach the named entry and, for the how-often entry, the row
for the named item; NEAR_MISSES ask how often to wash something that is not clothing (hair, sheets,
a dog, the washing machine) and must stay with their own entries.
"""

import unittest

from pybot import Bot

ROUTES = [
    ("How often are you supposed to wash your clothes?", "fashion.wash_often", "after every wear"),
    ("How many times can I wear a bra before I wash it?", "fashion.wash_often", "two to three wears"),
    ("Is it gross to wear the same hoodie three days in a row without washing it? How often should I wash it?",
     "fashion.wash_often", "hoodie"),
    ("How often should kids wash their pyjamas?", "fashion.wash_often", "pajamas"),
    ("How frequently do I need to wash gym clothes?", "fashion.wash_often", "every session"),
    ("How often should I get my suit cleaned?", "fashion.wash_often", "Dry-clean"),
    ("Do I really need to wash brand new shirts before wearing them?", "fashion.wash_new_clothes", "Yes"),
    ("I got some secondhand sweaters at a thrift store. Should I wash them before wearing?",
     "fashion.wash_new_clothes", "Thrifted"),
]

NEAR_MISSES = [
    "How often should I wash my hair?",
    "How often should I wash my bed sheets?",
    "How often do you need to wash a dog?",
    "How often should I clean the washing machine?",
    "How often should I wash my face?",
]


class FashionWashOftenTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry, part in ROUTES:
            with self.subTest(msg=msg):
                c = self.ask(msg)
                self.assertEqual(c.note, entry)
                self.assertIn(part, c.text)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith("fashion.wash_"), note)

    def test_replies_stay_short(self):
        for msg, _, _ in ROUTES:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(self.ask(msg).text), 420)


if __name__ == "__main__":
    unittest.main()
