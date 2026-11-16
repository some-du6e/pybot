"""Technology knowledge (internet, software, programming, history, security, social media,
troubleshooting): invented phrasings must reach the right entry, and near misses from other
areas (a flu virus, baking cookies, house windows, home alarm systems) must not."""

import unittest

from pybot import Bot


def route(msg):
    return Bot(seed=1).respond(msg)


HITS = [
    # internet basics
    ("Which browser should I use on my new laptop?", "technology.internet.web_browser"),
    ("What does incognito mode actually do?", "technology.internet.private_browsing"),
    ("How do I clear my browsing history and cookies?", "technology.internet.clear_browsing_data"),
    ("What's the difference between http and https?", "technology.internet.http_https"),
    ("Should I use wifi or mobile data when I'm at home?", "technology.internet.wifi_vs_data"),
    ("What's the difference between a modem and a router?", "technology.internet.router_modem"),
    ("What are some good cloud storage options for my photos?", "technology.internet.cloud_storage_options"),
    ("Every website asks me to accept cookies. What are they?", "technology.internet.cookies"),
    ("I travel a lot for work. Do I need a VPN?", "technology.internet.vpn"),
    ("Why do some countries censor websites?", "technology.internet.censorship"),
    ("Can you explain how the internet works?", "technology.internet.what_is_internet"),
    ("Is the world wide web the same thing as the internet?", "technology.internet.web_vs_internet"),
    ("How many Mbps do I need for streaming in 4K?", "technology.internet.speed_needed"),
    ("Is fiber internet worth it compared to cable?", "technology.internet.connection_types"),
    ("What's the best search engine besides Google?", "technology.internet.search_engines"),
    ("I want to make a website for my bakery. Where do I start?", "technology.internet.build_website"),
    # history
    ("Who invented the first computer?", "technology.history.first_computer"),
    ("When was the internet invented?", "technology.history.internet_invented"),
    ("Who created the world wide web?", "technology.history.web_invented"),
    ("What was the first smartphone ever made?", "technology.history.first_phone"),
    ("What was the first personal computer?", "technology.history.first_pc"),
    # software
    ("Are there any free alternatives to Microsoft Word?", "technology.software.word_processors"),
    ("Is Google Sheets as good as Microsoft Excel?", "technology.software.spreadsheets"),
    ("Can you recommend a good note taking app for college?", "technology.software.digital_note_taking"),
    ("My phone keeps asking me to install updates. Should I bother?", "technology.software.updates"),
    ("What's a good free app to edit photos on my phone?", "technology.software.photo_editing"),
    ("What video editing software is good for beginners?", "technology.software.video_editing"),
    ("Which video call app is best for talking to my family abroad?", "technology.software.video_call_apps"),
    ("I have a big video meeting with a client tomorrow. Any tips?", "technology.software.video_call_tips"),
    ("What's the difference between hardware and software?", "technology.software.software_vs_hardware"),
    # programming
    ("Which programming language should I learn first?", "technology.programming.languages"),
    ("What coding languages do I need to build websites?", "technology.programming.languages"),
    ("I want to teach myself to code. Where should I begin?", "technology.programming.learn_to_code"),
    ("My daughter is 9 and wants to try coding. How can she start?", "technology.programming.kids_coding"),
    ("How do I build an app for my small business?", "technology.programming.build_app"),
    # security
    ("How can I keep my laptop safe from malware?", "technology.security.virus_protection"),
    ("I think my computer has a virus. Lots of pop ups keep appearing.", "technology.security.virus_signs"),
    ("Do I really need to pay for antivirus software?", "technology.security.antivirus_choice"),
    ("Can hackers get into my iPhone through a text?", "technology.security.phone_hacking"),
    ("My Facebook account got hacked. What should I do?", "technology.security.hacked_account"),
    ("Is it safe to download apps from outside the app store?", "technology.security.app_safety"),
    ("How do I make a strong password I can actually remember?", "technology.security.passwords"),
    ("Are password managers safe to use?", "technology.security.password_manager"),
    ("I got a weird email saying my bank account is locked. Is it phishing?", "technology.security.phishing"),
    ("Is it safe to use the free wifi at the airport?", "technology.security.public_wifi"),
    ("How can I stop my neighbors from using my wifi?", "technology.security.home_wifi"),
    ("Are Zoom calls private?", "technology.security.video_calls"),
    ("How do I back up my photos from my phone?", "technology.security.backup"),
    ("What are parental controls and how do I set them up?", "technology.security.parental_controls"),
    ("Is the radiation from my wifi router dangerous?", "technology.security.wifi_radiation"),
    # social media
    ("Which social media platforms are the most popular right now?", "technology.social.platforms"),
    ("How do I make my Instagram account more private?", "technology.social.privacy"),
    ("How can I get more followers on TikTok?", "technology.social.grow_audience"),
    ("I spend way too much time on my phone scrolling. How do I stop?", "technology.social.less_scrolling"),
    ("Someone keeps leaving mean comments on my posts. What can I do about cyberbullying?",
     "technology.social.cyberbullying"),
    # troubleshooting, including statements with no question mark
    ("My laptop is so slow lately.", "technology.troubleshoot.slow_computer"),
    ("My phone has gotten really laggy.", "technology.troubleshoot.slow_phone"),
    ("The wifi in my bedroom is so slow.", "technology.troubleshoot.slow_internet"),
    ("Do wifi extenders actually help?", "technology.troubleshoot.slow_internet_phrase"),
    ("My internet keeps dropping every evening.", "technology.troubleshoot.wifi_drops"),
    ("My phone battery dies by lunchtime.", "technology.troubleshoot.phone_battery"),
    ("My laptop battery drains really fast.", "technology.troubleshoot.laptop_battery"),
    ("My phone keeps getting hot while charging.", "technology.troubleshoot.overheating"),
    ("My printer says it's offline even though it's on.", "technology.troubleshoot.printer_connection"),
    ("My printer keeps printing streaks on every page.", "technology.troubleshoot.printer_quality"),
    ("Chrome keeps crashing on my computer.", "technology.troubleshoot.frozen"),
    ("My laptop won't turn on at all.", "technology.troubleshoot.wont_turn_on"),
    ("My phone says storage is full. How can I free up space?", "technology.troubleshoot.storage_full"),
    ("My AirPods keep disconnecting from my phone.", "technology.troubleshoot.bluetooth"),
    ("I forgot my password for my email account.", "technology.troubleshoot.forgot_password"),
    ("My phone won't charge anymore.", "technology.troubleshoot.charging"),
    ("I dropped my phone in the toilet. What should I do?", "technology.troubleshoot.water_damage"),
    ("I cracked my phone screen. Is it worth fixing?", "technology.troubleshoot.cracked_screen"),
    ("My computer keeps restarting by itself.", "technology.troubleshoot.restarts"),
    ("People say they hear an echo when I'm on Teams calls.", "technology.troubleshoot.video_call_audio"),
    ("My Zoom calls keep freezing when I share my screen.", "technology.troubleshoot.video_call_connection"),
]

# Plain definition asks: the glossary module usually answers these; either is on topic.
DEFINITIONS = [
    ("My son asked me what an IP address is and I had no idea.", "technology.internet.ip_address"),
    ("What does DNS stand for?", "technology.internet.dns"),
    ("How does Wi-Fi actually work?", "technology.internet.wifi"),
    ("Everyone keeps saying their stuff is in the cloud. What does that mean?", "technology.internet.cloud"),
    ("What is 5G and is it much faster than 4G?", "technology.internet.5g"),
    ("What's an operating system?", "technology.software.operating_systems"),
    ("What is an algorithm in simple terms?", "technology.programming.algorithm"),
    ("What is ransomware?", "technology.security.malware_what"),
    ("What is two-factor authentication?", "technology.security.two_factor"),
    ("I keep hearing about malware. What is it exactly?", "technology.security.malware_what"),
]

MISSES = [
    "I have the flu virus. How long will it last?",
    "What's the best way to bake chocolate chip cookies?",
    "Should I replace the windows in my house?",
    "What are some common home security systems?",
    "Any life hacks for keeping the kitchen clean?",
    "It's freezing outside today. What should I wear?",
    "Can I make soup in a slow cooker?",
    "My car battery keeps dying. What should I do?",
    "What language should I learn before traveling to Spain?",
    "I'm a software engineer and feel burned out. Any tips?",
    "I'm thinking about a career in cybersecurity. What degree do I need?",
    "I'm having trouble communicating with my grandparents. They don't use the internet.",
    "Is it safe to shop online with my debit card?",
    "How much screen time is okay for my 4 year old?",
    "Can you recommend a good zoom lens for wildlife photography?",
    "I'm stuck on a level in my video game.",
    "We have a backup plan if it rains at the wedding.",
    "Our team keeps losing. How do we improve?",
    "I'm going to a networking event. How do I make a good connection?",
    "How much fiber should I eat each day?",
    "Should I get a phone with 128GB of storage?",
]


class TechnologyRoutingTest(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            got = route(msg).note
            self.assertEqual(got, want, msg)

    def test_definitions_stay_on_topic(self):
        for msg, want in DEFINITIONS:
            got = route(msg).note
            self.assertTrue(got == want or got.startswith("glossary."), "%s -> %s" % (msg, got))

    def test_near_misses_stay_out(self):
        for msg in MISSES:
            got = route(msg).note
            self.assertFalse(got.startswith("technology."), "%s -> %s" % (msg, got))

    def test_language_answer_follows_domain(self):
        self.assertIn("Unity", route("What programming language is used for making games?").text)
        self.assertIn("Swift", route("What coding language is used for iPhone apps?").text)
        self.assertIn("HTML", route("What programming languages do web developers use?").text)
        self.assertIn("SQL", route("What programming language is best for data analysis?").text)

    def test_replies_are_short(self):
        for msg, _ in HITS:
            self.assertLessEqual(len(route(msg).text), 500, msg)


if __name__ == "__main__":
    unittest.main()
