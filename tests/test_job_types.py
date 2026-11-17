"""'Types of X jobs' asks reach the field's list row (pybot/knowledge/work/job_fields.py LIST_ASK), and
asks about the field's other topics stay off it. All messages are invented."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=2).respond(msg).note


class JobTypesTest(unittest.TestCase):
    CASES = [
        ("Can you give me some info on the different kinds of factory jobs?", "work.jobs.manufacturing_list"),
        ("I'd like some information on hospitality jobs.", "work.jobs.hospitality_list"),
        ("I'm curious about the different kinds of government jobs.", "work.jobs.government_list"),
        ("Can you tell me about the different types of IT jobs?", "work.jobs.tech_list"),
    ]
    NEAR_MISSES = [
        "What types of materials are used in manufacturing?",
        "Tell me about the history of manufacturing.",
        "What kinds of stores are in the mall?",
    ]

    def test_cases(self):
        for msg, want in self.CASES:
            self.assertEqual(note(msg), want, msg)

    def test_near_misses(self):
        for msg in self.NEAR_MISSES:
            self.assertFalse(note(msg).startswith("work.jobs."), msg)


if __name__ == "__main__":
    unittest.main()
