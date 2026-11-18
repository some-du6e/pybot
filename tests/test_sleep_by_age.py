"""Sleep hours by age (modules/sleep_by_age.py): the child's age in the message, or said earlier in
the conversation, picks the range. Messages are invented."""

import unittest

from pybot import Bot
from pybot.modules.sleep_by_age import age_group


def reply(*msgs):
    bot = Bot(seed=0)
    for m in msgs:
        c = bot.respond(m)
    return c


class AgeGroupTest(unittest.TestCase):
    def test_ages(self):
        cases = [
            (" a 3 month old ", "newborn"), (" my 9 month old ", "infant"), (" a 18 month old ", "toddler"),
            (" a 2 year old ", "toddler"), (" my son is 5 ", "preschool"), (" an eleven year old ", "school"),
            (" a 16 year old ", "teen"), (" my toddler ", "toddler"), (" a newborn ", "newborn"),
        ]
        for text, group in cases:
            with self.subTest(text=text):
                self.assertEqual(age_group(text)[0], group)

    def test_no_child(self):
        for text in (" my 30 year old brother ", " she is 5 feet tall ", " the trip is 3 hours "):
            with self.subTest(text=text):
                self.assertIsNone(age_group(text))


class SleepByAgeTest(unittest.TestCase):
    def test_age_in_the_ask(self):
        for msg, part in [
            ("How many hours a night should my 7-year-old be sleeping?", "9 to 12 hours"),
            ("How much sleep does a 14 month old need?", "11 to 14 hours"),
            ("My daughter is 4. Is she getting enough sleep with 9 hours?", "10 to 13 hours"),
            ("How much sleep should a 5 month old baby get in a day?", "12 to 16 hours"),
        ]:
            with self.subTest(msg=msg):
                c = reply(msg)
                self.assertEqual(c.module, "sleep_by_age")
                self.assertIn(part, c.text)

    def test_age_from_earlier_in_the_conversation(self):
        c = reply("My son just turned 2 and fights every bedtime.", "How many hours of sleep does he need?")
        self.assertEqual(c.module, "sleep_by_age")
        self.assertIn("11 to 14 hours", c.text)

    def test_leaves_adults_pets_and_first_turn_pronouns(self):
        for msgs in [("How many hours of sleep do I need?",),
                     ("How much sleep does a puppy need?",),
                     ("How much sleep does she need?",),
                     ("My husband is 45.", "How much sleep does he need?")]:
            with self.subTest(msgs=msgs):
                self.assertNotEqual(reply(*msgs).module, "sleep_by_age")


if __name__ == "__main__":
    unittest.main()
