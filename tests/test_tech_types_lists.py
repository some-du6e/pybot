"""Kinds of things in computing (pybot/knowledge/lists/tech_types.py): computers, parts, app stores,
software, networks, storage, cables, AI. Every message here is invented for the test."""

import unittest

from pybot.core import bot as core_bot
from pybot.modules.examples import MODULE
from pybot.understanding.normalize import make_turn

HITS = [
    ("What are the most common kinds of computers?", "tech.computer_types"),
    ("what are the different categories of computers", "tech.computer_types"),
    ("It's for my son's homework: what are the parts of a computer?", "tech.computer_parts"),
    ("I need some apps. Which app stores are there besides Google Play?", "tech.app_stores"),
    ("What are the main kinds of software?", "tech.software_types"),
    ("What are some types of computer networks used in offices?", "tech.network_types"),
    ("We're moving to the countryside. What kinds of internet connections can we get?", "tech.internet_connections"),
    ("What kinds of storage devices are used for backups?", "tech.storage_devices"),
    ("What types of RAM are there?", "tech.memory_types"),
    ("What are some common cyber threats for small businesses?", "tech.cyber_attacks"),
    ("Can you give me examples of output devices?", "tech.output_devices"),
    ("What are some examples of input and output devices?", "tech.input_output_devices"),
    ("What kinds of charging cables are there for phones?", "tech.cables"),
    ("What are the main branches of AI?", "tech.ai_types"),
    ("What are some examples of AI in daily life?", "tech.ai_examples"),
    ("What different kinds of websites exist?", "tech.website_types"),
    ("What kinds of robots are used today?", "tech.robot_types"),
    ("What kinds of computer mice are good for wrist pain?", "tech.mouse_types"),
]

MISSES = [
    "What kinds of mice live in houses?",
    "What are some good storage ideas for a small closet?",
    "What are the best social networks?",
    "What types of chargers do electric cars use?",
    "What are some good robot toys for kids?",
    "What are the different types of memory in the brain?",
    "What are some good kitchen hacks?",
]


class TechTypesListsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        core_bot.warm()

    def row(self, msg):
        found = MODULE.match(make_turn(msg))
        return found[0].id if found else None

    def test_hits(self):
        for msg, row_id in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(self.row(msg), row_id)

    def test_misses_stay_out_of_these_rows(self):
        mine = set(row_id for _, row_id in HITS)
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(self.row(msg), mine)


if __name__ == "__main__":
    unittest.main()
