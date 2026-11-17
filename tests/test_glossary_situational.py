"""Glossary (task #57): "I'm wondering what X is" is a definition ask like "I was wondering", and "What's
the etiquette?" after a context sentence asks for that place's manners, so the definition of etiquette
only backs up answers that know the place."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class GlossarySituationalTest(unittest.TestCase):
    def test_wondering_what_x_is_gets_the_definition(self):
        rows = [
            ("I'm wondering what an HOV lane is.", "glossary.def:hov lane"),
            ("I'm wondering what a roundabout is.", "glossary.def:roundabout"),
            ("I've been wondering what photosynthesis is.", "glossary.def:photosynthesis"),
            ("Just curious what a toll road is.", "glossary.def:toll road"),
        ]
        bad = [(m, ask(m).note) for m, want in rows if ask(m).note != want]
        self.assertFalse(bad, bad)

    def test_the_etiquette_yields_to_the_place(self):
        rows = [
            ("I'm riding the bus every day now. What's the etiquette?", "bus.etiquette"),
            ("I'm carpooling with coworkers. What's the etiquette?", "carpool.etiquette"),
            ("I'm taking the subway in Tokyo for the first time. What's the etiquette?", "subway.etiquette"),
        ]
        bad = [(m, ask(m).note) for m, want in rows if ask(m).note != want]
        self.assertFalse(bad, bad)

    def test_etiquette_itself_is_still_defined(self):
        for msg in ("What is etiquette?", "What does etiquette mean?"):
            self.assertEqual(ask(msg).note, "glossary.def:etiquette", msg)
        # With nothing that knows the place, the definition still answers.
        self.assertEqual(ask("I'm going to a funeral. What's the etiquette?").module, "glossary")


if __name__ == "__main__":
    unittest.main()
