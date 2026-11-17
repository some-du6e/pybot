"""Parent and kin asks in knowledge/family/parent_asks.py, and picky-eater asks that say "without a fight".
Uses the knowledge module directly (a full Bot takes over 120 s under load). Invented messages, never dev
prompts."""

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


class ParentAsksTest(unittest.TestCase):
    def test_routes(self):
        for msg, want in [
            ("Is the twin who was born first considered the oldest?", "family.kin.twins_older"),
            ("My brother and I are twins and he came out ten minutes after me. Am I the big sister?",
             "family.kin.twins_older"),
            ("My uncle got married last year. Is his wife considered my aunt?", "family.kin.by_marriage"),
            ("My dad and his new wife just had a baby boy. Is he my half brother or stepbrother?",
             "family.kin.parent_new_baby"),
            ("What's a reasonable curfew for a 15 year old?", "family.parenting.curfew"),
            ("My daughter keeps staying out late with her friends. How do I get her home on time?",
             "family.parenting.curfew"),
            ("How do I stop yelling at my kids when I get frustrated?", "family.parenting.stop_yelling"),
            ("My wife says I never listen to her. How do I get better?", "family.communication.feel_heard"),
            ("My in-laws babysit our kids on Fridays and give them way too much candy. How do I talk to them?",
             "family.grandparents.minding_rules"),
            ("My toddler is so picky. How do I get him to try new meals without a fight?",
             "family.parenting.picky_eaters"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        for msg, bad in [
            ("My older twin brother always bosses me around. How do I get him to back off?", "family.kin.twins_older"),
            ("My mom yells at me all the time. How do I get her to stop?", "family.parenting.stop_yelling"),
            ("How do I get my kids to bed without a fight?", "family.siblings.fighting"),
            ("We're expecting twins in May. Which one will be older?", "family.kin.twins_older"),
        ]:
            with self.subTest(msg=msg):
                self.assertNotEqual(note(msg), bad)

    def test_wording(self):
        self.assertIn("half-sister", answer("My mom and stepdad had a baby girl. Is she my stepsister?").text)
        self.assertIn("uncle", answer("My aunt married a guy last spring. What should I call her husband, "
                                      "is he my uncle?").text)
        self.assertIn("p.m.", answer("How late should my 16 year old be allowed out? What's a fair curfew?").text)


if __name__ == "__main__":
    unittest.main()
