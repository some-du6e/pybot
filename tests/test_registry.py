import unittest

from pybot.core import registry
from pybot.core.bot import warm
from pybot.modules.knowledge import MODULE as KNOWLEDGE, _Entry
from pybot.understanding.normalize import make_turn


class RegistryTest(unittest.TestCase):
    def test_finds_nested_knowledge(self):
        names = registry._names("pybot.knowledge")
        self.assertTrue(any(n.startswith("pybot.knowledge.") for n in names))
        self.assertEqual(names, sorted(names))

    def test_warm_builds_index(self):
        warm()
        self.assertIsNotNone(KNOWLEDGE._entries)

    def test_weight_is_clamped(self):
        e = _Entry({"any": ["x"], "answers": ["y"], "weight": 5})
        self.assertEqual(e.weight, 0.2)

    def test_rare_word_index(self):
        warm()
        # "how" is common in triggers but must not make every entry a candidate
        found = KNOWLEDGE._candidates(make_turn("how"))
        self.assertLess(len(found), max(1, len(KNOWLEDGE._entries)))


if __name__ == "__main__":
    unittest.main()
