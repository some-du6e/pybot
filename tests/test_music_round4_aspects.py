"""Drum kits, ticket buying, writing rap, the easiest adult instrument and subgenres
(pybot/knowledge/music/aspects_round4.py), plus anniversary and retirement songs in qualified.py:
invented messages and near misses, never dev prompts. One file, so the suite warms the bot once."""

import unittest

from pybot import Bot

# (message, entry the reply must come from, a word the reply must contain)
CASES = [
    ("What drums come in a basic drum set?", "music.drums.kit_parts", "hi-hat"),
    ("Is an electronic drum kit as good as an acoustic one?", "music.drums.electronic_vs_acoustic", "headphones"),
    ("Electric drums or real drums for a teenager, which is better?", "music.drums.electronic_vs_acoustic",
     "mesh"),
    ("How is a snare different from a kick drum?", "music.drums.snare_vs_kick", "backbeat"),
    ("The guy upstairs bangs on his drums until midnight. How do I get him to stop?",
     "music.drums.neighbor_noise", "cut-off"),
    ("What's the best way to find cheaper tickets for a big tour?", "music.tickets.cheap", "presale"),
    ("Every concert I want sells out in minutes. Any tricks for getting tickets?", "music.tickets.sold_out",
     "queue"),
    ("How come concert tickets cost so much these days?", "music.tickets.why_expensive", "dynamic pricing"),
    ("My daughter wants to write her own rap lyrics. How should she go about it?", "music.rap.write_verse",
     "16 bars"),
    ("I'm 52. What's the simplest instrument to pick up at my age?", "music.learn.easiest_adult", "ukulele"),
    ("Can you name some subgenres of metal?", "music.genre.subgenres", "thrash"),
    ("What are the main styles of country music?", "music.genre.types_of", "outlaw"),
    ("What different types of electronic music are there?", "music.genre.types_of", "techno"),
    ("Can you suggest songs for my grandparents' 50th anniversary party?", "music.qualified.songs", "At Last"),
    ("What music should we play at Dad's retirement party?", "music.qualified.songs", "Celebration"),
]

NEAR_MISSES = [
    "What are the three types of rock?",
    "What are the different types of metal in the periodic table?",
    "Should I get an electric guitar or an acoustic one?",
    "Is an electric car better than a regular one?",
    "I want my son to learn drums but our neighbors will hate the noise. What can he practice on?",
    "Write me a rap about pizza.",
    "Who are the best rappers of all time?",
    "How can I find cheap flights to Denver?",
    "Why are movie tickets so expensive?",
    "What's the easiest instrument for my 6 year old?",
    "How much are concert tickets usually?",
]
_OURS = ("music.drums.", "music.tickets.", "music.rap.", "music.learn.easiest", "music.genre.subgenres",
         "music.genre.types_of")


class MusicRound4Test(unittest.TestCase):
    def test_cases(self):
        for msg, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual(got.note, want, msg + " -> " + got.note + " " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith(_OURS), msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
