import unittest

from pybot import Bot

# Invented messages (none taken from eval data) for pybot/knowledge/shopping/buying_choices.py (task #203).
ROUTES = [
    ("Do dealerships give better deals at the end of the year?", "shopping.choices.car_end_of_month"),
    ("Should I hold off on buying a Galaxy until the new one launches?", "shopping.choices.phone_wait"),
    ("Are Presidents Day sales good for mattresses?", "shopping.choices.holiday_sale"),
    ("What's actually worth buying on Prime Day?", "shopping.choices.holiday_sale"),
    ("Which rewards card gives the most cash back at the supermarket?", "shopping.choices.cashback_card"),
    ("Is Sam's Club cheaper than Costco?", "shopping.choices.costco_vs_sams"),
    ("How does curbside pickup work at Target?", "shopping.choices.store_pickup"),
    ("Are independent shops always more expensive than the big chains?", "shopping.choices.local_shops"),
    ("Where can I trade in an unwanted gift card for cash?", "shopping.choices.gift_card_sell"),
    ("The new mattress is too firm. Can I still send it back?", "shopping.choices.mattress_trial"),
    ("Is Zelle safe for paying a stranger on Marketplace?", "shopping.choices.payment_safety"),
    ("The landlord asked me to pay the deposit in Apple gift cards. Is that okay?", "shopping.choices.gift_card_scam"),
    ("I always end up buying too much when I go to the mall with my friends.", "shopping.choices.overspend_friends"),
    ("I always end up adding to cart when I'm bored. How do I stop?", "shopping.choices.night_shopping"),
    ("Is stress shopping a real problem?", "shopping.choices.retail_therapy"),
    ("My daughter throws tantrums every time we go to Target. Help!", "shopping.choices.toddler_store"),
    ("Does clearance mean the same as a sale?", "shopping.choices.sale_vs_clearance"),
    ("How far ahead should I start looking for a wedding gown?", "shopping.choices.wedding_dress"),
    ("Are expensive leather boots really worth it?", "shopping.choices.shoes_worth_price"),
]

NEAR_MISSES = [
    "What should I bring to a Labor Day barbecue?",
    "Can I pay with a gift card at Target?",
    "What should I wear to a wedding as a guest?",
    "Which galaxy is closest to the Milky Way?",
    "Is Costco open on Memorial Day?",
    "How do I get rid of an old mattress?",
    "When is the best time to buy a car?",
    "Which stores are open late at night?",
    "Is it worth paying more for running shoes?",
]


class ShoppingChoicesTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith("shopping.choices."), msg)

    def test_reply_follows_the_words(self):
        self.assertIn("Labor Day", self.ask("What's a good buy during the Labor Day sales?").text)
        self.assertIn("Samsung", self.ask("Should I wait for the new Samsung Galaxy phone?").text)
        self.assertIn("Goods and Services", self.ask("Is PayPal safe for buying from strangers online?").text)


if __name__ == "__main__":
    unittest.main()
