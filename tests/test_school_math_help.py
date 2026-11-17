"""Help with a basic operation and tiny recipe measures (pybot/knowledge/school/math_help.py,
pybot/knowledge/cooking/measures_small.py). Invented messages."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=6).respond(msg).note


class MathHelpTest(unittest.TestCase):
    def test_operations(self):
        self.assertEqual(note("Could you help me get better at adding numbers?"), "school.math.help_addition")
        self.assertEqual(note("I'm learning subtraction at school and it's hard."), "school.math.help_subtraction")

    def test_near_misses(self):
        for msg in ["We're planning a home addition. Any tips for hiring a contractor?",
                    "I'm struggling to understand cell division in biology.", "Can you help me with long division?"]:
            self.assertFalse((note(msg) or "").startswith("school.math.help_"), msg)


class PinchDashTest(unittest.TestCase):
    def test_measures(self):
        for msg in ["How much is a pinch of salt?", "Is a dash bigger than a pinch? What's the difference?"]:
            self.assertEqual(note(msg), "cooking.measure.pinch_dash", msg)
        self.assertNotEqual(note("Should I add a pinch of salt to my coffee?"), "cooking.measure.pinch_dash")


if __name__ == "__main__":
    unittest.main()
