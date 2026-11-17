import unittest

from pybot import Bot

# Invented store-directed asks (none taken from eval data) and the store-policy need each should reach.
ROUTES = [
    ("Buying a scarf for my aunt. Do you offer gift wrapping?", "shop.offer_gift_wrap"),
    ("I saw this TV cheaper on Amazon. Do you price match?", "shop.offer_price_match"),
    ("I'm in college and need a tablet. Do you offer student discounts?", "shop.offer_student"),
    ("I'm a student shopping for a couch. Do you offer financing?", "shop.offer_financing"),
    ("I'm getting a new dishwasher. Do you offer installation and haul away of the old one?", "shop.offer_install"),
    ("Ordering sneakers online. What payment methods do you accept?", "shop.offer_payment"),
    ("Do you accept Apple Pay at checkout?", "shop.offer_payment"),
    ("I shop here every week. Do you offer a loyalty program?", "shop.offer_loyalty"),
    ("My nephew is hard to shop for. Do you sell gift cards?", "shop.offer_gift_cards"),
    ("These trousers are too long. Do you offer alterations?", "shop.offer_alterations"),
    ("My husband served in the Navy. Do you offer a military discount?", "shop.offer_discounts"),
    ("Buying jeans online. Do you offer free returns?", "shop.offer_free_returns"),
    ("Do you offer an extended warranty on laptops?", "shop.offer_warranty"),
]

# Store-directed asks for something no policy row covers, or about a place that is not a shop.
NOT_POLICY = [
    "I'm visiting the museum today. Do you offer student discounts?",
    "Do you offer mountain bike rentals this weekend?",
    "Do you offer yoga classes near me?",
    "Can I pay with cash on the bus today?",
    "I'm looking for fitness classes near my home. What types of classes do you offer?",
]


class StorePolicyTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, need in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, need)

    def test_not_policy(self):
        for msg in NOT_POLICY:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith("shop.offer_"), self.ask(msg).note)

    def test_policy_answers_say_what_stores_do(self):
        text = self.ask("Do you offer gift wrapping?").text
        self.assertTrue(text.startswith("Many stores do"), text)
        self.assertNotIn("I'm not a store", text)


if __name__ == "__main__":
    unittest.main()
