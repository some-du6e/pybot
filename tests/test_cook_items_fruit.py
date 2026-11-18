"""Fruit and sweet corn rows (pybot/knowledge/cooking/items_fruit.py) through modules/cook_items.py alone,
so the test stays fast. Every message here is invented."""

import unittest

from pybot.core.types import Context
from pybot.modules import cook_items
from pybot.understanding.normalize import make_turn


def ask(msg):
    found = cook_items.MODULE.propose(make_turn(msg), Context(1, {}, []))
    return found[0] if found else None


class FruitRowsTest(unittest.TestCase):
    def test_asks_reach_their_cell(self):
        cases = [
            ("How can I tell if a watermelon is ripe?", "watermelon.ripe"),
            ("How do I know when a honeydew is ready to eat?", "melon.done"),
            ("What's the trick to choosing a good pineapple?", "pineapple.ripe"),
            ("How do I ripen mangoes that are still hard?", "mango.ripe"),
            ("Should nectarines go in the fridge or on the counter?", "peaches.store"),
            ("How long does cut cantaloupe keep in the fridge?", "melon.keeps"),
            ("Can you freeze grapes?", "grapes.freeze"),
            ("What's the best way to store limes?", "citrus.store"),
            ("How do I pick sweet corn that's fresh?", "sweet_corn.ripe"),
            ("My kiwis are rock hard. How do I ripen them?", "kiwi.ripe"),
        ]
        for msg, note in cases:
            c = ask(msg)
            self.assertEqual(c.note if c else None, note, msg)

    def test_choosing_at_the_store_gets_the_ripeness_answer(self):
        self.assertIn("heavy for its size", ask("How do I pick out a ripe pineapple at the store?").text)
        self.assertIn("refrigerate", ask("How do I store a ripe mango?").text)

    def test_near_misses_stay_out(self):
        for msg in [
            "When should I harvest the watermelons in my garden?",
            "How do I store peach cobbler?",
            "What color shoes go with an orange dress?",
            "How long does orange juice last?",
            "Is cherry picking data a bad habit?",
            "How long do I boil corn on the cob?",
            "How do I get rid of a corn on my foot?",
            "What should a pear shaped body wear?",
        ]:
            self.assertIsNone(ask(msg), msg)


if __name__ == "__main__":
    unittest.main()
