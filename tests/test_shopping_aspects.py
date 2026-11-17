import unittest

from pybot import Bot

# Invented messages (none taken from eval data): storm water and supplies, finding things in a mall,
# packing for a work trip, a first apartment's list, generic medicine, a tantrum at the store.
ROUTES = [
    ("How many gallons of water should we keep for a blackout?", "shopping.stock_up.water_amount"),
    ("We're prepping for earthquake season. How much bottled water do we need?", "shopping.stock_up.water_amount"),
    ("Tropical storm warning tomorrow. What should I stock up on tonight?", "shopping.stock_up.hurricane_supplies"),
    ("First hurricane in Florida for us. What supplies do we need to buy?", "shopping.stock_up.hurricane_supplies"),
    ("Which floor is the food court usually on?", "shopping.mall_map.food_court_where"),
    ("Where do malls normally put the food court?", "shopping.mall_map.food_court_where"),
    ("Where are the restrooms in most malls?", "shopping.mall_map.restrooms"),
    ("Do malls have baby changing rooms, and where would I find one?", "shopping.mall_map.restrooms"),
    ("I have a sales trip to Boston on Monday. What should I bring?", "travel.work_trip.packing"),
    ("What do I pack for a week-long trade show?", "travel.work_trip.packing"),
    ("I'm finally moving out of my parents' house. What essentials should I buy?", "shopping.first_home.list"),
    ("Living alone for the first time next month. What's a good checklist of things to buy?",
     "shopping.first_home.list"),
    ("Is generic ibuprofen as good as Advil?", "shopping.generic_meds"),
    ("Are store brand allergy pills the same as Zyrtec?", "shopping.generic_meds"),
    ("My son screams and throws a fit in the checkout line when I say no. What should I do?",
     "shopping.kids.meltdown"),
]

NEAR_MISSES = [
    ("How much water should I drink after a workout?", "shopping.stock_up.water_amount"),
    ("How often should I water my plants in summer?", "shopping.stock_up.water_amount"),
    ("How do I board up my windows before a hurricane?", "shopping.stock_up.hurricane_supplies"),
    ("When does hurricane season start?", "shopping.stock_up.hurricane_supplies"),
    ("What are the healthiest things to eat at a food court?", "shopping.mall_map.food_court_where"),
    ("How do I clean the grout in my bathroom?", "shopping.mall_map.restrooms"),
    ("What should I wear to a work conference?", "travel.work_trip.packing"),
    ("How do I prepare for a conference call?", "travel.work_trip.packing"),
    ("How much should I save for a down payment on my first home?", "shopping.first_home.list"),
    ("Is store brand cereal as good as the name brand?", "shopping.generic_meds"),
    ("My kids keep begging for candy at the checkout. How do I stop it?", "shopping.kids.meltdown"),
]


class ShoppingAspectsTest(unittest.TestCase):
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

    def test_water_follows_household_size(self):
        reply = self.ask("Hurricane prep: how much water do we need for a family of five?").text
        self.assertIn("15 gallons", reply)
        self.assertIn("70 gallons", reply)
        self.assertIn("12 gallons", self.ask("How much emergency water should I store?").text)


if __name__ == "__main__":
    unittest.main()
