"""'Nearest' and 'closest' are a near-me place search only when they measure from the user. Every
message here is invented for the test."""

import unittest

from pybot import Bot
from pybot.understanding.live import near_user
from pybot.understanding.normalize import make_turn


def _module(text):
    return Bot().respond(text).module


class NearestTest(unittest.TestCase):
    def test_measured_from_something_else_is_not_a_place_search(self):
        for text in ["Which planet is closest to the sun?",
                     "What's the closest star to Earth?",
                     "I'm learning about the planets. Which one is nearest to the sun?",
                     "How do I round 3.46 to the nearest tenth?",
                     "Round 1,482 to the nearest hundred.",
                     "What's the closest airport to Yosemite?",
                     "Which country is closest to Antarctica?",
                     "What animal is the closest relative of the whale?",
                     "My closest friend is getting married. What gift should I get her?",
                     "What's the closest thing to a croissant I can bake at home?"]:
            self.assertFalse(near_user(make_turn(text).text), text)
            self.assertNotEqual(_module(text), "live", text)

    def test_measured_from_the_user_stays_a_place_search(self):
        for text in ["Where's the nearest gas station?",
                     "What's the closest grocery store to me?",
                     "I need a pharmacy. Where is the nearest one?",
                     "What's the closest hospital?",
                     "Is there a coffee shop close to my hotel?",
                     "Where is the nearest bank to my house?"]:
            self.assertTrue(near_user(make_turn(text).text), text)
            self.assertEqual(_module(text), "live", text)


if __name__ == "__main__":
    unittest.main()
