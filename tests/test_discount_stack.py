"""modules/discount_stack.py: stacked discounts get the real total; two offers to choose between do not.
Invented messages (none taken from eval data)."""

import unittest

from pybot.core.types import Context
from pybot.modules.discount_stack import MODULE
from pybot.understanding.normalize import make_turn


def reply(msg):
    cands = MODULE.propose(make_turn(msg), Context(1, {}, []))
    return cands[0].text if cands else None


class DiscountStackTest(unittest.TestCase):
    def test_total_without_a_claim(self):
        text = reply("I have a 20% off coupon plus an extra 10% for members, how much is it in total?")
        self.assertTrue(text.startswith("You save 28% in total"), text)

    def test_claimed_total(self):
        self.assertTrue(reply("Is 30% off then another 20% off the same as 50% off?").startswith("No, it's 44% off"))
        self.assertTrue(reply("Is 30% off then another 20% off the same as 44% off?").startswith("Yes, that's 44%"))
        self.assertTrue(reply("40% off and then an extra 10% off, does that mean 50% off?").startswith("No, it's 46%"))

    def test_alternatives_are_not_stacked(self):
        for msg in ("Is it better to get 20% off or 15% off plus free shipping?",
                    "Store A has 30% off and store B has 25% off plus a free gift. Which should I pick?",
                    "Should I take 10% off now vs 15% off with a coupon next week?"):
            with self.subTest(msg=msg):
                self.assertIsNone(reply(msg))


if __name__ == "__main__":
    unittest.main()
