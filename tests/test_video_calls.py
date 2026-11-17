"""Video calls (pybot/knowledge/technology/video_calls.py): etiquette, audio dropouts, gatecrashers,
lighting and recording asks reach their entries through the whole bot, and near misses (relationships,
diets, in-person meetings, phone spam, filming people) stay out."""

import unittest

from pybot.core.bot import Bot

HITS = [
    ("Do we really have to keep our cameras on in every Teams meeting?", "technology.video_calls.camera_etiquette"),
    ("Would it be unprofessional to turn my video off during a long webinar?", "technology.video_calls.camera_etiquette"),
    ("Should I stay muted in a big Zoom call when I'm not the one talking?", "technology.video_calls.mute_etiquette"),
    ("Is chewing gum on camera during a Zoom interview a bad look?", "technology.video_calls.eating"),
    ("Is it okay to leave a Zoom class early if I have a doctor's note?", "technology.video_calls.late_or_early"),
    ("Can I hop off a Teams call before it ends without being rude?", "technology.video_calls.late_or_early"),
    ("My cousins all talk at once on our Sunday FaceTime calls. How do we take turns?",
     "technology.video_calls.talking_over"),
    ("Back-to-back Zoom meetings leave me totally drained. What helps?", "technology.video_calls.fatigue"),
    ("My spare room is cluttered and it shows on webcam. How can I look more presentable?",
     "technology.video_calls.look_professional"),
    ("There's a window behind my desk and I look like a silhouette on Zoom. How do I fix it?",
     "technology.video_calls.lighting"),
    ("My coworkers say my voice cuts out on Microsoft Teams. What's going on?", "technology.video_calls.robotic_audio"),
    ("On Discord my friends say I sound like a robot. Why?", "technology.video_calls.robotic_audio"),
    ("Trolls got into our school's Zoom and shared awful pictures. How can we keep them out next time?",
     "technology.video_calls.uninvited_guests"),
    ("Is it legal to record a Google Meet meeting without telling everyone?", "technology.video_calls.recording_consent"),
    ("My webcam won't show up in Zoom, it's just a black screen.", "technology.video_calls.camera_not_working"),
]

MISSES = [
    "My girlfriend is breaking up with me over FaceTime. What do I do?",
    "I'm cutting out sugar before my big meeting. Any tips?",
    "Is it rude to eat during a meeting at the office?",
    "What should I eat before a big meeting?",
    "Strangers keep calling me from random numbers. How do I stop the calls?",
    "How do I stop strangers from messaging me online?",
    "Is it legal to record a video of someone without permission?",
    "I'm tired of Zoom. What are some alternatives?",
    "Zoom is draining my laptop battery.",
    "What's a good webcam for my home office?",
    "Should I join a Zoom meeting early?",
    "Is it too late to start a YouTube video channel at 40?",
    "Why is my webcam light on when I'm not on a call?",
    "How do I deal with coworkers who talk over me in meetings?",
    "How can I blur my background on Zoom?",
]


def note(msg):
    return Bot(1).respond(msg).note or ""


class VideoCallTests(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            with self.subTest(msg=msg):
                self.assertEqual(note(msg), want)

    def test_misses(self):
        for msg in MISSES:
            with self.subTest(msg=msg):
                self.assertFalse(note(msg).startswith("technology.video_calls."), note(msg))


if __name__ == "__main__":
    unittest.main()
