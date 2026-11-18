"""Asks for an example of a concept mid-conversation (pybot/modules/example_of.py, task #754): the
reply names an example first and says why it fits; "another example" skips the ones already
given; a bare "Can you give me an example?" takes the concept from an earlier concept question.
Wrong senses ("a solution to traffic", "an allergic reaction") and first turns are left alone."""

import unittest

from pybot.core.types import Context
from pybot.modules.example_of import MODULE, compose, concept
from pybot.understanding.normalize import make_turn, normalize


def reply(history, msg):
    got = MODULE.propose(make_turn(msg), Context(5, {}, list(history)))
    return got[0].text if got else ""


class ConceptTest(unittest.TestCase):
    def row(self, text):
        found = concept(" " + normalize(text) + " ")
        return found[0] if found else None

    def test_picks_the_most_specific_row(self):
        self.assertEqual(self.row("a behavioral adaptation in desert animals"), "life.adaptation.behavioral")
        self.assertEqual(self.row("an adaptation that helps arctic animals"), "life.adaptation.physical")
        self.assertEqual(self.row("a noun and a verb working together"), "lang.noun_verb")
        self.assertEqual(self.row("an igneous rock you can find at a beach"), "earth.igneous")

    def test_wrong_senses_are_left_out(self):
        for text in ("a solution to traffic jams", "an allergic reaction to peanuts", "a personality trait employers want",
                     "a greenhouse gas from farms", "a famous orchestra conductor", "prime time television"):
            self.assertIsNone(self.row(text), text)


class ComposeTest(unittest.TestCase):
    rows = [("granite", "Granite is one."), ("basalt", "Basalt is another."), ("pumice", "pumice, which floats")]

    def test_skips_examples_already_named(self):
        self.assertEqual(compose(self.rows, " we talked about granite ", False, True),
                         "Basalt is another. Another one is pumice, which floats.")

    def test_plain_ask_falls_back_to_the_first_example(self):
        said = " granite and basalt and pumice "
        self.assertTrue(compose(self.rows, said, False, False).startswith("Granite is one."))
        self.assertEqual(compose(self.rows, said, False, True), "")


class ModuleTest(unittest.TestCase):
    def test_example_follow_ups(self):
        got = reply([("Why do some animals hide so well?", "They blend in.")],
                    "Cool! Could you give me an example of camouflage?")
        self.assertIn("chameleon", got.lower())
        got = reply([("What does a mnemonic do?", "It helps you remember.")],
                    "Nice. Any examples of mnemonics for the planets or the rainbow?")
        self.assertTrue(got, "mnemonic")
        got = reply([("What's a simile?", "\"As busy as a bee\" is a classic simile.")],
                    "Got it. Can you give me another example?")
        self.assertTrue(got and "busy as a bee" not in got, got)

    def test_left_alone(self):
        self.assertEqual(reply([], "What is an example of a metaphor?"), "")
        self.assertEqual(reply([("Help me plan a party.", "Sure.")], "Can you give me an example?"), "")
        self.assertEqual(reply([("What is a lever?", "A bar on a pivot.")], "What's an example of how to use one?"), "")
        self.assertEqual(reply([("Any tips for my commute?", "Leave early.")], "What's an example of a good podcast?"), "")


if __name__ == "__main__":
    unittest.main()
