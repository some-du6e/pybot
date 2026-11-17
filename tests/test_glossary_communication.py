"""Glossary terms for language technology, kinds of communication, community life and culture
(pybot/glossary/communication_community.py), and "the main goal/aim/objective of X" asks."""

import unittest

from pybot.core.types import Context
from pybot.modules.glossary import MODULE as GLOSSARY
from pybot.understanding.normalize import make_turn


def note(msg):
    """The glossary's own answer, as "glossary:<note>", or "" when it stays quiet."""
    found = GLOSSARY.propose(make_turn(msg), Context(1, {}, []))
    return "glossary:" + found[0].note if found else ""


class CommunicationTerms(unittest.TestCase):
    def test_definition_asks(self):
        for msg, term in [
            ("what does NLP stand for", "natural language processing"),
            ("Can you tell me what natural language processing is?", "natural language processing"),
            ("what is voice recognition", "speech recognition"),
            ("What's text to speech?", "text to speech"),
            ("define machine translation", "machine translation"),
            ("what is digital communication in simple terms", "digital communication"),
            ("What is electronic communication?", "digital communication"),
            ("What does mass communication mean?", "mass communication"),
            ("what's intrapersonal communication", "intrapersonal communication"),
            ("What is meant by visual communication?", "visual communication"),
            ("what is telecommunications", "telecommunication"),
            ("What does civic duty mean?", "civic duty"),
            ("What is community service?", "community service"),
            ("what's a rec center", "community center"),
            ("What is local government?", "local government"),
            ("What exactly is a not for profit?", "nonprofit"),
            ("What is an ethnic group?", "ethnicity"),
            ("What does cultural identity mean?", "cultural identity"),
            ("what is a cultural exchange program", "cultural exchange"),
            ("What is a taboo?", "taboo"),
            ("What are cultural norms?", "social norm"),
            ("what is a ritual", "ritual"),
            ("What's an emoticon?", "emoticon"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg).split(":", 2)[-1], term)

    def test_after_a_sentence_naming_the_term(self):
        for msg, term in [
            ("Our class is talking about diversity in our community. What does it mean?", "community diversity"),
            ("My teacher mentioned digital communication today. What is it?", "digital communication"),
            ("I keep hearing about civic engagement. What is that?", "civic engagement"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "glossary:glossary.it:" + term)

    def test_goal_aim_and_objective_ask_what_it_is_for(self):
        for msg, term in [
            ("What is the main goal of NLP?", "natural language processing"),
            ("what's the goal of speech recognition", "speech recognition"),
            ("What is the overall aim of natural language processing?", "natural language processing"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "glossary:glossary.use:" + term)
        self.assertEqual(note("What is the objective of community service?"),
                         "glossary:glossary.does:community service")

    def test_near_misses_stay_quiet(self):
        for msg in [
            "What is diversity in the rainforest?",
            "What is the goal of my diet this month?",
            "Where can I find a community center near me?",
            "How do I get better at texting my friends back?",
            "What's the best translation app for travel?",
        ]:
            with self.subTest(msg=msg):
                self.assertNotIn("community diversity", note(msg))
                self.assertNotIn("community center", note(msg))
                self.assertNotIn("glossary.def:texting", note(msg))
                self.assertNotIn("machine translation", note(msg))


if __name__ == "__main__":
    unittest.main()
