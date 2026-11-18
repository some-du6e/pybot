"""A term asked about at or before a game gets its definition (tasks #808, #847).

"I'm going to my first hockey game. What is icing?" used to get the spectator tips, and "What's a
technical foul?" the basketball rules overview, both at 0.80 over the glossary's 0.78. The sports
module now steps aside when the glossary defines the term the ask names. Messages are invented.
"""

import unittest

from pybot import Bot
from pybot.core.bot import warm


def reply(msg):
    warm()
    return Bot(seed=0).respond(msg)


class TermAsksTest(unittest.TestCase):
    def test_terms_after_a_game_context_get_the_definition(self):
        for msg, term in (
                ("We're taking the kids to a hockey game on Friday. What is icing?", "icing"),
                ("I'm going to my first baseball game next month. What does RBI mean?", "rbi"),
                ("My brother is taking me to a soccer match. What does offside mean?", "offside"),
                ("I'm watching my nephew's basketball game tonight. What's a technical foul?", "technical foul"),
                ("We have tickets to see the Rangers play. What is a power play?", "power play"),
                ("What is a technical foul in basketball?", "technical foul")):
            c = reply(msg)
            self.assertEqual(c.module, "glossary", msg)
            self.assertIn(term, c.note, msg)

    def test_other_sports_asks_keep_their_cells(self):
        for msg in ("I'm going to my first hockey game. Any tips?",
                    "What are the rules of basketball?",
                    "I'm going to a baseball game. What is a good glove?"):
            self.assertEqual(reply(msg).module, "sports", msg)

    def test_named_athlete_keeps_the_bio(self):
        self.assertEqual(reply("What is Serena Williams known for?").module, "sports")


if __name__ == "__main__":
    unittest.main()
