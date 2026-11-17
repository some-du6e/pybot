"""Sleep disorders, sleep diaries, alarms, "what factors affect sleep" and theme-less dream asks
(dream journals, other cultures, Freud and Jung, predicting the future). Invented messages, never
dev prompts."""

import unittest

from pybot import Bot

# message -> the row (and cell) that should answer it
EXPECT = [
    # sleep disorders as a group
    ("I've been sleeping terribly. Which sleep disorders are the most common?", "sleep.disorders:keyed"),
    ("What kinds of sleep disorders do people get?", "sleep.disorders:tip"),
    ("Could you list some sleeping disorders for me?", "sleep.disorders:tip"),
    ("How many different sleep disorders exist?", "sleep.disorders:amount"),
    ("I wake up a lot and snore. Could I have a sleep disorder?", "sleep.disorders:yes"),
    ("What are the warning signs of a sleep disorder?", "sleep.disorders:keyed"),
    ("What is the usual treatment for sleep disorders?", "sleep.disorders:keyed"),
    ("Can a sleep disorder be serious?", "sleep.disorders:keyed"),
    ("Is narcolepsy considered a sleep disorder?", "sleep.disorders:keyed"),
    # sleep diaries
    ("My doctor wants me to keep a sleep diary. Any tips?", "sleep.diary:"),
    ("Is a sleep log worth keeping?", "sleep.diary:"),
    # factors that affect sleep
    ("What are the biggest factors that influence how well people sleep?", "sleep.causes:why"),
    ("What can affect your sleep at night?", "sleep.causes:why"),
    ("I sleep badly lately. What sorts of things disrupt sleep?", "sleep.causes:why"),
    # alarms
    ("Which alarm tone is easiest to wake up to?", "sleep.morning:keyed"),
    ("I always sleep through my alarm, help!", "sleep.morning:keyed"),
    ("Are wake up lights any good for dark mornings?", "sleep.morning:keyed"),
    ("Is a gentle alarm better for waking up?", "sleep.morning:keyed"),
]

DREAMS = [
    ("I want to start a dream diary. Any tips?", "dreams.journal"),
    ("I sleep badly so I'm going to write down my dreams every morning to understand my sleep.",
     "dreams.journal"),
    ("Do people in other cultures see dreams the same way we do?", "dreams.cultures"),
    ("What did ancient civilizations believe dreams meant?", "dreams.cultures"),
    ("What was Carl Jung's view of dreams?", "dreams.theories"),
    ("What did Freud's theory say about dreaming?", "dreams.theories"),
    ("Can dreams really predict the future?", "dreams.future"),
]

# Share words with the new rows but belong elsewhere.
NEAR_MISSES = [
    ("The smoke alarm in my hallway keeps chirping at night. What should I do?", "sleep_aspects"),
    ("Our burglar alarm went off while we were asleep. Is that normal?", "sleep_aspects"),
    ("My dream is to study ancient history at university. Any advice?", "sleep_dreams"),
    ("I keep a journal about my workouts. How do I stay motivated?", "sleep_dreams"),
]


class SleepDisordersAlarmsTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=3).respond(msg)

    def test_rows(self):
        for msg, want in EXPECT:
            c = self.reply(msg)
            self.assertEqual(c.module, "sleep_aspects", "%s -> %s %s" % (msg, c.module, c.note))
            self.assertTrue(c.note.startswith(want), "%s -> %s" % (msg, c.note))
            self.assertLess(len(c.text), 450, msg)

    def test_dream_asks(self):
        for msg, want in DREAMS:
            c = self.reply(msg)
            self.assertEqual(c.note, want, "%s -> %s %s" % (msg, c.module, c.note))

    def test_journal_plan_beats_the_sleep_complaint(self):
        c = self.reply("I can't sleep lately, so I'm thinking of keeping a dream journal. Good idea?")
        self.assertEqual(c.note, "dreams.journal")

    def test_near_misses(self):
        for msg, module in NEAR_MISSES:
            self.assertNotEqual(self.reply(msg).module, module, msg)

    def test_dream_themes_still_win(self):
        self.assertEqual(self.reply("I wrote in my dream journal that I was falling. What does it mean?").note,
                         "dreams.falling")


if __name__ == "__main__":
    unittest.main()
