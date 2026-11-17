"""Word origins (pybot/modules/word_origins.py): asks about where a word comes from, and asks about
where the thing itself comes from, which stay with other modules."""

import unittest

from pybot.core.types import Context
from pybot.knowledge.school import word_origins as data
from pybot.modules.word_origins import MODULE
from pybot.understanding.normalize import make_turn


def note(msg):
    found = MODULE.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class WordOrigins(unittest.TestCase):
    def test_origin_asks(self):
        for msg, word in [
            ("where did the word disaster come from", "disaster"),
            ("What's the origin of the word 'alphabet'?", "alphabet"),
            ("Can you tell me the etymology of shampoo?", "shampoo"),
            ("What language does pajamas come from?", "pajamas"),
            ("Which language is the word tycoon from?", "tycoon"),
            ("Who came up with the word podcast?", "podcast"),
            ("How did the cardigan get its name?", "cardigan"),
            ("Why do we call it a sandwich?", "sandwich"),
            ("Why is a cappuccino called a cappuccino?", "cappuccino"),
            ("What did the word silly originally mean?", "silly"),
            ("Who are sideburns named after?", "sideburns"),
            ("Is the saxophone named after a person?", "saxophone"),
            ("What does radar stand for?", "radar"),
            ("Where does the name Thursday come from?", "thursday"),
            ("Is it true that the word muscle comes from mouse?", "muscle"),
            ("Where do the names of the months come from?", "months"),
            ("Why are kangaroos called kangaroos?", "kangaroo"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "origin:" + word)

    def test_word_named_in_an_earlier_sentence(self):
        self.assertEqual(note('My daughter keeps saying "okay" to everything. Where did that word come from?'),
                         "origin:ok")
        self.assertEqual(note("We read about a typhoon in class today. Where does that word come from?"),
                         "origin:typhoon")
        # A common word that was not quoted is not taken from the context.
        self.assertEqual(note("I'll see you in March. Where does that word come from?"), "")

    def test_asks_about_the_thing_stay_quiet(self):
        for msg in [
            "Where does coffee come from?",
            "Where do kangaroos live?",
            "Why is the hamburger so popular in America?",
            "What does OK mean in a text?",
            "Where does the word zorbleflax come from?",
            "Why are hurricanes called different names in different places?",
            "What language do people speak in Japan?",
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "")

    def test_the_word_outranks_the_food_origin(self):
        # Knowledge entries cap at 0.92, so "the word chocolate" beats the food-origin entry, while a plain
        # "where does chocolate come from" gets nothing here and stays with food.
        found = MODULE.propose(make_turn("Where does the word chocolate come from?"), Context(1, {}, []))
        self.assertEqual(found[0].note, "origin:chocolate")
        self.assertGreater(found[0].score, 0.92)
        self.assertEqual(note("Where does chocolate come from?"), "")

    def test_table_is_well_formed(self):
        for k, v in data.ALIASES.items():
            self.assertIn(v, data.ORIGINS, k)
        for k, text in data.ORIGINS.items():
            self.assertEqual(k, k.lower())
            self.assertLess(len(text), 400, k)


if __name__ == "__main__":
    unittest.main()
