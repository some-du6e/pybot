import unittest

from pybot import Bot

# Invented messages (none taken from eval data): judging a deal, price extensions, multi-buy maths, store
# points, unknown sellers, stalled tracking and delivery tips.
ROUTES = [
    ("This flash sale has a countdown timer on it. Is it actually a good deal?", "shopping.deal.real_sale"),
    ("The site shows a crossed out original price of $200 and now it's $99. Is that a real discount?",
     "shopping.deal.real_sale"),
    ("Is the Honey browser extension safe to use for finding coupons?", "shopping.deal.extensions"),
    ("Are cashback apps like Rakuten legit or a scam?", "shopping.deal.extensions"),
    ("Is buy one get one free better than 40% off?", "shopping.deal.bogo"),
    ("Do my Kroger fuel points expire if I don't use them?", "shopping.deal.loyalty_points"),
    ("I found an online store with really cheap sneakers. How can I tell if the website is legit?",
     "shopping.deal.seller_trust"),
    ("My order has said label created for three days. Is something wrong?", "shopping.order.tracking_stuck"),
    ("The tracking on my package hasn't updated in a week. Should I contact someone?",
     "shopping.order.tracking_stuck"),
    ("How much should I tip my DoorDash driver?", "shopping.order.delivery_tip"),
    ("What's a normal tip for a Shipt shopper who brought my groceries?", "shopping.order.delivery_tip"),
]

NEAR_MISSES = [
    ("How much should I tip at a restaurant?", "shopping.order.delivery_tip"),
    ("I'm stuck in traffic and my car keeps overheating.", "shopping.order.tracking_stuck"),
    ("Is raw honey good for a sore throat?", "shopping.deal.extensions"),
    ("How many points is a touchdown worth in football?", "shopping.deal.loyalty_points"),
    ("Someone is selling concert tickets on a resale site. How do I know they're legit?",
     "shopping.deal.seller_trust"),
    ("How can I tell if a clothing brand really pays its workers fairly?", "shopping.deal.seller_trust"),
    ("Are there any flash sales on headphones this week?", "shopping.deal.real_sale"),
]


class ShoppingDealChecksTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg, entry in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).note, entry)

    def test_bogo_maths_follows_the_numbers(self):
        reply = self.ask("Buy one get one 30% off, or just 15% off one item: which is better?").text
        self.assertIn("15%", reply)


if __name__ == "__main__":
    unittest.main()
