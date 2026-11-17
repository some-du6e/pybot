import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry each should reach.
ROUTES = [
    ("Our teacher asked what carbs actually do for us. What's the answer?", "school.nutrients.carbohydrates"),
    ("What job does iron do in your blood?", "school.nutrients.iron"),
    ("Why are we told to get enough calcium as kids?", "school.nutrients.calcium"),
    ("What's the role of vitamin K?", "school.nutrients.vitamin_k"),
    ("How does vitamin A help your body?", "school.nutrients.vitamin_a"),
    ("Why do humans need omega-3 fatty acids?", "school.nutrients.omega_3"),
    ("What does protein help with in our bodies?", "school.health.why_protein"),
]

# Sources, amounts, illnesses and other senses of the words stay with their own entries.
NEAR_MISSES = [
    "Which foods have the most potassium?",
    "How much vitamin C should I take each day?",
    "Can zinc cure a cold?",
    "Why does my plant need magnesium?",
    "What's the best way to iron a dress shirt?",
    "How do I burn fat fast?",
]


class SchoolNutrientsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith("school.nutrients."), note)


if __name__ == "__main__":
    unittest.main()
