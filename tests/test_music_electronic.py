"""Electronic instruments and studio gear (pybot/glossary/music_electronic.py), and album picks
(pybot/knowledge/lists/music_albums.py): invented asks reach their entry, and other senses of the
same words stay away (task #185)."""

import unittest

from pybot import Bot


def note(msg):
    return Bot(seed=0).respond(msg).note or ""


class MusicElectronicTest(unittest.TestCase):
    def test_terms(self):
        for msg, term in (("What is a theremin and how do you play it?", "theremin"),
                          ("What is a drum machine used for?", "drum machine"),
                          ("I keep hearing about samplers. What's a sampler in music production?", "sampler"),
                          ("What is a looper pedal?", "loop pedal"),
                          ("I'm buying my first guitar. What is an effects pedal?", "effects pedal"),
                          ("What are electronic drums?", "electronic drum kit"),
                          ("Is a digital piano good for beginners? What is a digital piano exactly?", "digital piano"),
                          ("What is a DJ controller?", "dj controller")):
            self.assertIn(term, note(msg), msg)

    def test_other_senses(self):
        for msg in ("We ordered the sampler platter. What is a sampler at a restaurant?",
                    "What is a midi skirt?",
                    "What's a stand mixer best for?"):
            n = note(msg)
            self.assertNotIn("music_electronic", n)
            self.assertNotIn("sampler", n, msg)
            self.assertNotIn("mixing desk", n, msg)

    def test_album_picks(self):
        self.assertEqual(note("Can you recommend a great album to listen to this weekend?"), "music.albums")
        self.assertNotEqual(note("I'm looking for new music. Can you recommend some 90s albums?"), "music.albums")


if __name__ == "__main__":
    unittest.main()
