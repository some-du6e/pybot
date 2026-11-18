"""Task #728 follow-on rows: lab eye strain, job details and commute asks reach their rows, and look-alike
messages keep their own answers."""

import unittest

from pybot import Bot


def note(text):
    return Bot(seed=0).respond(text).note


ROWS = [
    ("work.lab.eye_strain", ["I'm a lab tech looking through a microscope for hours. How do I stop my eyes hurting?"]),
    ("work.manufacturing.repetitive", ["Is assembly line work boring? It seems like the same motion all day."]),
    ("work.cert.capm", ["Is the CAPM worth getting if I've never managed a project?"]),
    ("work.cert.comptia_a_plus_time", ["How many weeks should I study for CompTIA A+?"]),
    ("work.cert.on_resume", ["Where do I list certifications on my resume?"]),
    ("work.nonprofit.benefits", ["Do nonprofits usually offer health insurance and retirement plans?"]),
    ("work.environment.big_to_startup", ["I'm leaving a big corporation for a startup. What should I expect?"]),
    ("work.server.remember_orders", ["I'm a new waitress and I keep mixing up orders. How do servers keep track?"]),
    ("work.commute.walk_winter", ["I walk to work and it's freezing lately. What should I wear?"]),
    ("work.commute.train_delays", ["My train to work is delayed almost every morning. How do I stop being late?"]),
]

NEAR_MISSES = [
    ("work.lab.eye_strain", "My eyes get tired from staring at my laptop screen all day. Any tips?"),
    ("work.environment.big_to_startup", "I want to start my own startup. Where do I begin?"),
    ("work.commute.train_delays", "Why are trains always delayed in winter?"),
    ("work.commute.walk_winter", "I walk to work. How do I deal with rainy days?"),
    ("work.cert.capm", "What is CAPM in finance and how do I calculate it?"),
    ("work.cert.comptia_a_plus_time", "How hard is the CompTIA Security+ exam?"),
]


class EverydayWorkRows(unittest.TestCase):
    def test_rows(self):
        for want, texts in ROWS:
            for text in texts:
                self.assertEqual(note(text), want, text)

    def test_near_misses(self):
        for avoid, text in NEAR_MISSES:
            self.assertNotEqual(note(text), avoid, text)


if __name__ == "__main__":
    unittest.main()
