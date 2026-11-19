"""Yes/no follow-ups about the conversation's subject get a verdict on the property asked
(pybot/modules/followup_verdicts.py), never on first turns or asks that name their own subject."""

import unittest

from pybot.core.bot import Bot
from pybot.modules import followup_verdicts as fv
from pybot.understanding import predicate
from pybot.understanding.normalize import make_turn


def chat(*messages):
    bot = Bot(seed=3)
    for m in messages:
        last = bot.respond(m)
    return last


class PointsBack(unittest.TestCase):
    def pred(self, text):
        return predicate.parse(make_turn(text))

    def test_pronoun_and_demonstrative_subjects(self):
        for text in ("Is that healthy?", "Are they pricey?", "Would that be expensive?",
                     "Will those shoes be expensive?", "Is it easy to set up?", "Are they hard to look after?"):
            self.assertTrue(fv._points_back(self.pred(text)), text)

    def test_own_subject(self):
        for text in ("Is it safe to swim after eating?", "Is it hard to find a job in nursing?",
                     "Is it okay to skip breakfast?"):
            p = self.pred(text)
            self.assertFalse(p is not None and fv._points_back(p), text)

    def test_hard_by_verb(self):
        self.assertIs(fv._hard(" is it easy to install ? ", "tech"), fv._SETUP)
        self.assertIs(fv._hard(" are they hard to grow ? ", "home"), fv._GROW)
        self.assertIs(fv._hard(" are they hard to take care of ? ", "pets"), fv._PET_CARE)
        self.assertIs(fv._hard(" is it hard to keep clean ? ", "home"), fv._UPKEEP)
        self.assertIs(fv._hard(" is it hard ? ", "music"), fv._LEARN)


class Followups(unittest.TestCase):
    def test_healthy_after_dinner_ideas(self):
        c = chat("I need a quick weeknight dinner idea.", "Is that healthy?")
        self.assertEqual(c.module, "followup_verdicts")
        self.assertIn("vegetables", c.text)

    def test_easy_flips_the_verdict(self):
        c = chat("I'm thinking of buying a video doorbell for my house.", "Is it easy to install?")
        self.assertEqual(c.module, "followup_verdicts")
        self.assertTrue(c.text.startswith("Usually, yes"), c.text)

    def test_first_turn_untouched(self):
        self.assertNotEqual(chat("Is that healthy?").module, "followup_verdicts")

    def test_own_subject_follow_up_untouched(self):
        c = chat("I've started running in the mornings.", "Is it okay to run on an empty stomach?")
        self.assertNotEqual(c.module, "followup_verdicts")


if __name__ == "__main__":
    unittest.main()
