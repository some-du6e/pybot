"""Second asks about everyday food topics (pybot/knowledge/food/aspect_gaps.py). Loads only that file's
entries into a private Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import aspect_gaps
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in aspect_gaps.ENTRIES]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only_this_file()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class AspectGapsTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        cases = [
            ("Can I make real hot cocoa at home without one of those packets?", "food.hot_chocolate.scratch"),
            ("Where's the best place to find grocery coupons?", "food.coupons.where_to_find"),
            ("How do you make a pitcher of sangria for a party?", "food.spanish.sangria"),
            ("What vegetables go in a ratatouille?", "food.french.ratatouille"),
            ("How long do I caramelize the onions for onion soup?", "food.french.onion_soup"),
            ("My daughter's class is peanut free. Which snack bars are safe to send?", "food.granola_bars.nut_free"),
            ("Is a charcoal grill better than a propane one?", "food.grill.charcoal_or_gas"),
            ("Why should I let a steak rest before cutting it?", "food.meat.resting"),
            ("What can I do with leftover juice pulp?", "food.juice.pulp"),
            ("Is it a bad idea to go grocery shopping when you're hungry?", "food.grocery.shopping_hungry"),
            ("Can Bisquick be used for waffles?", "food.waffles.pancake_mix"),
            ("How do I keep pancakes warm until everyone sits down?", "food.breakfast.keep_batch_warm"),
            ("What size should I chop vegetables for a stir fry?", "food.stir_fry.cutting"),
            ("Can I bake my wedding cake a few days in advance?", "food.cake.make_ahead"),
            ("How do I get buttercream smooth on a layer cake?", "food.cake.frost_smooth"),
            ("What's the healthiest sandwich to order at Subway?", "food.fast_food.subway"),
            ("What's the best way to freeze fresh strawberries?", "food.freezing.berries"),
            ("How do I stop sliced apples from going brown in a lunchbox?", "food.apples.browning"),
            ("How can I get protein in a shake naturally?", "food.smoothie.protein_no_powder"),
            ("Which pizza toppings are the healthiest?", "food.pizza.healthy_toppings"),
            ("What's the best marinade for tofu?", "food.tofu.flavor"),
            ("Any tips for hash browns that don't go mushy?", "food.breakfast.hash_browns"),
            ("My coworker swears by a three-day juice detox. Does it work?", "food.juice.cleanse"),
            ("What's the recipe for homemade ginger tea?", "food.tea.fresh_ginger"),
            ("Should I switch from tea bags to loose leaf?", "food.tea.loose_vs_bags"),
            ("Can we ask the waiter for separate checks?", "food.eating_out.split_bill"),
            ("How many cheeses should go on a cheese platter?", "food.cheese.board"),
            ("What goes on a charcuterie board besides meat?", "food.cheese.board"),
            ("Why are the bottoms of my cookies always burnt?", "food.cookies.burn_bottom"),
            ("Any tricks to doctor a boxed cake mix?", "food.cake.box_mix_upgrade"),
            ("Is a protein bar healthier than a granola bar?", "food.bars.protein_vs_granola"),
            ("Can I let pizza dough rise overnight in the fridge?", "food.pizza.dough_rise"),
            ("Are smoothies good for weight loss?", "food.smoothie.weight_loss"),
            ("Why is my acai bowl so runny?", "food.smoothie.bowl"),
            ("How do I set up a hot chocolate bar for a party?", "food.hot_chocolate.crowd"),
            ("Which plant milk is best for vegan hot cocoa?", "food.hot_chocolate.dairy_free"),
            ("Can breakfast burritos be frozen and reheated?", "food.breakfast.freeze_sandwiches"),
            ("My son has a nut allergy. What snacks can I pack for school?", "food.granola_bars.nut_free"),
        ]
        for msg, entry in cases:
            self.assertEqual(route(msg), entry, msg)

    def test_near_misses_stay_out(self):
        for msg in [
            "What's the best hot chocolate mix to buy?",
            "Is the Ratatouille movie good for kids?",
            "How many rest days should I take from the gym?",
            "How do I get pulp out of orange juice?",
            "My dog is always hungry. Is that normal?",
            "How do I get to the subway station from the airport?",
            "How do I make my ice cream cake smooth?",
            "Is charcoal good for drawing?",
            "Why does brown sugar get hard?",
            "Is tofu healthy?",
            "How do I keep bananas from turning brown so fast?",
            "Where should I keep my coupons so I don't forget them?",
            "How do I clean my wooden cutting board?",
            "How do I split utility bills with my roommates?",
        ]:
            self.assertEqual(route(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
