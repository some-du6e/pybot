"""Weather shared without a question (pybot/modules/weather_talk.py): the reply reacts in kind, and
messages that ask, need or worry, or are about a pet or a plan, are left to other modules. Messages
are invented (task #313)."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=3).respond(msg)


class WeatherTalkTest(unittest.TestCase):
    def test_reacts_in_kind(self):
        for msg, note, needle in (
                ("We finally got our first snow of the year! I love it.", "weather_talk.snow.like", "sledding"),
                ("Ugh, it's been raining for five days straight.", "weather_talk.rain.dislike", "cozy"),
                ("It's boiling hot out there today.", "weather_talk.heat.dislike", "water"),
                ("Gorgeous weather today, not a cloud in the sky.", "weather_talk.sun.like", "sunscreen"),
                ("Autumn is my favorite season.", "weather_talk.fall.like", "leaves"),
                ("I really don't like winter.", "weather_talk.winter.dislike", "daylight"),
                ("It is so windy outside right now.", "weather_talk.wind.like", "kite"),
                ("What a dreary morning.", "weather_talk.rain.dislike", "rain")):
            r = ask(msg)
            self.assertEqual(r.note, note, "%r -> %s: %s" % (msg, r.note, r.text[:60]))
            self.assertIn(needle, r.text.lower(), msg)
            self.assertTrue(r.text.rstrip().endswith("?"), msg)

    def test_leaves_asks_and_other_subjects_alone(self):
        for msg in ("It's sunny today. What should I do outside?",
                    "It snowed last night. How do I shovel without hurting my back?",
                    "I'm worried about the storm tonight.",
                    "My dog hates the rain.",
                    "It's raining on our wedding day.",
                    "I love hot chocolate when it's cold out.",
                    "I had a bad fall at work.",
                    "What a great game last night.",
                    "Is it going to rain today?"):
            self.assertNotEqual(ask(msg).module, "weather_talk", msg)


if __name__ == "__main__":
    unittest.main()
