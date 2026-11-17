import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry or row each should reach.
ROUTES = [
    # occasions.py: wedding guest colors by season and time of day
    ("I'm going to a fall wedding. What colors should I wear?", "fashion.occasion.wedding_colors"),
    ("What color should a guest wear to a spring wedding?", "fashion.occasion.wedding_colors"),
    ("I'm going to a wedding and I need to know what color dress to wear.", "fashion.occasion.wedding_colors"),
    ("I bought a dress for a summer wedding. Which colors are popular for guests?", "fashion.occasion.wedding_colors"),
    ("What colours are appropriate for a beach wedding?", "fashion.occasion.wedding_colors"),
    ("My cousin's wedding is in December. What's the best color to wear?", "fashion.occasion.wedding_colors"),
    ("What color suit should I wear to my friend's wedding?", "fashion.occasion.wedding_colors"),
    # buying.py: affordable picks for the item
    ("I'm looking for a new wallet. What are some affordable options?", "fashion.buy.affordable"),
    ("I need a watch that won't break the bank. Any ideas?", "fashion.buy.affordable"),
    ("I need new jeans that look good without spending a lot. Any picks?", "fashion.buy.affordable"),
    ("I need a winter coat but I'm on a tight budget. Any suggestions?", "fashion.buy.affordable"),
    ("What are some inexpensive sunglasses with real UV protection?", "fashion.buy.affordable"),
    ("I'm looking for a new handbag. What are some affordable brands?", "fashion.buy.affordable"),
    # trends/fashion_mens.py: men's versions of the item trend rows
    ("I'm looking for new shoes for my husband. What's popular right now?", "fashion.mens_shoes"),
    ("What jeans are in style for guys these days?", "fashion.mens_jeans"),
    ("What kind of boots are trendy for men this fall?", "fashion.mens_boots"),
    ("My boyfriend needs new shirts. What's in style lately?", "fashion.mens_tops"),
    ("What colors are popular in men's sneakers right now?", "fashion.mens_sneakers.colors"),
    ("What jewelry is trending for men?", "fashion.mens_jewelry"),
    # lists/fashion.py rows answer men with men's pieces
    ("I'm looking for a new pair of jeans for men. What styles are popular?", "fashion.jeans"),
    ("What are some popular men's accessories?", "fashion.accessory.mens"),
    # verb "dress" and "suit" no longer pick the noun's entries
    ("I'm looking for a new dress for work. What styles are appropriate?", "fashion.style.work_dresses"),
    ("How do I know which colors suit me?", "fashion.style.skin_tone"),
]

NEAR_MISSES = [
    # wedding colors: the couple's own planning, bridesmaids, decor, and a tie for a named suit color
    ("What colors should I choose for my wedding decor?", "fashion.occasion.wedding_colors"),
    ("What color should my bridesmaids wear?", "fashion.occasion.wedding_colors"),
    ("What color tie goes with a navy suit for a wedding?", "fashion.occasion.wedding_colors"),
    ("What color shoes should I wear with a gray suit to a wedding?", "fashion.occasion.wedding_colors"),
    # affordable picks: quality complaints, other areas and how much to spend
    ("My cheap boots fell apart. What should I look for in a good pair?", "fashion.buy.affordable"),
    ("I'm looking for a new coffee maker. What are some cheap options?", "fashion.buy.affordable"),
    ("How much should I spend on a good watch?", "fashion.buy.affordable"),
    ("Where can I buy cheap kids clothes?", "fashion.buy.affordable"),
    ("Where can I find cheap jeans that still look good?", "fashion.buy.affordable"),
    ("I'm looking for a new laptop. What are some affordable options?", "meals.budget"),
    ("I'm looking for a new watch. What are some affordable options?", "meals.budget"),
    # men's rows: both genders, still-in verdicts, and the dress verb
    ("What shoes are popular for men and women right now?", "fashion.mens_shoes"),
    ("Are skinny jeans still in for guys?", "fashion.mens_jeans"),
    ("I'm trying to dress more professionally for work. Any tips?", "fashion.style.work_dresses"),
    ("How should I dress for work when it's hot?", "fashion.buy.guide_dress"),
]


class FashionColorsBudgetMenTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=0).respond(msg)

    def test_routes(self):
        for msg, want in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, want)

    def test_near_misses(self):
        for msg, avoid in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith(avoid))

    def test_meal_plan_options_stay_with_meals(self):
        msg = "I'm planning cheap dinners for my family. Can you suggest some budget options?"
        self.assertEqual(self.ask(msg).note, "meals.budget_options")

    def test_wedding_colors_follow_the_season(self):
        self.assertIn("burgundy", self.ask("What colors should I wear to an autumn wedding?").text)
        self.assertIn("pastels", self.ask("What color should I wear to a spring wedding?").text)
        self.assertIn("jewel tones", self.ask("What colors are best for an evening wedding?").text)
        self.assertIn("white", self.ask("What color should I wear to a wedding?").text)

    def test_mens_answers_name_mens_pieces(self):
        text = self.ask("I'm shopping for my dad. What shoes are trendy right now?").text
        self.assertNotIn("ballet flats", text)
        self.assertNotIn("kitten heels", text)
        text = self.ask("I'm looking for new jeans for my husband. What styles are popular?").text
        self.assertNotIn("mom jeans", text)

    def test_answers_stay_short(self):
        for msg, _ in ROUTES:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(self.ask(msg).text), 450)


if __name__ == "__main__":
    unittest.main()
