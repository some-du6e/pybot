"""Owner asks (knowledge/technology/owner_asks.py): app reviews, permissions, social logins, store
regions, apps without a card, updating apps, Office, free software, dark mode, battery swaps, repair
shops, muffled speakers, stolen phones, Face ID, VPNs, 6G, phone AI, satellite texts, smart glasses,
mesh Wi-Fi, bulb hubs, app timers, smart speaker mics and Bluetooth, heated clothing and Ethernet.
Kids' screen time, car and laptop batteries, USB hubs and restaurant reviews keep their own answers."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("Does anyone at the company actually read my app review?", "developers_read_reviews", "reply"),
    ("Should I bother to rate the app if I enjoy it?", "leave_review", "Ratings & Reviews"),
    ("This game keeps asking me to rate it every day. Why?", "rating_prompts", "three times"),
    ("How can I flag a review on Google Play that's obviously fake?", "report_fake_review", "three dots"),
    ("A photo editing app wants access to my contacts. Should I allow that?", "app_permissions", "needs"),
    ("Is login with Facebook on random apps a bad idea?", "social_login", "two-factor"),
    ("Why does the Play Store say this app isn't available in my country?", "app_not_in_country", "payment method"),
    ("Can my teen download free apps on her iPhone without a credit card?", "apps_without_card", "None"),
    ("How do I make my Android apps update automatically?", "update_all_apps", "Auto-update"),
    ("Is Office 365 worth paying for if I only write letters?", "office_worth_paying", "LibreOffice"),
    ("Is freeware from download sites safe to install on my PC?", "free_software_safe", "developer's own website"),
    ("Will turning on dark mode make my Pixel's battery last longer?", "dark_mode_battery", "OLED"),
    ("My Galaxy S20 dies by lunch. Should I get a battery replacement?", "phone_battery_replace", "repair shop"),
    ("Is the Genius Bar better than a local repair shop for a cracked iPhone screen?", "repair_shop_choice", "Apple"),
    ("My iPhone speaker sounds crackly on calls. What can I do?", "muffled_speaker", "toothbrush"),
    ("Someone stole my iPhone at a concert. What do I do first?", "phone_stolen", "Mark As Lost"),
    ("Is the fingerprint scanner more secure than a PIN?", "biometrics_vs_passcode", "passcode"),
    ("Do I really need a VPN on my Android phone at home?", "vpn_on_phone", "public Wi-Fi"),
    ("Are VPNs illegal anywhere?", "vpn_legal", "China"),
    ("When will 6G phones come out?", "six_g", "2030"),
    ("Is Galaxy AI actually useful or just hype?", "phone_ai_features", "translation"),
    ("Can my iPhone send an emergency text by satellite when I'm hiking?", "satellite_texting", "SOS"),
    ("Are the Ray-Ban Meta glasses worth buying?", "smart_glasses_worth", "$300"),
    ("Would a Wi-Fi extender or a mesh network help my upstairs bedroom?", "mesh_wifi", "Eero"),
    ("Do Philips Hue bulbs work without the bridge?", "smart_bulb_hub", "Hue Bridge"),
    ("How can I put a daily limit on TikTok on my Samsung?", "app_time_limits", "Digital Wellbeing"),
    ("Is there a way to mute the mic on my Echo Dot?", "mute_smart_speaker", "red"),
    ("Can I play Spotify from my iPhone on my Google Nest speaker over Bluetooth?", "smart_speaker_bluetooth",
     "Bluetooth pairing"),
    ("Are heated gloves worth it for winter cycling?", "heated_clothing", "battery"),
    ("Would an ethernet cable stop my Teams calls from freezing?", "ethernet_video_calls", "Wi-Fi"),
]

MISSES = [
    "How do I set parental controls and time limits for my son's iPad?",
    "My car battery died, should I replace it?",
    "What's the best USB-C hub for my laptop?",
    "How do I leave a review for a restaurant on Google Maps?",
    "Can satellites see me from space?",
    "How do I mute someone on Instagram?",
    "Where can I find a good repair shop for my car?",
    "Is it safe to give my landlord access to my photos?",
]


def reply(msg):
    return Bot(1).respond(msg)


class OwnerAsksTest(unittest.TestCase):
    def test_hits(self):
        for msg, entry, word in HITS:
            c = reply(msg)
            self.assertEqual(c.note, "technology.owner_asks." + entry, msg)
            self.assertIn(word, c.text, msg)

    def test_misses(self):
        for msg in MISSES:
            c = reply(msg)
            self.assertFalse((c.note or "").startswith("technology.owner_asks."), (msg, c.note))


if __name__ == "__main__":
    unittest.main()
