import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry each should reach: the mall and shopping districts,
# how stores sell, shopping with kids, and a clothes-shopping trip.
ROUTES = [
    ("Spending Saturday at the shopping center. When does it start getting busy?", "shopping.trip.mall_best_time"),
    ("Heading to the mall with my roommate. What's good to eat at the food court?", "shopping.mall.food_court"),
    ("We'll be at the mall all afternoon. Where should we grab lunch?", "shopping.mall.food_court"),
    ("Going to a big outlet mall on Black Friday. How do I keep my stuff safe from pickpockets?",
     "shopping.mall.safety"),
    ("Taking my mom to the mall on Saturday. Are there any good deals going on?", "shopping.mall.sales_now"),
    ("First time exploring a downtown shopping street. Any advice?", "shopping.district.tips"),
    ("Spending the day on the high street. What should I bring with me?", "shopping.district.bring"),
    ("What are the most famous shopping streets in the world?", "shopping.district.famous"),
    ("Why are store windows always decorated for the holidays?", "shopping.retail.window_displays"),
    ("I just opened a boutique. How do I design a good window display?", "shopping.retail.window_displays"),
    ("I want a career in visual merchandising. What does the job involve?", "shopping.retail.merchandiser"),
    ("What tricks do supermarkets use to make you spend more?", "shopping.retail.layout"),
    ("My kids get bored at the grocery store. How do I make it fun for them?", "shopping.kids.entertain"),
    ("Every time we go to Target my daughter begs for toys. What should I do?", "shopping.kids.begging"),
    ("My 3 year old throws a fit at the checkout every time. Help?", "shopping.kids.meltdown"),
    ("The mall gets crowded on weekends. How do I keep my kids safe there?", "shopping.kids.safety"),
    ("Why do so many people love window shopping?", "shopping.mall.window_shopping"),
    ("How do I go window shopping without being tempted to buy everything?", "shopping.mall.window_no_spend"),
    ("Is it better to go clothes shopping with friends or by myself?", "shopping.clothes.with_friend"),
    ("How much should I spend on clothes each month?", "shopping.clothes.budget"),
    ("Going to the mall to try on jeans. What should I wear to the mall?", "shopping.clothes.what_to_wear"),
]

NEAR_MISSES = [
    "My son keeps asking me to buy him a phone. What should I do?",
    "I'm planning a shopping trip to Paris. Where should we eat?",
    "Is it safe to go shopping while pregnant?",
    "How do I keep my kids safe at the beach?",
    "What time does the mall open on Sunday?",
    "My kids get bored on long car rides. Any ideas?",
    "How do I set a budget for my wedding?",
    "How do I display my vintage toy collection?",
    "My toddler has tantrums at bedtime. What should I do?",
    "How do I store my kids' winter clothes safely?",
    "What should I wear to a job interview?",
    "My computer screen display is flickering. How do I fix it?",
    "Should I go to the gym alone or with a friend?",
    "How much should I spend on a birthday gift for my sister?",
]


class ShoppingMallKidsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        prefixes = ("shopping.mall.", "shopping.district.", "shopping.retail.", "shopping.kids.", "shopping.clothes.")
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(prefixes), note)

    def test_named_city_keeps_its_destination_answer(self):
        self.assertEqual(self.ask("We're visiting London in May. Where should we go shopping?").module,
                         "travel_destinations")

    def test_window_answer_follows_who_asks(self):
        self.assertIn("eye level", self.ask("Any tips to make a window display for my shop?").text)
        self.assertIn("passersby", self.ask("Why do stores change their window displays so often?").text)


if __name__ == "__main__":
    unittest.main()
