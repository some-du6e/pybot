"""Choosing a personal care product (pybot/knowledge/shopping/personal_care.py) and sports to play
without a team or partner (sports.solo_sports in pybot/knowledge/lists/sports.py).

Every message is invented. ROUTES must reach the named entry and the right product row;
NEAR_MISSES share a product or "alone" word but ask something else (an air conditioner, dish soap,
using a product, a dog's shampoo, feeling alone on a team) and must stay out.
"""

import unittest

from pybot import Bot

ROUTES = [
    ("I just ran out of conditioner. How do I pick a good one for curly hair?", "shop.personal_care.choose",
     "curly"),
    ("What should I be looking for in a sunscreen for my face?", "shop.personal_care.choose", "broad-spectrum"),
    ("Which kind of toothpaste should I buy?", "shop.personal_care.choose", "fluoride"),
    ("My deodorant isn't working anymore. What should I consider when buying a new one?",
     "shop.personal_care.choose", "antiperspirant"),
    ("I'm buying a new hair dryer, what features matter?", "shop.personal_care.choose", "watts"),
    ("Running low on shampoo, what should I look for in a new bottle?", "shop.personal_care.choose", "scalp"),
    ("What are some sports I can do on my own?", "sports.solo_sports", "on your own"),
    ("I want a sport I can play without a team. Any ideas?", "sports.solo_sports", "Running"),
]

NEAR_MISSES = [
    "What should I look for when buying an air conditioner?",
    "What kind of soap is best for washing dishes?",
    "How do I use dry shampoo?",
    "What should I look for in a shampoo for my dog?",
    "My son feels alone on his soccer team, what can I do?",
    "What are the most popular sports in the world?",
]

OURS = ("shop.personal_care.", "sports.solo_sports")


class PersonalCareSoloSportsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry, part in ROUTES:
            with self.subTest(msg=msg):
                c = self.ask(msg)
                self.assertEqual(c.note, entry)
                self.assertIn(part, c.text)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(OURS), note)


if __name__ == "__main__":
    unittest.main()
