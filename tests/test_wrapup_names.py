"""Thanks mid-conversation use the name the user gave: "You're welcome, Ines!"."""

import unittest

from pybot.core.bot import Bot
from pybot.modules.wrapup import _named


def last(*messages):
    bot = Bot(seed=3)
    reply = None
    for m in messages:
        reply = bot.respond(m)
    return reply.text


class NamedOpenerTest(unittest.TestCase):
    def test_openers(self):
        self.assertEqual(_named("You're welcome!", "Ines"), "You're welcome, Ines!")
        self.assertEqual(_named("Happy to help! I'm glad that cleared it up.", "Kofi"),
                         "Happy to help, Kofi! I'm glad that cleared it up.")
        self.assertEqual(_named("You're welcome, I'm glad it clicked!", "Ada"), "You're welcome, Ada! I'm glad it clicked!")
        self.assertEqual(_named("You're welcome!", None), "You're welcome!")
        self.assertEqual(_named("", "Ada"), "")


class ThanksByNameTest(unittest.TestCase):
    def test_name_from_the_intro(self):
        for intro, name in (("Hey there, I'm Priyanka. How do I keep basil alive on a windowsill?", "Priyanka"),
                            ("My name is Tobias and I need ideas for a rainy Saturday with my nephew.", "Tobias"),
                            ("Marta here. What should I pack for a weekend of camping?", "Marta")):
            with self.subTest(intro=intro):
                text = last(intro, "Thanks a lot!")
                self.assertIn(name, text)

    def test_no_name_no_name(self):
        text = last("I'm planning a camping weekend. What should I pack?", "Thanks a lot!")
        self.assertNotIn("Planning", text)
        self.assertNotIn(", !", text)


if __name__ == "__main__":
    unittest.main()
