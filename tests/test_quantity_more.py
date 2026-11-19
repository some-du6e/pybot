"""Quantity aspects round 2 (task #977): entries that carry the number for chicken doneness, risotto
stock, daily calcium, the wait after thunder, study sessions, kids' reading time, swim sessions,
interview answers and prep, airport trains, movie nights, wool washing and litter changes, asked on
their own or as follow-ups. Messages are written fresh, not taken from the eval sets."""

import unittest

from pybot.core.bot import Bot


def last(*messages):
    bot = Bot(seed=0)
    reply = None
    for m in messages:
        reply = bot.respond(m)
    return reply


class FollowUpTest(unittest.TestCase):
    def test_cooking_and_health(self):
        self.assertIn("165 F", last("How do I roast a chicken so it stays juicy?",
                                    "What temperature should it be inside?").text)
        self.assertIn("3 to 4 cups", last("What rice is best for risotto?", "How much stock per cup of rice?").text)
        self.assertIn("1,000 mg", last("I'm lactose intolerant and want more calcium.", "How much do I need a day?").text)

    def test_weather_study_and_work(self):
        self.assertIn("30 minutes", last("A storm is rolling in. Should I stay off the porch?",
                                         "How long should we wait after it passes?").text)
        self.assertIn("50 minutes", last("I'm trying to get better at studying for finals.",
                                               "How long should my study sessions be?").text)
        self.assertIn("a minute or two", last("I have a big interview on Monday.", "How long should my answers be?").text)
        self.assertIn("a few hours", last("I have a big interview on Monday.",
                                           "How much time should I spend preparing?").text)

    def test_family_travel_and_home(self):
        self.assertIn("20 minutes of reading", last("My daughter is 6 and just started reading.",
                                               "How many minutes a day should she read?").text)
        self.assertIn("three hours", last("We're having a family movie night Friday.", "How long should it last?").text)
        self.assertIn("20 to 45 minutes", last("Is the train from the airport to the city center a good idea?",
                                               "How long does it take?").text)
        self.assertIn("30 C", last("I want to hand-wash my cashmere sweater.", "What water temperature should I use?").text)
        self.assertIn("every week or two", last("How often should I scoop my cat's litter box?",
                                           "And how often should I change all of it?").text)
        self.assertIn("20 to 30 minutes", last("I want to start swimming for exercise.",
                                               "How long should each session be?").text)

    def test_near_misses(self):
        self.assertNotIn("165 F", last("What's the best temperature for my fridge?").text)
        self.assertNotIn("20 to 45 minutes", last("How early should I get to the airport before my flight?").text)


if __name__ == "__main__":
    unittest.main()
