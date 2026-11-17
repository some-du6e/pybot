import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry each should reach: deals on electronics, sale dates,
# shopping lists and warehouse clubs, subscription-box gifts, and money asks (debt, retirement, savings).
ROUTES = [
    ("Thinking of getting a refurbished iPad. Is that a smart buy?", "shopping.deals.refurbished"),
    ("Is it risky to buy a second hand phone off Facebook Marketplace?", "shopping.deals.refurbished"),
    ("Best Buy has an open-box TV for cheap. Should I get it?", "shopping.deals.refurbished"),
    ("What date does Cyber Monday fall on?", "shopping.deals.event_date"),
    ("When do Memorial Day sales usually start?", "shopping.deals.event_date"),
    ("When is Amazon Prime Day usually held?", "shopping.deals.event_date"),
    ("Are the deals on Prime Day real or a gimmick? Is it worth waiting for?", "shopping.deals.prime_day"),
    ("Is it cheaper to shop at Costco than at a regular supermarket?", "shopping.buy.membership"),
    ("Which grocery list apps can my whole family share?", "shopping.list.method"),
    ("Would a snack subscription box make a fun gift for my brother?", "shopping.gift.subscription_box"),
    ("I owe so much on my cards and I'm panicking. Where do I even begin with this debt?", "shopping.money.debt_ask"),
    ("What's the smartest way to pay off my student loans?", "shopping.money.debt_ask"),
    ("I'm 30 and haven't started saving for retirement. Is it too late?", "shopping.money.retirement"),
    ("How much of my paycheck should go into my 401k?", "shopping.money.retirement"),
    ("I'm planning my retirement. How much should I save?", "shopping.money.retirement"),
    ("For everyday spending, is it smarter to use cash or a card?", "shopping.money.cash_or_card"),
    ("Where should I keep my savings so they earn something?", "shopping.money.savings_account"),
    ("Are there apps that help you save money automatically?", "shopping.money.savings_apps"),
    ("Doing the weekly shop at the supermarket tomorrow. What staples do I need?", "shopping.list.staples"),
    ("Could you remind me to get bread at the grocery store?", "shopping.list.remind"),
    ("Trying to eat healthier. What should go in my cart when I'm grocery shopping?", "shopping.list.healthy"),
]

NEAR_MISSES = [
    "When is Cyber Monday this year?",
    "When is the best time to buy a TV, Black Friday?",
    "I mailed the letter in an envelope. How long will it take?",
    "My phone plan renewed automatically. Can I cancel it?",
    "I'm retiring next year. How should I celebrate?",
    "Should I cancel my Netflix subscription to save money?",
    "I'm buying a used car. What should I check?",
    "Where can I donate my old laptop?",
    "How do I recycle an old phone?",
    "Should I tip in cash or on the card at a restaurant?",
    "Can you remind me to take my medicine?",
    "I'm going to the store. What do I need to make spaghetti?",
]


class ShoppingDealsMoneyTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        prefixes = ("shopping.deals.", "shopping.money.retirement", "shopping.money.cash_or_card",
                    "shopping.money.savings", "shopping.gift.subscription_box", "shopping.list.staples",
                    "shopping.list.remind")
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(prefixes), note)

    def test_answers_follow_the_ask(self):
        self.assertIn("November 23 and 29", self.ask("When does Black Friday start?").text)
        self.assertIn("Open-box", self.ask("Is an open box laptop a good deal?").text)
        self.assertIn("A high-yield savings account is", self.ask("What is a high yield savings account?").text)

    def test_amazon_and_ebay_compare(self):
        self.assertEqual(self.ask("Which is better for buying headphones, Amazon or eBay?").note, "shopping.amazon_ebay")

    def test_reminder_names_the_item(self):
        self.assertIn("buy eggs", self.ask("Can you remind me to buy eggs later?").text)

    def test_money_terms_are_defined(self):
        self.assertEqual(self.ask("What's the envelope system for budgeting?").note, "glossary.def:envelope method")
        self.assertIn("change from month to month", self.ask("What are variable expenses?").text)


if __name__ == "__main__":
    unittest.main()
