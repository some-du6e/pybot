"""Snack, lunch and shopping asks (pybot/knowledge/food/snack_lunch_shop.py). Loads only that file's
entries into a private Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import snack_lunch_shop
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in snack_lunch_shop.ENTRIES]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only_this_file()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class SnackLunchShopTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        cases = [
            ("We grabbed a huge pack of ground beef at Sam's Club. How long will it keep in the freezer?",
             "food.bulk.freeze_meat"),
            ("I stocked up on chicken at Costco, how do I store it so none goes to waste?", "food.bulk.freeze_meat"),
            ("Does a Costco run make sense if it's just me in a small apartment?", "food.bulk.for_one"),
            ("Are rice cakes good for you if I'm dieting?", "food.rice_cakes.healthy"),
            ("What toppings go well on rice cakes?", "food.rice_cakes.toppings"),
            ("Do rice cakes contain gluten?", "food.rice_cakes.gluten"),
            ("Which protein bars are low in added sugar?", "food.granola_bars.low_sugar"),
            ("How do I make homemade granola bars that don't crumble?", "food.granola_bars.homemade"),
            ("What's a lighter option at Taco Bell if I'm on a diet?", "food.fast_food.healthier"),
            ("There's no microwave at my new job, what should I bring for lunch?", "food.lunch.no_microwave"),
            ("I'm in a rush, any quick lunch from canned stuff in my cupboard?", "food.lunch.pantry_quick"),
            ("Which fruits don't bruise in a backpack?", "food.snacks.portable_fruit"),
            ("I always buy candy at the checkout. How do I stop?", "food.shopping.checkout_snacks"),
            ("My coupons always expire before I remember them. Any system?", "food.coupons.organize"),
        ]
        for msg, entry in cases:
            self.assertEqual(route(msg), entry, msg)

    def test_near_misses_stay_out(self):
        for msg in [
            "Should I do a lean bulk to gain muscle?",
            "How do I bulk up for football season?",
            "What fruit trees grow in shade?",
            "Which microwave oven should I buy?",
            "How do I organize my pantry shelves?",
            "What's a good promo code site for online shopping?",
            "Are fast food jobs good for teenagers?",
        ]:
            self.assertEqual(route(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
