"""Recording apps: a screen, voice, lecture or interview recorder is not music production software
(the music rows used to take any "recording" ask, task #185), and recording music still gets the
music answers."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=0).respond(msg).note or ""


class RecordingAppsTest(unittest.TestCase):
    def test_voice_and_lectures(self):
        for msg in ("Which voice recorder app is best for an Android phone?",
                    "I want to record my lectures at university. What app should I use?",
                    "Is there a good app for taking voice memos?",
                    "How can I record an interview on my phone?"):
            self.assertEqual(note(msg), "technology.recording.voice", msg)

    def test_screen(self):
        for msg in ("What's the easiest way to record my laptop screen?",
                    "Any free screen recorder software for Windows?"):
            self.assertEqual(note(msg), "technology.howto.screen_recording", msg)

    def test_podcast_recording_is_making_one(self):
        self.assertEqual(note("We want to try recording a podcast at home. What app should we use?"),
                         "ent.start_podcast")

    def test_music_recording_stays_music(self):
        for msg in ("What's a good app to record songs on my phone?",
                    "What software do I need to record my band?"):
            n = note(msg)
            self.assertFalse(n.startswith("technology.recording"), msg + " -> " + n)
            self.assertIn("music", n, msg + " -> " + n)


if __name__ == "__main__":
    unittest.main()
