"""Music aspects in pybot/knowledge/music/aspects_more.py and the glossary terms beside them
(one-hit wonder, diss track, mumble rap, modular synth): invented messages and near misses, never
dev prompts. One file, so the suite warms the bot once."""

import unittest

from pybot import Bot

# (message, module, entry the reply must come from, a word the reply must contain)
CASES = [
    ("What's a one-hit wonder?", "glossary", "glossary.def:one hit wonder", "Macarena"),
    ("Name a few famous one-hit wonders?", "knowledge", "music.one_hit_wonders", "Tubthumping"),
    ("What's a diss track?", "glossary", "glossary.def:diss track", "Hit 'Em Up"),
    ("What is mumble rap?", "glossary", "glossary.def:mumble rap", "Future"),
    ("What is Eurorack?", "glossary", "glossary.def:modular synth", "patch cables"),
    ("Should I switch to Tidal from Spotify?", "knowledge", "music.stream.tidal", "lossless"),
    ("Can my girlfriend and I build a shared playlist on Spotify?", "knowledge", "music.stream.collab_playlist",
     "Invite collaborators"),
    ("We inherited an old upright. How often does a piano need tuning?", "knowledge", "music.gear.piano_tuning",
     "humidity"),
    ("Which drumsticks should my daughter get for her first lessons?", "knowledge", "music.gear.drumsticks", "5A"),
    ("The toms on my drum set sound awful. How do I tune them?", "knowledge", "music.gear.drum_tuning",
     "star pattern"),
    ("What's the best first instrument for a 4 year old?", "knowledge", "music.gear.kid_first_instrument",
     "Suzuki"),
    ("Are the ABBA Voyage shows actually holograms?", "knowledge", "music.concert.abba_voyage", "motion capture"),
    ("Why does the audio in my festival videos sound so muffled and distorted?", "knowledge",
     "music.concert.video_audio", "gain"),
    ("Which instruments do you hear in Hindustani music?", "knowledge", "music.world.indian_instruments", "sitar"),
    ("Why did The Who smash their guitars?", "knowledge", "music.rock.guitar_smashing", "Townshend"),
    ("Why do so many rappers use autotune on their songs?", "knowledge", "music.pop.autotune_why", "pitch"),
]

NEAR_MISSES = [
    "Is tidal energy worth investing in?",
    "Which sticks are best for hiking?",
    "How long do I bake chicken drumsticks?",
    "What's a nice tune to play on piano every day?",
    "Can I record my daughter's school concert on my phone?",
    "What is Auto-Tune?",
    "What songs does my 5 year old like?",
    "What are the seven wonders of the world?",
]


class MusicAspectsMoreTest(unittest.TestCase):
    def test_cases(self):
        for msg, module, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual((got.module, got.note), (module, want), msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith(("music.stream.", "music.gear.", "music.concert.", "music.pop.",
                                                  "music.rock.", "music.world.")), msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
