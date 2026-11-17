"""The objective of a game (pybot/knowledge/sports/objectives.py) and penalty names with a head noun
("a tripping penalty", "a traveling violation") answered from the glossary."""

import unittest

from pybot import Bot


def respond(msg):
    return Bot(seed=3).respond(msg)


class ObjectiveTest(unittest.TestCase):
    def test_objective_asks(self):
        for msg, want in [
            ("We're signing my daughter up for basketball. What's the main aim of the game there?",
             "basketball.objective"),
            ("What exactly is the aim of soccer?", "soccer.objective"),
            ("My nephew plays ice hockey now. What's the point of the game?", "hockey.objective"),
            ("I put curling on TV last night. What are they trying to do?", "curling.objective"),
            ("What's the main goal in golf?", "golf.objective"),
            ("Just started watching rugby. What's the objective?", "rugby.objective"),
            ("What is the basic idea of baseball?", "baseball.objective"),
            ("Could you explain the object of the game in volleyball?", "volleyball.objective"),
        ]:
            c = respond(msg)
            self.assertEqual((c.module, c.note), ("sports", want), msg)

    def test_sport_without_cell_uses_rules(self):
        c = respond("What's the objective in hurling?")
        self.assertEqual(c.note, "hurling.objective")
        self.assertIn("15 a side", c.text)

    def test_near_misses(self):
        # A rule or a position is not the whole game's objective.
        for msg in ["What's the point of the offside rule in soccer?",
                    "What's the goal of a midfielder in soccer?"]:
            self.assertNotIn("objective", respond(msg).note, msg)


class PenaltyNameTest(unittest.TestCase):
    def test_head_noun_dropped(self):
        for msg, want in [
            ("The ref keeps calling hooking. What is a hooking penalty in the NHL?", "hooking"),
            ("What is a tripping penalty in hockey?", "tripping"),
            ("What's a traveling violation in basketball?", "traveling"),
            ("What's a roughing penalty in the NHL?", "roughing"),
        ]:
            c = respond(msg)
            self.assertEqual(c.module, "glossary", msg)
            self.assertTrue(c.note.endswith(":" + want), (msg, c.note))


if __name__ == "__main__":
    unittest.main()
