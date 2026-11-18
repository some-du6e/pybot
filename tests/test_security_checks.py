"""Security checks (knowledge/technology/security_checks.py): "is this message a scam?" answers by
who the message claims to be from, reusing one password gets a verdict first, saving a card gets
the app or browser answer; after-click asks, news, websites and plastic bags stay out."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("I got an email that my bank account was suspended and I have to log in through a link. How do I know if "
     "it's a scam?", "technology.security_checks.scam_message", "phishing"),
    ("A pop-up on my laptop says it's infected and to call Microsoft. Is this real?",
     "technology.security_checks.scam_message", "Microsoft, Apple"),
    ("My dad got a call from someone saying his granddaughter was arrested and needs bail. Is that a scam?",
     "technology.security_checks.scam_message", "grandparent scam"),
    ("I got a text saying a parcel couldn't be delivered and I owe a customs fee. Is it legit?",
     "technology.security_checks.scam_message", "tracking number"),
    ("A text says I have unpaid tolls and need to pay today. Is it fake?",
     "technology.security_checks.scam_message", "toll"),
    ("Someone rang me claiming to be from my bank and wanted my PIN. How can I tell if it's genuine?",
     "technology.security_checks.scam_message", "Hang up"),
    ("An email says my Apple ID is locked. Is it really from Apple?",
     "technology.security_checks.scam_message", "phishing"),
    ("A woman messaged me with a work from home offer paying $40 an hour. Is this legit?",
     "technology.security_checks.scam_message", "job offers"),
    ("I got a letter and an email from the IRS about a refund. How can I check if it's real?",
     "technology.security_checks.scam_message", "IRS"),
    ("Is it a big deal to use the same password for my email and my bank?",
     "technology.security_checks.password_reuse", "Yes, it really is"),
    ("Is it fine to reuse one password on shopping sites?", "technology.security_checks.password_reuse",
     "No, it isn't safe"),
    ("Should I let Safari autofill my credit card?", "technology.security_checks.save_card", "Chrome, Safari"),
    ("Is it safe to keep my debit card saved in food delivery apps?", "technology.security_checks.save_card",
     "Apple Pay"),
]

MISSES = [
    "I clicked a link in a fake text from my bank. What should I do?",
    "How do I stop getting so many spam emails?",
    "Is this news story about the floods fake?",
    "Is this website legit for buying concert tickets?",
    "My boyfriend texted that he loves me but is it real?",
    "Can I reuse glass jars for jam?",
    "How do I write an email to my real estate agent?",
    "Should I save my passwords in Chrome?",
]


def reply(msg):
    return Bot(1).respond(msg)


class SecurityCheckTests(unittest.TestCase):
    def test_hits(self):
        for msg, want, phrase in HITS:
            with self.subTest(msg=msg):
                c = reply(msg)
                self.assertEqual(c.note, want)
                self.assertIn(phrase, c.text)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((reply(msg).note or "").startswith("technology.security_checks."))


if __name__ == "__main__":
    unittest.main()
