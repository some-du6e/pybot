import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the why-entry, glossary term or comparison each should reach.
ROUTES = [
    ("Why do baking recipes use unsalted butter?", "cooking.why.unsalted_butter"),
    ("What does yeast actually do in bread dough?", "cooking.why.yeast"),
    ("What kind of yeast should I use for pizza dough?", "cooking.why.yeast_type"),
    ("Is there a reason to salt the water when I cook spaghetti?", "cooking.why.salt_pasta_water"),
    ("Do I have to chill cookie dough before baking?", "cooking.why.chill_cookie_dough"),
    ("What's the point of sifting cocoa powder?", "cooking.why.sift_flour"),
    ("Does a marinade really tenderize steak?", "cooking.why.marinate"),
    ("My pound cake always cracks on top. Why?", "cooking.why.cake_crack"),
    ("What is a springform pan used for?", "glossary.use:springform pan"),
    ("What exactly is ghee?", "glossary.def:ghee"),
    ("What is a double boiler?", "glossary.def:double boiler"),
    ("Is cilantro different from parsley?", "herb.cilantro_parsley"),
]

NEAR_MISSES = [
    "How do I treat a yeast infection?",
    "How do I sift through all my emails?",
    "Why does my phone screen have a crack on top?",
    "Is salted butter healthier?",
    "How long should I chill the dough for pie crust?",
]


class CookingWhyTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(self.ask(msg).note.startswith("cooking.why."))


if __name__ == "__main__":
    unittest.main()
