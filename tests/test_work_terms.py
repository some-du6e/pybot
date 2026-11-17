"""Workplace terms (pybot/glossary/work_terms.py): pay, benefits, hiring steps, unions, meetings and
kinds of employment. Ambiguous names (union, strike, bonus, cobra, cola, contractor) answer only in a
job setting. All messages are invented."""

import unittest

from pybot import Bot
from pybot.glossary import work_terms

# Headwords can be shared ("bonus" is also a basketball term), so near misses are checked by the text.
MINE = set(t["def"][:50] for t in work_terms.TERMS)


def note(msg):
    return Bot(seed=6).respond(msg).note or ""


class WorkTermsTest(unittest.TestCase):
    CASES = [
        ("What's a sabbatical?", "glossary.def:sabbatical"),
        ("Can you explain what at-will employment means?", "glossary.def:at will employment"),
        ("What is a W-2 form?", "glossary.def:w 2"),
        ("My new client says I'll get a 1099. What is it?", "glossary.it:1099"),
        ("What is workman's comp?", "glossary.def:workers compensation"),
        ("What does a headhunter do?", "glossary.does:headhunter"),
        ("What's a sign-on bonus?", "glossary.def:signing bonus"),
        ("What is a bonus at work?", "glossary.def:bonus"),
        ("What is COBRA coverage?", "glossary.def:cobra"),
        ("Our union is talking about collective bargaining. What is that?", "glossary.it:collective bargaining"),
        ("What's a 360 review?", "glossary.def:360 review"),
        ("What are blue collar jobs?", "glossary.def:blue collar job"),
        ("What is a performance improvement plan?", "glossary.def:performance improvement plan"),
        ("What is an exit interview?", "glossary.def:exit interview"),
        ("I keep hearing the phrase glass ceiling. What does it mean?", "glossary.it:glass ceiling"),
    ]
    NEAR_MISSES = [
        "What is a cobra?",
        "What is a cola?",
        "What is a strike in bowling?",
        "What is a bonus in basketball?",
        "What is stand-up comedy?",
        "How do I ask my boss for a bonus?",
    ]

    def test_terms(self):
        for msg, want in self.CASES:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        # Other meanings keep their own entries (or none): no near miss lands on a workplace term.
        for msg in self.NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(Bot(seed=6).respond(msg).text[:50], MINE)
