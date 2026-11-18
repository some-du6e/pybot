"""Capital checks, why-capital asks and "Why?" after a capital answer (pybot/modules/capital_checks.py,
task #850). Messages are written fresh, not taken from the eval sets. The module runs on its own with a
stub context, so the test does not load the whole bot."""

import unittest

from pybot.modules import capital_checks
from pybot.understanding.normalize import make_turn


class _Ctx(object):
    def __init__(self, history=()):
        self.history = list(history)
        self.memory = {}
        self.seed = 0


def reply(msg, history=()):
    out = capital_checks.MODULE.propose(make_turn(msg), _Ctx(history))
    return out[0].text if out else ""


class CheckTest(unittest.TestCase):
    def test_claims_with_context(self):
        self.assertTrue(reply("My nephew insists Toronto is the capital of Canada. Is he right?")
                        .startswith("No, the capital of Canada is Ottawa"))
        self.assertTrue(reply("My teacher said Ankara is the capital of Turkey. Is that true?")
                        .startswith("Yes, Ankara is the capital of Turkey"))
        self.assertTrue(reply("The capital of Australia is Sydney, right?").startswith("No, the capital of Australia"))

    def test_guess_after_the_ask(self):
        self.assertTrue(reply("Our trivia night asked for the capital of Australia. Is it Melbourne?")
                        .startswith("No, the capital of Australia is Canberra"))
        self.assertTrue(reply("What's the capital of Turkey? Is it Istanbul or Ankara?").startswith("It's Ankara."))

    def test_leaves_other_asks_alone(self):
        self.assertEqual(reply("Which city is the capital of Peru?"), "")
        self.assertEqual(reply("We're flying to the capital of Japan in May. Is it rainy then?"), "")
        self.assertEqual(reply("I know Lima is the capital of Peru, but what's the capital of Chile?"), "")


class WhyTest(unittest.TestCase):
    def test_why_asks(self):
        self.assertIn("Sydney and Melbourne", reply("How come Melbourne isn't Australia's capital?"))
        self.assertIn("1960", reply("My son wants to know why Brazil built Brasilia as its capital."))
        self.assertIn("Ontario", reply("Why did they pick Ottawa as the capital of Canada?"))
        self.assertIn("Bonn", reply("Why is Berlin the capital and not Bonn anymore?"))
        self.assertIn("three capitals", reply("Why does South Africa have three capitals?"))

    def test_not_always_biggest(self):
        self.assertTrue(reply("Are capitals usually the largest cities?").startswith("No, not always."))

    def test_why_needs_a_reason_row(self):
        self.assertEqual(reply("Why is Austin the capital of Texas?"), "")
        self.assertEqual(reply("Why is Paris the capital of France?"), "")
        self.assertEqual(reply("Why is capital gains tax so high?"), "")
        self.assertEqual(reply("Why is the ocean salty?"), "")


class FollowUpTest(unittest.TestCase):
    CANADA = ("What's the capital of Canada?", "The capital of Canada is Ottawa. Toronto is the largest city.")

    def test_bare_why_after_a_capital(self):
        self.assertIn("Queen Victoria", reply("Huh, why?", [self.CANADA]))
        self.assertIn("Queen Victoria", reply("Why not Toronto?", [self.CANADA]))
        self.assertIn("Queen Victoria", reply("How come?", [self.CANADA]))

    def test_no_capital_no_follow_up(self):
        self.assertEqual(reply("Why?", [("How do I clean my oven?", "Spread baking soda paste inside...")]), "")
        self.assertEqual(reply("Why?"), "")
        self.assertEqual(reply("Why do leaves change color?", [self.CANADA]), "")


if __name__ == "__main__":
    unittest.main()
