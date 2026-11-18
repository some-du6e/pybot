"""Waffle, oatmeal, tortilla and juice rows (pybot/knowledge/cooking/items_breakfast.py) and the cook_items
ask fixes that came with them (hedged smells, "is it bad?", "to bake later", "coming out dry", textures
after "instead of"), through modules/cook_items.py alone so the test stays fast. Every message here is
invented."""

import unittest

from pybot.core.types import Context
from pybot.modules import cook_items
from pybot.understanding.normalize import make_turn


def ask(msg):
    found = cook_items.MODULE.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class BreakfastRowsTest(unittest.TestCase):
    def test_asks_reach_their_cell(self):
        cases = [
            ("Is it okay to freeze leftover Belgian waffles?", "waffles.freeze"),
            ("What's the best way to reheat waffles so they're crisp again?", "waffles.reheat"),
            ("Can I make waffle batter the night before?", "waffles.ahead"),
            ("How long can overnight oats sit in the fridge?", "oatmeal.keeps"),
            ("Can you freeze cooked steel cut oats?", "oatmeal.freeze"),
            ("How do I keep my porridge from turning gluey?", "oatmeal.texture"),
            ("What's the best way to warm up flour tortillas for burritos?", "tortillas.reheat"),
            ("Why do my corn tortillas keep cracking when I roll them?", "tortillas.texture"),
            ("Can you freeze tortillas?", "tortillas.freeze"),
            ("Can I freeze fresh orange juice?", "juice.freeze"),
            ("Is it fine to make green juice ahead of time for the morning?", "juice.ahead"),
            ("Can I freeze a frosted cake?", "cake.freeze"),
        ]
        for msg, note in cases:
            self.assertEqual(ask(msg), note, msg)

    def test_ask_fixes(self):
        cases = [
            ("This milk smells a little sour. Is it still okay to drink?", "milk.bad"),
            ("Our cantaloupe smells kind of like vinegar, is it bad?", "melon.bad"),
            ("Can I freeze cookie dough now and bake it later?", "cookies.freeze"),
            ("Why do my red potatoes fall apart in the pot?", "potatoes.texture"),
        ]
        for msg, note in cases:
            self.assertEqual(ask(msg), note, msg)

    def test_stays_out(self):
        for msg in ["How do I keep my cake from coming out dry?",  # a baking fix, not storage
                    "How do I make waffle fries in an air fryer?",
                    "Is oat milk healthier than cow's milk?",
                    "How do I make tortilla chips at home?",
                    "Can I use pickle juice to brine chicken?",
                    "I eat a banana every day, is it bad?"]:
            self.assertFalse(ask(msg).endswith((".store", ".keeps", ".freeze", ".bad")), msg)


if __name__ == "__main__":
    unittest.main()
