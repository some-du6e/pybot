"""Health asks that got wrong-topic replies (task #151): a doctor's appointment took the vet's check-up
questions, caffeine withdrawal got a list of coffee drinks, dentist nerves got brushing tips.
Invented messages only."""

import unittest

from pybot import Bot

EXPECT = [
    ("I've got my annual physical next week. What questions should I ask the doctor?", "health.doctor.questions"),
    ("I see my doctor on Monday about my knee. What should I ask?", "health.doctor.questions"),
    ("We're taking our puppy for his first check-up at the vet. What questions should we ask?",
     "pets.vet.questions"),
    ("I've been drinking way too much coffee and want to quit. How do I handle the caffeine withdrawal?",
     "health.caffeine.cut_back"),
    ("How can I wean myself off caffeine without getting headaches?", "health.caffeine.cut_back"),
    ("I get really anxious before going to the dentist. What can I do?", "health.dentist.nervous"),
    ("I need a filling next week and I'm scared. Any advice?", "health.dentist.nervous"),
    ("How often do adults need to see a dentist?", "health.dentist.how_often"),
]

NOT_THESE = [
    ("My daughter is nervous about her first dentist visit. Any tips?", "health.dentist.nervous"),
    ("How often should I floss my teeth?", "health.dentist.how_often"),
    ("Which coffee has the most caffeine?", "health.caffeine.cut_back"),
    ("I'm pregnant. How much caffeine is safe?", "health.caffeine.cut_back"),
]


class HealthCaffeineDentistTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=1).respond(msg)

    def test_expected_entries(self):
        for msg, want in EXPECT:
            c = self.reply(msg)
            self.assertEqual(c.note, want, "%s -> %s %s" % (msg, c.module, c.note))

    def test_left_to_other_entries(self):
        for msg, wrong in NOT_THESE:
            self.assertNotEqual(self.reply(msg).note, wrong, msg)


if __name__ == "__main__":
    unittest.main()
