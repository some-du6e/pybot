"""Instrument families x aspect (pybot/knowledge/music/instrument_families.py), world music genres
(knowledge/music/qualified.py) and world instruments (pybot/glossary/music_world.py). Invented asks and
near misses, never dev prompts."""

import unittest

from pybot import Bot

# (message, module, entry or term the reply must come from, a word the reply must contain)
CASES = [
    ("My son just joined the school band. Which percussion instruments are most common?", "knowledge",
     "music.family.percussion", "drum"),
    ("What is the biggest instrument in the string family?", "knowledge", "music.family.strings", "double bass"),
    ("Which string instrument is the easiest for an adult beginner?", "knowledge", "music.family.strings",
     "ukulele"),
    ("Can you name some woodwind instruments?", "knowledge", "music.family.woodwind", "clarinet"),
    ("Which woodwind plays the highest notes?", "knowledge", "music.family.woodwind", "piccolo"),
    ("What is the lowest brass instrument?", "knowledge", "music.family.brass", "tuba"),
    ("How do brass instruments make sound?", "knowledge", "music.family.brass", "buzz"),
    ("I'm curious about wind instruments. Which one is the oldest?", "knowledge", "music.family.wind", "flute"),
    ("What are the oldest keyboard instruments?", "knowledge", "music.family.keyboard", "organ"),
    ("What is the loudest instrument in an orchestra?", "knowledge", "music.family.orchestra_superlatives",
     "brass"),
    ("Which instruments play the highest notes in the orchestra?", "knowledge",
     "music.family.orchestra_superlatives", "piccolo"),
    ("Can you suggest some world music I could explore?", "knowledge", "music.qualified.world_genres", "samba"),
    ("What is a tabla?", "glossary", "glossary.def:tabla", "India"),
    ("I just bought a kalimba. What is it exactly?", "glossary", "glossary.it:kalimba", "thumb"),
    ("What are bagpipes?", "glossary", "glossary.def:bagpipes", "drones"),
    ("What is a steel drum?", "glossary", "glossary.def:steel drum", "Trinidad"),
    ("What's a cajón?", "glossary", "glossary.def:cajon", "Peru"),
    ("I'm seeing my favorite band live on Friday. Any tips for taking photos at the concert?", "knowledge",
     "music.concert.photography", "shutter"),
    ("I want to get into rap. Do you know anything about hip hop?", "glossary", "glossary.explain:hip hop",
     "Kendrick"),
]

# Share a family or superlative word but ask something else.
NEAR_MISSES = [
    "What's the difference between a woodwind and a brass instrument?",
    "What are the four sections of a symphony orchestra?",
    "What is the largest orchestra in the world?",
    "Is a percussion massage gun good for sore muscles?",
    "How do I polish a brass doorknob?",
    "I'm interested in learning about keyboard shortcuts. Which are the most common?",
]


class MusicFamiliesTest(unittest.TestCase):
    def test_cases(self):
        for msg, module, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual((got.module, got.note), (module, want), msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith("music.family.") or got.note.startswith("music.qualified."),
                             msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
