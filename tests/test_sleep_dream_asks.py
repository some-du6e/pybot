"""Dream asks that are about something other than what the dream means (pybot/modules/sleep_dreams.py):
beliefs in other cultures, remembering dreams, controlling them, cheese and late meals, blind people,
black-and-white dreams, how long dreams last and strangers' faces. Invented messages, never dev prompts."""

import unittest

from pybot import Bot

EXPECT = [
    ("My aunt swears that dreaming of snakes means someone is lying to you. Do other cultures believe that?",
     "dreams.cultures", "cultures"),
    ("I keep dreaming my teeth crumble. Is there any truth to the idea that it predicts something bad?",
     "dreams.future", "no scientific evidence"),
    ("I always lose my dreams a minute after waking up. How can I get better at remembering them?",
     "dreams.recall", "notebook"),
    ("I often dream that I'm flying. Can I learn to control my dreams?", "dreams.lucid", "reality checks"),
    ("Does eating spicy food late at night really give you nightmares?", "dreams.food", "lighter"),
    ("Do people who are born blind have dreams?", "dreams.blind", "sounds"),
    ("Is it weird that I dream in black and white?", "dreams.colour", "color"),
    ("How long does a dream usually last?", "dreams.length", "REM"),
    ("I dreamed about a stranger I've never met. Where do those faces come from?", "dreams.faces", "faces"),
    ("Why do my dreams feel so incredibly real sometimes?", "dreams.vivid", "REM"),
]


class SleepDreamAsksTest(unittest.TestCase):
    def test_asks_beat_themes(self):
        for msg, note, word in EXPECT:
            c = Bot(seed=1).respond(msg)
            self.assertEqual(c.module, "sleep_dreams", "%s -> %s %s" % (msg, c.module, c.note))
            self.assertEqual(c.note, note, msg)
            self.assertIn(word, c.text, msg)

    def test_theme_still_answers_its_meaning(self):
        c = Bot(seed=1).respond("I keep dreaming that I'm being chased. What does it mean?")
        self.assertEqual(c.note, "dreams.chased")


if __name__ == "__main__":
    unittest.main()
