"""Bedtime worked out from the user's own wake-up time (pybot/modules/bedtime_calc.py). Invented messages."""

import unittest

from pybot import Bot
from pybot.modules import bedtime_calc


class BedtimeCalcTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=1).respond(msg)

    def test_window_from_wake_time(self):
        for msg, window in [
            ("I have to be up at 6 a.m. for work. What time should I go to bed?", "between 9 and 10:30 p.m."),
            ("My alarm goes off at 5:30 every morning. When should I be asleep?", "between 8:30 and 10 p.m."),
            ("I need to wake up at 7:15 for my commute. What's a good bedtime?", "between 10:15 and 11:45 p.m."),
            ("I get up at 9 on weekdays. How late can I go to sleep?", "between midnight and 1:30 a.m."),
        ]:
            c = self.reply(msg)
            self.assertEqual(c.module, "bedtime_calc", msg)
            self.assertIn(window, c.text, msg)
            self.assertNotIn("..", c.text, msg)

    def test_wake_minutes(self):
        self.assertEqual(bedtime_calc.wake_minutes("I wake up at 6 AM"), 360)
        self.assertEqual(bedtime_calc.wake_minutes("my alarm is set for 5:45"), 345)
        self.assertIsNone(bedtime_calc.wake_minutes("I start my shift at 7 pm"))
        self.assertIsNone(bedtime_calc.wake_minutes("I stay up until midnight"))

    def test_left_alone(self):
        # no wake time, someone else's sleep, or not a bedtime ask
        for msg in ["What time should I go to bed?", "My son has to wake up at 7. What time should he go to bed?",
                    "I wake up at 6 every day. Is that too early?"]:
            self.assertNotEqual(self.reply(msg).module, "bedtime_calc", msg)


if __name__ == "__main__":
    unittest.main()
