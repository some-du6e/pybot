"""home.safety.fire_most_important (pybot/knowledge/home/safety_essentials.py; task #80): asks for the one
thing that matters most for fire safety at home lead with working smoke alarms. Invented messages and near
misses."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=3).respond(msg)


class FireSafetyEssentialTest(unittest.TestCase):
    def test_leads_with_smoke_alarms(self):
        for msg in ("What's the one thing every home needs for fire safety?",
                    "What is the most essential fire safety item for an apartment?",
                    "For fire safety, what's the most important thing I should buy for my house?"):
            c = ask(msg)
            self.assertEqual(c.note, "home.safety.fire_most_important", "%r -> %s" % (msg, c.note))
            self.assertTrue(c.text.startswith("Working smoke alarms"), msg)

    def test_near_misses(self):
        for msg in ("What's the most important thing to know about campfire safety?",
                    "What is the most important fire safety rule at work?",
                    "How can I prevent a house fire?"):
            self.assertNotEqual(ask(msg).note, "home.safety.fire_most_important", msg)


if __name__ == "__main__":
    unittest.main()
