"""Run in the device sense (task #407): "make my laptop run faster" is a slow computer, not a
speed workout, while "I want to run faster" keeps the running answer. All messages are invented."""

import unittest

from pybot import Bot
from pybot.core.bot import warm
from pybot.understanding import senses
from pybot.understanding.normalize import normalize


def _seen(msg):
    return senses.mask(normalize(msg), "fitness.running.speed")


def _note(msg):
    return Bot(seed=0).respond(msg).note


class DeviceRunSenseTest(unittest.TestCase):
    DEVICE = [
        "My laptop is so slow. How can I make it run faster?",
        "my phone is sluggish lately, how do i get it to run faster",
        "How do I make Windows 11 run faster?",
        "Any tricks to get my old MacBook Air to run smoother?",
        "Everything runs so slow on my work laptop.",
        "How do I keep my PS5 running smoothly?",
        "How can I make my games run smoother on my PC?",
        "My Chromebook keeps running slow after the update.",
        "Is there a way to make Chrome run faster?",
    ]
    SPORT = [
        "I want to run faster. Any tips?",
        "How can I run faster in a 5k?",
        "How do I get faster at running without getting hurt?",
        "Is it OK to run slow on easy days?",
        "I listen to podcasts on my phone when I run. How do I run faster?",
        "My kids want to run faster at sports day.",
    ]

    def test_device_asks_blank_run_for_the_sport(self):
        for msg in self.DEVICE:
            seen = _seen(msg)
            self.assertNotRegex(seen, r"(?<!~)\brun(?:s|ning)?\b", msg)

    def test_running_asks_keep_the_sport(self):
        for msg in self.SPORT:
            self.assertNotIn("~", _seen(msg), msg)

    def test_slow_devices_get_device_answers(self):
        warm()
        for msg, want in [
            ("My laptop is slow. How can I make it run faster?", "technology.troubleshoot.slow_computer"),
            ("How do I make Windows 10 run faster?", "technology.troubleshoot.slow_computer"),
            ("My phone is so slow these days. How do I get it to run faster?",
             "technology.troubleshoot.slow_phone"),
            ("My iPad runs really slow now, what can I do?", "technology.troubleshoot.slow_phone"),
        ]:
            self.assertEqual(_note(msg), want, msg)

    def test_runners_keep_running_answers(self):
        warm()
        self.assertTrue(_note("I want to run faster. Any tips?").startswith("fitness.running"))
        self.assertFalse(_note("How can I run faster in a 5k?").startswith("technology"))


if __name__ == "__main__":
    unittest.main()
