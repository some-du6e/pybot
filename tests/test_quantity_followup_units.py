"""Quantity follow-ups read the last reply more carefully: "every 3 days" says how often, not how
long; "how many weeks?" wants weeks; "until" and "ahead" name nothing new; a clause that names
everything the ask names answers it surely; a second quantity ask is not a repeat of the first."""

import unittest

from pybot.core.bot import Bot
from pybot.modules import quantity_followup as q
from pybot.understanding.normalize import make_turn


def ask(message, *history):
    t = make_turn(message)
    return q.answer(t.focus or t.text, t.sentences, list(history))


CUTTING = ("Snip a 4 to 6 inch stem just below a node and stand it in a jar of water. Change the water every 3 "
           "days. After about 2 to 4 weeks you should see roots, and once they're an inch long it can go in soil.")
PLAN = ("Run three times a week for 20 to 30 minutes at an easy pace, and most beginner plans get you to a "
        "steady 5K in 8 to 10 weeks.")
TRIP = "Book 3 to 4 months ahead for summer flights, and compare prices on a few sites first."
SEEDS = "Keep the soil moist and warm; most herb seeds sprout in 7 to 14 days."
OATS = "Stir together half a cup of rolled oats with about half a cup of milk, cover, and chill overnight."


class DurationTest(unittest.TestCase):
    def test_every_is_not_how_long(self):
        got = ask("How long does that take?", ("How do I root a pothos cutting?", CUTTING))
        self.assertIsNotNone(got)
        self.assertIn("2 to 4 weeks", got[0])
        self.assertNotIn("every 3 days", got[0].lower())

    def test_named_unit(self):
        got = ask("How many weeks does it take?", ("How should I start running?", PLAN))
        self.assertIsNotNone(got)
        self.assertIn("8 to 10 weeks", got[0])
        self.assertEqual(q.asked_units("how many weeks does it take"), frozenset(("day", "week", "month")))
        self.assertEqual(q.asked_units("how long does it take"), frozenset())

    def test_until_and_ahead(self):
        got = ask("How many days until they sprout?", ("How do I grow basil from seed?", SEEDS))
        self.assertIsNotNone(got)
        self.assertIn("7 to 14 days", got[0])
        got = ask("How far ahead should I book?", ("Any tips for cheap flights to Spain?", TRIP))
        self.assertIsNotNone(got)
        self.assertIn("3 to 4 months", got[0])


class ScoreTest(unittest.TestCase):
    def test_clause_names_the_ask(self):
        got = ask("How much milk do I need?", ("How do I make overnight oats?", OATS))
        self.assertIsNotNone(got)
        self.assertIn("half a cup of milk", got[0])
        self.assertGreaterEqual(got[1], 0.8)


class SecondAskTest(unittest.TestCase):
    def test_two_quantity_asks_in_a_row(self):
        bot = Bot(seed=1)
        bot.respond("I'd like to make a sourdough starter at home. How do I get going?")
        first = bot.respond("How often should I feed it?")
        second = bot.respond("How many days before I can bake with it?")
        self.assertNotEqual(first.text, second.text)
        self.assertIn("days", second.text)


if __name__ == "__main__":
    unittest.main()
