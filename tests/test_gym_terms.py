import unittest

from pybot import Bot

# Invented messages (none taken from eval data).
TERMS = [
    ("What does spotting mean when lifting weights?", "glossary", "spotter"),
    ("What does a spotter do on the bench press?", "glossary", "spotter"),
    ("What's a 1RM?", "glossary", "heaviest weight"),
    ("What are drop sets?", "glossary", "cut the weight"),
    ("My gym class does EMOM workouts. What is an EMOM workout?", "glossary", "every minute on the minute"),
    ("What are compound lifts?", "glossary", "several joints"),
    ("What does the word isolation exercise mean?", "glossary", "one joint"),
    ("What is a deload?", "glossary", "easy week"),
    ("What's a bro split?", "glossary", "muscle groups"),
]


class GymTermsTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=1).respond(msg)

    def test_terms(self):
        for msg, module, phrase in TERMS:
            with self.subTest(msg=msg):
                reply = self.ask(msg)
                self.assertEqual(reply.module, module)
                self.assertIn(phrase, reply.text)

    def test_spotting_needs_a_lifting_word(self):
        # A health ask about spotting is not about the gym.
        self.assertNotIn("lift", self.ask("I noticed some spotting between my periods. Is that normal?").text)

    def test_compound_exercise_is_not_chemistry(self):
        self.assertNotIn("elements", self.ask("I just joined a gym. What are compound movements?").text)
        self.assertIn("elements", self.ask("What is a chemical compound?").text)


class EquipmentAsksTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=1).respond(msg)

    def test_ball_size_ask_leads_with_the_size(self):
        reply = self.ask("Which size exercise ball should a 6 ft tall person buy?")
        self.assertEqual(reply.note, "fitness.equip.stability_ball")
        self.assertTrue(reply.text.startswith("Go by your height"), reply.text)
        moves = self.ask("What moves can I do on a swiss ball?")
        self.assertTrue(moves.text.startswith("Try ball crunches"), moves.text)

    def test_little_equipment_routine_is_not_a_shopping_list(self):
        reply = self.ask("Can you suggest a home routine that does not need much equipment?")
        self.assertNotIn(reply.note, ("fitness.equip.home_gym", "fitness.home_gym"))
        self.assertEqual(self.ask("What equipment should I buy for my home gym?").note, "fitness.equip.home_gym")
        self.assertEqual(self.ask("Any workout ideas that use minimal equipment?").note, "fitness.home.full_body")


if __name__ == "__main__":
    unittest.main()
