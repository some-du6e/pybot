"""Family situations with the user's own context (pybot/knowledge/family/situations.py) and the
"without a fight" sense row. All messages are invented, not eval prompts."""

import unittest

from pybot import Bot


def respond(msg):
    return Bot(seed=5).respond(msg)


def note(msg):
    return respond(msg).note or ""


class FamilySituationsTest(unittest.TestCase):
    def test_routes(self):
        cases = [
            ("My mom keeps pressuring me about my grades and I'm burned out. How do I tell her?",
             "family.communication.parent_pressure"),
            ("My dad expects straight A's and gets mad at anything less. How do I talk to him?",
             "family.communication.parent_pressure"),
            ("My sister goes quiet for days after every argument while I want to talk it out. Any advice?",
             "family.siblings.conflict_styles"),
            ("My mom shuts down whenever we disagree. How can we communicate better?",
             "family.siblings.conflict_styles"),
        ]
        for msg, want in cases:
            self.assertEqual(note(msg), want, msg)

    def test_near_misses(self):
        cases = [
            "My computer keeps shutting down when my brother plays games on it.",
            "My kids feel peer pressure to vape. How do I talk to them?",
            "My boss pressures me to work weekends. What should I do?",
            "My husband shuts down whenever we argue. What should I do?",
        ]
        for msg in cases:
            self.assertNotIn(note(msg), ("family.siblings.conflict_styles", "family.communication.parent_pressure"),
                             msg)

    def test_without_a_fight(self):
        self.assertEqual(note("My kids only eat pasta. How do I get them to try vegetables without a fight?"),
                         "family.parenting.picky_eaters")
        self.assertEqual(note("My kids fight constantly over the TV remote. Help!"), "family.siblings.fighting")


if __name__ == "__main__":
    unittest.main()
