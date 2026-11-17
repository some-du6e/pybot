"""Dream themes and dream asks (pybot/modules/sleep_dreams.py): invented messages, never dev prompts."""

import unittest

from pybot import Bot

EXPECT = [
    ("For weeks I've had a dream where I keep falling down a hole. What could it mean?", "dreams.falling"),
    ("Last night I dreamt that all my teeth fell out. Why would I dream that?", "dreams.teeth"),
    ("Is it normal to dream about being chased by someone?", "dreams.chased"),
    ("I had a dream where I could fly. What does that symbolize?", "dreams.flying"),
    ("I keep dreaming I'm late for a meeting. Why?", "dreams.late"),
    ("I dreamed my grandpa died. Does that mean something?", "dreams.death"),
    ("I had a nightmare about a zombie in my house. What does it mean?", "dreams.monsters"),
    ("I'm moving to Spain next month. Last night I dreamed I was naked at the airport. Why?", "dreams.naked"),
    ("I dreamt the brakes failed while I was driving down a hill. What does it mean?", "dreams.car"),
    ("Why do I keep dreaming that I'm getting married?", "dreams.wedding"),
    ("I had a dream that someone attacked me on the street. Is that common?", "dreams.attacked"),
    ("How can I stop having the same nightmare?", "dreams.nightmares:stop"),
    ("I keep having the same weird dream. How do I make it stop?", "dreams.recurring:stop"),
    ("Why do I forget my dreams so fast?", "dreams.recall"),
    ("What is the purpose of dreaming?", "dreams.why"),
    ("Do dreams have any meaning?", "dreams.meaning"),
    ("Why are my dreams so vivid lately?", "dreams.vivid"),
]

NEAR_MISSES = [
    "It's my dream to open a bakery. How do I start?",
    "What's your dream vacation?",
    "Do dogs dream when they sleep?",
    "I have a dream of becoming a pilot. What should I study?",
    "I fell asleep on the couch and woke up with a stiff neck. Any tips?",
]


class SleepDreamsTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=2).respond(msg)

    def test_themes_and_asks(self):
        for msg, want in EXPECT:
            c = self.reply(msg)
            self.assertEqual(c.module, "sleep_dreams", msg)
            self.assertEqual(c.note, want, msg)

    def test_common_asks_open_with_yes(self):
        self.assertTrue(self.reply("Do lots of people dream about falling?").text.startswith("Yes, falling"))

    def test_theme_comes_from_the_dream_not_the_context(self):
        c = self.reply("I'm flying to Rome on Friday. Last night I dreamt I was being chased. Why?")
        self.assertEqual(c.note, "dreams.chased")

    def test_falling_asleep_is_not_a_falling_dream(self):
        c = self.reply("I had a strange dream right after falling asleep. Why are dreams so weird?")
        self.assertEqual(c.note, "dreams.vivid")

    def test_other_senses_left_alone(self):
        for msg in NEAR_MISSES:
            self.assertNotEqual(self.reply(msg).module, "sleep_dreams", msg)


if __name__ == "__main__":
    unittest.main()
