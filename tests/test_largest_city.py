"""Largest city of a country, state or province, asked alone or after a capital question
(pybot/modules/largest_city.py, task #751). Messages are written fresh, not taken from the eval sets.
The module runs on its own here, with a stub context, so the test does not load the whole bot."""

import unittest

from pybot.modules import largest_city
from pybot.understanding.normalize import make_turn


class _Ctx(object):
    def __init__(self, history=()):
        self.history = list(history)


def reply(msg, history=()):
    out = largest_city.MODULE.propose(make_turn(msg), _Ctx(history))
    return out[0].text if out else ""


class LargestCityTest(unittest.TestCase):
    def test_what(self):
        self.assertTrue(reply("What's the biggest city in Canada?").startswith("Toronto is the largest city in Canada"))
        self.assertIn("as well as its capital", reply("Which city is the largest in Japan?"))
        self.assertTrue(reply("What's the most populous city in Texas?").startswith("Houston"))
        self.assertTrue(reply("Can you tell us the largest city in Brazil?").startswith("São Paulo"))

    def test_check(self):
        self.assertTrue(reply("Is Sydney the largest city in Australia?").startswith("Yes, Sydney"))
        self.assertTrue(reply("Is Austin the largest city in Texas?").startswith("No, Austin is the capital"))
        self.assertTrue(reply("Is New York the biggest city in America?").startswith("Yes, New York City"))
        self.assertTrue(reply("Oh nice. Is Toronto the biggest city in Canada?").startswith("Yes, Toronto"))

    def test_follow_up(self):
        cap = [("What's the capital of Australia?", "The capital of Australia is Canberra.")]
        self.assertTrue(reply("That's cool. Is it the largest city too?", cap).startswith("No, Canberra is the capital"))
        fr = [("What's the capital of France?", "The capital of France is Paris.")]
        self.assertTrue(reply("Is it also the biggest city?", fr).startswith("Yes, Paris"))

    def test_left_alone(self):
        for msg in ("What is the largest city in the world?", "What's the biggest city in Europe?",
                    "What's the largest city near us?", "What's the largest city in Washington, D.C.?",
                    "Is it the largest city?", "What's the biggest city in Atlantis?"):
            with self.subTest(msg=msg):
                self.assertEqual(reply(msg), "")


if __name__ == "__main__":
    unittest.main()
