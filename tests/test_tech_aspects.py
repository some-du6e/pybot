"""Technology aspect entries (knowledge/technology/app_store.py, social_aspects.py, web_basics.py):
unseen wordings of refunds, subscriptions, creator and social-media habits, web errors and basics
reach their entry, and near misses (restaurants, food, area codes, habits apps, earnings) stay out."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("I paid for a photo editing app by accident on my iPad. Can Apple give me my money back?",
     "technology.app_store.refund"),
    ("This meditation app keeps charging me every month. How do I unsubscribe?",
     "technology.app_store.cancel_subscription"),
    ("How do I stop my Duolingo subscription from renewing?", "technology.app_store.cancel_subscription"),
    ("My son spent a fortune on Robux using my card. How do I lock that down?", "technology.app_store.kids_purchases"),
    ("What does Google charge to publish my app on the Play Store?", "technology.app_store.publish_cost"),
    ("Which language should I learn to build Android apps?", "technology.app_store.which_language"),
    ("Can I make an app for my club without coding?", "technology.app_store.no_code"),
    ("I'm not a coder but I need a website for my bakery. What's the easiest tool?",
     "technology.app_store.no_code_website"),
    ("How many times a week should a small business post on Instagram?",
     "technology.social_aspects.posting_frequency"),
    ("What's the ideal length for a TikTok video?", "technology.social_aspects.video_length"),
    ("Nobody watches my YouTube videos. How do I get discovered?", "technology.social_aspects.get_views"),
    ("Should I pay to boost a post on Facebook for my bakery?", "technology.social_aspects.paid_ads"),
    ("My engagement rate dropped on Instagram. What's normal?", "technology.social_aspects.engagement_rate"),
    ("Which stats should I focus on in my TikTok analytics?", "technology.social_aspects.which_metrics"),
    ("Instagram makes me feel bad about myself because everyone's life looks perfect.",
     "technology.social_aspects.comparison"),
    ("I keep opening TikTok out of habit. How do I stop?", "technology.social_aspects.autopilot"),
    ("Would quitting Instagram for a few weeks help my mood?", "technology.social_aspects.take_break"),
    ("I keep getting a 404 page not found on a recipe site. What does it mean?", "technology.web_basics.error_404"),
    ("My bank's website shows a 503 error. Is something wrong with my computer?",
     "technology.web_basics.server_error"),
    ("What are servers used for in a data center?", "technology.web_basics.server"),
    ("Should my laptop use the 5 GHz band or the 2.4 GHz one?", "technology.web_basics.wifi_bands"),
    ("Which governments censor the internet the most?", "technology.web_basics.censorship_countries"),
    ("Will WhatsApp and Google work when I visit Shanghai?", "technology.web_basics.china_blocked"),
    ("If I clear my cookies, will I lose my saved logins?", "technology.web_basics.cache_cookies"),
    ("What were punched cards used for in old computers?", "technology.web_basics.punch_cards"),
    ("Can my MacBook get a virus?", "technology.web_basics.mac_antivirus"),
]

MISSES = [
    "How much should I tip my server at a restaurant?",
    "What area is the 404 area code?",
    "What's a 504 plan at school?",
    "Is there an app to build a habit of reading?",
    "How much do YouTubers earn from ads?",
    "What's the best Chinese food to order for a party?",
    "How do I clear my cache in Chrome?",
    "I don't code. How do I make a resume?",
    "How do I cancel my gym membership?",
    "My phone charges really slowly. Why?",
    "Should I accept cookies on websites?",
    "Does Instagram care about my data?",
    "How do I deal with a jealous friend?",
    "Can I return shoes I bought online for a refund?",
    "What's the best way to bake chocolate chip cookies?",
]

PREFIXES = ("technology.app_store.", "technology.social_aspects.", "technology.web_basics.")


def note(msg):
    return Bot(1).respond(msg).note or ""


class TechAspectTests(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith(PREFIXES), note(msg))


if __name__ == "__main__":
    unittest.main()
