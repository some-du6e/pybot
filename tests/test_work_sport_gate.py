"""Task #728: work meetings leave the sports generics (game-day nerves, practice plans), and safety wearables
leave the factory-job safety row."""

import unittest

from pybot import Bot


def note(text):
    return Bot(seed=0).respond(text).note


class FactorySafety(unittest.TestCase):
    def test_wearables_are_tech(self):
        for text in ["Which wearables help prevent injuries in a warehouse?",
                     "What safety wearables are used in factories?"]:
            got = note(text)
            self.assertNotEqual(got, "work.manufacturing.safety", text)
            self.assertTrue(got.startswith(("tech", "technology")), (text, got))

    def test_job_seeker_keeps_factory_answer(self):
        for text in ["Is working in a factory dangerous?", "I just got a job offer at a warehouse. Is it safe?"]:
            self.assertEqual(note(text), "work.manufacturing.safety", text)


class WorkNotSport(unittest.TestCase):
    def test_meetings_skip_sport_generics(self):
        for text in ["I always freeze when I try to speak up in team meetings. How can I get more confident?",
                     "My team rushes every decision in our weekly meetings. How do I slow us down?",
                     "My boss wants me to coach the new hires on our team. Where do I start?",
                     "Busy season at the office starts next week and my team is already stressed. Any tips?"]:
            self.assertFalse(note(text).startswith("generic."), text)

    def test_games_keep_them(self):
        self.assertEqual(note("I get really nervous before a big game. Any tips?"), "generic.mental")
        self.assertEqual(note("I'm coaching my daughter's team this season. How should I plan practices?"),
                         "generic.coaching")


if __name__ == "__main__":
    unittest.main()
