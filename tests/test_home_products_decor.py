"""Cleaning-product brands, seasonal decor and the one fire-safety essential
(pybot/knowledge/home/products.py, decor_seasons.py, safety.py). Invented messages, never dev prompts."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=6).respond(msg).note


class HomeProductsTest(unittest.TestCase):
    def test_brand_asks(self):
        for msg, want in [
            ("What's the best laundry detergent for sensitive skin?", "home.products.laundry_detergent"),
            ("Can you recommend a good glass cleaner that doesn't streak?", "home.products.glass"),
            ("Which dishwasher pods work best?", "home.products.dishwasher_detergent"),
            ("What's a good cleaner for granite countertops?", "home.products.stone"),
            ("I need a new toilet bowl cleaner. Any brand you'd recommend?", "home.products.toilet"),
            ("What are some natural cleaning products I can buy?", "home.products.eco_cleaners"),
            ("Which oven cleaner works best on baked-on grease?", "home.products.oven"),
            ("What's the best carpet cleaner to buy?", "home.products.carpet_cleaner"),
            ("What's the best stain remover for carpets?", "home.products.carpet_cleaner"),
            ("I'm looking for a good floor cleaner for my hardwood floors.", "home.products.floor_cleaner"),
            ("What's the best mold remover for the shower?", "home.products.mold"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_how_to_and_safety_asks_keep_their_entries(self):
        for msg in ["How do I make my own all-purpose cleaner?", "How do I clean my oven?",
                    "Can I use disinfectant wipes on my phone?", "What's the best way to clean a glass stovetop?",
                    "Is dish soap safe for my dog?"]:
            self.assertFalse((note(msg) or "").startswith("home.products."), msg)


class SeasonalDecorTest(unittest.TestCase):
    def test_seasons_and_holidays(self):
        for msg, want in [
            ("How can I decorate my patio for summer?", "home.decor.summer"),
            ("Any spring decorating ideas for my living room?", "home.decor.spring"),
            ("Easter decorating ideas for the house?", "home.decor.easter"),
            ("What are some winter decor ideas for after the holidays?", "home.decor.winter"),
            ("Ideas for Fourth of July decorations on my porch?", "home.decor.fourth_of_july"),
            ("How do I decorate my house for the winter holidays?", "home.furnish.christmas_decor"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_near_misses(self):
        for msg in ["What are some fun summer activities for kids?", "What should I wear to a summer party?",
                    "I'm planning a summer wedding. What decorations should I use?",
                    "How should I decorate my classroom for spring?"]:
            self.assertFalse((note(msg) or "").startswith("home.decor."), msg)


class FireSafetyTest(unittest.TestCase):
    def test_one_thing_leads_with_smoke_alarms(self):
        for msg in ["We just moved in. What's the one thing every home needs for fire safety?",
                    "What's the most important fire safety rule for a family with kids?"]:
            self.assertEqual(note(msg), "home.safety.fire_most_important", msg)
        self.assertEqual(note("What should I take with me if my house catches fire?"),
                         "home.safety.fire_what_to_grab")

    def test_near_misses(self):
        for msg in ["What's the number one cause of house fires?",
                    "What's the most important thing to know before I fire an employee?"]:
            self.assertNotEqual(note(msg), "home.safety.fire_most_important", msg)


if __name__ == "__main__":
    unittest.main()
