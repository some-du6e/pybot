"""Car static shocks (school.electricity.car_static in pybot/knowledge/school/heat_electricity_basics.py)
explain sliding off the seat, while doorknob shocks keep the carpet-and-winter answer. Tested on the
knowledge module alone so the file stays fast. Messages are invented; near misses use the other senses
of car "shocks" (suspension, a repair bill, a battery, radio static)."""

import unittest

from pybot.core.types import Context
from pybot.modules.knowledge import MODULE as KNOWLEDGE
from pybot.understanding.normalize import make_turn


def reply(msg):
    found = KNOWLEDGE.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


class CarStaticShock(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        KNOWLEDGE.warm()

    def test_car_shocks_explain_the_seat(self):
        for msg in ["Why does my car door shock me?",
                    "Why do I get zapped every time I climb out of my SUV?",
                    "My truck keeps shocking me when I shut the door, what's going on?",
                    "How come touching the car door handle gives me a jolt?",
                    "Why does my car shock me in the winter?",
                    "Why does my car shock me?"]:
            note, text = reply(msg)
            self.assertTrue(note.startswith("school.electricity."), (msg, note))
            self.assertIn("seat", text, msg)
            self.assertNotIn("doorknob", text, msg)

    def test_how_to_stop_leads_with_the_fix(self):
        for msg in ["How do I stop getting static shocks when I get out of my car?",
                    "Any tips to avoid getting zapped by my car door?"]:
            self.assertTrue(reply(msg)[1].startswith("Grab the metal door frame"), msg)

    def test_doorknobs_keep_their_answer(self):
        for msg in ["Why do I get a shock from the doorknob every winter?",
                    "Why do doorknobs zap me after I walk across the carpet?"]:
            self.assertEqual("school.electricity.doorknob_shock", reply(msg)[0], msg)

    def test_other_car_shocks_stay_off(self):
        for msg in ["When should I replace the shocks on my car?",
                    "My car's shocks are making a clunking noise over bumps.",
                    "I was shocked by how much my car repair cost.",
                    "Why is there static on my car radio?",
                    "Can a car battery shock you?",
                    "Why does a Van de Graaff generator make your hair stand up?"]:
            note, text = reply(msg)
            self.assertNotEqual("school.electricity.car_static", note, msg)
            self.assertNotIn("seat", text, msg)


if __name__ == "__main__":
    unittest.main()
