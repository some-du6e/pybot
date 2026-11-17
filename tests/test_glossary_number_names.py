"""Number names and counting words (pybot/glossary/number_names.py). Invented messages."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=6).respond(msg).note


class NumberNamesTest(unittest.TestCase):
    def test_definitions(self):
        for msg, want in [
            ("My kid asked me what a billion is.", "glossary.def:billion"),
            ("What's a googol?", "glossary.def:googol"),
            ("My son asked me what a baker's dozen is.", "glossary.def:baker's dozen"),
            ("What is a gross in math?", "glossary.def:gross"),
            ("What does four score mean?", "glossary.def:four score"),
            ("What is the Fibonacci sequence?", "glossary.def:fibonacci sequence"),
            ("What's a number line?", "glossary.def:number line"),
            ("What is an ordinal number?", "glossary.def:ordinal numbers"),
        ]:
            self.assertEqual(note(msg), want, msg)

    def test_biggest_everyday_number(self):
        self.assertEqual(note("What's the largest number people actually use in real life?"),
                         "school.math.biggest_everyday_number")
        self.assertEqual(note("Is there a biggest number?"), "school.math.biggest_number")

    def test_other_senses_of_gross(self):
        for msg in ["That movie was gross. What is gross?", "What is gross income?"]:
            self.assertNotEqual(note(msg), "glossary.def:gross", msg)


if __name__ == "__main__":
    unittest.main()
