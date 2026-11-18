"""Breakfast needs and choice asks (pybot/knowledge/food/breakfast_asks.py, choice_asks.py) and the head-noun
rule for nutrient amounts (modules/food_verdicts.py). Loads only those files' entries into a private
Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import breakfast_asks, choice_asks, everyday_more
from pybot.modules import food_verdicts
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in breakfast_asks.ENTRIES + choice_asks.ENTRIES
                                                     + everyday_more.ENTRIES]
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
            ("What breakfast can I take to work and eat at my desk?", "food.breakfast.on_the_go"),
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
            ("How can I plan our meals on a tight budget?", "food.grocery.meal_plan_budget"),
            ("What's an easy way to make gazpacho at home?", "food.spanish.gazpacho"),
            ("Are those cold pressed juice bottles at the gym worth it?", "food.juice.cold_pressed"),
            ("My blender broke. Can I still make a smoothie?", "food.smoothie.no_blender"),
            ("Any tricks to dress up a frozen pizza so it's healthier?", "food.pizza.frozen_healthier"),
            ("What dinner can I cook in a microwave in my dorm?", "food.meals.microwave"),
            ("Which cuisines have the spiciest dishes?", "food.cuisines.spiciest"),
            ("Which is better, digital coupons or paper coupons?", "food.coupons.digital_or_paper"),
            ("How do cocoa bombs work?", "food.hot_chocolate.bomb"),
            ("We have 12 people staying over. What breakfast can I make for a crowd?", "food.breakfast.crowd"),
            ("Are there snack bars with a lot of protein?", "food.granola_bars.most_protein"),
            ("How do I get tempeh to taste less bitter?", "food.tempeh.cook"),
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
                    "Is lemon juice in a blender bad for the blades?",
                    "There's no microwave at work. What lunch can I bring?",
                    "Can I put a cold pressed olive oil on salad?",
                    "What's the spiciest chili pepper?"]:
            self.assertEqual(route(msg), "", msg)


class AmountHeadNounTest(unittest.TestCase):
    def test_last_food_word_is_the_food(self):
        for msg, note in [("How many calories are in a slice of pepperoni pizza?", "amount.pizza"),
                          ("How many calories in a banana?", "amount.banana"),
                          ("How many calories are in diet soda?", "amount.diet soda"),
                          ("Is hot cocoa bad for you?", "verdict.hot chocolate"),
                          ("Are waffles a healthy breakfast?", "verdict.pancakes"),
                          ("Are blueberry muffins healthy?", "verdict.muffin")]:
            found = food_verdicts.MODULE.propose(make_turn(msg), Context(1, {}, []))
            self.assertEqual(found[0].note if found else "", note, msg)


if __name__ == "__main__":
    unittest.main()
