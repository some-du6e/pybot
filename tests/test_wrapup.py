"""Wrap-ups mid-conversation (pybot/modules/wrapup.py, task #708): thanks, "I'll try that" and
"sounds good" turns get a short warm reply tied to the conversation; new asks and first turns do not.
The tests call the module directly (no bot warm-up), so the file stays fast."""

import unittest

from pybot.core.types import Context
from pybot.modules.wrapup import MODULE, echo, ing, parse
from pybot.understanding.normalize import make_turn, normalize


def reply(*turns):
    history = [(t, "Here is a short answer.") for t in turns[:-1]]
    got = MODULE.propose(make_turn(turns[-1]), Context(3, {}, history))
    return got[0].text if got else ""


class WrapUpTest(unittest.TestCase):
    def says(self, turns, *needles):
        text = reply(*turns)
        self.assertTrue(text, turns[-1])
        for n in needles:
            self.assertIn(n, text, turns[-1])
        return text

    def test_thanks_names_the_occasion(self):
        self.says(("My sister's wedding is in June. What should a guest wear to a beach ceremony?",
                   "Cheers, that helps a lot!"), "wedding")
        self.says(("I'm shopping for a new laptop for college. How much RAM do I need?",
                   "Got it, I'll keep that in mind. Thanks so much!"), "perfect laptop")
        self.says(("I have a dentist appointment on Monday and I'm nervous. Any tips?", "Okay, thank you!"), "appointment")
        text = self.says(("I'm running low on dish soap. Which kind cleans best?", "Great, thanks!"))
        self.assertNotIn("running", text)

    def test_plan_is_echoed(self):
        text = self.says(("What's an easy weeknight dinner for two?",
                          "Sounds good, I think I'll make a stir fry with tofu tonight."), "Making a stir fry with tofu")
        self.assertNotIn("You're welcome", text)
        self.says(("My back hurts after long days at my desk. Any stretches?",
                   "Okay, I'll try to stand up every hour. Thanks for the tips!"), "Standing up every hour")
        self.says(("Which robot vacuum is best for pet hair?", "Great, I think I'll go with the cheaper vacuum then. Thanks!"),
                  "Enjoy your new vacuum")

    def test_understood(self):
        text = self.says(("Why do leaves change color in the fall?", "Oh I see, that makes sense now. Thank you for explaining!"))
        self.assertRegex(text, "makes sense|cleared it up|clicked")

    def test_not_a_wrapup(self):
        self.assertEqual(reply("Thanks so much!"), "")                       # first turn: smalltalk
        self.assertEqual(reply("What's a good beginner guitar?", "Thanks! What about for a child?"), "")
        self.assertEqual(reply("What's a good beginner guitar?", "Thanks. I live in a small apartment, so it can't be loud."), "")
        self.assertEqual(reply("Can you suggest a pasta recipe?", "Yes please, thank you."), "")
        self.assertEqual(reply("Can you suggest a pasta recipe?", "Okay, I will be cooking for six people."), "")

    def test_parse_and_echo(self):
        self.assertEqual(parse(normalize("ok will do, thx")), ("thanks", False))
        self.assertIsNone(parse(normalize("thanks, but how long does it take")))
        self.assertEqual(echo("Great, I'll look into those bamboo sheets."), "Looking into those bamboo sheets")
        self.assertEqual(echo("I'll ask my vet about it then"), "Asking your vet about it")
        self.assertEqual(echo("Okay, I'll check those out."), "")
        self.assertEqual(ing("jog") + ing("bake") + ing("try"), "joggingbakingtrying")


if __name__ == "__main__":
    unittest.main()
