import unittest

from pybot import Bot


class TrendsOutInTest(unittest.TestCase):
    """"out in" is a trend cue only before a cinema ("what's out in the cinema?"): "work out in the
    morning" is a workout ask, not a request for this year's fitness trends."""

    def ask(self, msg):
        return Bot(seed=1).respond(msg)

    def test_work_out_in_is_not_a_trend_ask(self):
        for msg in ["Should I work out in the morning or at night?",
                    "Is it safe to work out in hot weather?",
                    "Any tips for staying motivated to work out in the winter months?",
                    "Is it a bad idea to work out in the rain?"]:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.ask(msg).module, "trends")

    def test_cinema_asks_still_reach_trends(self):
        self.assertEqual(self.ask("What new films are out in the cinema?").module, "trends")


if __name__ == "__main__":
    unittest.main()
