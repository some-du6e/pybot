"""Health: an allergy meeting its trigger (health.first_aid.allergic_reaction) and being too sick, or
without a ride, to get to a doctor's appointment (health.doctor.too_sick_to_go).

Every message is invented. ROUTES must reach the named entry; NEAR_MISSES share a trigger word
(allergic, allergy, too sick, from home) but ask something else, and must stay out of both entries.
"""

import unittest

from pybot import Bot

OURS = ("health.first_aid.allergic_reaction", "health.doctor.too_sick_to_go")

ROUTES = [
    ("My boyfriend is allergic to tree nuts and just bit into a cookie with walnuts. What do I do?",
     "health.first_aid.allergic_reaction"),
    ("I'm allergic to shellfish and I accidentally ate some shrimp. What should I do?",
     "health.first_aid.allergic_reaction"),
    ("My daughter has a sesame allergy and her lips are swelling after lunch, should I call 911?",
     "health.first_aid.allergic_reaction"),
    ("I'm too sick to make it to my doctor's appointment this morning. What are my options?",
     "health.doctor.too_sick_to_go"),
    ("Is there any way to talk to a doctor without leaving my house?", "health.doctor.too_sick_to_go"),
    ("I have a checkup today but I'm stuck in bed with a fever. Any alternatives?",
     "health.doctor.too_sick_to_go"),
]

NEAR_MISSES = [
    "What are the signs of an allergic reaction?",
    "My son has a peanut allergy. What snacks can I pack for his school lunch?",
    "I think my new laundry detergent is giving me hives. What should I do?",
    "My dog ate something he's allergic to, what should I do?",
    "How do I know if I'm too sick to go to work?",
    "I work from home and need a doctor's note for my boss.",
]


class HealthUrgentAsksTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(OURS), note)

    def test_reaction_names_epipen_and_911(self):
        text = self.ask("My coworker is allergic to peanuts and ate a granola bar with peanuts, what do I do?").text
        self.assertIn("EpiPen", text)
        self.assertIn("911", text)
        self.assertIn("help them", text)
        self.assertIn("your outer thigh", self.ask("I'm allergic to bees and just got stung, what should I do?").text)

    def test_cant_go_offers_a_video_visit(self):
        text = self.ask("I'm too ill to leave home for my doctor appointment. What else can I do?").text
        self.assertTrue(text.startswith("Call the office"), text)
        self.assertIn("video or phone visit", text)


if __name__ == "__main__":
    unittest.main()
