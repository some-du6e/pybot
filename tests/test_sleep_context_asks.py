"""Sleep asks whose context changes the answer (pybot/modules/sleep_aspects.py): shift workers asking about
schedules, alcohol with sleeping pills, melatonin for travel, a nap after a short night, "Is that normal or
should I worry?", "Is there anything I can do...?" and asks that point back at the context ("Could that be
messing with my sleep?"). Invented messages, never dev prompts."""

import unittest

from pybot import Bot

EXPECT = [
    ("I'm a nurse on rotating shifts and my body clock is a wreck. How do I reset it?", "sleep.shift_work:keyed",
     "anchor"),
    ("I work the graveyard shift. What's the best sleep schedule for me?", "sleep.schedule:keyed", "night shifts"),
    ("My doctor gave me Ambien. Can I still have a beer in the evening?", "sleep.alcohol:keyed", "risky mix"),
    ("Is it safe to take a sleeping pill after a couple of drinks?", "sleep.pills:keyed", "risky mix"),
    ("I got melatonin for my trip to Tokyo. When should I take it?", "sleep.melatonin:keyed", "local bedtime"),
    ("I barely slept last night. Should I take a long nap this afternoon?", "sleep.naps:keyed", "90 minutes"),
    ("In winter I sleep way more than usual. Is that normal or should I be concerned?", "sleep.seasons:keyed",
     "darker months"),
    ("I hit the snooze button over and over. How do I stop?", "sleep.morning:keyed", "arm's reach"),
    ("Would it help to keep my alarm clock on the other side of the room?", "sleep.morning:keyed", "Yes"),
    ("I wake up at 4 every night. Is there anything I can do to get back to sleep?", "sleep.night_waking:keyed",
     "20 minutes"),
    ("My bedside table is covered in junk. Could the clutter be hurting my sleep?", "sleep.clutter:", "clutter"),
    ("Summer break wrecked my sleep schedule. How can I move my bedtime back earlier?", "sleep.bedtime:keyed",
     "15 to 30 minutes"),
    ("I scroll on my tablet in bed every night. How do I kick that habit?", "sleep.screens:tip", "screens-off"),
    # other angles on the same topics
    ("Does melatonin make you groggy the next morning?", "sleep.melatonin:keyed", "grogginess"),
    ("How does melatonin actually work?", "sleep.melatonin:why", "hormone"),
    ("I've taken melatonin for two weeks and it isn't helping. Why?", "sleep.melatonin:keyed", "body clock"),
    ("Is it bad to nap at 6pm after work?", "sleep.naps:keyed", "3 p.m."),
    ("Does sleeping with a fan running all night dry out your sinuses?", "sleep.sound_aids:keyed", "fan"),
    ("Is working out at 9pm going to ruin my sleep?", "sleep.exercise:keyed", "finish hard workouts"),
    ("I run every evening. Could that be keeping me up?", "sleep.exercise:keyed", "evening"),
    ("Is it okay to drink coffee as soon as I wake up?", "sleep.caffeine:keyed", "morning coffee"),
    ("Does daylight saving time really mess with your sleep for a week?", "sleep.seasons:keyed", "clock change"),
    ("Can low iron cause restless legs at night?", "sleep.restless_legs:keyed", "ferritin"),
    ("My legs feel tingly and jumpy when I lie down at night. What helps?", "sleep.restless_legs:tip", "iron"),
    ("Can anxiety give you nightmares?", "sleep.stress:keyed", "nightmare"),
    ("Does counting sheep actually work?", "sleep.relaxation:keyed", "Oxford"),
    ("My partner and I have different bedtimes. How do we deal with that?", "sleep.partner:keyed", "night owl"),
    ("My fitness tracker says I only get 40 minutes of deep sleep. Is that bad?", "sleep.stages:keyed", "1 to 2 hours"),
    ("Why do I always wake up right before my alarm?", "sleep.morning:keyed", "body clock"),
    ("Can I train myself to need less sleep?", "sleep.less_sleep:", "7 to 9"),
    ("Do blue light glasses really help you sleep?", "sleep.screens:keyed", "amber"),
]


class SleepContextAsksTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=1).respond(msg)

    def test_rows_and_cells(self):
        for msg, note, word in EXPECT:
            c = self.reply(msg)
            self.assertEqual(c.module, "sleep_aspects", msg)
            self.assertTrue(c.note.startswith(note), "%s -> %s" % (msg, c.note))
            self.assertIn(word, c.text, msg)
            self.assertLess(len(c.text), 450, msg)

    def test_pointed_ask_takes_the_context_aspect(self):
        # "Could that be...?" names nothing, so the context's aspect answers
        c = self.reply("I drink a glass of red wine every night to calm down. Could that be wrecking my sleep?")
        self.assertEqual(c.note.split(":")[0], "sleep.alcohol")

    def test_real_choices_and_near_misses(self):
        self.assertNotEqual(self.reply("Should I nap or just go to bed early tonight?").module, "sleep_aspects")
        self.assertNotIn("risky mix", self.reply("I take Benadryl and drink coffee in the morning. Is that okay?").text)
        self.assertNotEqual(self.reply("Should I put the TV across the room from the sofa?").module, "sleep_aspects")
        c = self.reply("Will hanging my clothes in a messy pile mess with my sleep?")
        self.assertNotEqual(c.note.split(":")[0], "sleep.bedroom")
        # "before bed" alone is still a routine ask
        self.assertEqual(self.reply("What should I do before bed to relax?").note.split(":")[0], "sleep.routine")
        # real choices and other senses stay with their own modules
        self.assertNotEqual(self.reply("Is it bad to leave my phone charging all night?").module, "sleep_aspects")
        self.assertNotEqual(self.reply("My legs cramp at night. Any tips?").note.split(":")[0], "sleep.restless_legs")
        self.assertNotIn("Late naps", self.reply("I only slept about 4 hours. Should I nap today?").text)


if __name__ == "__main__":
    unittest.main()
