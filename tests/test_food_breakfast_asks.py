"""Breakfast needs and choice asks (pybot/knowledge/food/breakfast_asks.py, choice_asks.py) and the head-noun
rule for nutrient amounts (modules/food_verdicts.py). Loads only those files' entries into a private
Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import breakfast_asks, choice_asks
from pybot.modules import food_verdicts
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in breakfast_asks.ENTRIES + choice_asks.ENTRIES]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only_this_file()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class BreakfastAsksTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        cases = [
            ("I eat breakfast in the car most days. What's easy to grab on the way out the door?",
             "food.breakfast.on_the_go"),
            ("Any portable breakfast ideas for my train commute?", "food.breakfast.on_the_go"),
            ("My breakfast never holds me over and I'm starving by 10. What should I eat?",
             "food.breakfast.keeps_full"),
            ("What's the most filling breakfast I can make in a hurry?", "food.breakfast.keeps_full"),
            ("I'm in a breakfast rut. How can I mix it up?", "food.breakfast.bored"),
            ("I'm not into sweet stuff in the morning. Any savoury breakfast ideas?", "food.breakfast.savory"),
            ("I'm doing keto. What can I have for breakfast?", "food.breakfast.low_carb"),
            ("Flour or corn for fish tacos?", "food.tortillas.corn_or_flour"),
            ("Which has fewer calories, a flour tortilla or a corn tortilla?", "food.tortillas.lighter"),
            ("Which red should I pour with coq au vin?", "food.french.coq_au_vin_wine"),
            ("Is a cold press juicer worth the money?", "food.juicing.which_juicer"),
            ("Can I make carrot juice in my blender?", "food.juicing.no_juicer"),
            ("Will planning our meals actually cut our grocery bill?", "food.grocery.meal_planning_saves"),
            ("What's an easy way to make gazpacho at home?", "food.spanish.gazpacho"),
        ]
        for msg, note in cases:
            self.assertEqual(route(msg), note, msg)

    def test_stays_out(self):
        for msg in ["What's a good breakfast?",
                    "We're staying at a bed and breakfast on the coast. What should we pack?",
                    "What can I make for breakfast without eggs?",
                    "My dog is bored with his food. What can I do?",
                    "What's a filling lunch I can pack for work?",
                    "Can I thicken gravy with corn or flour?",
                    "How do I clean my juicer?",
                    "Is lemon juice in a blender bad for the blades?"]:
            self.assertEqual(route(msg), "", msg)


class AmountHeadNounTest(unittest.TestCase):
    def test_last_food_word_is_the_food(self):
        for msg, note in [("How many calories are in a slice of pepperoni pizza?", "amount.pizza"),
                          ("How many calories in a banana?", "amount.banana"),
                          ("How many calories are in diet soda?", "amount.diet soda")]:
            found = food_verdicts.MODULE.propose(make_turn(msg), Context(1, {}, []))
            self.assertEqual(found[0].note if found else "", note, msg)


if __name__ == "__main__":
    unittest.main()
