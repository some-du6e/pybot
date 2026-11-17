"""Destinations module: a list ask that points back at a noun in an earlier clause ("We want to see
a few temples. Which are the nicest?") takes its aspect from that clause. Every message here is
invented for the test."""

import unittest

from pybot import Bot
from pybot.core import bot as core_bot


def answer(msg):
    c = Bot(seed=2).respond(msg)
    return c.module, c.note


CASES = [
    ("Heading to Mexico in March and I'd like to bring back a few souvenirs. What are some good ones?",
     "mexico.souvenirs"),
    ("I'm going to Japan this fall and want to pick up some gifts for my coworkers. Which ones are popular?",
     "japan.souvenirs"),
    ("We're visiting Thailand and want to spend a few days on the islands. Which ones do you recommend?",
     "thailand.islands"),
    ("My wife and I are going to Greece and we want to island hop. Which are the nicest?", "greece.islands"),
    ("I'm visiting London soon and want to see the famous landmarks. What are the must-see ones?",
     "london.attractions"),
    ("Going to Iceland in June and I really want to see some waterfalls. Which are the most beautiful?",
     "iceland.attractions"),
    ("We're taking the kids to Hawaii and they love the beach. Which ones are best?", "hawaii.beaches"),
    ("I'm planning a safari for next year. Where should we go?", "safari.attractions"),
    ("I want to go on safari. Which country is the best?", "safari.attractions"),
]

# Asks that must keep their current answers.
KEEP = [
    ("We're flying to Japan and my son is obsessed with anime. Which ones are popular?", "examples"),  # not an aspect noun
    ("I'm going to the Greek islands next month. Any tips?", "travel_destinations"),     # still the overview
]


class PointingAskTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core_bot.warm()

    def test_points_back(self):
        for msg, want in CASES:
            with self.subTest(msg=msg):
                self.assertEqual(answer(msg), ("travel_destinations", want))

    def test_keeps_other_answers(self):
        for msg, module in KEEP:
            with self.subTest(msg=msg):
                self.assertEqual(answer(msg)[0], module)
        self.assertEqual(answer("I'm going to the Greek islands next month. Any tips?")[1], "greece.overview")


if __name__ == "__main__":
    unittest.main()
