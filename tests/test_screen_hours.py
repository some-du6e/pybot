"""Screen hours: "is N hours a day of social media, phone, TV or screens normal?" gets the average
for comparison. Every message here is invented for the test."""

import unittest

from pybot.core.types import Context
from pybot.modules.screen_hours import MODULE, amount
from pybot.understanding.normalize import make_turn


def reply(msg):
    found = MODULE.propose(make_turn(msg), Context(0, {}, []))
    return found[0] if found else None


class ScreenHoursTest(unittest.TestCase):
    def test_amounts(self):
        self.assertEqual(amount("i spend 4 hours a day on reddit"), (4.0, False))
        self.assertEqual(amount("about two and a half hours daily on my phone"), (2.5, False))
        self.assertEqual(amount("i watch 14 hours a week of tv"), (2.0, True))
        self.assertEqual(amount("i spend 3-5 hours on tiktok"), (4.0, False))
        self.assertIsNone(amount("the battery lasts 5 hours"))

    def test_verdicts(self):
        cases = [
            ("Honestly I'm on TikTok and Instagram for 5 hours a day. Is that crazy?", "social", "well above average"),
            ("Is scrolling Facebook for an hour a day okay?", "social", "less than average"),
            ("I use my phone around 4 hours daily, is that normal?", "phone", "Yes, four hours a day is about average"),
            ("We watch about 6 hours of television every day. Too much?", "tv", "well above average"),
            ("My screen time is 8 hours a day and I'm kind of worried. Is that bad?", "phone", "keeping an eye"),
        ]
        for msg, act, words in cases:
            with self.subTest(msg=msg):
                c = reply(msg)
                self.assertIsNotNone(c)
                self.assertIn("." + act + ".", c.note + ".")
                self.assertIn(words, c.text)

    def test_general_and_average(self):
        for msg, note in [("How much YouTube a day is too much?", "screen_hours.social.general"),
                          ("What's a healthy amount of TV to watch?", "screen_hours.tv.general"),
                          ("How many hours a day does the average person spend online?", "screen_hours.online.average"),
                          ("Is staring at screens all day bad for adults?", "screen_hours.screen.general"),
                          ("I sit at a computer 9 hours a day for my job. Is that bad for me?",
                           "screen_hours.computer_work")]:
            with self.subTest(msg=msg):
                c = reply(msg)
                self.assertIsNotNone(c)
                self.assertEqual(c.note, note)

    def test_near_misses(self):
        for msg in ["How much screen time should my 7 year old get?",
                    "My teenager is on his phone 6 hours a day, is that normal?",
                    "I game 3 hours a day, is that too much?",
                    "My phone battery dies after 6 hours, is that normal?",
                    "Is it normal for my laptop to get hot after 2 hours?",
                    "I spend 3 hours a day on social media.",
                    "How do I post on Instagram every day?",
                    "Is TV bad for you?"]:
            with self.subTest(msg=msg):
                self.assertIsNone(reply(msg))


if __name__ == "__main__":
    unittest.main()
