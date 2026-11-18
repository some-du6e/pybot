"""Device asks (knowledge/technology/device_asks.py and the devices facets they lean on): what is eating
memory or CPU, coming battery technology, fake app reviews, rice for a wet phone, skipping updates,
whether fast charging is worth it, and app refunds by store; RAM buying, SSDs, product reviews,
pantry rice and skipped workouts stay with their own answers."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("What's hogging all the memory on my Windows PC?", "technology.device_asks.memory_hog", "Task Manager"),
    ("How do I check which program is using the most CPU on my iMac?", "technology.device_asks.memory_hog",
     "Activity Monitor"),
    ("Which app is draining the memory on my Samsung phone?", "technology.device_asks.memory_hog", "Device care"),
    ("Is there any new battery technology that will make laptops last longer?",
     "technology.device_asks.battery_tech", "Solid-state"),
    ("How can I tell if the 5-star ratings on a game app are fake?", "technology.device_asks.fake_app_reviews",
     "newest"),
    ("My tablet got soaked in the rain. Should I bury it in rice overnight?", "technology.device_asks.rice",
     "bother with rice"),
    ("Is it bad to keep putting off updates on my phone?", "technology.device_asks.skip_updates", "Yes"),
    ("Is a phone with fast charging really worth spending more on?", "power.fast_charging_worth", "W fast charger"),
    ("I bought the wrong game on the Play Store. Can I get my money back?", "technology.app_store.refund",
     "play.google.com"),
]

MISSES = [
    "How much RAM should my next laptop have?",
    "Which is faster, a solid state drive or a hard drive?",
    "How do I spot fake reviews on a hotel website?",
    "What's the best way to cook brown rice?",
    "Should I skip breakfast if I'm not hungry?",
    "Will electric car batteries get cheaper?",
]


def reply(msg):
    return Bot(1).respond(msg)


class DeviceAskTests(unittest.TestCase):
    def test_hits(self):
        for msg, want, word in HITS:
            with self.subTest(msg=msg):
                c = reply(msg)
                self.assertEqual(c.note, want)
                self.assertIn(word, c.text)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((reply(msg).note or "").startswith("technology.device_asks."), reply(msg).note)


if __name__ == "__main__":
    unittest.main()
