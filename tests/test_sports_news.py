"""Sports news statements get a reaction, one point and a follow-up (pybot/modules/sports_news.py);
questions, stated needs and wins or losses that are not sport stay with other modules."""

import unittest

from pybot import Bot


def respond(msg):
    return Bot(seed=5).respond(msg)


class SportsNewsTest(unittest.TestCase):
    def test_news(self):
        for msg, kind, needle in [
            ("My team just won the championship!", "won", "Congratulations"),
            ("Guess what, we won the game!", "won", "Congratulations"),
            ("We lost our soccer game today and I feel terrible.", "lost", "sorry"),
            ("My son's team lost the championship game.", "lost", "your son's team"),
            ("I finally ran my first 5K today!", "first_race", "10K"),
            ("I just signed up for my first triathlon.", "signed_up", "triathlon"),
            ("I joined a soccer league.", "signed_up", "league"),
            ("My son made the varsity basketball team!", "made_team", "will he play"),
            ("I got cut from the volleyball team.", "cut", "next season"),
            ("My daughter scored her first goal today!", "scored", "first goal"),
            ("I got a hole in one!", "scored", "hole in one"),
            ("I just set a new PR in the half marathon.", "scored", "personal best"),
        ]:
            with self.subTest(msg=msg):
                c = respond(msg)
                self.assertEqual(c.note, "sports_news." + kind)
                self.assertIn(needle, c.text)

    def test_not_news(self):
        for msg in [
            "I won the lottery!", "We lost the case.", "I joined a book club.", "We made a team decision at work.",
            "I hit my goal weight!", "My daughter won the spelling bee!", "I lost my keys again.",
            "We lost the game, how do we bounce back?", "My team at work won an award.",
            "Who won the game last night?", "I made the team. What should I eat before practice?",
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(respond(msg).module, "sports_news")


if __name__ == "__main__":
    unittest.main()
