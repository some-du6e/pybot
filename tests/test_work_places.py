"""Commuting asks, what a workplace is like, and doing well at work (pybot/knowledge/work/)."""

import unittest

from pybot import Bot


def entry(msg):
    return Bot(seed=3).respond(msg).note or ""


class WorkPlacesTest(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            with self.subTest(msg=msg):
                self.assertEqual(entry(msg), want)

    def avoid(self, cases):
        prefixes = ("work.commute.", "work.environment.", "work.performance.", "work.first_day.restaurant",
                    "work.first_day.hospital", "work.first_day.factory", "work.first_day.retail",
                    "work.first_day.construction", "work.first_day.call_center")
        for msg in cases:
            with self.subTest(msg=msg):
                self.assertFalse(entry(msg).startswith(prefixes), entry(msg))

    def test_commute(self):
        self.check([
            ("My train ride to work is an hour. What can I do on my commute to pass the time?",
             "work.commute.make_better"),
            ("Traffic on my drive to work is making me miserable. How can I make it less stressful?",
             "work.commute.stress"),
            ("Gas is so expensive. How can I spend less on commuting?", "work.commute.cost"),
            ("I want to start riding my bike to work. What are the advantages?", "work.commute.cycling_benefits"),
        ])

    def test_environments(self):
        self.check([
            ("I got a job offer at a warehouse. What's it like working there day to day?", "work.environment.factory"),
            ("What is it like to work in a call center?", "work.environment.call_center"),
            ("I'm thinking about a career in construction. What's the work environment like?",
             "work.environment.construction"),
            ("I'm starting a new job at a grocery store. What happens on the first day?", "work.first_day.retail"),
            ("I got hired as a line cook. What should I expect on my first shift?", "work.first_day.restaurant"),
        ])

    def test_performance(self):
        self.check([
            ("How can I be more successful at my job?", "work.performance.improve"),
            ("I feel like I'm in a dead-end job. What should I do?", "work.performance.stuck"),
        ])

    def test_near_misses(self):
        self.avoid([
            "I'm going to a nice restaurant for my anniversary. What should I expect?",
            "My dad is in the hospital for surgery. What should I bring when I visit?",
            "What's the traffic like on my commute right now?",
            "My car is stuck in the snow. What should I do?",
            "How can I improve my performance in basketball?",
            "What are some key factors that affect job performance?",
        ])


if __name__ == "__main__":
    unittest.main()
