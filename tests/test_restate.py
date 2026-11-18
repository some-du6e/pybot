"""Restatements mid-conversation (pybot/modules/restate.py, task #708): "I see. So, X." is confirmed
in the user's words; new asks behind "so" are not."""

import unittest

from pybot.core.types import Context
from pybot.modules.restate import MODULE, claim
from pybot.understanding.normalize import make_turn


def reply(msg, history=(("Why do bats hang upside down?", "Their legs are built to lock in place."),)):
    got = MODULE.propose(make_turn(msg), Context(1, {}, list(history)))
    return got[0].text if got else ""


class RestateTest(unittest.TestCase):
    def test_confirms_in_second_person(self):
        self.assertEqual(claim("Oh I see. So I should repot it every spring."), "you should repot it every spring")
        self.assertEqual(claim("That makes sense, so my battery drains faster in the cold?"),
                         "your battery drains faster in the cold")
        self.assertRegex(reply("Got it. So, bats save energy by hanging that way."),
                         r"^(Exactly|Yes, exactly|That's right)!?\.? Bats save energy by hanging that way\.$")

    def test_new_asks_are_not_restatements(self):
        self.assertEqual(claim("I see. So, how long do they sleep?"), "")
        self.assertEqual(claim("That makes sense. So, are they blind?"), "")
        self.assertEqual(claim("I see. So bats are mammals. Do they lay eggs?"), "")
        self.assertEqual(claim("Okay so I want to see some bats this summer."), "")
        self.assertEqual(reply("I see. So, bats save energy that way.", history=()), "")    # first turn


if __name__ == "__main__":
    unittest.main()
