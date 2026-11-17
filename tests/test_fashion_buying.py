"""Buying one item (pybot/knowledge/fashion/buying.py): what to look for, what material, what
color, including "I'm looking for a new X, but I'm not sure where to start." Every message here
is invented for the test."""

import unittest

from pybot import Bot
from pybot.knowledge.fashion import buying

# (message, entry id, a word the answer must contain so the right item was picked)
ROUTES = [
    ("I want a new backpack for my commute, but I'm not sure where to start.",
     "fashion.buy.guide_backpack", "laptop"),
    ("Thinking about a decent wallet as a birthday present for myself. What should I look for?",
     "fashion.buy.guide_wallet", "card"),
    ("I need a new tie for work. Any tips?", "fashion.buy.guide_tie", "silk"),
    ("Shopping for a winter hat. Can you help me choose?", "fashion.buy.guide_hat", "felt"),
    ("I'd like a good blazer for the office, but I don't know where to begin.", "fashion.buy.guide_blazer",
     "shoulder"),
    ("I'm after a comfy hoodie. What should I consider before buying one?", "fashion.buy.guide_hoodie", "gsm"),
    ("My old slippers fell apart. What makes a good pair?", "fashion.buy.guide_slippers", "footbed"),
    ("I'm buying leggings for the gym. What should I look for?", "fashion.buy.guide_leggings", "squat"),
    ("I need new dress pants for my new job. What should I look for?", "fashion.buy.guide_trousers", "waist"),
    ("Looking for a nice skirt for summer, any advice?", "fashion.buy.guide_skirt", "midi"),
    ("I want to buy a couple of button-down shirts. What should I look for?", "fashion.buy.guide_shirt",
     "collar"),
    ("Planning to get a polo shirt for golf. Any tips?", "fashion.buy.guide_polo", "collar"),
    ("I need new flats I can walk in all day. What should I look for?", "fashion.buy.guide_flats", "insole"),
    ("I'm shopping for penny loafers. Any tips?", "fashion.buy.guide_loafers", "heel"),
    ("Which gloves should I get for a cold winter? Any advice on choosing?", "fashion.buy.guide_gloves",
     "lined"),
    ("I want warm pajamas for winter. Any tips for choosing?", "fashion.buy.guide_pajamas", "flannel"),
    ("I'm looking for a new denim jacket, but I'm not sure where to start.", "fashion.buy.guide_jacket", "denim"),
    ("I'm looking for a new pair of boots, but I'm not sure where to start.", "fashion.shop.boots", "boot"),
    ("What material is best for a backpack?", "fashion.buy.material", "nylon"),
    ("I'm getting a new wallet. Which material lasts longest?", "fashion.buy.material", "leather"),
    ("What fabric is best for a dress shirt?", "fashion.buy.material", "poplin"),
    ("I need a winter scarf. What material is best?", "fashion.buy.material", "cashmere"),
    ("What color backpack should I get for school?", "fashion.buy.color", "black"),
    ("Which color hat should I buy for everyday wear?", "fashion.buy.color", "black"),
    # The item the ask names, not the one the context mentions first.
    ("I have a navy blazer. What color pants should I get?", "fashion.buy.color", "trouser"),
    ("I have brown boots. What color jacket should I get?", "fashion.buy.color", "jacket"),
]

# Same words, other things: none of these may reach a buying entry.
NEAR_MISSES = [
    "I'm looking for new flats to rent in London. Any tips?",
    "I'm looking for a life jacket for kayaking. What should I look for?",
    "We had a tie game last night. Any tips for the rematch?",
    "I'm interested in water polo. Any tips for beginners?",
    "I'm looking for new YouTube shorts ideas. Any tips?",
    "I'm looking for new boxing gloves. What should I look for?",
    "I'm looking for a new laptop, but I'm not sure where to start.",
    "I'm trying to find my personal style, but I'm not sure where to start.",
    "What should I look for in a good crypto wallet app?",
]


class FashionBuyingTest(unittest.TestCase):

    def test_routes(self):
        for msg, entry, word in ROUTES:
            with self.subTest(msg=msg):
                c = Bot(seed=1).respond(msg)
                self.assertEqual(c.note, entry)
                self.assertIn(word, c.text.lower())

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = Bot(seed=1).respond(msg).note or ""
                self.assertFalse(note.startswith("fashion.buy."), note)

    def test_dress_comes_last(self):
        # "dress shoes", "dress shirt", "dress pants", "dress socks", "a dress watch" name their own item.
        self.assertEqual(buying.ITEMS[-1][0], "dress")

    def test_tables_cover_their_items(self):
        keys = set(buying._WORDS)
        for table in (buying.GUIDE, buying.MATERIAL, buying.COLOR, buying.PRICE):
            self.assertLessEqual(set(table), keys)
        for table in (buying.GUIDE, buying.MATERIAL, buying.COLOR):
            for key, text in table.items():
                self.assertLessEqual(len(text), 330, key)


if __name__ == "__main__":
    unittest.main()
