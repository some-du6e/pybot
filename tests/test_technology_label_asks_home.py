"""Technology label asks, round 3 (#860): pybot/knowledge/technology/label_asks_home.py."""
import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=3).respond(msg)


class LabelAsksHomeTest(unittest.TestCase):
    CASES = [
        ("How many files fit on one of those old floppy disks?", "technology.labels.floppy_disk"),
        ("When did home computers become common?", "technology.labels.home_computers"),
        ("Why was the Commodore 64 so popular back then?", "technology.labels.home_computers"),
        ("Why do programmers call mistakes in code bugs?", "technology.labels.computer_bug_word"),
        ("Is Moore's law still true today?", "technology.labels.moores_law"),
        ("Who invented the computer mouse?", "technology.labels.first_mouse"),
        ("How did early computers get so much smaller?", "technology.labels.early_computers_huge"),
        ("My cursor moves on its own sometimes. Is someone hacking me?", "technology.labels.remote_access_signs"),
        ("How do I fill out a PDF form on my laptop?", "technology.labels.edit_pdf"),
        ("What app can I use to make a photo slideshow for our anniversary?", "technology.labels.photo_slideshow"),
        ("Our school website looks weird in Safari. Why?", "technology.labels.site_breaks_in_browser"),
        ("Links keep opening in Edge. How do I make Chrome my default?", "technology.labels.default_browser"),
        ("How do I set up a Google Home routine for when I leave for work?", "technology.labels.smart_routines"),
        ("Can my porch light turn on at sunset with a smart bulb?", "technology.labels.lights_on_arrival"),
        ("Will my coffee machine work with Alexa on a timer?", "technology.labels.coffee_smart_plug"),
        ("My landlord won't let me drill holes. Can I still get a smart doorbell?",
         "technology.labels.renter_smart_home"),
        ("I have smart plugs from three different brands. Can one app run them all?", "technology.labels.mixed_brands"),
        ("Is my Samsung TV spying on me?", "technology.labels.smart_tv_tracking"),
        ("Do Ring doorbell owners have to give footage to the police?", "technology.labels.police_recordings"),
        ("Can a Roomba send pictures of my house to the cloud?", "technology.labels.robot_vacuum_privacy"),
        ("I can't stop doomscrolling before bed. Is it hurting me?", "technology.labels.news_doomscrolling"),
        ("Why do I get anxious when I'm away from my phone?", "technology.labels.notification_anxiety"),
        ("Playing VR makes me dizzy after ten minutes. Any fixes?", "technology.labels.vr_motion_sickness"),
        ("Is virtual reality bad for my son's eyes?", "technology.labels.vr_eyes"),
        ("Do warehouse workers really wear exoskeletons?", "technology.labels.factory_exoskeleton"),
        ("I got a Zoom invite from someone I don't know. Is it a scam?", "technology.labels.fake_meeting_link"),
    ]

    MISSES = [
        "Why do insects have exoskeletons?",
        "How do I get rid of a mouse in my kitchen?",
        "We're going on a safari in Tanzania. What should I pack?",
        "My car headlights turn on automatically. Can I turn that off?",
        "What's a good morning routine for productivity?",
        "How do I send a Zoom link to my team?",
        "I have a stomach bug. What should I eat?",
        "What's the best robot vacuum for pet hair?",
        "How do I convert a Word document to PDF?",
        "I rent an apartment. Is renters insurance worth it?",
        "My dog gets sick in the car. What can I do?",
        "Does the Quest 3 have eye tracking?",
        "What was the first computer?",
    ]

    def test_cases(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                c = ask(msg)
                self.assertEqual(c.note, note)
                self.assertLess(len(c.text), 480)

    def test_misses(self):
        for msg in self.MISSES:
            with self.subTest(msg=msg):
                note = ask(msg).note or ""
                self.assertFalse(note.startswith("technology.labels."), msg)


if __name__ == "__main__":
    unittest.main()
