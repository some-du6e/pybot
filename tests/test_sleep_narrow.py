"""Narrow sleep rows (task #816, pybot/knowledge/sleep/aspect_narrow.py) and the fixes beside them:
sleep talking, sleep when ill, siestas, water and a dry mouth on waking, sleep debt, red light, a new
wake-up time, cold or warm rooms, stress and grinding, tired however long you sleep. Invented
messages, never dev prompts; modules are called directly, as in test_sleep_subasks.py."""

import unittest

from pybot.modules import sleep_aspects
from pybot.understanding.normalize import make_turn


def aspect(msg):
    found = sleep_aspects.MODULE.find(make_turn(msg))
    return "%s:%s" % (found[0].id, found[1]) if found else ""


class NarrowRows(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            got = aspect(msg)
            self.assertTrue(got.startswith(want), "%r -> %r, want %r" % (msg, got, want))

    def test_sleep_talking(self):
        self.check([
            ("My girlfriend says I mumble in my sleep. Is that weird?", "sleep.talking:normal"),
            ("My wife talks in her sleep most nights. Should I be concerned?", "sleep.talking:bad"),
            ("Can you say things you mean when you sleep talk? My roommate heard me spill secrets.",
             "sleep.talking:keyed"),
            ("Why do people talk in their sleep?", "sleep.talking:why"),
        ])

    def test_sick(self):
        self.check([
            ("Should I sleep a lot when I have a fever?", "sleep.sick:"),
            ("Why am I so sleepy when I'm ill?", "sleep.sick:why"),
            ("I've got a chest infection and my coughing keeps me up. How can I sleep?", "sleep.sick:keyed"),
            ("How many hours of sleep do you need while you're sick?", "sleep.sick:amount"),
        ])

    def test_siesta_and_naps_stay_apart(self):
        self.check([
            ("My friend from Madrid naps every afternoon. Do Spaniards get less sleep at night?",
             "sleep.siesta:keyed"),
            ("How long should a siesta be?", "sleep.siesta:amount"),
            ("How long should a power nap be?", "sleep.naps:"),
        ])

    def test_water_on_waking(self):
        self.check([
            ("I wake up so thirsty every morning. What can I do?", "sleep.morning_water:tip"),
            ("Is it good to drink a glass of water as soon as I wake up?", "sleep.morning_water:yes"),
            ("Should I stop drinking water before bed so I don't wake up to pee?", "sleep.bathroom:"),
        ])

    def test_sleep_debt(self):
        self.check([
            ("Is it possible to make up for lost sleep?", "sleep.debt:yes"),
            ("What is sleep debt?", "sleep.debt:what"),
            ("I slept 5 hours a night all month. How long until I catch up on sleep?", "sleep.debt:amount"),
            ("Is sleeping in on Saturdays a good way to catch up on sleep?", "sleep.schedule:"),
        ])

    def test_red_light(self):
        self.check([
            ("Do red light panels actually help you sleep better?", "sleep.red_light:keyed"),
            ("Is a red bulb in the bedroom okay at night for sleep?", "sleep.red_light:yes"),
        ])

    def test_new_wake_time(self):
        self.check([
            ("My new job means I have to wake up at 5. How do I get used to it so I'm not tired?",
             "sleep.wake_shift:"),
            ("I'm trying to start getting up at 6 instead of 7:30. How long until my sleep adjusts?",
             "sleep.wake_shift:amount"),
            ("I keep waking up at 3 and can't fall back asleep. Why?", "sleep.night_waking:"),
        ])

    def test_fixed_rows(self):
        self.check([
            ("Should my bedroom be warm or cool for the best sleep?", "sleep.temperature:keyed"),
            ("Can anxiety make you clench your jaw and grind your teeth at night?", "sleep.stress:keyed"),
            ("Do sour cherries really help with sleep?", "sleep.natural_remedies:keyed"),
            ("How long before bed should I begin my wind down?", "sleep.routine:amount"),
            ("I feel exhausted even though I sleep nine hours. Any idea why?", "sleep.waking_tired:"),
            ("I've been sleeping badly for weeks. What might be wrong?", "sleep.causes:"),
        ])

    def test_near_misses(self):
        for msg in ("I'm sick of my job. Any advice?", "Is the water in Spain safe to drink?",
                    "What should I pack for a trip to Spain?", "My throat is dry and sore. What helps?"):
            self.assertEqual(aspect(msg), "", msg)


if __name__ == "__main__":
    unittest.main()
