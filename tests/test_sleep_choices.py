"""Sleep asks that weigh two things or mix two directions (task #826): "Does X help or keep me awake?",
counts like "once or twice a night", real choices with no keyed cell, and the narrow rows for the night
before a big day and athletes' sleep. Invented messages, never dev prompts."""

import unittest

from pybot.modules import sleep_aspects
from pybot.understanding.normalize import make_turn


def found(msg):
    got = sleep_aspects.MODULE.find(make_turn(msg))
    return ("%s:%s" % (got[0].id, got[1]), got[3]) if got else ("", 0.0)


class SleepChoices(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            got = found(msg)[0]
            self.assertTrue(got.startswith(want), "%r -> %r, want %r" % (msg, got, want))

    def test_help_or_hurt_is_an_effect_ask(self):
        self.check([
            ("Does a nightcap help you drift off or make your sleep worse?", "sleep.alcohol"),
            ("Will a hot shower at night help me sleep or wake me up?", "sleep.bath"),
            ("Does a warm bath help me relax or does it keep me awake?", "sleep.bath"),
        ])

    def test_counts_are_not_choices(self):
        self.check([
            ("Is it normal to wake up two or three times every night?", "sleep.night_waking"),
            ("I wake up once or twice a night. Should I worry?", "sleep.night_waking"),
        ])

    def test_unweighed_choice_falls_back_low(self):
        msg, score = found("Should I sleep with the curtains open or closed?")
        self.assertTrue(msg, "a named row should still answer")
        self.assertTrue(score <= sleep_aspects.SCORE_LAST + 1e-9 or msg.endswith(":keyed"), msg)

    def test_keyed_choices(self):
        self.check([
            ("Is it healthier to sleep on your side or your back?", "sleep.position:keyed"),
            ("Which is better for sleep, magnesium or melatonin?", "sleep.melatonin:keyed"),
            ("Should I be an early bird or stay up late if I get 8 hours either way?", "sleep.schedule:keyed"),
        ])

    def test_night_owl_health(self):
        self.check([
            ("Is being a night owl bad for your health?", "sleep.schedule:keyed"),
            ("I'm a night owl and my mom says it's unhealthy. Is she right?", "sleep.schedule:keyed"),
        ])

    def test_tired_after_full_night(self):
        self.check([
            ("I sleep 9 hours a night and I'm still drained. Is something off?", "sleep.waking_tired"),
            ("Why am I still exhausted after a full night in bed?", "sleep.waking_tired"),
        ])

    def test_nap_at_work_norms(self):
        msg = found("Would my coworkers think it's unprofessional if I nap in the break room?")[0]
        self.assertTrue(msg.startswith("sleep.naps:keyed"), msg)

    def test_big_day(self):
        self.check([
            ("My driving test is tomorrow and I can't sleep. Help?", "sleep.big_day"),
            ("Is it normal to toss and turn the night before a job interview?", "sleep.big_day:normal"),
            ("Should I stay up all night cramming or sleep before my test tomorrow?", "sleep.big_day:keyed"),
        ])
        # jet lag before a flight belongs to the travel row
        self.assertFalse(found("How should I sleep the night before a red eye flight to Paris?")[0]
                         .startswith("sleep.big_day"))

    def test_athletes(self):
        self.check([
            ("How many hours of sleep do marathon runners need?", "sleep.athletes:amount"),
            ("Does sleep matter for muscle growth?", "sleep.athletes"),
            ("Is it bad to train for a marathon on only 5 hours of sleep?", "sleep.athletes:keyed"),
        ])
        # nap asks stay with the naps row
        self.assertTrue(found("Do naps help athletes recover?")[0].startswith("sleep.naps"))

    def test_cold_feet_is_not_a_cold(self):
        for msg in ("I have cold feet every night and can't fall asleep. Any tips?",
                    "I always get cold at night under the duvet. What should I do?"):
            self.assertFalse(found(msg)[0].startswith("sleep.sick"), msg)
        self.assertTrue(found("I have a nasty cold and can't sleep. Any tips?")[0].startswith("sleep.sick"))

    def test_symptom_not_the_partner(self):
        self.check([
            ("My husband says I gasp for air in my sleep. How worried should I be?", "sleep.snoring"),
            ("My legs kick all night and keep my girlfriend awake. What is going on?", "sleep.restless_legs"),
        ])
        self.assertTrue(found("My boyfriend and I go to bed at different times. Any tips?")[0]
                        .startswith("sleep.partner"))

    def test_wake_up_sounds(self):
        self.check([("What kind of music is good to wake up to?", "sleep.morning:keyed")])


if __name__ == "__main__":
    unittest.main()
