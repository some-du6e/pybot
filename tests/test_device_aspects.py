"""Device aspects (knowledge/technology/device_aspects.py): antivirus on a phone, signs of a hacked
phone, hacks by call or text, apps from outside the stores, switching between iPhone and Android,
5G, foldables, screen protectors, phone versus real camera, streaming sound quality and unsaved
documents. Computer antivirus, hacked social accounts, case shopping and camera-type comparisons
keep their own answers."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("Does my Samsung tablet need a virus scanner?", "phone_antivirus", "Play Protect"),
    ("Is Norton worth installing on an iPhone 15?", "phone_antivirus", "sandbox"),
    ("I think someone is spying on my phone. What are the signs?", "phone_hacked_signs", "battery"),
    ("Could a hacker get in if I pick up a call from an unknown number?", "hack_by_call", "verification code"),
    ("A friend sent me an APK for a game. Is it safe to install it?", "sideload_apps", "F-Droid"),
    ("If I go from iPhone to a Pixel, do my purchased apps come with me?", "switch_platform_apps", "buy them"),
    ("Moving from Android to an iPhone soon. How do I keep my photos and contacts?", "switch_platform_data",
     "Move to iOS"),
    ("Do I really need 5G on my next phone?", "five_g_worth", "4G"),
    ("Do the creases on folding phones get worse over time?", "foldable_phones", "200,000"),
    ("Is a tempered glass protector really necessary for a new phone?", "screen_protector_worth", "repair"),
    ("Is it still worth buying a mirrorless camera when phones are this good?", "phone_vs_real_camera", "sensor"),
    ("Which streaming app has the best audio quality, Spotify or Tidal?", "streaming_sound_quality", "lossless"),
    ("My PowerPoint froze and I closed it without saving. Is my presentation gone?", "unsaved_document",
     "Recover Unsaved Presentations"),
    ("I forgot to save my Google Docs essay before my browser crashed!", "unsaved_document", "Version history"),
]

MISSES = [
    "Which antivirus should I buy for my gaming PC?",
    "Someone hacked my Facebook account. What should I do?",
    "What's a good rugged phone case for a toddler?",
    "Is a surge protector worth it for my TV?",
    "Can 5G radiation hurt my kids?",
    "Should I call my landlord or text him about the leak?",
    "How do I save my game progress on the Switch?",
    "What is the difference between a mirrorless camera and a DSLR?",
]


def reply(msg):
    return Bot(1).respond(msg)


class DeviceAspectsTest(unittest.TestCase):
    def test_hits(self):
        for msg, entry, word in HITS:
            c = reply(msg)
            self.assertEqual(c.note, "technology.device_aspects." + entry, msg)
            self.assertIn(word, c.text, msg)

    def test_misses(self):
        for msg in MISSES:
            c = reply(msg)
            self.assertFalse((c.note or "").startswith("technology.device_aspects."), (msg, c.note))


if __name__ == "__main__":
    unittest.main()
