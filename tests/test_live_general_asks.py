"""General asks that only sit next to a live cue are not live (task #847).

The ask clause decides: a question that names its own subject ("How long is a hockey game?")
wants the usual answer even when the context says the game is tonight, and "What X do you have
to...?" asks about a rule, not what a shop stocks. Every message is invented for the test.
"""

import unittest

from pybot.understanding import asks
from pybot.understanding.live import is_live
from pybot.understanding.normalize import make_turn


def live(msg):
    return is_live(make_turn(msg))


class GeneralAsksTest(unittest.TestCase):
    def test_ask_naming_its_subject_is_not_live(self):
        for msg in ("I'm going to a hockey game tonight. How long is a hockey game?",
                    "We have a soccer match this weekend. How many players are on a soccer team?",
                    "There's a ballet at the theater tomorrow. How long is a ballet?",
                    "My daughter has a swim meet this Saturday. How long is an Olympic pool?"):
            self.assertFalse(live(msg), msg)

    def test_obligation_is_not_a_stock_ask(self):
        for msg in ("What age do you have to be to play esports professionally?",
                    "What documents do you have to bring to renew a passport?",
                    "What grades do you have to get to join the honor society?"):
            self.assertFalse(live(msg), msg)

    def test_live_asks_stay_live(self):
        for msg in ("There's a big game tonight. What channel is it on?",
                    "There's a concert in the park tonight. What time does the concert start?",
                    "What sizes do you have in stock?",
                    "What flavors do you offer?",
                    "Is the hockey game on tonight?"):
            self.assertTrue(live(msg), msg)

    def test_context_cue_does_not_leak_into_a_why_ask(self):
        msg = "The pool near me is closed, but the lake isn't. Why is lake water colder than pool water?"
        self.assertFalse(live(msg))


class ContractionEndsSentenceTest(unittest.TestCase):
    def test_contraction_before_period_splits(self):
        self.assertEqual(len(make_turn("My cat purrs a lot but my dog doesn't. Why is that?").sentences), 2)
        self.assertEqual(make_turn("I know I should stretch, but I don't. How do I start?").focus,
                         "how do i start ?")
        self.assertEqual([s for s, _ in asks.split_sentences("Everyone says it's fine. It isn't. Help?")],
                         ["Everyone says it's fine.", "It isn't.", "Help?"])

    def test_initials_still_do_not_split(self):
        self.assertEqual(len(asks.split_sentences("I met J. K. Rowling once. Who is she?")), 2)
        self.assertEqual(len(asks.split_sentences("Hi Dr. Lee. Is it bad?")), 2)


if __name__ == "__main__":
    unittest.main()
