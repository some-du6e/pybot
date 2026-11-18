"""Calendar order, conversion how-tos and sequence asks after an acknowledgment (task #751): the
second questions of grade-school chats that used to fall back. Messages are written fresh, not
taken from the eval sets."""

import unittest

from pybot import Bot


def reply(msg):
    return Bot(seed=3).respond(msg)


def chat(*msgs):
    bot = Bot(seed=3)
    out = None
    for m in msgs:
        out = bot.respond(m)
    return out


class CalendarOrderTest(unittest.TestCase):
    def check(self, cases):
        for msg, note, want in cases:
            with self.subTest(msg=msg):
                r = reply(msg)
                self.assertEqual(r.note or "", note)
                self.assertIn(want, r.text)

    def test_neighbors(self):
        self.check([
            ("Which day follows Thursday?", "calendar.neighbor", "Friday comes after Thursday"),
            ("what day is before monday", "calendar.neighbor", "Sunday comes just before Monday"),
            ("Do you know what month comes right after December?", "calendar.neighbor", "January comes after December"),
            ("What's the month before August?", "calendar.neighbor", "July comes just before August"),
            ("What is two days after Saturday?", "calendar.neighbor", "Two days after Saturday is Monday"),
            ("What season comes before summer?", "calendar.neighbor", "Spring comes just before summer"),
            ("What comes after autumn?", "calendar.neighbor", "Winter comes after autumn"),
        ])

    def test_today_and_ends(self):
        self.check([
            ("Today is Sunday. What day was yesterday?", "calendar.today", "yesterday was Saturday"),
            ("If it's Wednesday today, what day is the day after tomorrow?", "calendar.today",
             "the day after tomorrow is Friday"),
            ("What's the last month of the year?", "calendar.first_last", "December is the last month"),
            ("When is the first day of the year?", "calendar.first_last", "January 1"),
            ("What is the last day of the week?", "calendar.first_last", "Saturday"),
            ("Which is the third month of the year?", "calendar.nth_month", "March is the third month"),
            ("June is what month?", "calendar.month_number", "sixth month"),
            ("Is the 1st of January the first day of the year?", "calendar.check", "Yes, January 1"),
            ("Is December 30 the last day of the year?", "calendar.check", "No, the last day of the year is December 31"),
            ("Is March the first month of the year?", "calendar.check", "No, March is the third month"),
            ("Is Sunday part of the weekend?", "calendar.check", "Yes, Sunday is part of the weekend"),
            ("Is Thursday a weekday?", "calendar.check", "Yes, Thursday is a weekday"),
            ("Does March come after February?", "calendar.check", "Yes, March comes right after February"),
            ("What are the months of the year?", "calendar.list", "January, February, March"),
            ("Can you list the weekdays?", "calendar.list", "Monday, Tuesday, Wednesday, Thursday and Friday"),
        ])

    def test_follow_up_after_ack(self):
        r = chat("What's 5 + 5?", "Cool, thanks. What day comes after Sunday?")
        self.assertEqual(r.note, "calendar.neighbor")
        self.assertTrue(r.text.startswith("Monday comes after Sunday"))

    def test_near_misses(self):
        for msg in ("What should I do the day after Christmas?",
                    "What is the first day of the week like at a new job?",
                    "What happens after summer camp ends?",
                    "Is it worth going to Paris in May?",
                    "Today is Monday and I feel tired. What should I eat tomorrow?",
                    "How was your first month at college?"):
            with self.subTest(msg=msg):
                self.assertFalse((reply(msg).note or "").startswith("calendar."))


class ConversionHowToTest(unittest.TestCase):
    def test_no_amount(self):
        for msg, want in (
                ("How do you convert miles to kilometers?", "multiply by about 1.61"),
                ("How can I change kilograms into pounds?", "multiply by about 2.2"),
                ("What's the conversion rate between liters and gallons?", "divide by about 3.79"),
                ("How about converting from tablespoons to teaspoons?", "multiply by 3,"),
        ):
            with self.subTest(msg=msg):
                r = reply(msg)
                self.assertEqual(r.note, "units.how_to")
                self.assertIn(want, r.text)

    def test_the_two_from_history(self):
        r = chat("Is a foot longer than an inch?", "Okay. How do I convert between the two?")
        self.assertEqual(r.note, "units.how_to")
        self.assertIn("To convert feet to inches, multiply by 12", r.text)

    def test_leaves_others(self):
        for msg in ("How do I switch from feet to meters in Google Maps?",
                    "How do I convert cups to grams?",
                    "Is there a way to convert them?"):
            with self.subTest(msg=msg):
                self.assertNotEqual(reply(msg).note, "units.how_to")


class SequenceAfterAckTest(unittest.TestCase):
    def test_after_ack(self):
        r = chat("Can you count to 5?", "Great, that helps. What comes after 49?")
        self.assertEqual(r.note, "arithmetic.neighbor")
        self.assertTrue(r.text.startswith("50 comes after 49"))
        r = chat("What's 3 + 3?", "That makes sense. What about the pattern 3, 6, 9, 12? What comes next?")
        self.assertEqual(r.note, "arithmetic.pattern")
        self.assertIn("15", r.text)


if __name__ == "__main__":
    unittest.main()
