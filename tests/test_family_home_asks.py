"""Everyday family asks in knowledge/family/home_asks.py, plus parents who can't agree on strictness. Uses the knowledge module directly (a full Bot takes over 120 s under
load). Invented messages, never dev prompts."""

import unittest

from pybot.core.types import Context
from pybot.modules.knowledge import MODULE
from pybot.understanding.normalize import make_turn


def answer(msg):
    found = MODULE.propose(make_turn(msg), Context(3, {}, []))
    return found[0] if found else None


def note(msg):
    found = answer(msg)
    return found.note if found else ""


class HomeAsksTest(unittest.TestCase):
    def test_routes(self):
        for msg, want in [
            ("My 6 year old says sorry but clearly doesn't mean it. How do I teach a real apology?",
             "family.parenting.sincere_apology"),
            ("My 15 year old never does chores unless I nag. What works?", "family.parenting.teen_chores"),
            ("My mother in law offered to babysit our baby two days a week. What should we discuss first?",
             "family.grandparents.childcare_setup"),
            ("My mom retired in June and seems so bored and lost. How can I help her?", "family.parents.retired"),
            ("My parents never say I love you or talk about feelings. How do I open up to them?",
             "family.feelings.open_up"),
            ("My husband and I can not agree on how strict to be with our son. Any advice?",
             "family.parenting.disagree"),
            ("Snow day tomorrow and my two boys will be bouncing off the walls. How do I keep them busy?",
             "family.kids.indoor_day"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        for msg, bad in [
            ("How do I apologize to my kids after I lost my temper?", "family.parenting.sincere_apology"),
            ("How much should I save for retirement?", "family.parents.retired"),
            ("Our nanny ignores our rules. What should we do?", "family.grandparents.childcare_setup"),
            ("My sister wants to open up a bakery with our parents' help. Where do we start?",
             "family.feelings.open_up"),
            ("How can my teenager help out a friend who seems sad?", "family.parenting.teen_chores"),
            ("What should my kids wear to school on a rainy day?", "family.kids.indoor_day"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), bad)

    def test_lifted_over_other_modules(self):
        # pet_species answers cat training at 0.65 and the occasions Christmas cell scores 0.72
        found = answer("Our kitten keeps scratching the sofa. Can I train him out of it?")
        self.assertEqual(found.note, "pets.cats.scratching_furniture")
        self.assertGreater(found.score, 0.65)
        found = answer("My aunt sends a handmade ornament every Christmas. How can I start a gift tradition like "
                       "hers for my nieces?")
        self.assertEqual(found.note, "family.traditions.start_new")
        self.assertGreater(found.score, 0.72)

    def test_cousin_note(self):
        from pybot.modules.family_relations import relation
        text = make_turn("What is my cousin's daughter to me?").text
        self.assertIn("first cousin once removed", relation(text))
        self.assertIn("just say cousin", relation(text))

    def test_wording(self):
        self.assertIn(" him", answer("My dad just retired and he's lonely. What can we do together?").text)
        self.assertIn("the baby", answer("My parents want to watch our newborn twice a week. What should we "
                                         "talk about before they start?").text)


if __name__ == "__main__":
    unittest.main()
