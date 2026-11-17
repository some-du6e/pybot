"""Choosing a sport when none is named (pybot/knowledge/sports/choosing.py)."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=6).respond(msg).note


class ChoosingTest(unittest.TestCase):
    def test_criteria(self):
        for msg, want in [
            ("What sport should I try if I love running?", "sports.choose.like_running"),
            ("I have bad knees. Which sports are easy on the joints?", "sports.choose.low_impact"),
            ("Which sport burns the most calories?", "sports.choose.calories"),
            ("What's the hardest sport to play?", "sports.choose.hardest"),
            ("What sport would help my son build confidence?", "sports.choose.confidence"),
            ("What sport could my kid with ADHD try?", "sports.choose.adhd"),
            ("What's the most dangerous sport?", "sports.choose.dangerous"),
            ("What's a fun sport to play with a group of friends?", "sports.choose.friends"),
            ("What's a cheap sport to get into?", "sports.choose.cheap"),
            ("My daughter is really shy. What sport should she try?", "sports.choose.shy"),
            ("Which sport is best for overall fitness?", "sports.choose.overall_fitness"),
            ("What's the oldest sport in the world?", "sports.choose.oldest"),
            ("What's the most watched sport in America?", "sports.choose.most_watched_us"),
            ("What sports are good for seniors?", "sports.choose.seniors"),
            ("What's a good sport for a teenager to try?", "sports.choose.teens"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        for msg in [
            "Which sport should I add to my weekly routine?", "What should be my son's first sport?",
            "What sport can I do in my free time?", "What's the oldest team in the NFL?",
            "I'm stressed before my game tomorrow. Any tips?", "Is swimming good for bad knees?",
        ]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("sports.choose."), msg)


if __name__ == "__main__":
    unittest.main()
