"""Camera owners' asks about one setting, feature or film choice (pybot/knowledge/technology/devices/cameras.py)."""
import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=3).respond(msg)


class CameraOwnerAsksTest(unittest.TestCase):
    CASES = [
        ("Which camera features matter for shooting my daughter's volleyball matches?", "camera.action_features"),
        ("My camera's pictures under the kitchen lights look yellow. How do I fix that?", "camera.white_balance"),
        ("what does white balance do on a camera", "camera.white_balance"),
        ("Got a mirrorless camera for Christmas. Is it worth learning manual mode or is auto fine?",
         "camera.auto_vs_manual"),
        ("What is shutter priority mode on my Nikon camera?", "camera.auto_vs_manual"),
        ("Can I take my DSLR out when it's drizzling or will it get ruined?", "camera.weather_sealing"),
        ("What settings should I use to photograph fireworks on the 4th of July?", "camera.fireworks"),
        ("What settings do I need to photograph the northern lights?", "camera.night_sky"),
        ("Is there a way to use my Sony camera as a webcam for meetings?", "camera.as_webcam"),
        ("Does a camera really need a flip screen for YouTube?", "camera.flip_screen"),
        ("What features should a camera for vlogging have?", "camera.vlog_features"),
        ("Should I film my vacation in 4K or 1080p on my camera?", "camera.4k_vs_1080p"),
        ("Is shooting in 4K on my mirrorless camera worth the storage?", "camera.4k_video"),
        ("Why are so many photographers still shooting film in 2024?", "camera.why_film"),
        ("Why is film photography so popular with teenagers?", "camera.film_comeback"),
        ("What film should I load in my old 35mm camera?", "camera.film_stock_ask"),
        ("Is Portra 400 a good film for a beginner?", "camera.film_stock"),
        ("Are disposable cameras still a thing?", "camera.disposable"),
        ("What's a good film camera to start with?", "film_camera.choose"),
        ("What are the most popular film cameras?", "film_camera.popular"),
        ("What batteries does my old Canon AE-1 film camera take?", "camera.film_batteries"),
        ("How do I know if the film is loaded properly in my 35mm camera?", "camera.load_film"),
        ("How can I send pictures from my mirrorless camera to my iPhone?", "camera.transfer_to_phone"),
    ]

    def test_cases(self):
        for msg, note in self.CASES:
            with self.subTest(msg=msg):
                c = ask(msg)
                self.assertEqual((c.module, c.note), ("devices", note))
                self.assertLess(len(c.text), 480)

    MISSES = [
        "What kind of film should we watch on movie night?",
        "Should I learn to drive a manual or an automatic car?",
        "My dog hides under the bed during fireworks. How can I help him?",
        "My spray tan looks orange in every photo, how do I fix it?",
        "Is it okay to leave my security camera out in the rain?",
        "Where is the best place to see the northern lights?",
        "Should I buy a 4K TV or stick with 1080p?",
        "Is it worth getting a webcam for my laptop?",
        "What's a good camera for my 7 year old?",
        "Why film your workouts at the gym?",
        "How do I take better photos with my camera than on my phone?",
        "How do I load the dishwasher properly?",
        "What's a good 4K action camera for skiing?",
        "Is a 4K drone worth it for a beginner?",
    ]

    def test_misses(self):
        for msg in self.MISSES:
            with self.subTest(msg=msg):
                c = ask(msg)
                self.assertFalse(c.note.startswith(("camera.action", "camera.white", "camera.auto", "camera.weather",
                                                    "camera.fireworks", "camera.night", "camera.as_", "camera.flip",
                                                    "camera.vlog_f", "camera.4k", "camera.why", "camera.film_c",
                                                    "camera.film_s", "camera.disposable", "camera.film_b",
                                                    "camera.load", "camera.transfer")), (msg, c.note))


if __name__ == "__main__":
    unittest.main()
