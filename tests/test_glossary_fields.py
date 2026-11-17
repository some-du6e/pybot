"""Glossary: a trailing "in Y" that only names the term's own field still gets the definition
("What does a point guard do in basketball?"); one that changes the question does not."""

import unittest

from pybot import Bot


class GlossaryFieldTest(unittest.TestCase):
    def note(self, msg):
        c = Bot(seed=2).respond(msg)
        return c.module + ":" + c.note

    def test_field_qualifier(self):
        for msg, note in [
            ("What does a point guard do in basketball?", "glossary:glossary.does:point guard"),
            ("How does a tiebreak work in tennis?", "glossary:glossary.explain:tiebreak"),
            ("What does a libero do in volleyball?", "glossary:glossary.does:libero"),
            ("How does a power play work in hockey?", "glossary:glossary.explain:power play"),
            ("What does a coxswain do in rowing?", "glossary:glossary.does:coxswain"),
            ("What does the heart do in the human body?", "glossary:glossary.does:heart"),
            ("I'm new to soccer. What does a center back do?", "glossary:glossary.does:center back"),
            ("What does the setter do in volleyball?", "glossary:glossary.does:setter"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(self.note(msg), note)

    def test_other_qualifiers_change_the_question(self):
        for msg, bad in [
            ("How does a heat pump work in a tiny studio apartment?", "glossary:glossary.explain:heat pump"),
            ("What does a point guard do in his free time?", "glossary:glossary.does:point guard"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(self.note(msg), bad)

    def test_new_position_terms(self):
        for msg, note in [
            ("What is a wicketkeeper in cricket?", "glossary:glossary.def:wicketkeeper"),
            ("What's a fly half in rugby?", "glossary:glossary.def:fly half"),
            ("What is a cornerback?", "glossary:glossary.def:cornerback"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(self.note(msg), note)


if __name__ == "__main__":
    unittest.main()
