"""Dressing for the weather the message names (pybot/modules/weather_wear.py). Every message here is
invented for the test."""

import unittest

from pybot import Bot

# (message, the module's note, a word the reply must contain)
ROUTES = [
    ("Heatwave all week. What do people wear to stay cool?", "weather_wear.hot", "linen"),
    ("Brr, it's getting cold out tonight. How should I dress?", "weather_wear.cold", "layers"),
    ("Snow is forecast for Saturday, what clothes should I wear to go into town?", "weather_wear.snow", "boots"),
    ("Thunderstorms this evening and I have to go out. What should I wear?", "weather_wear.storm", "umbrella"),
    ("It's meant to be 95 degrees on Friday. What kind of outfit should I wear?", "weather_wear.hot", "95°F"),
    ("Highs in the low 40s tomorrow, what should I wear?", "weather_wear.cold", "40s"),
    ("It will be -15°C in the morning. What should I wear?", "weather_wear.bitter", "-15°C"),
    ("It's going to be about 20 degrees tomorrow. What should I wear?", "weather_wear.freezing", "20°F"),
    ("It's a cold, rainy day. What's the best thing to wear?", "weather_wear.rain_cold", "waterproof"),
    ("Warm and showery today. What should I wear?", "weather_wear.rain_warm", "breathable"),
    ("Cold in the morning but it warms up later. What should I wear?", "weather_wear.variable", "layers"),
    ("Below zero all week. What should I wear to stay warm?", "weather_wear.bitter", "frostbite"),
    ("It's really sunny out. What should I wear?", "weather_wear.sun", "hat"),
    ("Foggy and damp this morning, what should I wear?", "weather_wear.fog", "reflective"),
]

# (message, the module's note, how the verdict starts)
VERDICTS = [
    ("Rain until evening. Do I need rain boots?", "weather_wear.rain", "Yes"),
    ("Highs around 50 degrees. Do I need a coat?", "weather_wear.chilly", "Yes"),
    ("It'll be 88 degrees. Should I bring a jacket?", "weather_wear.hot", "No"),
    ("Freezing out there. Should I wear gloves?", "weather_wear.freezing", "Yes"),
    ("It's going to be 45 degrees. Can I wear shorts?", "weather_wear.chilly", "I'd skip"),
    ("Thunderstorms tonight. Should I wear boots?", "weather_wear.storm", "Yes"),
    ("Scorching hot today. Can I get away with jeans?", "weather_wear.hot", "I'd skip"),
    ("It's hot today. Can I wear shorts to the office?", "weather_wear.hot", "Most offices"),
    ("It's going to be freezing. How many layers should I wear?", "weather_wear.freezing", "Three"),
]

# Messages the module must leave to other answers.
SILENT = [
    "What should I wear today?",
    "Should I wear boots tomorrow?",
    "What did people wear in the 80s?",
    "What should I wear to an 80s party?",
    "It might rain at my sister's wedding. What should I wear?",
    "What should I wear running when it's cold?",
    "How do I dress my baby for cold weather?",
    "Is it cool to wear socks with sandals?",
    "It's windy and cold out. What should I wear?",
    "Hot and humid today. What should I wear?",
    "Does my dog need a coat when it snows?",
    "What should I pack for a rainy week in London?",
    "It's so hot today, I can barely stand it.",
]


class WeatherWearTest(unittest.TestCase):
    def test_routes(self):
        for msg, note, word in ROUTES:
            c = Bot(seed=0).respond(msg)
            self.assertEqual(c.note, note, msg)
            self.assertIn(word, c.text, msg)

    def test_verdicts(self):
        for msg, note, start in VERDICTS:
            c = Bot(seed=0).respond(msg)
            self.assertEqual(c.note, note, msg)
            self.assertTrue(c.text.startswith(start), (msg, c.text[:80]))

    def test_silent(self):
        for msg in SILENT:
            c = Bot(seed=0).respond(msg)
            self.assertNotEqual(c.module, "weather_wear", (msg, c.text[:80]))

    def test_not_a_birthday(self):
        c = Bot(seed=0).respond("It's going to be 90 degrees on Sunday, what should I wear?")
        self.assertNotIn("birthday", c.text.lower())
        c = Bot(seed=0).respond("Grandpa will be 90 in May. How should we celebrate?")
        self.assertEqual(c.module, "knowledge")

    def test_short(self):
        for msg, _, _ in ROUTES + VERDICTS:
            self.assertLess(len(Bot(seed=0).respond(msg).text), 480, msg)


if __name__ == "__main__":
    unittest.main()
