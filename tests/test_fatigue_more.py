"""Causes people suspect for tiredness (pybot/knowledge/health/fatigue_more.py, task #826). Invented messages,
never dev prompts. A knowledge module that knows only these entries, as in test_focus_gate.py."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.health import fatigue_more
from pybot.modules import knowledge
from pybot.understanding.normalize import make_turn


def module_with(entries):
    k = knowledge.Knowledge()
    real = registry.knowledge_entries
    registry.knowledge_entries = lambda: list(entries)
    try:
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


class FatigueCauses(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k = module_with(fatigue_more.ENTRIES)

    def pick(self, msg):
        found = self.k.propose(make_turn(msg), Context(1, {}, []))
        return max(found, key=lambda c: c.score).note if found else ""

    def test_suspected_causes(self):
        for msg, want in [
            ("I've been exhausted for a month. Could my thyroid be off?", "health.fatigue.thyroid"),
            ("Could a B12 deficiency explain why I'm so drained?", "health.fatigue.vitamins"),
            ("I'm worn out and I've felt low for weeks. Could it be depression?", "health.fatigue.depression"),
            ("Can anxiety leave you physically exhausted?", "health.fatigue.stress"),
            ("I'm on screens nine hours a day and feel sluggish. Is screen time making me tired?",
             "health.fatigue.screens"),
            ("Since switching blood pressure meds I'm so tired. Could the tablets be the cause?",
             "health.fatigue.medication"),
            ("Why do I always feel so sluggish in winter?", "health.fatigue.winter"),
            ("Is it normal to feel tired from hay fever?", "health.fatigue.allergies"),
            ("I'm 62 and tired a lot. Is that just old age?", "health.fatigue.age"),
            ("I wake up tired every day. Could my pillow be the problem?", "health.fatigue.mattress"),
            ("I have a couple of beers every evening and wake up drained. Could the alcohol be why?",
             "health.fatigue.alcohol"),
        ]:
            self.assertEqual(self.pick(msg), want, msg)

    def test_near_misses(self):
        for msg in ["I'm tired of my stressful commute. Should I move closer to work?",
                    "My cat seems tired lately. Could it be allergies?",
                    "I'm stressed at work and worn out. How do I unwind in the evening?"]:
            self.assertEqual(self.pick(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
