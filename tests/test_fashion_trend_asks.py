"""Trend asks that knowledge entries answer (fashion.style.trends_into_style): what to add wants
trend pieces, how to blend trends in wants advice, how to keep up wants where to follow them.
Every message here is invented for the test."""

import unittest

from pybot import Bot

ENTRY = "fashion.style.trends_into_style"

# (message, a phrase the reply must contain)
PIECES = [
    ("I'm trying to keep up with fashion trends. What are some trendy items right now?", "trend pieces"),
    ("What trendy pieces should I pick up for my closet?", "trend pieces"),
    ("I want to keep up with the latest trends. What should I buy first?", "trend pieces"),
    ("I'm trying to keep up with the latest fashion trends. What are this season's must-haves?",
     "trend pieces"),
]
BLEND = [
    ("How can I incorporate trends into my wardrobe without spending much?", "one or two current pieces"),
    ("What is the best way to mix trendy and classic pieces?", "one or two current pieces"),
    ("Any tips for adding trends to my style without looking try-hard?", "one or two current pieces"),
]
KEEP_UP = [
    ("I really like following fashion trends. How do I keep up with them?", "Follow a few stylists"),
]
# Basics asks without trend words still get the wardrobe basics.
ESSENTIALS = [
    "What are the wardrobe essentials every man should own?",
    "What are this season's must-have trends?",
]


class TrendAsksTest(unittest.TestCase):

    def check(self, cases):
        for msg, phrase in cases:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertEqual(c.note, ENTRY)
                self.assertIn(phrase, c.text)

    def test_what_to_add_gets_pieces(self):
        self.check(PIECES)

    def test_how_to_blend_gets_advice(self):
        self.check(BLEND)

    def test_keep_up_gets_where_to_follow(self):
        for msg, phrase in KEEP_UP:
            with self.subTest(msg=msg):
                self.assertIn(phrase, Bot(seed=1).respond(msg).text)

    def test_basics_asks_keep_the_essentials(self):
        for msg in ESSENTIALS:
            with self.subTest(msg=msg):
                self.assertEqual(Bot(seed=1).respond(msg).note, "fashion.shop.essentials")


if __name__ == "__main__":
    unittest.main()
