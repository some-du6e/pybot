"""Helmet buying, fit, replacement and cleaning asks (pybot/knowledge/sports/helmets.py)."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=2).respond(msg).note


class HelmetsTest(unittest.TestCase):
    def test_choosing_by_type(self):
        for msg, want in [
            ("Shopping for a helmet for my commute by bike. Which one should I buy?", "sports.helmets.bike_choose"),
            ("Are MIPS helmets worth it for road cycling?", "sports.helmets.bike_choose"),
            ("What kind of helmet is best for snowboarding?", "sports.helmets.ski_choose"),
            ("Any advice on picking a motorcycle helmet?", "sports.helmets.motorcycle_choose"),
            ("Which helmet should my daughter get for roller skating?", "sports.helmets.skate_choose"),
            ("Do I need a special helmet for horseback riding?", "sports.helmets.horse_choose"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_fit_replace_clean_need(self):
        for msg, want in [
            ("How do I know if my kid's bike helmet fits right?", "transport.cycling.helmet_fit"),
            ("Do bicycle helmets expire?", "sports.helmets.replace"),
            ("I took a spill on my bike this morning. Should I replace my helmet?", "sports.helmets.replace"),
            ("My cycling helmet smells awful. How do I clean it?", "sports.helmets.clean"),
            ("Is it really necessary to wear a helmet for a short bike ride?", "sports.helmets.need_bike"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_near_misses(self):
        for msg in ["What's the best football helmet for youth players?",
                    "What gear do I need to start cycling?",
                    "How do hockey helmets protect against concussions?"]:
            self.assertNotIn("sports.helmets", note(msg), msg)


if __name__ == "__main__":
    unittest.main()
