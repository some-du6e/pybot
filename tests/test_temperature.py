"""Temperature conversion (pybot/modules/temperature.py), in the ways people type it. Invented
messages (task #313)."""

import unittest

from pybot import Bot
from pybot.modules.temperature import convert


def ask(msg):
    return Bot(seed=2).respond(msg)


class TemperatureTest(unittest.TestCase):
    def test_conversions(self):
        for msg, start in (("How warm is 18 degrees Celsius in Fahrenheit?", "18 °C is 64.4 °F"),
                           ("convert 45°F to °C", "45 °F is 7.2 °C"),
                           ("-10 C in F", "-10 °C is 14 °F"),
                           ("What's 104.5 fahrenheit in celsius?", "104.5 °F is 40.3 °C"),
                           ("What is 1,500 F in C?", "1500 °F is 815.6 °C"),
                           ("Room temperature is 20 C. What is that in kelvin?", "20 °C is 293.15 K"),
                           ("What's minus 40 in Fahrenheit?", "-40 °C is -40 °F")):
            r = ask(msg)
            self.assertEqual(r.module, "temperature", msg)
            self.assertTrue(r.text.startswith(start), "%r -> %s" % (msg, r.text))

    def test_landmarks_and_rules(self):
        self.assertIn("boils", convert("What is 100 C in F?"))
        self.assertIn("body temperature", convert("98.6 F to C"))
        self.assertIn("multiply by 1.8 and add 32", convert("5 C in F"))

    def test_not_conversions(self):
        for msg in ("Is 20 C warm enough for shorts?", "I need 2 c of flour in ml.", "Convert 5 k to miles.",
                    "I have 3 dogs. What is that in Fahrenheit?", "How do I convert Celsius to Fahrenheit?"):
            self.assertNotEqual(ask(msg).module, "temperature", msg)


if __name__ == "__main__":
    unittest.main()
