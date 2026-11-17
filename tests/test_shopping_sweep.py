import unittest

from pybot import Bot

# Invented messages (none taken from eval data) for the shopping sweep (task #203): budgeting apps asked
# for after a budget context, and sales on seasonal clothes.
ROUTES = [
    ("I want to get my spending under control with a budget. Is there an app for that?",
     "shopping.money.budget_apps_context"),
    ("I'm terrible at budgeting. What tools could help me?", "shopping.money.budget_apps_context"),
    ("I need cheap swimsuits before my vacation. Any sales on swimwear?", "shopping.sales.season_clothes"),
    ("Do you know of any good deals on winter coats?", "shopping.sales.season_clothes"),
]

NEAR_MISSES = [
    "What restaurants are usually in a mall food court?",
    "My bathroom tiles are moldy. How do I clean them?",
    "Where can I find a job at the mall?",
    "I'm trying to budget for a trip. Are there apps for cheap flights?",
    "I want to build a budgeting app. What language should I learn?",
    "When is the best time to buy a winter coat?",
    "How should I store my summer clothes for the winter?",
    "Any Black Friday deals on winter coats?",
]


class ShoppingSweepTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        mine = ("shopping.money.budget_apps_context", "shopping.sales.season_clothes")
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(mine), note)

    def test_season_follows_the_clothes(self):
        self.assertIn("mid-July", self.ask("Are there any sales on summer clothes going on?").text)
        self.assertIn("after Christmas", self.ask("Do you know of any discounts on winter boots?").text)


if __name__ == "__main__":
    unittest.main()
