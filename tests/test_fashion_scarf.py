"""fashion.style.scarf when the ask points back at a scarf named earlier. Every message here is invented
for the test."""

import unittest

from pybot import Bot


class ScarfPointsBackTest(unittest.TestCase):
    def test_tie_it(self):
        for msg in ("I got a long silk scarf for my birthday. How do I tie it?",
                    "Just bought two wool scarves. What are some ways to wear them?",
                    "I'm looking for a new scarf. How should I style it with a coat?"):
            c = Bot(seed=0).respond(msg)
            self.assertIn("Parisian knot", c.text, msg)

    def test_other_senses(self):
        c = Bot(seed=0).respond("My hair keeps falling in my face. Should I tie it up with a scarf?")
        self.assertNotIn("Parisian knot", c.text)


if __name__ == "__main__":
    unittest.main()
