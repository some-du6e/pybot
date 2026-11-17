"""Language pairs (pybot/compare/languages.py): which language to learn and how two differ, with
the nationality-word senses (food, dogs, wine) kept out. All messages are invented."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=2).respond(msg).note or ""


class LanguagePairsTest(unittest.TestCase):
    def test_pairs(self):
        cases = [
            ("I can't choose between German and Spanish for next year. Any advice?", "lang.spanish_german"),
            ("Is German easier than French for an English speaker?", "lang.french_german"),
            ("I'm torn between Spanish and Italian for my semester abroad.", "lang.spanish_italian"),
            ("Are Spanish and Portuguese very different?", "lang.spanish_portuguese"),
            ("K-pop or J-pop fan here: should I study Korean or Japanese?", "lang.japanese_korean"),
            ("Is Chinese harder to learn than Japanese?", "lang.japanese_chinese"),
            ("Korean vs Mandarin for a beginner?", "lang.korean_chinese"),
            ("Do people in Hong Kong speak Cantonese or Mandarin, and how are they different?",
             "lang.mandarin_cantonese"),
            ("How similar are Dutch and German?", "lang.german_dutch"),
            ("How different are Spanish and Portuguese, really?", "lang.spanish_portuguese"),
            ("Is Korean harder to learn than Japanese?", "lang.japanese_korean"),
            ("Brazilian Portuguese vs European Portuguese: which should I learn?",
             "lang.european_brazilian_portuguese"),
        ]
        for msg, want in cases:
            self.assertEqual(note(msg), want, msg)

    def test_other_senses_stay_out(self):
        for msg in ["Which is healthier, Japanese or Chinese cuisine?",
                    "Is a French bulldog or a German shepherd better with kids?",
                    "Spanish or French wine for a steak dinner?",
                    "Who won more often, the French or the Spanish football team?"]:
            self.assertFalse(note(msg).startswith("lang."), msg)


if __name__ == "__main__":
    unittest.main()
