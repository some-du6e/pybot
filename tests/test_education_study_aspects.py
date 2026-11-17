"""Study-skill aspect rows (knowledge/education/study_aspects.py): invented asks about one part of a
named method or a study habit reach their row, and look-alike messages from other areas do not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _aspects_only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [e for e in real() if str(e.get("id", "")).startswith("education.aspect.")]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _aspects_only()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


HITS = [
    ("What exactly happens in the recite part of SQ3R?", "education.aspect.sq3r_steps", "Recite"),
    ("Is SQ3R too slow to use for every chapter?", "education.aspect.sq3r_steps", "saves time"),
    ("Can you walk me through how to use SQ3R?", "education.aspect.sq3r_steps", "Survey"),
    ("What am I supposed to put in the cue column of my Cornell notes?", "education.aspect.cornell_parts", "cue"),
    ("How long should the summary at the bottom of Cornell notes be?", "education.aspect.cornell_parts", "summary"),
    ("Why is elaborative rehearsal better than rote memorizing?", "education.aspect.elaborative_rehearsal", None),
    ("I highlight way too much of my chemistry textbook. How do I pick what to mark?",
     "education.aspect.highlighting", None),
    ("Is skimming my history chapters good enough before a quiz?", "education.aspect.skimming", None),
    ("What should I do on my study breaks so I don't end up on my phone?", "education.aspect.study_breaks", None),
    ("How do I summarize a long article in my own words?", "education.aspect.summarizing", None),
    ("I always leave my lab reports until the last minute. How do I start earlier?",
     "education.aspect.start_early", None),
    ("Any tricks to memorize the bones of the body for my anatomy exam?", "education.aspect.memorize_list", None),
    ("I type everything on my laptop in class. Is writing notes by hand actually better?",
     "education.aspect.handwrite_or_type", None),
    ("Our apartment is tiny and I share a room with my brother. Where can I study?",
     "education.aspect.study_spot", None),
    ("How do I make a text-to-world connection for my book report?", "education.aspect.text_connections",
     "real world"),
    ("I keep forgetting my Spanish vocab words before the test. How do I remember them?",
     "education.aspect.vocab_quiz", None),
    ("How do I fix a comma splice in my essay?", "education.aspect.run_on", None),
]

MISSES = [
    "Can you summarize the plot of Hamlet for me?",
    "Should I get highlights in my hair this summer?",
    "Is skim milk healthier than whole milk?",
    "I keep putting off doing my taxes. Any tips?",
    "I procrastinate at work on big projects. How do I start earlier?",
    "How do I make connections at a networking event?",
    "Can my car run on E85 gas?",
    "Is it hard to get into Cornell University?",
    "I need a desk for my small bedroom, any recommendations?",
    "What should I remember to pack for a camping trip?",
    "How do I take better breaks at work?",
    "How can I improve my messy handwriting?",
]


class StudyAspectTests(unittest.TestCase):
    def test_hits(self):
        for msg, want, word in HITS:
            note, text = route(msg)
            self.assertEqual(note, want, msg)
            if word:
                self.assertIn(word, text, msg)

    def test_misses(self):
        for msg in MISSES:
            note, _ = route(msg)
            self.assertEqual(note, "", msg)


if __name__ == "__main__":
    unittest.main()
