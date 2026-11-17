"""Whole-word phrase tests without regexes (pybot/understanding/wordmatch.py), and the trigger
phrases of the knowledge, examples and trends modules that use them. They must give what the
phrase regexes "(?:^| )piece piece(?= |$)" gave, offsets included. All messages are invented."""

import re
import unittest

from pybot.modules import examples, knowledge, trends
from pybot.understanding.normalize import make_turn
from pybot.understanding.wordmatch import Words


def _regex(parts):
    pieces = []
    for w, how, skip in parts:
        if how == "*":
            guard = r"(?!(?:" + "|".join(map(re.escape, skip)) + r")(?= |$))" if skip else ""
            pieces.append(guard + re.escape(w) + r"[a-z0-9']*")
        else:
            pieces.append(re.escape(w) + (r"(?:'s)?" if how == "s" else ""))
    return re.compile(r"(?:^| )" + " ".join(pieces) + r"(?= |$)")


class WordsTest(unittest.TestCase):
    PHRASES = [
        [("potty", "=", ()), ("train", "*", ())],
        [("tent", "*", ("tenth", "tenths"))],
        [("type", "*", ()), ("of", "s", ()), ("dog", "*", ())],
        [("sister", "s", ())],
        [("best", "=", ()), ("way", "=", ()), ("to", "=", ())],
        [("?", "=", ())],
    ]
    TEXTS = [
        "how do i potty train my puppy",
        "we started potty training last week ?",
        "potty trained",
        "my potty ~training went badly",
        "the tenth time i pitched a tent",
        "the tenth tenths",
        "what types of dogs shed the least",
        "type of dog",
        "my sister's wedding is in june",
        "my sisters are visiting",
        "sister",
        "what is the best way to learn guitar ?",
        "best way to",
        "potty train-ing",
        "potty  train",
        " potty train",
        "",
    ]

    def test_same_as_regex(self):
        for parts in self.PHRASES:
            rx, words = _regex(parts), Words(parts)
            for text in self.TEXTS:
                m = rx.search(text)
                with self.subTest(parts=parts, text=text):
                    self.assertEqual(words.span(text), (m.start(), m.end()) if m else None)
                    self.assertEqual(words.test(" " + text + " "), m is not None)

    def test_offsets(self):
        w = Words([("tent", "*", ("tenth",))])
        text = "the tenth tent"
        self.assertEqual(w.span(text), (9, 14))
        self.assertEqual(text[w.span(text)[1]:], "")
        self.assertEqual(Words([("the", "=", ())]).span(text), (0, 3))

    def test_empty_phrase_matches_nothing(self):
        self.assertIsNone(Words([]).span("anything at all"))


class PhraseClassesTest(unittest.TestCase):
    def test_knowledge_star_and_exceptions(self):
        tent = knowledge._Phrase("tent*")
        self.assertTrue(tent.match(make_turn("Which tents are best for rainy weather?")))
        self.assertFalse(tent.match(make_turn("It's my tenth try at baking bread.")))
        train = knowledge._Phrase("crate train*")
        turn = make_turn("Is crate training cruel for a puppy?")
        self.assertTrue(train.match(turn))
        self.assertTrue(train.match(None, (turn.text, turn.padded)))
        self.assertFalse(train.match(None, ("is crate ~training cruel", " is crate ~training cruel ")))

    def test_examples_possessive_and_span(self):
        p = examples._Phrase("type* of dog*")
        self.assertTrue(p.search("what types of dogs are calm"))
        self.assertFalse(p.search("a typo of dog food"))
        sister = examples._Phrase("sister")
        text = "my sister's coffee maker broke"
        start, end = sister.span(text)
        self.assertEqual(text[start:end], " sister's")
        self.assertIsNone(examples._Phrase("*").span(text))

    def test_trends_find(self):
        p = trends._Phrase("skinny jean*")
        self.assertEqual(p.find("are skinny jeans still in"), 3)
        self.assertEqual(p.find("skinny jeans"), 0)
        self.assertEqual(p.find("skinnyjeans"), -1)
        self.assertTrue(trends._Phrase("mom").search("my mom's style"))


if __name__ == "__main__":
    unittest.main()
