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

    def test_leaves_other_senses_alone(self):
        # Idioms, things named for the weather, teams, and "so hot" about a dish, a person or a room.
        for msg in ("My manager has been giving me the cold shoulder all week.",
                    "I'm completely snowed under with emails.",
                    "My coworker stole my thunder in the meeting again.",
                    "My lightning cable keeps disconnecting.",
                    "The Heat lost again last night.",
                    "Huge Thunder fan here.",
                    "My mind is so foggy after this cold medicine.",
                    "I've been walking around in a fog all day.",
                    "I absolutely love spring rolls.",
                    "I hate summer school.",
                    "This salsa is way too hot for me.",
                    "My girlfriend is really cold to me lately.",
                    "The real estate market is super hot right now.",
                    "My hands are always so cold at the office.",
                    "I had a lovely day with my niece.",
                    "It was a nice day at school today.",
                    "We need to weather the storm until payday."):
            r = ask(msg)
            self.assertNotEqual(r.module, "weather_talk", "%r -> %s" % (msg, r.text[:60]))

    def test_bare_heat_and_cold_need_a_weather_word(self):
        for msg, kind in (("So cold this morning!", "weather_talk.cold."),
                          ("Really muggy out there.", "weather_talk.heat."),
                          ("Such a gorgeous day!", "weather_talk.sun.")):
            self.assertTrue(ask(msg).note.startswith(kind), msg)


if __name__ == "__main__":
    unittest.main()
