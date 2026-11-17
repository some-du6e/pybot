"""Grade-school why-questions about exercise reach pybot/knowledge/fitness/exercise_science.py, and
how-to asks and other causes stay with their own entries."""

import unittest

from pybot import Bot


def note(msg):
    c = Bot(seed=4).respond(msg)
    return c.note


class ExerciseScienceTest(unittest.TestCase):
    def test_why_questions(self):
        for msg, want in [
            ("Why do we sweat when we exercise?", "fitness.science.sweat"),
            ("How come I get so sweaty when I play tennis? Why does that happen?", "fitness.science.sweat"),
            ("Why do we breathe faster when we run?", "fitness.science.breathing"),
            ("Why does your heart beat faster when you exercise?", "fitness.science.heart_rate"),
            ("Why do we get tired when we exercise?", "fitness.science.tired"),
            ("Why do my muscles get sore a day after working out?", "fitness.science.sore_why"),
            ("Why is it important to warm up before a game?", "fitness.science.warm_up_why"),
            ("What happens to your body when you exercise?", "fitness.science.body_effects"),
            ("How does exercise make you stronger?", "fitness.science.stronger"),
            ("What muscles do you use when you run?", "fitness.science.muscles_running"),
            ("Why do runners wear special shoes?", "fitness.science.running_shoes"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        for msg in [
            "Why does my heart race when I play video games?",
            "Why do I sweat so much at night?",
            "Why do my legs cramp at night?",
            "How do I get rid of sore muscles after a workout?",
            "How do I warm up before a run?",
            "Why do I get tired after eating lunch?",
            "Why is my dog panting so much?",
            "Should I buy a sweatshirt or a hoodie?",
        ]:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("fitness.science."), msg)


if __name__ == "__main__":
    unittest.main()
