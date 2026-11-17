"""Tech uses: how a technology is used, overall or in one field. Every message here is invented."""

import unittest

from pybot.modules.tech_uses import answer
from pybot.understanding.normalize import make_turn


def note(msg):
    found = answer(make_turn(msg).text)
    return found[2] if found else ""


class TechUsesTest(unittest.TestCase):
    def test_fields(self):
        for msg, want in [
            ("In what ways do doctors use artificial intelligence?", "tech_uses.ai.health"),
            ("How can machine learning help farmers?", "tech_uses.ai.agriculture"),
            ("How do banks use AI these days?", "tech_uses.ai.finance"),
            ("Are drones being used on construction sites?", "tech_uses.drones.construction"),
            ("What role do drones play in construction?", "tech_uses.drones.construction"),
            ("How is VR changing the way surgeons train?", "tech_uses.vr.health"),
            ("How do factories use robots?", "tech_uses.robots.manufacturing"),
            ("How are 3D printers used in construction?", "tech_uses.printing3d.construction"),
            ("How can technology help students learn?", "tech_uses.technology.education"),
            ("How do pro athletes use wearables?", "tech_uses.wearables.sports"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_overviews(self):
        for msg, want in [
            ("Which industries use drones the most?", "tech_uses.drones.industries"),
            ("Can you give examples of wearables in different industries?", "tech_uses.wearables.industries"),
            ("What are the practical uses of blockchain?", "tech_uses.blockchain.general"),
            ("What is the Internet of Things used for?", "tech_uses.iot.general"),
            ("How are robots used in movies?", "tech_uses.robots.general"),
        ]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_near_misses(self):
        for msg in ["How does AI work?", "How can I use AI to write a cover letter?", "Is VR bad for your eyes?",
                    "What are smartwatches used for?", "I love tech gadgets!", "What are the risks of AI in schools?",
                    "Should I buy a drone for my son?"]:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), "")


if __name__ == "__main__":
    unittest.main()
