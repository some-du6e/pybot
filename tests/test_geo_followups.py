"""Geography asks after a capital, country or river answer, and the same asks as first messages
(pybot/modules/geo_followups.py, task #850). Messages are written fresh, not taken from the eval sets.
The module runs on its own with a stub context, so the test does not load the whole bot."""

import unittest

from pybot.modules import geo_followups, largest_city
from pybot.understanding.normalize import make_turn


class _Ctx(object):
    def __init__(self, history=()):
        self.history = list(history)
        self.memory = {}


def reply(msg, history=(), module=geo_followups):
    out = module.MODULE.propose(make_turn(msg), _Ctx(history))
    return out[0].text if out else ""


CAPITAL_PE = ("Do you know the capital of Peru?", "The capital of Peru is Lima.")
CAPITAL_KR = ("What's South Korea's capital city?", "The capital of South Korea is Seoul.")
LONGEST_EU = ("Which river is the longest in Europe?",
              "The Volga is the longest river in Europe, flowing about 3,530 km through Russia.")


class PopulationTest(unittest.TestCase):
    def test_named_places(self):
        self.assertTrue(reply("How many people live in Brazil these days?").startswith("Brazil has about 212 million"))
        self.assertTrue(reply("what's mexico's population").startswith("Mexico has about 130 million"))
        self.assertTrue(reply("How populated is Ireland?").startswith("Ireland has about 5.4 million"))
        self.assertTrue(reply("Population of Ontario?").startswith("Ontario has about 16 million"))
        self.assertTrue(reply("How many people are there in the United Kingdom?").startswith("The United Kingdom"))
        self.assertTrue(reply("What's the current population of Texas?").startswith("Texas has about 31 million"))

    def test_cities(self):
        self.assertTrue(reply("How many people live in Paris, France?").startswith("Paris has about 2.1 million"))
        self.assertTrue(reply("What is the population of Mexico City?").startswith("Mexico City has about 9 million"))
        self.assertTrue(reply("How many people call Istanbul home?").startswith("Istanbul has about 15.5 million"))
        both = reply("What's the population of New York?")
        self.assertIn("New York City has", both)
        self.assertIn("New York State has", both)

    def test_world(self):
        self.assertIn("8.2 billion", reply("How many people live on Earth right now?"))

    def test_followups(self):
        self.assertTrue(reply("How many people live there?", [CAPITAL_PE]).startswith("Lima has about 10 million"))
        both = reply("Cool. And what's the population?", [CAPITAL_KR])
        self.assertTrue(both.startswith("Seoul has about 9.4 million"))
        self.assertIn("South Korea as a whole has about 52 million", both)
        trip = ("We're flying to Portugal in May, any tips?", "Portugal is lovely in May.")
        self.assertTrue(reply("How many people live there?", [trip]).startswith("Portugal has about 10.6 million"))
        self.assertTrue(reply("We just moved to Denver. How many people live there?").startswith("Denver has"))

    def test_left_alone(self):
        self.assertEqual(reply("What's the population?"), "")
        self.assertEqual(reply("How many people live there?"), "")
        self.assertEqual(reply("How many people live in a typical dorm?"), "")
        self.assertEqual(reply("What is the population of my town?"), "")
        board = ("I'm hosting a board game night. Any ideas?", "Pick games that teach fast.")
        self.assertEqual(reply("how many people?", [board]), "")


class RiverTest(unittest.TestCase):
    def test_named(self):
        self.assertIn("Germany, Austria, Slovakia", reply("What countries does the Danube pass through?"))
        self.assertIn("six countries", reply("Which countries does the Mekong River run through?"))
        self.assertTrue(reply("How long is the Yangtze River?").startswith("The Yangtze is about 6,300 km"))
        self.assertIn("Lake Itasca", reply("Where does the Mississippi start?"))
        self.assertIn("North Sea", reply("Where does the Rhine end?"))
        self.assertIn("Arabian Sea", reply("Which sea does the Indus flow into?"))

    def test_yes_no(self):
        self.assertTrue(reply("Does the Ganges flow through other countries too?").startswith("Yes, the Ganges"))
        self.assertTrue(reply("Does the Thames run through any other countries?").startswith("No, the Thames"))

    def test_followups(self):
        self.assertIn("Russia", reply("Which countries does it flow through?", [LONGEST_EU]))
        self.assertTrue(reply("How long is it?", [LONGEST_EU]).startswith("The Volga is about 3,530 km"))
        danube = ("Does the Danube flow through Vienna?", "Yes, it does.")
        self.assertTrue(reply("Where does it start?", [danube]).startswith("The Danube starts"))

    def test_left_alone(self):
        self.assertEqual(reply("How long is the Amazon return window?"), "")
        self.assertEqual(reply("Where does Amazon ship from?"), "")
        cruise = ("We booked a Nile cruise for March.", "That sounds amazing.")
        self.assertEqual(reply("How long is it?", [cruise]), "")
        movie = ("Can you recommend a good sci-fi movie?", "Try Arrival.")
        self.assertEqual(reply("How long is it?", [movie]), "")


class CapitalFollowupTest(unittest.TestCase):
    def test_capital_check(self):
        canada = ("What's the capital of Canada?", "The capital of Canada is Ottawa. Toronto is the largest city.")
        self.assertTrue(reply("Is Toronto the capital?", [canada]).startswith("No, the capital of Canada is Ottawa"))
        self.assertTrue(reply("So is Ottawa the capital city?", [canada]).startswith("Yes, Ottawa"))
        self.assertEqual(reply("Is it the capital?", [canada]), "")
        self.assertEqual(reply("Is Toronto the capital?"), "")

    def test_language_and_currency(self):
        self.assertIn("Spanish", reply("What language do they speak?", [CAPITAL_PE]))
        self.assertIn("sol", reply("And what currency do they use there?", [CAPITAL_PE]))
        self.assertEqual(reply("What currency do they use?"), "")

    def test_largest_city_after_coref(self):
        japan = ("What is the capital of Japan?", "The capital of Japan is Tokyo.")
        out = reply("is capital the largest city too ?", [japan], largest_city)
        self.assertTrue(out.startswith("Yes, Tokyo"), out)


if __name__ == "__main__":
    unittest.main()
