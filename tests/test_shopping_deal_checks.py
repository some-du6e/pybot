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
    # lists, registry, returns, money and in-store manners
    ("My roommate and I keep buying the same things twice. Can we share a grocery list?", "shopping.list.shared"),
    ("Is there a way for my wife and I to sync a shopping list on our phones?", "shopping.list.shared"),
    ("I keep running out of toilet paper and dish soap. How can I make a list of things I always need?",
     "shopping.list.master"),
    ("How do I stop buying things that aren't on my list?", "shopping.list.method"),
    ("My cousin's baby registry is mostly picked over. Is it ok to buy something not on the list?",
     "shopping.gift.off_registry"),
    ("These sneakers I ordered online don't fit. Who pays for return shipping?", "shopping.returns.ask"),
    ("Do I have to pay to ship back clothes that don't fit?", "shopping.returns.ask"),
    ("I just got a $1,500 bonus and want to set it aside for emergencies. Where should I keep it?",
     "shopping.money.emergency_fund"),
    ("Is it safe to connect my bank to a budgeting app?", "shopping.money.budget_apps"),
    ("Is it rude to try on a bunch of clothes and leave without buying anything?",
     "shopping.etiquette.browse_try_on"),
    # grocery delivery problems, price matching, clearance timing, selling handmade things
    ("My shopper replaced my oat milk with a different brand. Can I get a refund?",
     "shopping.order.grocery_substitutions"),
    ("Part of my grocery delivery order was missing. How do I get a refund?", "shopping.order.grocery_missing"),
    ("Is an Instacart membership worth paying for?", "shopping.order.delivery_membership"),
    ("Is DashPass worth it if I order food twice a week?", "shopping.order.delivery_membership"),
    ("Does Best Buy price match Amazon?", "shopping.deal.price_match"),
    ("I bought a TV at Target and the price dropped a week later. Can I get the difference back?",
     "shopping.deal.price_adjust"),
    ("When do winter coats get marked down?", "shopping.buy.best_time"),
    ("How much should I charge for my handmade earrings on Etsy?", "shopping.sell.pricing"),
    ("How do I take good photos of jewelry to sell online?", "shopping.sell.photos"),
    # outlets, store windows, metals and accessories, bulk staples, shoe sizes
    ("Should I buy shoes at the outlet or the regular store?", "shopping.trip.outlet"),
    ("Why do mannequins in shop windows wear complete outfits?", "shopping.retail.mannequin_outfits"),
    ("How can I recreate an outfit from a store window without spending much?", "shopping.retail.copy_the_look"),
    ("Should I wear gold or silver jewelry with a navy dress?", "fashion.accessories.metal_by_color"),
    ("How many accessories is too many?", "fashion.accessories.how_many"),
    ("How should I store rice I bought in bulk?", "shopping.bulk.storage"),
    ("How do I convert EU shoe sizes to US sizes?", "shopping.sizes.shoe_conversion"),
    ("I'm a US men's 10. What's that in European shoe sizes?", "shopping.sizes.shoe_conversion"),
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
    ("What should be on a grocery list for my family of four?", "shopping.list.shared"),
    ("How do I window shop without spending money?", "shopping.etiquette.browse_try_on"),
    ("Is it rude to leave a restaurant without ordering?", "shopping.etiquette.browse_try_on"),
    ("What can I substitute for butter in cookies?", "shopping.order.grocery_substitutions"),
    ("Is a Costco membership worth it for a single person?", "shopping.order.delivery_membership"),
    ("How do I take good photos of my kids at the beach?", "shopping.sell.photos"),
    ("What should I charge for babysitting?", "shopping.sell.pricing"),
    ("How many pieces should a capsule wardrobe have?", "fashion.accessories.how_many"),
    ("How long does cooked rice last in the fridge?", "shopping.bulk.storage"),
    ("Is the outlet in my bathroom safe to use?", "shopping.trip.outlet"),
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

    def test_answers_follow_the_ask(self):
        self.assertIn("savings account", self.ask("Where should I keep my emergency fund?").text)
        self.assertTrue(self.ask("Is it okay to browse a boutique if I'm not going to buy?").text.startswith("Of course"))
        self.assertTrue(self.ask("Is it rude to browse a boutique and leave?").text.startswith("Not at all"))

    def test_wrapping_follows_the_ask(self):
        self.assertIn("furoshiki", self.ask("How can I wrap a present without using tape?").text)
        self.assertIn("gift bag", self.ask("How do I wrap a gift that's a bottle of wine?").text)

    def test_windows_and_metals_follow_the_ask(self):
        self.assertIn("Google Lens",
                      self.ask("How can I recreate an outfit from a store window without spending much?").text)
        self.assertIn("odd numbers", self.ask("How do I design a window display for my boutique?").text)
        self.assertIn("Either one works with black",
                      self.ask("I'm wearing a little black dress to a gala. Gold or silver earrings?").text)
        self.assertIn("mixing", self.ask("Is it okay to mix gold and silver jewelry?").text)

    def test_bogo_maths_follows_the_numbers(self):
        reply = self.ask("Buy one get one 30% off, or just 15% off one item: which is better?").text
        self.assertIn("15%", reply)


if __name__ == "__main__":
    unittest.main()
