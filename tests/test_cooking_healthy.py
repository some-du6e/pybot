import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the healthy-cooking or swap entry each should reach.
ROUTES = [
    ("My new year's resolution is to cook healthier. Where do I even begin?", "cooking.healthy.start"),
    ("Any advice for making our family dinners healthier?", "cooking.healthy.start"),
    ("I'd like to start eating healthier by cooking at home more. Any advice?", "cooking.healthy.start_eating"),
    ("What does a balanced meal look like?", "cooking.healthy.balanced_meal"),
    ("I need to throw together a healthy dinner for the kids tonight. Where do I start?",
     "cooking.healthy.balanced_meal"),
    ("Can I cut the sugar in my banana bread recipe?", "cooking.healthy.less_sugar"),
    ("What can I bake my muffins with instead of sugar?", "cooking.healthy.less_sugar"),
    ("Is there a natural sweetener I could use in place of refined sugar?", "cooking.healthy.sugar_swap"),
    ("Can I bake brownies with maple syrup instead of sugar?", "cooking.healthy.less_sugar"),
    ("Any tips for healthier baking at home?", "cooking.healthy.baking"),
    ("How do I make crispy chicken tenders without deep frying them?", "cooking.healthy.oven_fry"),
    ("Is there a healthier way to make fried fish?", "cooking.healthy.oven_fry"),
    ("How can I use less oil when I saute vegetables?", "cooking.healthy.less_oil"),
    ("My doctor told me to cut down on salt. How can I keep my cooking tasty?", "cooking.healthy.less_salt"),
    ("Does boiling broccoli destroy the nutrients?", "cooking.healthy.methods"),
    ("Which oil is the healthiest for everyday cooking?", "cooking.healthy.oil"),
    ("Is frozen spinach as nutritious as fresh?", "cooking.healthy.frozen_veg"),
    ("How do I hide more veggies in my family's meals?", "cooking.healthy.more_veg"),
    ("What are some healthier swaps I can make when I cook?", "cooking.healthy.swaps"),
    ("How do I make my lasagna healthier?", "cooking.healthy.makeover"),
    ("I love mac and cheese. Can I make it a bit healthier?", "cooking.healthy.makeover"),
    ("Is Greek yogurt a good substitute for sour cream?", "cooking.swap.sour_cream"),
    ("I ran out of mayo. What can I put in my tuna salad instead?", "cooking.swap.mayo"),
    ("What can I use in place of heavy cream in a pasta sauce?", "cooking.swap.heavy_cream"),
    ("Could I swap the vegetable oil in my brownie mix for applesauce?", "cooking.swap.oil_in_baking"),
    ("What's a good low carb substitute for rice in a stir fry?", "cooking.swap.rice"),
    ("Are zucchini noodles a good replacement for spaghetti?", "cooking.swap.pasta"),
    ("I'm out of breadcrumbs for my meatballs. What else can I use?", "cooking.swap.breadcrumbs"),
    ("The stew recipe calls for red wine but I don't drink. What can I use instead?", "cooking.swap.wine"),
    ("Can I make pancakes without milk?", "cooking.swap.milk"),
    ("Can I use whole wheat flour instead of all purpose in cookies?", "cooking.swap.whole_wheat"),
    ("I'm out of brown sugar. Can I make my own?", "cooking.swap.brown_sugar"),
    ("How do I make powdered sugar at home?", "cooking.swap.powdered_sugar"),
    ("What can I use instead of cornstarch to thicken gravy?", "cooking.swap.cornstarch"),
]

# Messages from other areas that share words with these entries but must not get them.
NEAR_MISSES = [
    "Is it healthy to feed my dog home-cooked chicken and rice?",
    "What's a healthy alternative to soda?",
    "How do I melt the ice on my driveway without salt?",
    "Is salt water good for a sore throat?",
    "What's the healthiest way to lose weight?",
    "How do I light my grill without lighter fluid?",
    "What vegetables should I plant to eat more vegetables from my garden?",
    "How often should I change the oil in my car?",
    "Is sugar bad for my teeth?",
    "Can I replace the screen on my phone myself?",
    "Is frozen yogurt a healthy dessert?",
    "What are some healthy dinner ideas?",
    "What's the healthiest food for my dog?",
    "Is homemade dog food healthier than kibble?",
    "Can you recommend a good Italian restaurant in town?",
    "Where can I get a healthy lunch near my office?",
]


class CookingHealthyTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note
                self.assertFalse(note.startswith("cooking.healthy.") or note.startswith("cooking.swap."), note)

    def test_answers_lead_with_the_swap(self):
        self.assertIn("Greek yogurt", self.ask("What can I use instead of sour cream on tacos?").text[:40])
        self.assertIn("3/4 cup", self.ask("Can I use honey instead of sugar in cookies?").text)
        self.assertIn("425 F", self.ask("What's a healthier alternative to deep frying chicken?").text)

    def test_yes_no_asks_open_with_yes(self):
        self.assertTrue(self.ask("Can I use applesauce instead of oil in muffins?").text.startswith("Yes"))
        self.assertTrue(self.ask("Can I use whole wheat flour instead of white flour?").text.startswith("Yes, but start"))
        self.assertFalse(self.ask("What can I use instead of oil in a cake?").text.startswith("Yes"))


if __name__ == "__main__":
    unittest.main()
