import unittest

from pybot import Bot

# One file for the #203 shopping sweep, so the bot warms up once per test run.

# Invented messages (none taken from eval data) for the shopping sweep (task #203): budgeting apps asked
# for after a budget context, and sales on seasonal clothes.
SWEEP_ROUTES = [
    ("I want to get my spending under control with a budget. Is there an app for that?",
     "shopping.money.budget_apps_context"),
    ("I'm terrible at budgeting. What tools could help me?", "shopping.money.budget_apps_context"),
    ("I need cheap swimsuits before my vacation. Any sales on swimwear?", "shopping.sales.season_clothes"),
    ("Do you know of any good deals on winter coats?", "shopping.sales.season_clothes"),
]

SWEEP_NEAR_MISSES = [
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
        for msg, entry in SWEEP_ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        mine = ("shopping.money.budget_apps_context", "shopping.sales.season_clothes")
        for msg in SWEEP_NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(mine), note)

    def test_season_follows_the_clothes(self):
        self.assertIn("mid-July", self.ask("Are there any sales on summer clothes going on?").text)
        self.assertIn("after Christmas", self.ask("Do you know of any discounts on winter boots?").text)


# Invented messages (none taken from eval data) for pybot/knowledge/shopping/money_habits.py.
HABITS_ROUTES = [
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

HABITS_NEAR_MISSES = [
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
        for msg, entry in HABITS_ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in HABITS_NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith("shopping.habits."), msg)

    def test_reply_follows_the_words(self):
        self.assertIn("Zara", self.ask("Does Zara run small?").text)
        self.assertIn("farmers", self.ask("Is it rude to bargain at the farmers market?").text)
        self.assertIn("card open", self.ask("I finally paid off my credit card!").text)


# Invented messages (none taken from eval data) for pybot/knowledge/shopping/buying_choices.py.
CHOICES_ROUTES = [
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

CHOICES_NEAR_MISSES = [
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
        for msg, entry in CHOICES_ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in CHOICES_NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith("shopping.choices."), msg)

    def test_reply_follows_the_words(self):
        self.assertIn("Labor Day", self.ask("What's a good buy during the Labor Day sales?").text)
        self.assertIn("Samsung", self.ask("Should I wait for the new Samsung Galaxy phone?").text)
        self.assertIn("Goods and Services", self.ask("Is PayPal safe for buying from strangers online?").text)


if __name__ == "__main__":
    unittest.main()
