"""Clock sums (modules/clock_math.py): start time plus a duration, a deadline minus one, and the span
between two clock times. Every message is invented for the test."""

import unittest

from pybot import Bot
from pybot.core.bot import warm
from pybot.modules.clock_math import clock_reply


class ForwardTest(unittest.TestCase):
    def test_start_plus_duration(self):
        cases = {
            "Our ferry departs at 8:20 AM and the crossing takes 2 hours 25 minutes. When will we arrive?": "10:45 AM",
            "The concert starts at 8 PM and runs about 2 and a half hours. What time will it be over?": "10:30 PM",
            "My shift starts at 6:45 AM and lasts 8 hours. What time do I get off?": "2:45 PM",
            "If I leave at 10 and it's a 90-minute drive, what time will I get there?": "11:30",
            "It's 4:10 PM now. What time will it be in 3 hours?": "7:10 PM",
            "What time is 45 minutes after 11:30 AM?": "12:15 PM",
            "The cake goes in at 2:40 and bakes for 50 minutes. When do I take it out?": "3:30",
        }
        for msg, want in cases.items():
            self.assertIn(want, clock_reply(msg), msg)

    def test_crossing_midnight_says_next_morning(self):
        r = clock_reply("Our red-eye leaves at 10:30 PM and the flight is 5 hours and 45 minutes. What time will we land?")
        self.assertIn("4:15 AM the next morning", r)

    def test_ignoring_time_zones_is_answered(self):
        r = clock_reply("A bus leaves at 11 PM and takes 7 hours. What time will it arrive, ignoring time zones?")
        self.assertIn("6 AM", r)


class BackwardTest(unittest.TestCase):
    def test_deadline_minus_duration(self):
        cases = {
            "The wedding starts at 4 PM and it's a 50 minute drive. When should we leave?": "3:10 PM",
            "Dinner is at 7 PM and the lasagna needs an hour and a half. What time should I start cooking?": "5:30 PM",
            "My train is at 7:15 AM and I need 45 minutes to get ready. What time do I need to get up?": "6:30 AM",
            "I need 8 hours of sleep and my alarm is at 5:30 AM. When should I go to bed?": "9:30 PM",
        }
        for msg, want in cases.items():
            self.assertIn(want, clock_reply(msg), msg)

    def test_margin_before_a_flight(self):
        r = clock_reply("My flight boards at 9 AM and I want to be at the gate 90 minutes early. What time should I leave?")
        self.assertIn("7:30 AM", r)
        self.assertIn("be there by", r)

    def test_a_start_verb_counts_forward(self):
        r = clock_reply("My toddler woke up at 6:30 AM and can handle about 5 hours awake. When should I put him down?")
        self.assertIn("11:30 AM", r)


class SpanTest(unittest.TestCase):
    def test_between_two_times(self):
        cases = {
            "The museum is open from 9:30 AM to 5 PM. How many hours is that?": "7 hours and 30 minutes",
            "Practice runs from 3:15 to 5:40. How long is practice?": "2 hours and 25 minutes",
            "I work from 8 to 4. How many hours is my shift?": "8 hours",
        }
        for msg, want in cases.items():
            self.assertIn(want, clock_reply(msg), msg)

    def test_sleep_span_gets_the_adult_range(self):
        r = clock_reply("I fell asleep at 1 AM and got up at 6:20 AM. How much sleep did I get?")
        self.assertIn("5 hours and 20 minutes", r)
        self.assertIn("7 to 9 hours", r)


class SilentTest(unittest.TestCase):
    def test_near_misses(self):
        for msg in ("I have a meeting at 3 PM. Any tips for staying focused all afternoon?",
                    "My shift is from 7 AM to 7 PM. How do I stay energized?",
                    "I work from 9 to 5. How long should my lunch break be?",
                    "How long should I bake salmon at 400 degrees?",
                    "I have to be up at 6 AM. What time should I go to bed?",
                    "The ham needs 20 minutes per pound and goes in at noon. When will it be done?",
                    "The hike takes 3 to 4 hours. If we start at 9, when will we finish?",
                    "I work 9 to 5. How many hours is that a week?",
                    "Lunch is at noon and lasts 45 minutes. When does the next class start?",
                    "My flight leaves Paris at 1 PM and takes 8 hours to reach New York. What local time do I land?",
                    "Denver is 1 hour ahead of LA. If it's 10 AM in Denver, what time is it in LA?",
                    "I took a pill 4 hours ago. When can I take another?",
                    "I'm meeting friends at 7 for dinner. What should I wear?"):
            self.assertEqual(clock_reply(msg), "", msg)


class RoutingTest(unittest.TestCase):
    def test_beats_the_flight_status_pointer(self):
        warm()
        c = Bot(seed=0).respond("My plane takes off at 1:20 PM and the flight is 4 hours 50 minutes. When will I land?")
        self.assertEqual(c.module, "clock_math")
        self.assertIn("6:10 PM", c.text)


if __name__ == "__main__":
    unittest.main()
