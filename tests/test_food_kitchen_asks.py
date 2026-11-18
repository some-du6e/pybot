"""Drink, sweet and cooking asks (pybot/knowledge/food/kitchen_asks.py). Loads only that file's
entries into a private Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import kitchen_asks
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in kitchen_asks.ENTRIES]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only_this_file()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class KitchenAsksTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        cases = [
            ("Any smoothie recipes without bananas?", "food.smoothie.no_banana"),
            ("I hate bananas. How else can I make my smoothies thick?", "food.smoothie.no_banana"),
            ("Can you freeze smoothies for later?", "food.smoothie.make_ahead"),
            ("What should I juice first with my new juicer?", "food.juicing.combos"),
            ("How do I brew tea with lemon balm from my garden?", "food.tea.fresh_herbs"),
            ("What is a snickerdoodle?", "food.cookies.snickerdoodle"),
            ("Is a crumble the same as a cobbler?", "food.desserts.cobbler_crisp"),
            ("Why is the beef in my stir fry always tough?", "food.stir_fry.tender_meat"),
            ("I don't own a wok. Can I still make a stir fry?", "food.stir_fry.no_wok"),
            ("How many minutes per side for hamburgers on the grill?", "food.burgers.grill_time"),
            ("Why does my charcoal grill keep catching fire when I cook chicken?", "food.grill.flare_ups"),
            ("Is it hard to bake croissants from scratch?", "food.croissants.homemade"),
            ("What is tteokbokki?", "food.korean.tteokbokki"),
            ("Is there a way to make hot cocoa from scratch, not from a packet?", "food.hot_chocolate.from_scratch"),
            ("Why is my French toast mushy in the middle?", "food.french_toast.soggy"),
            ("I don't have a waffle maker. Can I still make waffles?", "food.waffles.no_iron"),
            ("What's the trick to a good Spanish omelette?", "food.spanish.tortilla"),
            ("What's the best way to dice a mango?", "food.cut.mango"),
            ("How do you peel a pineapple?", "food.cut.pineapple"),
            ("How do I get the pit out of an avocado?", "food.cut.avocado"),
            ("Any easy way to deseed a pomegranate?", "food.cut.pomegranate"),
        ]
        for msg, entry in cases:
            self.assertEqual(route(msg), entry, msg)

    def test_near_misses_stay_out(self):
        for msg in [
            "My smoothie is too thin, how do I thicken it?",
            "What's a good banana bread recipe?",
            "Is juice good for you?",
            "How do I stop mint from spreading all over my garden?",
            "How do I make snickerdoodles?",
            "Where can I find a good cobbler to fix my boots?",
            "How do I season a new wok?",
            "How long do I cook a frozen burger in the oven?",
            "How do I put out a grease fire in a pan?",
            "Where can I buy good croissants?",
            "Are rice cakes healthy?",
            "Can I mix hot chocolate with coffee?",
            "Which waffle maker should I buy?",
            "How do I keep a cut avocado from turning brown?",
            "When should I prune my mango tree?",
        ]:
            self.assertEqual(route(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
