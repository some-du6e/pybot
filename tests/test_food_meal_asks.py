"""Meal, snack and eating-out asks (pybot/knowledge/food/meal_asks.py). Loads only that file's
entries into a private Knowledge, so the test stays fast. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.food import meal_asks
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only_this_file():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [dict(e) for e in meal_asks.ENTRIES]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only_this_file()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class MealAsksTest(unittest.TestCase):
    def test_asks_reach_their_entry(self):
        cases = [
            ("Any breakfast ideas without eggs? I'm allergic.", "food.breakfast.no_eggs"),
            ("I'm sick of eggs every morning, what else can I eat for breakfast?", "food.breakfast.no_eggs"),
            ("What can I make with eggs and spinach for brunch?", "food.breakfast.eggs_and_veg"),
            ("I have rice and a couple of eggs, what can I make for dinner?", "food.eggs_rice.fried_rice"),
            ("How can I make my porridge less bland?", "food.oatmeal.toppings"),
            ("What's a good dinner for nights when I'm too tired to cook?", "food.dinner.short_time"),
            ("Need a supper I can get on the table in 30 minutes", "food.dinner.short_time"),
            ("I'm bored of sandwiches, what can I bring to work for lunch?", "food.lunch.beyond_sandwiches"),
            ("How do I meal prep salads so the greens don't wilt?", "food.lunch.salad_not_soggy"),
            ("What goes in a good trail mix?", "food.snacks.trail_mix"),
            ("What food should I pack for a day hike?", "food.snacks.hiking"),
            ("Never had sushi before, what's a safe first order?", "food.sushi.first_order"),
            ("Which cheeses from France would you recommend?", "food.cheese.french_board"),
            ("Would making my own coffee instead of buying it every day really save money?",
             "food.coffee.home_savings"),
            ("What does fast casual mean?", "food.eating_out.fast_casual"),
            ("Are farmers markets more expensive than grocery stores?", "food.produce.farmers_market_price"),
            ("Can I combine a store coupon and a manufacturer coupon?", "food.coupons.manufacturer_vs_store"),
            ("My son's class is peanut free. Which granola bars are safe?", "food.granola_bars.nut_free"),
            ("We're hosting vegetarian friends and I want something other than pasta.", "food.vegetarian.not_pasta"),
            ("There's no fridge at my job site. What lunch can I bring?", "food.lunch.no_fridge"),
            ("I never eat breakfast. Is that unhealthy?", "food.breakfast.skipping"),
            ("Is it a bad idea to go grocery shopping when I'm starving?", "food.shopping.hungry"),
            ("How much juice should my toddler drink?", "food.juice.for_kids"),
            ("Good snacks to keep in my office drawer?", "food.snacks.desk"),
        ]
        for msg, entry in cases:
            self.assertEqual(route(msg), entry, msg)

    def test_near_misses_stay_out(self):
        for msg in [
            "How do I boil eggs for breakfast?",
            "How many eggs can I eat a day?",
            "What should I eat for dinner tonight?",
            "Is it bad to eat dinner right before bed when I'm tired?",
            "How do I make an ice cream sandwich?",
            "How do I keep lettuce fresh in the fridge?",
            "How do I store food away from bears on a hike?",
            "Is sushi safe to eat while pregnant?",
            "How do I make French onion soup with cheese?",
            "Does coffee keep me awake at night?",
            "What's the difference between fast food and casual dining?",
            "When does the farmers market open?",
            "What is a manufacturer warranty?",
            "My toddler skips breakfast before school. Is that bad?",
            "Is it bad to skip breakfast before a workout?",
            "Which apple juice is best for a toddler with constipation?",
            "What snacks should I bring to share at the office party?",
            "Is it okay to give my dog vegetarian food?",
            "My kid asked why the ice floats in her juice. How do I explain it?",
            "My toddler spilled grape juice on the carpet. How do I get it out?",
        ]:
            self.assertEqual(route(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
