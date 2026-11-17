import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the list row each should reach.
ROUTES = [
    ("It's freezing out. What kinds of hot chocolate are worth trying?", "food.hot_chocolate_kinds"),
    ("Which granola bars taste the best?", "food.snack_bars"),
    ("Can you suggest some protein bars for after the gym?", "food.protein_bars"),
    ("What different kinds of chocolate are there?", "food.chocolate_kinds"),
    ("What types of doughnuts are popular in the US?", "food.doughnut_kinds"),
    ("What are some dumplings from around the world?", "food.dumpling_kinds"),
    ("What are some good brands of potato chips?", "food.potato_chips"),
    ("What are the most popular plant milks?", "food.milk_kinds"),
    ("What kinds of Asian noodles should I try?", "food.noodle_kinds"),
]

# Other senses and other asks about the same foods: none of these may reach the new rows.
NEAR_MISSES = [
    "How do I make hot cocoa on the stove?",
    "Is chocolate safe for cats?",
    "What computer chips are in the new phones?",
    "How long does oat milk keep once it's open?",
    "How do I fold dumplings so they don't open?",
    "Where's a good donut shop near me?",
    "What are some popular breakfast cereals?",
]
NEW_ROWS = tuple(entry for _, entry in ROUTES)


class FoodKindsListsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(self.ask(msg).note, NEW_ROWS)


if __name__ == "__main__":
    unittest.main()
