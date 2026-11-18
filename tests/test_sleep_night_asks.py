"""Sleep asks fixed while landing parked/sleep-narrow (task #826): a night-time worry or drink opens the
sleep module only when the ask is about it, water before bed is not "bad", a stiff neck on waking is the
pillow, bedtime by the clock, night-light colour, making the bed. Invented messages, never dev prompts;
the module is called directly, as in test_sleep_narrow.py."""

import unittest

from pybot.modules import sleep_aspects
from pybot.understanding.normalize import make_turn


def aspect(msg):
    found = sleep_aspects.MODULE.find(make_turn(msg))
    return "%s:%s" % (found[0].id, found[1]) if found else ""


class NightAsks(unittest.TestCase):
    def check(self, cases):
        for msg, want in cases:
            got = aspect(msg)
            if want is None:
                self.assertEqual(got, "", "%r -> %r, want nothing" % (msg, got))
            else:
                self.assertTrue(got.startswith(want), "%r -> %r, want %r" % (msg, got, want))

    def test_night_worry_asks_about_it(self):
        self.check([
            ("I overthink everything at night. How do I stop?", "sleep.stress:"),
            ("My mind races at night and I can't switch off. Any tips?", "sleep.stress:"),
            ("My brain won't shut off at night, what can I do?", "sleep.stress:"),
        ])

    def test_night_worry_about_something_else(self):
        self.check([
            ("I worry about my rent every night. How do I make a budget that works?", None),
            ("I stress about my grades all night. How can I study smarter?", None),
            ("I keep drinking water at night. What's a good water bottle for the gym?", None),
        ])

    def test_water_before_bed_is_not_bad(self):
        self.check([
            ("Is it unhealthy to drink a glass of water right before bed?", "sleep.bathroom:bad"),
            ("Is drinking water at night bad for your kidneys?", "sleep.bathroom:bad"),
        ])

    def test_stiff_neck_is_the_pillow(self):
        self.check([
            ("Every morning I wake up with a stiff neck. What am I doing wrong?", "sleep.pain:keyed"),
            ("Why does my neck hurt when I wake up?", "sleep.pain:keyed"),
        ])

    def test_waking_by_the_clock(self):
        self.check([
            ("My mom wakes at 12 every night and can't drift off again", "sleep.night_waking:"),
            ("I keep waking up at 1 every night, why?", "sleep.night_waking:"),
            ("Is waking up at 5am really healthier like all the productivity people say?", "sleep.morning:keyed"),
            ("Starting Monday I have to wake up at 6. How do I get used to it?", "sleep.wake_shift:"),
        ])

    def test_bedtime_by_the_clock(self):
        self.check([
            ("Is falling asleep at 1am worse than 11pm if I still get eight hours?", "sleep.midnight_myth:keyed"),
            ("Does it really matter when I go to bed if I sleep 8 hours either way?", "sleep.midnight_myth:keyed"),
            ("Is a late bedtime worse than an early one for your health?", "sleep.midnight_myth:keyed"),
        ])

    def test_night_light_colour(self):
        self.check([
            ("Which colour night light should I get so it doesn't wreck my sleep?", "sleep.red_light:"),
            ("What color bulb is best for a bedside lamp so it doesn't keep me awake?", "sleep.red_light:"),
        ])

    def test_making_the_bed(self):
        self.check([
            ("Is it worth making my bed every morning after I wake up?", "sleep.morning_routine:keyed"),
        ])

    def test_siesta(self):
        self.check([
            ("Is Siesta Key worth a day trip from Tampa?", None),  # the beach, not a nap
            ("What other countries have a nap tradition like the siesta?", "sleep.siesta:keyed"),
            ("Do Italians and Greeks nap in the afternoon too?", "sleep.siesta:keyed"),
            ("Do shops in Spain close for siesta in the afternoon?", "sleep.siesta:keyed"),
            ("My Spanish friend swears by her afternoon nap. Is a siesta healthy?", "sleep.siesta:yes"),
        ])
        texts = [sleep_aspects.MODULE.find(make_turn(m))[2][0] for m in (
            "What other countries have a nap tradition like the siesta?",
            "My Spanish friend swears by her afternoon nap. Is a siesta healthy?")]
        self.assertNotIn("stereotype", " ".join(texts))  # the Spain-only verdict is for asks about Spain


if __name__ == "__main__":
    unittest.main()
