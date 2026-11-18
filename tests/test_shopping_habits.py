import unittest

from pybot import Bot

# Invented messages (none taken from eval data) for pybot/knowledge/shopping/money_habits.py (task #203).
ROUTES = [
    ("Is it worth waiting for the January sales to buy bedding?", "shopping.habits.january_sales"),
    ("How come stuff is often cheaper online than at the mall?", "shopping.habits.online_cheaper_why"),
    ("I bought a blender 40 days ago. Is it too late to return it?", "shopping.habits.return_window"),
    ("Will I be charged a restocking fee for an opened camera?", "shopping.habits.restocking_fee"),
    ("My new TV broke after 8 months. Will the warranty cover it?", "shopping.habits.manufacturer_warranty"),
    ("Will my Visa card cover a broken laptop under warranty?", "shopping.habits.card_warranty"),
    ("This blender has nothing but 5-star reviews. Can I trust that?", "shopping.habits.all_five_star"),
    ("Klarna says I have a late payment. What happens now?", "shopping.habits.bnpl_missed"),
    ("Does the 24-hour rule really stop impulse buying?", "shopping.habits.wait_rule"),
    ("I'm thinking of doing a no spend month in February. Any advice?", "shopping.habits.no_spend"),
    ("Does Zara run small or true to size?", "shopping.habits.brand_runs_small"),
    ("What does it mean when reviews say a shoe runs small?", "shopping.habits.true_to_size"),
    ("Why do clothing stores blast loud music?", "shopping.habits.store_music"),
    ("Why is everything priced at $19.99 instead of $20?", "shopping.habits.charm_pricing"),
    ("Can I haggle at a flea market or is that rude?", "shopping.habits.haggle_market"),
    ("I'm shopping for a sofa. Can you negotiate prices at furniture stores?",
     "shopping.habits.negotiate_furniture"),
    ("I'm moving into my first apartment and have no furniture. What should I buy first?",
     "shopping.habits.furnish_first_home"),
    ("We just paid off our student loans!", "shopping.habits.paid_off"),
    ("Should I wait for the price of the PS5 to drop?", "shopping.habits.price_drop"),
]

NEAR_MISSES = [
    "When should I return to work after surgery?",
    "What's the best hotel with five-star reviews in Paris?",
    "How do I negotiate my rent with my landlord?",
    "What's the 30-day rule in dating?",
    "I need to pay off my credit card fast. How?",
    "I play music in my store. Do I need a license?",
    "When do TVs go on sale?",
    "Is an extended warranty on a TV worth it?",
    "What should I buy at Zara?",
]


class ShoppingHabitsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith("shopping.habits."), msg)

    def test_reply_follows_the_words(self):
        self.assertIn("Zara", self.ask("Does Zara run small?").text)
        self.assertIn("farmers", self.ask("Is it rude to bargain at the farmers market?").text)
        self.assertIn("card open", self.ask("I finally paid off my credit card!").text)


if __name__ == "__main__":
    unittest.main()
