"""Gadget repair (pybot/knowledge/technology/repair.py): can I fix it myself, what a screen repair
costs, repair or replace. The answer follows the device. Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _technology_only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [e for e in real() if str(e.get("id", "")).startswith("technology.")]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_TECH = _technology_only()


def route(msg):
    found = _TECH.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


class TechRepairTest(unittest.TestCase):
    def test_hits_follow_the_device(self):
        cases = [
            ("Dropped my Samsung and now the display is smashed. Could I swap it myself?", "diy_screen", "iFixit"),
            ("The glass on my iPad cracked. Is a DIY repair realistic?", "diy_screen", "tablet glass"),
            ("My Chromebook screen has lines on it. Can I replace the screen myself?", "diy_screen", "panel"),
            ("Is it difficult to replace a cracked phone screen yourself?", "diy_screen", "It's doable but fiddly"),
            ("My iPhone battery is dying fast. Could I put in a new battery myself?", "diy_battery", "glued in"),
            ("Can I swap the battery in my Dell laptop on my own?", "diy_battery", "bottom panel"),
            ("Roughly how much would it cost to repair a smashed Pixel screen?", "screen_cost", "$100 to $300"),
            ("What's the cost to fix my cracked MacBook screen?", "screen_cost", "AppleCare+"),
            ("Is it worth repairing my 6 year old laptop or should I get a new one?", "fix_or_replace", "six years"),
            ("A key fell off my laptop keyboard. How do I fix it?", "keyboard_key", "clicks"),
        ]
        for msg, entry, words in cases:
            with self.subTest(msg=msg):
                note, text = route(msg)
                self.assertTrue(note.endswith("repair." + entry), note)
                self.assertIn(words, text)

    def test_ram_upgrade_facet(self):
        from pybot.modules.devices import MODULE as DEVICES
        DEVICES.warm()
        for msg in ["Is it possible to add more RAM to my HP laptop myself?",
                    "Can I upgrade the memory in my desktop PC?"]:
            with self.subTest(msg=msg):
                found = DEVICES.propose(make_turn(msg), Context(1, {}, []))
                self.assertTrue(found and found[0].note == "computers.ram_upgrade")
        found = DEVICES.propose(make_turn("How much RAM do I need for photo editing?"), Context(1, {}, []))
        self.assertTrue(found and found[0].note == "computers.ram")

    def test_near_misses(self):
        for msg in ["Can I fix a cracked car windshield myself?",
                    "The screen door on our patio is torn. Can I fix it myself?",
                    "Can I replace my watch battery myself?",
                    "My phone screen is cracked, what should I do?",
                    "How much does it cost to fix a TV screen?",
                    "The piano has a sticky key. Can I fix it?"]:
            with self.subTest(msg=msg):
                self.assertNotIn("technology.repair.", route(msg)[0])


if __name__ == "__main__":
    unittest.main()
