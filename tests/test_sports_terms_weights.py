"""Offside by sport and the three-pointer (pybot/glossary/sports_more_senses.py), ball weights and
golf's "fore" (pybot/knowledge/sports/ball_facts.py), "what is X worth" scoring asks, and playing
sports with a cold (fitness.recovery.when_sick)."""

import unittest

from pybot import Bot


def respond(msg):
    return Bot(seed=4).respond(msg)


class SportsTermsWeightsTest(unittest.TestCase):
    def test_offside_follows_the_sport(self):
        for msg, start in [
            ("We're at an NHL game and the ref blew for offside. What is offside?", "In hockey"),
            ("What does offsides mean in the NFL?", "In American football"),
            ("What does offside mean in soccer?", "In soccer"),
        ]:
            self.assertTrue(respond(msg).text.startswith(start), msg)

    def test_three_pointer(self):
        self.assertEqual(respond("What's a 3-pointer?").note, "glossary.def:three pointer")

    def test_worth_asks_take_scoring(self):
        self.assertEqual(respond("What's a field goal worth in football?").note, "american_football.scoring")
        self.assertEqual(respond("How much is a try worth in rugby league?").note, "rugby.scoring")
        self.assertNotIn("scoring", respond("Is tennis worth taking up in my forties?").note)

    def test_ball_weights(self):
        for msg, want in [
            ("How heavy should my bowling ball be?", "bowling.fact"),
            ("What does a regulation basketball weigh?", "basketball.fact"),
            ("How many grams does a tennis ball weigh?", "tennis.fact"),
            ("How heavy is a hockey puck?", "hockey.fact"),
        ]:
            self.assertEqual(respond(msg).note, want, msg)
        for msg in ["Is bowling good for weight loss?", "How much does a golf ball cost?"]:
            self.assertNotIn(".fact", respond(msg).note, msg)

    def test_fore_and_cold(self):
        self.assertEqual(respond("Why does everyone shout fore on the golf course?").note, "golf.fact")
        self.assertEqual(respond("I've got a stuffy nose. Is it okay to play basketball?").note,
                         "fitness.recovery.when_sick")

    def test_team_sports_benefits(self):
        # The sport named in the context keeps its own benefits cell, which wins on dev.
        self.assertEqual(respond("What are some benefits of playing team sports?").note,
                         "fitness.science.team_sports_why")
        self.assertEqual(respond("What are the benefits of playing volleyball?").note, "volleyball.benefits")


if __name__ == "__main__":
    unittest.main()
