"""Big-number names (pybot/glossary/number_names.py, pybot/knowledge/school/number_names.py).
Messages are invented."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class NumberNamesTest(unittest.TestCase):
    def starts(self, messages, start):
        for m in messages:
            c = ask(m)
            self.assertTrue(c.text.startswith(start), "%r -> %s %s: %s" % (m, c.module, c.note, c.text[:80]))

    def test_names(self):
        self.starts(["My son asked me what a billion is.", "what's a billion"], "A billion is 1,000,000,000")
        self.starts(["Can you tell me what a trillion is?"], "A trillion is 1,000,000,000,000")
        self.starts(["What is a googol?"], "A googol is 1 followed by 100 zeros")
        self.starts(["What does four score mean?"], "As a number, a score is 20")

    def test_relations(self):
        self.starts(["How many millions are in a billion?", "how many billions make a trillion"],
                    "Each name is 1,000 times the one before")
        self.starts(["Which is larger, a trillion or a billion?"], "A trillion is the biggest")

    def test_near_misses(self):
        for m in ["What is a score in basketball?", "What's a good credit score?", "How many zeros are in a billion?"]:
            c = ask(m)
            self.assertFalse(c.text.startswith(("As a number, a score", "Each name is 1,000")), "%r -> %s" % (m, c.note))


if __name__ == "__main__":
    unittest.main()
