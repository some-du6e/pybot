"""Temperature conversions in context (task #700, #600): a forecast or trip message gets what the
temperature feels like instead of the formula, with a "yes" when the user asked which scale it was;
an oven message gets the nearest dial setting; a plain ask keeps the formula."""

import unittest

from pybot.modules.temperature import convert
from pybot.understanding.normalize import normalize


def reply(msg):
    return convert(msg, normalize(msg))


class TemperatureContextTest(unittest.TestCase):
    def test_trip_forecast_gets_feel_and_scale_check(self):
        r = reply("Off to Madrid next week and the forecast says 31 degrees. Is that Celsius? What's it in F?")
        self.assertTrue(r.startswith("Yes, that's Celsius"), r)
        self.assertIn("87.8 °F", r)
        self.assertIn("hot", r)
        self.assertNotIn("multiply", r)

    def test_fahrenheit_forecast_both_ways(self):
        r = reply("We're visiting Chicago and tomorrow's high is 40 degrees. Is that Fahrenheit? What is it in Celsius?")
        self.assertTrue(r.startswith("Yes, that's Fahrenheit"), r)
        self.assertIn("coat", r)

    def test_oven_gets_dial_setting(self):
        self.assertIn("400 °F", reply("The bread recipe says to bake at 200 C. What is that in Fahrenheit?"))
        self.assertIn("190 °C", reply("Preheat the oven to 375 F, what is that in Celsius?"))

    def test_plain_and_medical_asks_keep_the_formula(self):
        self.assertIn("multiply by 1.8", reply("What is 12 C in F?"))
        self.assertIn("multiply by 1.8", reply("My son has a fever of 39 C, what is that in Fahrenheit?"))


if __name__ == "__main__":
    unittest.main()
