"""Everyday tech asks (knowledge/technology/everyday_asks.py): Wi-Fi that is weak in one room, someone
else on your Wi-Fi, "Not secure" and certificate warnings, app permissions, leaving devices on the
charger, browser tabs and choice, grainy webcams, foldables, smart glasses, last year's flagship,
Docs against Word, assistants and other brands, signs of a hacked phone and password manager safety;
near misses (bill overcharges, foldable chairs, bed sheets, sharing Wi-Fi) stay elsewhere."""

import unittest

from pybot import Bot

HITS = [
    ("The Wi-Fi is great downstairs but my son's bedroom barely gets a signal. What can we do?",
     "technology.everyday.wifi_weak_room", "mesh"),
    ("Our internet keeps cutting out in the back of the house. Would an extender help?",
     "technology.everyday.wifi_weak_room", "router"),
    ("I think my neighbor is stealing my Wi-Fi. How would I check?", "technology.everyday.wifi_intruder",
     "connected devices"),
    ("There's an unknown device on my home network. How do I kick it off?", "technology.everyday.wifi_intruder",
     "WPA"),
    ("A shopping site I found shows Not secure in the address bar. Should I still order from it?",
     "technology.everyday.not_secure", "Not for anything private"),
    ("Chrome keeps saying your connection is not private on one website. What does that mean?",
     "technology.everyday.certificate_warning", "certificate"),
    ("How do I see which apps have access to my camera on my Samsung?", "technology.everyday.app_permissions",
     "Permission manager"),
    ("Is some app using my microphone on my iPhone? How can I check?", "technology.everyday.app_permissions",
     "Privacy & Security"),
    ("Is it bad to leave my MacBook plugged in all the time?", "technology.everyday.plugged_in", "100%"),
    ("Will charging my phone overnight ruin the battery?", "technology.everyday.plugged_in", "overnight"),
    ("Do all these open tabs slow down my computer?", "technology.everyday.browser_tabs", "Memory Saver"),
    ("Which browser is the most private, Firefox or Brave?", "technology.everyday.browser_choice", "trackers"),
    ("My webcam looks blurry and dark in meetings. How can I make it look better?",
     "technology.everyday.webcam_quality", "light"),
    ("How durable is the Galaxy Z Fold hinge, really?", "technology.everyday.foldable_durable", "folds"),
    ("Are smart glasses worth it or just a gimmick?", "technology.everyday.smart_glasses_worth", "Ray-Ban"),
    ("Is it smarter to buy last year's Pixel or a brand new budget phone?",
     "technology.everyday.last_year_flagship", "updates"),
    ("Can I use Google Docs instead of paying for Microsoft Word?", "technology.everyday.docs_vs_word",
     "office.com"),
    ("Is Google Sheets good enough or do I need Excel for my small business?",
     "technology.everyday.sheets_vs_excel", "Excel"),
    ("Can my Google Home control smart plugs from other brands?", "technology.everyday.assistant_brands",
     "Google Home app"),
    ("How do I know if my iPhone has spyware on it?", "technology.everyday.phone_hacked_signs", "battery"),
    ("Is it actually safe to keep all my passwords in Bitwarden?", "technology.everyday.password_manager_safe",
     "encrypted"),
    ("Our construction crew keeps getting back strains. Are there wearables that help keep workers safe?",
     "technology.everyday.safety_wearables", "posture"),
    ("How can I tell if anyone else is using my Wi-Fi?", "technology.everyday.wifi_intruder", "router"),
    ("My webcam picture looks grainy on Teams calls. How can I make it clearer?",
     "technology.everyday.webcam_quality", "light"),
]

MISSES = [
    ("My phone company overcharged me this month. How do I get a refund?", "technology.everyday.plugged_in"),
    ("Is a foldable chair or a stool better for camping?", "technology.everyday.foldable_durable"),
    ("How do I share my Wi-Fi password with a guest?", "technology.everyday.wifi_intruder"),
    ("I feel insecure about my body when I post online. Any advice?", "technology.everyday.not_secure"),
    ("I'm planning a safari in Kenya. Which park is best?", "technology.everyday.browser_choice"),
    ("How do I clear my browser cache on Chrome?", "technology.everyday.browser_choice"),
    ("What size bed sheets fit a queen mattress?", "technology.everyday.sheets_vs_excel"),
    ("My birth certificate expired, how do I renew it?", "technology.everyday.certificate_warning"),
    ("Should I let my kids' apps access the camera?", "technology.everyday.app_permissions"),
    ("What wearables can help my grandma if she falls at home?", "technology.everyday.safety_wearables"),
]


def note(msg):
    return Bot(1).respond(msg).note or ""


class EverydayAsksTest(unittest.TestCase):
    def test_hits(self):
        for msg, entry, word in HITS:
            c = Bot(1).respond(msg)
            self.assertEqual(c.note, entry, msg)
            self.assertIn(word, c.text, msg)

    def test_misses(self):
        for msg, entry in MISSES:
            self.assertNotEqual(note(msg), entry, msg)


if __name__ == "__main__":
    unittest.main()
