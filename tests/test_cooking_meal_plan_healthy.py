"""Planning meals to eat healthier or lose weight (pybot/knowledge/cooking/meal_plan_healthy.py).

Every message is invented. ROUTES name a health goal and ask how to plan meals; NEAR_MISSES ask
for meal-prep ideas, a plain plan with no goal, something else in a meal-prep context, or a
diet-specific plan, and must stay out.
"""

import unittest

from pybot import Bot

ROUTES = [
    "I really want to eat better this year. Any advice on planning my meals for the week?",
    "Any advice for planning healthy meals for the week?",
    "I'm trying to lose weight, how should I plan my meals?",
]

NEAR_MISSES = [
    "What are some healthy meal prep ideas?",
    "How do I get started with meal planning?",
    "I've been meal prepping for a while. What are some healthy snacks for work?",
    "I'm diabetic. How should I plan my meals?",
    "I want healthy meals on a tight budget. How do I meal plan cheaply?",
]


class HealthyMealPlanTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg in ROUTES:
            with self.subTest(msg=msg):
                c = self.ask(msg)
                self.assertEqual(c.note, "cooking.plan.healthy_meal_plan")
                self.assertIn("grocery list", c.text)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).note, "cooking.plan.healthy_meal_plan")


if __name__ == "__main__":
    unittest.main()
