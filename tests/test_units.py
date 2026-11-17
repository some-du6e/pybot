"""Unit facts (pybot/modules/units.py): conversions within time, length, mass and volume, special
wording for months and leap years, and asks that only look like conversions."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=2).respond(msg)


class UnitsTest(unittest.TestCase):
    def says(self, msg, *parts):
        c = ask(msg)
        self.assertEqual(c.module, "units", "%r -> %s: %s" % (msg, c.module, c.text[:80]))
        for p in parts:
            self.assertIn(p, c.text, "%r -> %s" % (msg, c.text))

    def test_time(self):
        self.says("How many seconds are in an hour?", "3,600 seconds in an hour", "60 seconds x 60 minutes")
        self.says("how many minutes are there in a day", "1,440")
        self.says("How many hours does a week have?", "168")
        self.says("How many minutes are in 3 hours?", "180 minutes in 3 hours")
        self.says("how many minutes in half an hour", "30 minutes in half an hour")
        self.says("How many years are in a century?", "100 years")

    def test_calendar(self):
        self.says("How many days are in a year?", "365", "366 in a leap year")
        self.says("how many weeks in a year", "52 weeks")
        self.says("How many days are in a month?", "28 to 31")
        self.says("How many days does February have?", "28", "29")
        self.says("how many days are in september", "30 days")
        self.says("How many days are in a leap year?", "366")

    def test_length_mass_volume(self):
        self.says("How many centimeters are in a meter?", "100 centimeters in a meter")
        self.says("how many feet in a mile", "5,280")
        self.says("How many inches is a foot?", "12 inches in a foot")
        self.says("how many cm in an inch", "2.54")
        self.says("How many kilometres are in a mile?", "about 1.61")
        self.says("How many ounces are in a pound?", "16 ounces")
        self.says("how many grams in a kilogram", "1,000 grams")
        self.says("How much is a kilogram in pounds?", "about 2.2 pounds")
        self.says("how many ounces in a cup", "8 fluid ounces")
        self.says("How many cups are in a gallon?", "16 cups")

    def test_not_conversions(self):
        for msg in ["How many hours a day should I study?", "how many hours per week should a teenager work?",
                    "How many grams are in a cup of flour?", "How many miles should I run each week?",
                    "how many minutes does it take to boil an egg", "How many calories are in a banana?",
                    "How many people live in Tokyo?"]:
            self.assertNotEqual(ask(msg).module, "units", msg)


if __name__ == "__main__":
    unittest.main()
