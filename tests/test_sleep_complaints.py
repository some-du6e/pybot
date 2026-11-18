"""Sleep complaints as the context of a vague ask (task #151): "I can't seem to fall asleep lately.
Any advice?" must reach the sleep rows, not the ask-for-details fallback. Invented messages only."""

import unittest

from pybot import Bot

# complaint context + vague ask -> the row (and cell) that should answer it
EXPECT = [
    ("I'm having trouble falling asleep most nights. What can I do?", "sleep.sleep_better:keyed"),
    ("I just can't fall asleep anymore. Any tips?", "sleep.sleep_better:keyed"),
    ("I have such a hard time getting to sleep. What would you suggest?", "sleep.sleep_better:keyed"),
    ("It takes me forever to fall asleep. Any advice?", "sleep.sleep_better:keyed"),
    ("I haven't been sleeping well since I moved. What can I do?", "sleep.sleep_better:tip"),
    ("I've been sleeping really poorly this month. Any suggestions?", "sleep.sleep_better:tip"),
    ("My sleep has been awful lately. How can I fix it?", "sleep.sleep_better:tip"),
    ("I've had sleep problems for a while now. What should I do?", "sleep.sleep_better:tip"),
    ("I've been struggling to sleep. Do you have any tips?", "sleep.sleep_better:tip"),
    ("I'm a really light sleeper. Any tips?", "sleep.sleep_better:keyed"),
    ("How can I get a good night's sleep?", "sleep.sleep_better:tip"),
    ("Why do I have so much trouble falling asleep?", "sleep.causes:why"),
    ("Why has my sleep been so bad lately?", "sleep.causes:why"),
    # an aspect in the context still beats the general complaint row
    ("I can't fall asleep because my neighbors are loud. What can I do?", "sleep.noise:"),
    ("I sleep in until noon on weekends. Is that bad?", "sleep.schedule:"),
    # an ask that names only sleep itself points back at the context
    ("My girlfriend snores like a train. How am I supposed to sleep through that?", "sleep.snoring:keyed"),
    ("I have two lattes every afternoon. Can I still sleep well?", "sleep.caffeine:"),
    # cells for asks that used to get a neighbor's answer
    ("What are the warning signs of sleep apnea?", "sleep.snoring:keyed"),
    ("I'm having trouble sleeping. What does a sleep specialist actually do?", "sleep.doctor:keyed"),
    ("What happens at an overnight sleep study?", "sleep.sleep_study:"),
    ("How long does it take to reset my sleep schedule after vacation?", "sleep.schedule:amount"),
    ("Should I wear socks to bed to fall asleep faster?", "sleep.temperature:keyed"),
]

# share words with the complaint patterns but belong elsewhere
NEAR_MISSES = [
    "My toddler has trouble falling asleep. What can I do?",
    "My puppy can't sleep at night. What should I do?",
    "Is a sleeper sofa good enough for guests?",
    "I'm booking a sleeper train to Venice. Will I sleep well?",
]


class SleepComplaintsTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=1).respond(msg)

    def test_complaints_reach_the_sleep_rows(self):
        for msg, want in EXPECT:
            c = self.reply(msg)
            self.assertEqual(c.module, "sleep_aspects", msg)
            self.assertTrue(c.note.startswith(want), "%s -> %s" % (msg, c.note))
            self.assertLess(len(c.text), 450, msg)

    def test_near_misses_left_alone(self):
        for msg in NEAR_MISSES:
            c = self.reply(msg)
            self.assertNotEqual(c.module, "sleep_aspects", msg)
            self.assertNotIn("caffeine", c.text, msg)

    def test_general_list_ask_gets_no_personal_tips(self):
        c = self.reply("What are the most common sleep problems?")
        self.assertNotEqual(c.note, "sleep.fall_asleep_faster")


if __name__ == "__main__":
    unittest.main()
