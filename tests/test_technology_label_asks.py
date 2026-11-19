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
        ("Do I need a gigabit switch if my router only has two ports?", "technology.labels.network_switch"),
        ("How do I find the MAC address of my laptop?", "technology.labels.mac_address"),
        ("What is port forwarding and do I need it for gaming?", "technology.labels.port_number"),
        ("Is a webinar different from a regular Zoom meeting?", "technology.labels.webinar_vs_meeting"),
        ("Is it rude to check emails during a Teams meeting?", "technology.labels.multitask_meetings"),
        ("How do I pick the cheapest cell phone plan?", "technology.labels.compare_phone_plans"),
        ("How do I design YouTube thumbnails that get more clicks?", "technology.labels.thumbnail"),
        ("What kind of content should my small business post on TikTok?", "technology.labels.business_post_ideas"),
        ("Can I erase a photobomber from my vacation picture?", "technology.labels.remove_from_photo"),
        ("Does my Fitbit miss steps when I push a shopping cart?", "wearables.still_wrist_steps"),
        ("Will my Garmin watch count reps during strength training?", "wearables.tracker_weights"),
        ("How many years does an Apple Watch last?", "wearables.watch_lifespan"),
        ("Can you take calls on a Galaxy Watch?", "wearables.watch_calls"),
        ("Does Apple Pay work on the Apple Watch?", "wearables.watch_pay"),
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
        "Should I leave a review for my hairdresser?",
        "Can I trust sponsored results on Google?",
        "Is the Nintendo Switch worth buying?",
        "How do I remove a stain from my shirt?",
        "What's a good phone plan for my teenager?",
        "What should I post on my personal Instagram?",
    ]

    def test_misses(self):
        for msg in self.MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(ask(msg).note.startswith("technology.labels."), msg)

    def test_watch_near_misses(self):
        self.assertEqual(ask("How long does my Apple Watch battery last?").note, "wearables.watch_battery")
        self.assertEqual(ask("Can I make calls on my smartwatch without my phone?").note, "wearables.without_phone")
        for msg in ("How do I track my weightlifting progress?", "What's a good stroller for jogging?"):
            self.assertNotEqual(ask(msg).module, "devices", msg)


if __name__ == "__main__":
    unittest.main()
