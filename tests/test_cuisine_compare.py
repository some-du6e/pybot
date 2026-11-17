import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the pair each should reach.
ROUTES = [
    ("How would you describe the difference between Japanese and Chinese cuisine?", "cuisine.chinese_japanese"),
    ("Which is spicier, Korean or Japanese food?", "cuisine.japanese_korean"),
    ("Thai vs Vietnamese food: what sets them apart?", "cuisine.thai_vietnamese"),
    ("Are Indian and Thai curries different?", "cuisine.indian_thai"),
    ("How is French cooking different from Italian cooking?", "cuisine.italian_french"),
    ("Is Spanish food similar to Mexican food?", "cuisine.mexican_spanish"),
    ("Is a pinch the same as a dash?", "measure.pinch_dash"),
]

# The same nationality words without food: the language pairs keep these.
LANGUAGE = [
    "Is Japanese harder to learn than Chinese?",
    "Should I study Spanish or Italian first?",
]


class CuisineCompareTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_language_asks_stay_with_languages(self):
        for msg in LANGUAGE:
            with self.subTest(msg=msg):
                self.assertTrue(self.ask(msg).note.startswith("lang."), self.ask(msg).note)

    def test_hobby_plan_without_a_verb_gets_the_take(self):
        reply = self.ask("I'd like a hobby to do at home this winter. I'm thinking about baking.")
        self.assertEqual(reply.note, "hobby.baking.take")
        reply = self.ask("I'm making dinner tonight. I was thinking about tacos.")
        self.assertFalse(reply.note.startswith("hobby."), reply.note)


if __name__ == "__main__":
    unittest.main()
