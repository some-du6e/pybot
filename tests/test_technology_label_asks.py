"""Technology label asks with no entry before task #860 (pybot/knowledge/technology/label_asks.py)."""
import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=5).respond(msg)


class LabelAsksTest(unittest.TestCase):
    CASES = [
        ("What does LAN stand for?", "technology.labels.lan"),
        ("Is a local area network the same thing as the internet?", "technology.labels.lan"),
        ("Is SFTP safer than FTP?", "technology.labels.ftp"),
        ("How do emails get delivered to the right inbox?", "technology.labels.email_route"),
        ("Can I trust tech reviewers on YouTube who get free products?", "technology.labels.sponsored_reviews"),
        ("Any tips for leaving a review for a vacuum I bought online?", "technology.labels.write_review"),
        ("Are verified buyer reviews more reliable?", "technology.labels.verified_purchase"),
        ("How do I edit TikTok videos on my phone for free?", "technology.labels.short_video_editor"),
        ("Can you grow a YouTube channel without showing your face?", "technology.labels.faceless_content"),
        ("What gear do I need for Zoom meetings from home?", "technology.labels.call_gear"),
        ("My boss keeps forgetting to mute on Teams calls. How do I tell him?", "technology.labels.tell_unmuted"),
        ("Our team lead is unmuted and her dog keeps barking. Should I say something?",
         "technology.labels.tell_unmuted"),
        ("I keep interrupting people on Zoom because of the lag. Any advice?",
         "technology.labels.talking_over_people"),
        ("The Amazon app keeps sending me notifications, how do I stop them?",
         "technology.labels.shopping_app_alerts"),
        ("Are there app-only deals at Target?", "technology.labels.app_deals"),
        ("Is it risky to shop online on the free airport wifi?", "technology.security.public_wifi"),
    ]

    def test_cases(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                c = ask(msg)
                self.assertEqual(c.note, note)
                self.assertLess(len(c.text), 480)

    def test_fitbit_vs_garmin(self):
        c = ask("Fitbit or Garmin for a beginner runner?")
        self.assertEqual((c.module, c.note), ("devices", "wearables.fitbit_vs_garmin"))

    MISSES = [
        "What's a good FTP for a beginner cyclist?",
        "How do I write a review for my employee?",
        "How do I leave a review on Google Maps for a restaurant?",
        "How do I get sponsored as a YouTuber?",
        "How do I mute myself on Zoom?",
        "How do I turn off notifications on my phone at night?",
        "Do I need a LAN cable for my PS5?",
        "Why are store mannequins faceless?",
        "I'm nervous about being on camera for my job interview. Tips?",
        "What should I wear to look professional on a Zoom interview?",
        "What camping gear do I need?",
        "My dog barks at every delivery truck. How do I stop it?",
    ]

    def test_misses(self):
        for msg in self.MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(ask(msg).note.startswith("technology.labels."), msg)


if __name__ == "__main__":
    unittest.main()
