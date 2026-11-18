"""Technology knowledge (internet, software, programming, history, security, social media,
troubleshooting): invented phrasings must reach the right entry, and near misses from other
areas (a flu virus, baking cookies, house windows, home alarm systems) must not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _technology_only():
    """A knowledge module that sees only the technology entries, so these tests check how they
    match without depending on what other modules answer."""
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: [e for e in real() if str(e.get("id", "")).startswith("technology.")]
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_TECH = _technology_only()


class _Reply(object):
    def __init__(self, text="", note=""):
        self.text, self.note = text, note


def route(msg):
    found = _TECH.propose(make_turn(msg), Context(1, {}, []))
    return _Reply(found[0].text, found[0].note) if found else _Reply()


HITS = [
    # internet basics
    ("Which browser should I use on my new laptop?", "technology.everyday.browser_choice"),
    ("How do I clear my browsing history and cookies?", "technology.internet.clear_browsing_data"),
    ("What's the difference between http and https?", "technology.internet.http_https"),
    ("Should I use wifi or mobile data when I'm at home?", "technology.internet.wifi_vs_data"),
    ("What's the difference between a modem and a router?", "technology.internet.router_modem"),
    ("What are some good cloud storage options for my photos?", "technology.internet.cloud_storage_options"),
    ("Every website asks me to accept cookies. What are they?", "technology.internet.cookies"),
    ("I travel a lot for work. Do I need a VPN?", "technology.internet.vpn"),
    # "Why do some countries censor websites?" goes to web_basics.censorship_countries since 9cb2e79
    # (task to restore it filed by L1y-w2); the why-ask still reaches the explanation here.
    ("Why would a government censor the internet?", "technology.internet.censorship"),
    ("How do I cancel my fitness app subscription?", "technology.app_store.cancel_subscription"),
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
    ("Is Google Sheets as good as Microsoft Excel?", "technology.everyday.sheets_vs_excel"),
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
    ("Is it safe to download apps from outside the app store?", "technology.device_aspects.sideload_apps"),
    ("How do I make a strong password I can actually remember?", "technology.security.passwords"),
    ("Are password managers safe to use?", "technology.everyday.password_manager_safe"),
    # "is this message phishing?" gets a verdict by claimed sender; general phishing asks get the explainer
    ("I got a weird email saying my bank account is locked. Is it phishing?",
     "technology.security_checks.scam_message"),
    ("How do I spot a phishing email?", "technology.security.phishing"),
    ("What should I do if I get a phishing text?", "technology.security.phishing"),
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
    ("The wifi in my bedroom is so slow.", "technology.everyday.wifi_weak_room"),
    ("Do wifi extenders actually help?", "technology.owner_asks.mesh_wifi"),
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
    ("I cracked my phone screen. Is it worth fixing?", "technology.repair.fix_or_replace"),
    ("My phone screen is cracked. How do I fix it?", "technology.troubleshoot.cracked_screen"),
    ("My computer keeps restarting by itself.", "technology.troubleshoot.restarts"),
    ("People say they hear an echo when I'm on Teams calls.", "technology.troubleshoot.video_call_audio"),
    ("My Zoom calls keep freezing when I share my screen.", "technology.troubleshoot.video_call_connection"),
    ("I can never hear anyone on Teams meetings, but they can hear me.", "technology.troubleshoot.video_call_audio"),
    ("Our wifi says connected but there's no internet.", "technology.troubleshoot.wifi_drops"),
    # everyday how-tos
    ("How do you take a screenshot on a Mac?", "technology.howto.screenshot"),
    ("Can I connect my laptop to the TV to watch a movie?", "technology.howto.phone_to_tv_ask"),
    ("How do I get my photos off my phone and onto my computer?", "technology.howto.photos_to_computer"),
    ("I lost my iPhone at the mall. How can I find it?", "technology.owner_asks.phone_stolen"),
    ("Is it better to shut down my laptop or just let it sleep?", "technology.howto.shutdown_or_sleep"),
    ("How should I recycle my old phone?", "technology.howto.old_devices"),
    ("Any tips for organizing my digital photos?", "technology.howto.organize_files"),
    ("I stare at screens all day for work and my eyes hurt.", "technology.howto.eye_strain"),
    ("My dad wants to learn how to use video calls. How can I teach him?", "technology.howto.helping_elders"),
    ("How do I uninstall programs I don't use on Windows?", "technology.howto.uninstall"),
    ("What are the most useful keyboard shortcuts?", "technology.howto.keyboard_shortcuts"),
    ("I forgot the wifi password. How can I find it?", "technology.howto.wifi_password"),
    ("Can you suggest an app for my to do list?", "technology.howto.todo_apps"),
    ("Is Ubuntu a good choice for an old laptop?", "technology.howto.linux"),
    # more security and AI
    ("Is it safe to store my documents in Google Drive?", "technology.security.cloud_safety"),
    ("Is it safe to use my debit card for online shopping?", "technology.security.shopping_online"),
    ("How can I tell if an online store is a scam website?", "technology.security.website_check"),
    ("How do I stop getting so much spam in my email?", "technology.security.spam_email"),
    ("I keep getting robocalls. How do I block them?", "technology.security.spam_calls"),
    ("How do I limit what my kids can see on YouTube?", "technology.security.kids_online"),
    ("Will artificial intelligence replace teachers?", "technology.ai.jobs"),
    ("Is it dangerous to rely on ChatGPT for medical facts?", "technology.ai.risks"),
    ("How do AI chatbots actually learn?", "technology.ai.how_it_works"),
    ("Should I start investing in Bitcoin?", "technology.crypto.investing"),
    # round 3: calls, history, social media, coding
    ("How do I share my screen during a Zoom meeting?", "technology.software.screen_share"),
    ("Is it possible to record a Teams meeting?", "technology.software.record_call"),
    ("Can I blur my background on video calls?", "technology.software.call_background"),
    ("Who is known as the father of computers?", "technology.history.first_computer"),
    ("Who invented the computer mouse?", "technology.history.computer_mouse"),
    ("When was Google founded and by whom?", "technology.history.founders"),
    ("What was the very first social network?", "technology.history.first_social_media"),
    ("What is the Turing test?", "technology.history.turing"),
    ("What was the first programming language?", "technology.history.first_program"),
    ("Is social media bad for your mental health?", "technology.social.pros_cons"),
    ("How do I permanently delete my Instagram account?", "technology.social.delete_account"),
    ("What's the best time to post on TikTok?", "technology.social.when_to_post"),
    ("How should I promote my small business on social media?", "technology.social.for_business"),
    ("How long does it take to learn programming?", "technology.programming.how_hard"),
    ("What does a front end developer do compared to back end?", "technology.programming.front_back_end"),
    ("What does ISP stand for?", "technology.internet.isp"),
    # round 4
    ("Which platform is best for starting a blog?", "technology.internet.blog_platform"),
    ("How can my small business avoid cyber attacks?", "technology.security.small_business"),
    ("How can I learn touch typing?", "technology.howto.typing"),
    ("What apps do I need for working remotely?", "technology.software.remote_work_tools"),
    ("My laptop fan is really loud all of a sudden.", "technology.troubleshoot.computer_noise"),
    ("My Gmail is not sending emails.", "technology.internet.email_problems"),
    ("The wifi works on every device except my laptop.", "technology.troubleshoot.wifi_drops"),
    ("Is Wi-Fi 6 worth it over Wi-Fi 5?", "technology.internet.wifi_generations"),
    ("What was the first video game ever made?", "technology.history.first_video_game"),
    ("How does GPS work without internet?", "technology.internet.gps"),
    ("Is it safe to check email on a library computer?", "technology.security.public_computer"),
    ("How can I tell if a video is a deepfake?", "technology.security.deepfakes"),
    ("I just joined Instagram. Any tips?", "technology.social.get_started"),
    ("Why do I keep seeing ads for things I searched for on Google?", "technology.security.targeted_ads"),
    ("Can you explain how blockchain works?", "technology.crypto.blockchain_how"),
    ("Should our company use Zoom or Google Meet?", "technology.software.zoom_vs_teams"),
    ("I want to learn about AI. Where do I begin?", "technology.ai.learn_ai"),
    ("I keep getting spam texts from random numbers.", "technology.security.spam_texts"),
    ("How do I send a big file that's too large for email?", "technology.internet.large_files"),
    # apps by purpose, asked from any area
    ("Can you recommend a good workout app for beginners?", "technology.apps.fitness"),
    ("Is there an app that can teach me piano?", "technology.apps.music_making"),
    ("What software do people use to make beats?", "technology.apps.music_making"),
    ("Should I get Spotify or Apple Music?", "technology.apps.music_streaming"),
    ("Are there any good learning apps for my preschooler?", "technology.apps.kids_learning"),
    ("What are the best websites to learn new skills online?", "technology.apps.online_courses"),
    ("Do you know any free online courses about world history?", "technology.apps.online_courses"),
    ("Which app is best for practicing Japanese vocabulary?", "technology.apps.language_learning"),
    ("Are there any apps that help with anxiety and stress?", "technology.apps.meditation"),
    ("Any good apps for saving recipes?", "technology.apps.recipes"),
    ("What apps are useful for planning a road trip?", "technology.apps.travel"),
    ("What's a good app for audiobooks?", "technology.apps.reading"),
    ("What are the best websites to buy a gaming PC?", "technology.apps.electronics_shops"),
    ("What app can I use to identify a song?", "technology.apps.song_id"),
]

# Plain definition asks: in the full bot the glossary module usually answers these first.
DEFINITIONS = [
    ("My son asked me what an IP address is and I had no idea.", "technology.internet.ip_address"),
    ("What does DNS stand for?", "technology.internet.dns"),
    ("How does Wi-Fi actually work?", "technology.internet.wifi"),
    ("Everyone keeps saying their stuff is in the cloud. What does that mean?", "technology.internet.cloud"),
    ("What is 5G and is it much faster than 4G?", "technology.device_aspects.five_g_worth"),
    ("What's an operating system?", "technology.software.operating_systems"),
    ("What is an algorithm in simple terms?", "technology.programming.algorithm"),
    ("What is ransomware?", "technology.security.malware_what"),
    ("What is two-factor authentication?", "technology.security.two_factor"),
    ("I keep hearing about malware. What is it exactly?", "technology.security.malware_what"),
    ("What does incognito mode actually do?", "technology.internet.private_browsing"),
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
    "How much screen time is okay for my 4 year old?",
    "Can you recommend a good zoom lens for wildlife photography?",
    "I'm stuck on a level in my video game.",
    "We have a backup plan if it rains at the wedding.",
    "Our team keeps losing. How do we improve?",
    "I'm going to a networking event. How do I make a good connection?",
    "How much fiber should I eat each day?",
    "Should I get a phone with 128GB of storage?",
    "Is it safe for my kids to play outside alone?",
    "I'd like to teach my mom how to bake bread.",
    "Should I turn off the AC at night?",
    "My car is acting weird when I brake.",
    "How do I clean the screen door?",
    "Is it safe to eat raw cookie dough?",
    "Should I shut down my small business for the holidays?",
    "Is Gemini a good match for a Leo? I'm a little worried.",
    "I'm concerned about the accuracy of my bathroom scale.",
    "Is Facebook Marketplace worth it for selling furniture?",
    "How does weather affect my mood?",
    "The back end of my car is making noise.",
    "Is a python a good pet snake for beginners?",
    "How long does it take to learn Spanish?",
    "Who founded the Red Cross?",
    "How do I change the background on my phone's lock screen?",
    "Is it better to work in teams or alone?",
    "How do I protect my small business from lawsuits?",
    "How can I reduce noise from the street coming through my windows?",
    "Any tips for getting better at ping pong?",
    "My dog's GPS collar keeps losing signal.",
    "What's a good travel blog to read about Japan?",
    "My neighbors are so loud at night.",
    "How do I write a professional email to my boss?",
    "Is there a good app to keep my dog calm during storms?",
    "What's a good app to read PDFs on my phone?",
    "Are there online resources for caregivers?",
    "What are some fun board games for kids that are educational?",
    "What's the best way to learn Spanish?",
    "What music should I listen to while studying?",
]


class TechnologyRoutingTest(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            got = route(msg).note
            self.assertEqual(got, want, msg)

    def test_definitions_stay_on_topic(self):
        for msg, want in DEFINITIONS:
            got = route(msg).note
            self.assertEqual(got, want, msg)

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
