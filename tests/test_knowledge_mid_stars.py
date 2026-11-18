"""A * on any word of a knowledge trigger is a stem (task #785): "type* of" used to normalize to
"type of" and never match "types of". All messages are invented."""

import unittest
from unittest import mock

from pybot.core.types import Context
from pybot.modules import knowledge
from pybot.understanding import focus
from pybot.understanding.normalize import make_turn


def _matches(phrase, message):
    return knowledge._Phrase(phrase).match(make_turn(message))


class MidStarPhraseTest(unittest.TestCase):
    def test_star_on_a_middle_word(self):
        self.assertTrue(_matches("type* of dog*", "What types of dogs are calm around toddlers?"))
        self.assertTrue(_matches("type* of dog*", "which type of dog sheds least"))
        self.assertFalse(_matches("type* of dog*", "I made a typo of dog food on the list"))
        self.assertTrue(_matches("time pass* differently", "Why does time passes differently in space?"))
        self.assertTrue(_matches("vacation* for teens", "Any good vacations for teens who hate hiking?"))
        self.assertFalse(_matches("vacation* for teens", "vacations for toddlers"))

    def test_middle_stem_keeps_its_exceptions(self):
        self.assertTrue(_matches("tent* pole*", "one of my tent poles snapped"))
        self.assertFalse(_matches("tent* pole*", "it was the tenth pole we put up"))

    def test_words_and_stems(self):
        p = knowledge._Phrase("type* of dog*")
        self.assertEqual((p.text, p.stars), ("type of dog", (True, False, True)))
        self.assertEqual((p.fixed_words(), p.stems()), (["of"], ["type", "dog"]))
        train = knowledge._Phrase("crate train*")
        self.assertEqual((train.fixed_words(), train.stems()), (["crate"], ["train"]))
        self.assertEqual(knowledge._Phrase("dog").word, "dog")
        self.assertIsNone(knowledge._Phrase("dog*").word)

    def test_contraction_inside_a_phrase(self):
        p = knowledge._Phrase("do not want* to")
        self.assertEqual(p.stars, (False, False, True, False))
        self.assertTrue(p.match(make_turn("My kid don't wants to read, help")))


class MidStarIndexTest(unittest.TestCase):
    ENTRIES = [
        {"id": "t.habitat", "any": ["destroy* habitat*"], "answers": ["habitat answer"]},
        {"id": "t.party", "any": ["celebrat* their"], "answers": ["party answer"]},
    ]

    def _answer(self, message):
        k = knowledge.Knowledge()
        with mock.patch.object(knowledge.registry, "knowledge_entries", return_value=self.ENTRIES):
            k.warm()
        found = k.propose(make_turn(message), Context(1, {}, []))
        return found[0].note if found else None

    def test_all_stem_phrase_is_reached(self):
        self.assertEqual(self._answer("Why are people destroying habitats in the rainforest?"), "t.habitat")

    def test_stem_beats_a_common_word_as_key(self):
        k = knowledge.Knowledge()
        with mock.patch.object(knowledge.registry, "knowledge_entries", return_value=self.ENTRIES):
            k.warm()
        self.assertNotIn("their", k._exact)
        self.assertIn("celebrat", k._prefix)
        self.assertEqual(self._answer("How do teams celebrate their wins?"), "t.party")


class AskNamesTest(unittest.TestCase):
    def test_per_word_flags(self):
        ask = focus.Ask("what types of kites fly best", {"type", "kite", "fly", "best"})
        self.assertTrue(ask.names(["type", "of"], (True, False)))
        self.assertTrue(ask.names(["kit", "of"], (True, False)))
        self.assertFalse(ask.names(["kit", "of"], (False, False)))
        self.assertTrue(ask.names(["kit"], star=True))


if __name__ == "__main__":
    unittest.main()
