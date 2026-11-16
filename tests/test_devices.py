import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=7).respond(msg)


class DevicesHitTest(unittest.TestCase):
    """Unseen phrasings: each must reach the device module with the right entry."""

    CASES = [
        ("Which smartwatch should I get if I have an Android phone?", "smartwatch.popular"),
        ("My son starts college soon. What kind of laptop should he get?", "computers.laptop_student"),
        ("What should I look for when buying headphones?", "headphones.choose"),
        ("We're thinking about a smart thermostat. Is it worth it?", "smart_thermostat.about"),
        ("What does a fitness tracker actually do?", "fitness_tracker.about"),
        ("Should I get a Kindle or an iPad for reading in bed?", "computers.kindle_vs_tablet"),
        ("Is a mac better than a windows pc for a beginner?", "computers.mac_vs_pc"),
        ("how is a smart watch different from a fitness band", "wearables.smartwatch_vs_tracker"),
        ("I'm new to photography. What camera should I start with?", "camera.choose"),
        ("what does iso mean on my camera", "camera.iso"),
        ("How much RAM do I need in a laptop for college?", "computers.ram"),
        ("I want to get my mom a smart speaker. Which one is best?", "smart_speaker.popular"),
        ("Do Alexa devices record everything we say at home?", "smart_home.always_listening"),
        ("What can a video doorbell do?", "video_doorbell.about"),
        ("I'm thinking about buying a VR headset. What are some good ones?", "vr_headset.popular"),
        ("What can smart glasses do?", "smart_glasses.about"),
        ("My daughter is 11. Is it time for her first phone?", "phones.kids_first_phone"),
        ("I'm looking for a good gaming laptop. Any recommendations?", "gaming_pc.popular"),
        ("Which laptop is best for gaming on a budget?", "computers.laptop_budget"),
        ("What's the difference between an SSD and a hard drive?", "computers.ssd_vs_hdd"),
        ("iphone or android, which should i buy?", "phones.iphone_vs_android"),
        ("Any new trends in mobile phones lately?", "phones.trends"),
        ("I want to start vlogging. What gear do I need?", "camera.video_creator_gear"),
        ("What tablet is good for a 6 year old kid?", "computers.tablet_kids"),
        ("I'm curious about smart rings. What do they do?", "smart_ring.about"),
        ("What are the different types of cameras?", "camera.types"),
        ("We'd like to make our house smarter. Where should we start?", "smart_home.choose"),
        ("Should I buy an inkjet or a laser printer?", "computers.inkjet_vs_laser"),
        ("What size TV should I get for a small living room?", "tv.size"),
        ("What are the best noise cancelling headphones?", "headphones.popular"),
        ("How does noise cancelling work?", "audio.noise_cancelling"),
        ("Is it OK to leave my phone charging overnight?", "power.charge_overnight"),
        ("Can I take a power bank in my checked luggage?", "power.bank_on_plane"),
        ("How does a camera work?", "camera.how_it_works"),
        ("What are some popular wearable gadgets?", "wearables.popular"),
        ("I just got a new iPhone! Any tips?", "smartphone.tips"),
        ("We finally bought a new TV for the living room.", "tv.tips"),
        ("I got my first DSLR for my birthday. Where should I start?", "dslr.tips"),
        ("Which console should we get for our kids?", "gaming.console_kids"),
        ("PS5 or Xbox, which one is better?", "gaming.playstation_vs_xbox"),
        ("Is it better to game on a console or a PC?", "gaming.console_vs_pc"),
        ("My phone is 4 years old. Should I upgrade?", "phones.upgrade"),
        ("How long do iPhones usually last?", "phones.lifespan"),
        ("What's a good phone for my elderly mother?", "phones.seniors"),
        ("How do I move everything from my old Android to a new iPhone?", "phones.transfer_data"),
        ("We're going snorkeling in Hawaii. What camera should I bring for underwater shots?", "camera.underwater"),
        ("What's the difference between optical and digital zoom?", "camera.optical_vs_digital_zoom"),
        ("Do I need a home security system?", "home_security.about"),
        ("Can an Apple Watch detect heart problems?", "wearables.watch_health"),
        ("How long does a Garmin watch battery last?", "wearables.watch_battery"),
        ("What's a good smartwatch for a 9 year old?", "wearables.watch_kids"),
        ("Kindle or Kobo, which e-reader is better?", "computers.kindle_vs_kobo"),
        ("Is a smart TV better than a regular TV with a Roku?", "tv.smart_vs_regular"),
        ("What headphones are safe for a toddler?", "audio.headphones_kids"),
        ("What's the best way to build a gaming PC?", "gaming.build_pc"),
        ("My photos always come out too dark. What is exposure?", "camera.exposure"),
        ("How can I take better pictures of my kids with my phone?", "camera.photo_tips"),
        ("Are AirPods worth it?", "airpods.about"),
        ("Will AirPods work with my Samsung phone?", "audio.airpods_android"),
        ("Can I use an Apple Watch with an Android phone?", "wearables.apple_watch_android"),
        ("Could an iPad replace my laptop for college?", "computers.ipad_as_laptop"),
        ("What should I do with my old iPhone?", "phones.old_phone"),
        ("Should I buy my next phone unlocked or from my carrier?", "phones.unlocked"),
        ("I'm traveling to Italy. How does an eSIM work?", "phones.esim"),
        ("What's the difference between USB-C and Lightning?", "power.usbc_vs_lightning"),
        ("Is fast charging bad for my phone battery?", "power.fast_charging"),
        ("What laptop is good for video editing?", "computers.editing_machine"),
        ("Which camera should I get for bird photography?", "camera.wildlife"),
        ("I'm thinking of a robot vacuum. Do they really work on carpet?", "robot_vacuum.about"),
        ("I'm new to photography. What are the basics I should focus on?", "camera.photo_basics"),
        ("Going to Peru next month and want great photos on my trip. Any advice?", "camera.travel_photos"),
        ("Why should I get a smart speaker?", "smart_speaker.about"),
        ("Which brand makes the best laptops?", "laptop.popular"),
        ("Is a smartwatch a good gift for my dad?", "smartwatch.about"),
        ("What features should I look for in a smartwatch?", "smartwatch.choose"),
        ("Can smart lights save me money?", "smart_home.energy_saving"),
        ("I need a new laptop.", "laptop.choose"),
        ("Thinking about getting an Apple Watch, thoughts?", "smartwatch.about"),
        ("How does a smartwatch track heart rate?", "wearables.heart_rate_sensor"),
        ("What's the most popular smartphone?", "smartphone.popular"),
        ("good headphones under 100?", "headphones.popular"),
        ("Tell me about smart lighting.", "smart_lighting.about"),
        ("What's the point of a smart plug?", "smart_plug.about"),
    ]

    def test_cases(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                c = ask(msg)
                self.assertEqual((c.module, c.note), ("devices", note))

    def test_answer_is_short_and_specific(self):
        c = ask("I'm planning to buy a new phone. What are the popular ones?")
        self.assertIn("Pixel", c.text)
        self.assertLess(len(c.text), 500)


class DevicesNearMissTest(unittest.TestCase):
    """Messages that mention a device word but are not asking about the device."""

    MISSES = [
        "My teenager is always on her phone. How can I get her to put it down?",
        "What's a good age to let my kid watch TV?",
        "I need to wear something smart for a job interview. Any ideas?",
        "Is smart clothing appropriate for a wedding?",
        "What's a good recipe for apple pie?",
        "Do apples help with weight loss?",
        "My phone screen cracked. What should I do?",
        "My laptop keeps crashing. What should I do?",
        "I just got a new puppy! Any tips?",
        "I just got a new job. Any tips for my first week?",
        "I just got a new phone but the screen is already cracked.",
        "How can I console my friend after her breakup?",
        "What's a good keyboard for a beginner piano player?",
        "I want to switch careers. How do I transfer my skills?",
        "How much sun exposure do I need for vitamin D?",
        "How do I print photos of my vacation?",
        "How can I recycle more at home?",
        "I forgot my passcode and my phone is locked. What do I do?",
        "What animals can I see on a safari in Kenya?",
        "Do these stretches really work for back pain?",
        "How do I become a professional wedding photographer?",
        "What's the best way to organize my vacation photos?",
        "Good morning! How are you?",
        "best way to clean a laptop screen?",
        "Why should I get a dog?",
        "I need a new pair of running shoes.",
        "What is the best app for editing photos on my phone?",
        "What's a good case for my iPhone?",
        "What TV shows do you recommend?",
        "What are some good beats for studying?",
        "What is a monitor lizard?",
        "How can I reduce echo in my room?",
        "What kind of film should I watch tonight?",
        "What's the difference between a film and a movie?",
        "How do I change the ring on my doorbell?",
        "What is a smart goal?",
        "I'm getting a new laptop. What antivirus should I use?",
        "What was the first phone ever made?",
    ]

    def test_misses(self):
        for msg in self.MISSES:
            with self.subTest(msg=msg):
                self.assertNotEqual(ask(msg).module, "devices")


if __name__ == "__main__":
    unittest.main()
