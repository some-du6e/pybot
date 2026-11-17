"""Avalanche safety asks on a ski or hiking trip get the avalanche answer, not ski injury advice."""

import unittest

from pybot import Bot

ID = "weather.snow.avalanche_safety"


class AvalancheSafetyTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=0).respond(msg)

    def test_avalanche_asks(self):
        for msg in ["We're going backcountry skiing in Utah and I'm nervous about avalanches. Any advice?",
                    "How do I stay safe from avalanches on a snowboarding trip?",
                    "Is there a risk of avalanches when hiking in the Rockies in spring?"]:
            self.assertEqual(self.ask(msg).note, ID, msg)

    def test_near_misses(self):
        for msg in ["I'm going skiing for the first time. How do I stay safe?",
                    "Should I pay off my debts with the avalanche method?",
                    "What causes avalanches?"]:
            self.assertNotEqual(self.ask(msg).note, ID, msg)


if __name__ == "__main__":
    unittest.main()
