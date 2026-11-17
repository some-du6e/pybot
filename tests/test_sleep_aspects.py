"""Sleep aspect x ask table (pybot/modules/sleep_aspects.py): invented messages, never dev prompts."""

import os
import sys
import unittest

from pybot import Bot

sys.path.insert(0, os.path.dirname(__file__))
from probes_sleep import NEAR_MISSES, PROBES  # noqa: E402

# message -> the row (and cell) that should answer it
EXPECT = [
    ("My sleep has been awful for a month. What might be causing it?", "sleep.causes:why"),
    ("I'm having trouble sleeping lately. Do you think work stress is to blame?", "sleep.stress:yes"),
    ("I'm 67 and I can't sleep through the night anymore. Is that just age?", "sleep.age:"),
    ("I'm having trouble sleeping. Could the winter be affecting it?", "sleep.seasons:yes"),
    ("I'm having trouble sleeping. Could it be the coffee I drink after lunch?", "sleep.caffeine:yes"),
    ("I'm having trouble sleeping. Is it okay to have an espresso after dinner?", "sleep.caffeine:no"),
    ("How late can I drink coffee without it ruining my sleep?", "sleep.caffeine:amount"),
    ("Does drinking beer before bed mess up your sleep?", "sleep.alcohol:"),
    ("Is a nightcap good for sleep?", "sleep.alcohol:no"),
    ("Is scrolling on my phone before bed really that bad?", "sleep.screens:bad"),
    ("I'm having trouble sleeping. How long before bed should I turn off screens?", "sleep.screens:amount"),
    ("I've been sleeping badly. Could eating dinner late be the reason?", "sleep.food:yes"),
    ("What's the ideal bedroom temperature for sleep?", "sleep.temperature:amount"),
    ("I'm having trouble sleeping because my room is freezing. Any tips?", "sleep.temperature:keyed"),
    ("Do earplugs help with sleeping?", "sleep.noise:"),
    ("Is it better to sleep in complete darkness?", "sleep.light:"),
    ("Could my old pillow be why I sleep so badly?", "sleep.mattress:yes"),
    ("My wife snores and I can't sleep. Any ideas?", "sleep.snoring:keyed"),
    ("Should I be worried that I snore every night?", "sleep.snoring:"),
    ("How long should a power nap last?", "sleep.naps:amount"),
    ("Is napping in the afternoon bad for night sleep?", "sleep.naps:"),
    ("I'm having trouble sleeping. What's a good bedtime for someone who wakes at 6?", "sleep.bedtime:amount"),
    ("How do I reset my body clock after a late week?", "sleep.schedule:"),
    ("Why do I always wake up at 4am?", "sleep.night_waking:"),
    ("Is it normal to wake up a few times a night?", "sleep.night_waking:normal"),
    ("Why do I keep waking up too early?", "sleep.early_waking:why"),
    ("I sleep 8 hours but I still wake up tired. Why?", "sleep.waking_tired:why"),
    ("Do sleep apps actually work?", "sleep.relaxation:"),
    ("Can a hot shower before bed help me sleep?", "sleep.bath:yes"),
    ("Why is getting enough sleep so important?", "sleep.importance:why"),
    ("What are the benefits of good sleep?", "sleep.importance:tip"),
    ("I want to sleep better. What do you suggest?", "sleep.sleep_better:"),
    ("I'm having trouble sleeping. Do you think a glass of milk before bed would help?", "sleep.natural_remedies:yes"),
    ("I just started night shifts. How do I get good sleep during the day?", "sleep.shift_work:tip"),
    ("Can lack of sleep affect my memory?", "sleep.learning:yes"),
    # -ing forms of "turn off my brain" are the stress row's, not the routine row's
    ("How do I get better at turning my brain off when I go to bed?", "sleep.stress:tip"),
    ("Is there a trick to switching off at bedtime? My head just keeps going.", "sleep.stress:tip"),
    ("What helps with calming my mind before sleep?", "sleep.stress:tip"),
]


class SleepAspectsTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=1).respond(msg)

    def test_expected_rows(self):
        for msg, want in EXPECT:
            c = self.reply(msg)
            self.assertEqual(c.module, "sleep_aspects", msg)
            self.assertTrue(c.note.startswith(want), "%s -> %s" % (msg, c.note))

    def test_every_probe_gets_an_answer(self):
        for msg in PROBES:
            c = self.reply(msg)
            self.assertGreater(c.score, 0.3, msg)
            self.assertLess(len(c.text), 450, msg)

    def test_near_misses_left_alone(self):
        for msg in NEAR_MISSES:
            self.assertNotEqual(self.reply(msg).module, "sleep_aspects", msg)

    def test_ask_clause_beats_the_context_sentence(self):
        c = self.reply("I'm having trouble sleeping. Do you think it's because of the time change?")
        self.assertIn("clock change", c.text)
        c = self.reply("I'm having trouble sleeping at night. Do you have tips for a bedtime routine?")
        self.assertIn("wind-down", c.text)

    def test_direction_of_yes_no(self):
        self.assertTrue(self.reply("Does alcohol help you sleep?").text.startswith("Not really"))
        self.assertTrue(self.reply("Does alcohol ruin your sleep?").text.startswith("For sleep, yes"))
        self.assertTrue(self.reply("Is reading in bed bad for sleep?").text.startswith("No,"))

    def test_choice_and_definition_asks_are_left_alone(self):
        self.assertNotEqual(self.reply("Should I nap or just go to bed early tonight?").module, "sleep_aspects")
        self.assertNotEqual(self.reply("What is melatonin?").module, "sleep_aspects")

    def test_list_asks_go_to_the_lists(self):
        # Lists that name things (pieces of music, drinks, pillow types) beat a general tip.
        for msg in ("I'm having trouble sleeping. Can you recommend some calming music?",
                    "I'm having trouble sleeping. What are some good drinks to have before bed?",
                    "I'm having trouble sleeping. What kind of sheets should I buy?"):
            self.assertNotEqual(self.reply(msg).module, "sleep_aspects", msg)
        self.assertIn("Clair de Lune", self.reply("What kind of music helps you fall asleep?").text)

    def test_named_aspect_without_a_cell_keeps_general_rows_out(self):
        c = self.reply("I'm having trouble sleeping. Any ideas to make my bedroom better for sleep?")
        self.assertNotEqual(c.note.split(":")[0], "sleep.sleep_better")

    def test_hours_needs_a_sleep_word(self):
        self.assertNotIn("7 to 9", self.reply("How many hours a week should I work out?").text)


if __name__ == "__main__":
    unittest.main()
