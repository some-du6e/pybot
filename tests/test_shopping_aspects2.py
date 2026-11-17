import unittest

from pybot import Bot

# Invented messages (none taken from eval data): private car sales, Black Friday and grocery channels,
# grocery-store gifts, first office basics, money choices, food court and parking-lot asks, brands,
# Black Friday TVs, price tools, haggling, custom gift timing, the organic seal, stacked discounts.
ROUTES = [
    ("Found a pickup on Facebook Marketplace. How do I haggle with the owner?", "transport.private_seller.negotiate"),
    ("What's the safest way to pay cash for a car from a private seller?", "transport.private_seller.payment"),
    ("Buying my neighbor's old SUV from a private owner. What paperwork do we need?",
     "transport.private_seller.paperwork"),
    ("What should my first offer be on a used truck listed at $9,000?", "transport.private_seller.offer_amount"),
    ("Do Cyber Monday deals work better online or in stores?", "shopping.black_friday_online_in_store"),
    ("Should I order my groceries online or keep going to the store?", "shopping.groceries_online_in_store"),
    ("My neighbor's going away party is tonight and I can only get to the supermarket. What gift can I grab?",
     "shopping.gift.from_grocery_store"),
    ("First corporate job in two weeks and my wardrobe is all T-shirts. What staples should I buy?",
     "fashion.new_job.basics_first"),
    ("Is it smarter to save or pay off my student loans first?", "shopping.money.debt_or_save"),
    ("How much money should I leave in my checking account each month?", "shopping.money.checking_balance"),
    ("Is the Kohl's card worth signing up for?", "shopping.money.store_card"),
    ("How can I stop impulse shopping on Amazon at night?", "shopping.online.impulse"),
    ("Is Monarch Money worth paying for?", "shopping.money.paid_budget_app"),
    ("Any healthier picks at a mall food court?", "shopping.mall_map.food_court_healthy"),
    ("Is it risky to leave shopping bags in the car while I keep shopping at the outlets?",
     "shopping.mall_map.bags_in_car"),
    ("Is paying more for a big brand vacuum actually worth it?", "shopping.brand_value.name_brand_worth"),
    ("Are the doorbuster TVs on Black Friday worse than normal ones?", "shopping.black_friday.tv_quality"),
    ("Should I wait for Black Friday to buy a new TV?", "shopping.black_friday.tv_timing"),
    ("How does CamelCamelCamel work?", "shopping.deal.price_tracker_how"),
    ("Can I haggle at Home Depot?", "shopping.deal.haggle_big_store"),
    ("How early should I order a custom engraved necklace for Mother's Day?",
     "shopping.gift.personalized_lead_time"),
    ("What does the USDA organic seal mean on eggs?", "shopping.organic.label"),
    ("A sweater is 25% off and I have an extra 10% off coupon. What's the total discount?", "discount_stack"),
]

NEAR_MISSES = [
    ("How do I negotiate my salary for a new job?", "transport.private_seller.negotiate"),
    ("I'm selling my car to a private buyer. How should they pay me?", "transport.private_seller.payment"),
    ("What documents do I need to drive in Italy?", "transport.private_seller.paperwork"),
    ("Is it better to take an online class or an in-person one?", "shopping.black_friday_online_in_store"),
    ("What can I grab at the grocery store for a quick dinner?", "shopping.gift.from_grocery_store"),
    ("What should I wear to a job interview?", "fashion.new_job.basics_first"),
    ("Should I keep my emergency fund in checking?", "shopping.money.checking_balance"),
    ("I lost my Target gift card. Can I get it replaced?", "shopping.money.store_card"),
    ("How do I stop overspending on groceries?", "shopping.online.impulse"),
    ("What food is usually at the mall food court?", "shopping.mall_map.food_court_healthy"),
    ("Is it safe to leave my dog in the car while I shop?", "shopping.mall_map.bags_in_car"),
    ("How do I build a personal brand on LinkedIn?", "shopping.brand_value.name_brand_worth"),
    ("When is the best time to buy a laptop?", "shopping.black_friday.tv_timing"),
    ("How do I bargain at a flea market?", "shopping.deal.haggle_big_store"),
    ("What's a good personalized gift for my sister?", "shopping.gift.personalized_lead_time"),
    ("What is organic chemistry?", "shopping.organic.label"),
    ("My art teacher says my drawing needs more organic shapes. What does that mean?", "shopping.organic.label"),
    ("I have $3,000 saved for emergencies in my checking account. Where should I keep it instead?",
     "shopping.money.checking_balance"),
    ("Is 30% off better than 20% off?", "discount_stack"),
    ("I ran 5 miles then took a day off. Is that 20% more than last week?", "discount_stack"),
]


class ShoppingAspects2Test(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, note in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, note)

    def test_near_misses(self):
        for msg, note in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).note, note)

    def test_stacked_discount_maths(self):
        reply = self.ask("Is 30% off and then another 20% off the same as 50% off?").text
        self.assertTrue(reply.startswith("No, it's 44% off"))


if __name__ == "__main__":
    unittest.main()
