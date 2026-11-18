"""Everyday food asks (pybot/knowledge/food/everyday_asks.py). Loads only that file's entries into a
private Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import everyday_asks
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in everyday_asks.ENTRIES]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only_this_file()


def answer(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


def route(msg):
    return answer(msg)[0]


class EverydayAsksTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        cases = [
            ("My aunt does extreme couponing. Could I really save that much?", "food.coupons.extreme"),
            ("Can you combine coupons with a store sale?", "food.coupons.stacking"),
            ("I need lunches on a tight budget, any ideas?", "food.lunch.cheap_week"),
            ("What breakfast can I prep the night before?", "food.breakfast.make_ahead"),
            ("It's too hot to cook. What can we eat for dinner?", "food.meals.no_cook"),
            ("How do I make iced hibiscus tea?", "food.tea.iced"),
            ("Is a granola bar enough as breakfast?", "food.bars.as_a_meal"),
            ("What do Japanese people usually eat for breakfast?", "food.breakfast.by_country"),
            ("Should I put an egg in my burger patties?", "food.burgers.mix_ins"),
            ("How can I make my homemade pizza a bit healthier?", "food.pizza.healthier_homemade"),
            ("Which foods give you steady energy all day?", "food.energy.lasting"),
            ("What juice has the least sugar?", "food.drinks.low_sugar_juice"),
            ("We're going meatless twice a week. Any hearty dinners that keep you full?",
             "food.vegetarian.filling_mains"),
            ("Why does my stir fry always turn out watery?", "food.stir_fry.soggy"),
            ("What are some authentic taco fillings for a party?", "food.tacos.beyond_ground_beef"),
            ("Do potatoes go into cold water or boiling water?", "food.potatoes.cold_start"),
            ("Which smoothie fruits go well together?", "food.smoothie.combos"),
            ("Is produce really cheaper when it's in season?", "food.seasonal.cheaper"),
        ]
        for msg, entry in cases:
            self.assertEqual(route(msg), entry, msg)

    def test_answer_follows_the_country_and_tea(self):
        self.assertIn("cornetto", answer("What's a typical breakfast in Italy?")[1])
        self.assertIn("congee", answer("What do people eat for breakfast in China?")[1])
        self.assertIn("black tea", answer("How do I make iced tea at home?")[1])
        self.assertIn("Hibiscus", answer("How do I make iced peppermint tea?")[1])

    def test_vegan_mains_skip_dairy(self):
        text = answer("My roommate is vegan. What hearty dinner can I make that fills us both up?")[1]
        self.assertNotIn("cheese", text)
        self.assertNotIn("yogurt", text)

    def test_near_misses_stay_out(self):
        for msg in [
            "How do I stack firewood?",
            "Can I stack a 20% off coupon with 10% off?",
            "Where can I get a cheap lunch near me?",
            "What should I pack for my kid's lunch?",
            "Which hotel in Rome has the best breakfast?",
            "How do I make turkey bacon crispy?",
            "Are energy drinks bad for you?",
            "How much energy does a fridge use?",
            "What are good veggie burger toppings?",
            "Which frozen pizza is the healthiest?",
            "Is bubble tea bad for you?",
            "What can I make for breakfast with leftover turkey?",
            "Is French toast a good breakfast for kids?",
            "What are the best taco toppings?",
            "Which juicer should I buy?",
            "Is there a good vegan restaurant near me?",
            "How do I plan dinners without cooking three different meals for picky kids?",
            "I have no cooking experience. What's an easy dinner?",
            "What's a hearty vegan main for Thanksgiving?",
        ]:
            self.assertEqual(route(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
