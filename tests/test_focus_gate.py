"""The "focus" key of knowledge entries: groups the ask clause must match, so a context sentence
cannot pick the entry ("We want a greener home. Which plastics go in the blue bin?" skips an
eco-living primer). A bare or pointing-back ask ("Any tips?", "How should I handle it?") is about
its context and keeps the entry. Entries without "focus" behave as before. See the
modules/knowledge.py docstring and docs/calibration.md.
"""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules import knowledge
from pybot.understanding import focus
from pybot.understanding.normalize import make_turn

PRIMER = {"id": "t.green.primer", "any": ["go green", "greener home"], "answers": ["Start with energy."],
          "focus": [["green", "greener", "eco", "energy", "waste"]]}
PLAIN = {"id": "t.green.plain", "any": ["go green", "greener home"], "answers": ["Start with energy."]}


def module_with(*entries):
    """A knowledge module that knows only `entries`."""
    k = knowledge.Knowledge()
    real = registry.knowledge_entries
    registry.knowledge_entries = lambda: list(entries)
    try:
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


def pick(k, msg):
    found = k.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class FocusGateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gated = module_with(PRIMER)
        cls.plain = module_with(PLAIN)

    def test_ask_about_something_else_skips_the_entry(self):
        for msg in ["I want to go green at home. Which plastics go in the blue bin?",
                    "We're trying to go green. How often should I run my dishwasher?",
                    "We want a greener home. Can I paint over wallpaper?"]:
            self.assertEqual(pick(self.gated, msg), "", msg)
            self.assertEqual(pick(self.plain, msg), "t.green.plain", msg)

    def test_ask_about_the_goal_keeps_the_entry(self):
        for msg in ["How do I go green at home?",                               # one clause: the whole message
                    "I want to go green at home. Any tips?",                    # bare ask: about the context
                    "I want to go green at home. Where do we start?",
                    "We want to go green. How should we approach it?",          # points back
                    "I want to go green. How do I cut our energy use?",         # names a focus word
                    "We want a greener home. What creates the most waste?"]:
            self.assertEqual(pick(self.gated, msg), "t.green.primer", msg)

    def test_every_group_must_match_the_ask(self):
        e = knowledge._Entry({"id": "t.two", "any": ["go green"], "answers": ["x"],
                              "focus": [["energy", "power"], ["home", "house"]]})

        def asked(msg):
            t = make_turn(msg)
            return knowledge._asked(e, t, None, frozenset(t.text.split(" ")), focus.own_subject(t))

        self.assertTrue(asked("I want to go green. How do I use less energy in my house?"))
        self.assertFalse(asked("I want to go green at home. How do I use less energy in my car?"))
        self.assertTrue(asked("I want to go green at home and save energy. Any tips?"))

    def test_points_back(self):
        back = ["My kids fight all the time. How do I handle this?",
                "My kids fight all the time. How should I respond?",
                "My son is being bullied. Should I be worried?",
                "My kids fight all the time. Is it my fault?",
                "I read that owls can turn their heads all the way around. Is that true?"]
        new = ["My kids fight all the time. How do I plan a birthday party?",
               "My house is a mess. How do I get rid of fruit flies?"]
        for msg in back:
            ask = focus.own_subject(make_turn(msg))
            self.assertTrue(ask is None or ask.points_back(), msg)
        for msg in new:
            ask = focus.own_subject(make_turn(msg))
            self.assertTrue(ask is not None and not ask.points_back(), msg)

    def test_no_focus_key_means_no_gate(self):
        self.assertEqual(knowledge._Entry(PLAIN).focus, [])


if __name__ == "__main__":
    unittest.main()
