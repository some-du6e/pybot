"""Instrument gear asks (pybot/knowledge/music/instrument_gear.py) and standing-crowd concert asks
(knowledge/music/concert_going.py), plus the concert asks they hand to existing rows: invented
messages and near misses, never dev prompts. One file, so the suite warms the bot once."""

import unittest

from pybot import Bot

# (message, module, entry the reply must come from, a word the reply must contain)
CASES = [
    ("Do I need a computer to use a MIDI controller?", "knowledge", "music.gear.midi_sound", "no sound"),
    ("My son got a MIDI keyboard for Christmas but it makes no noise. Is it broken?", "knowledge",
     "music.gear.midi_sound", "USB"),
    ("How do I hook up my MIDI controller to GarageBand?", "knowledge", "music.gear.midi_connect", "USB cable"),
    ("I want my son to learn drums but our neighbors will hate the noise. What can he practice on?", "knowledge",
     "music.gear.quiet_drums", "practice pad"),
    ("Is there a way to practise drumming quietly in a flat?", "knowledge", "music.gear.quiet_drums", "pad"),
    ("Is a 61-key keyboard enough for a beginner or do I need 88 keys?", "knowledge", None, "88"),
    ("What size keyboard should an adult beginner buy?", "knowledge", "music.gear.keyboard_keys", "88 keys"),
    ("Do I really need weighted keys to learn piano?", "knowledge", "music.gear.weighted_keys", "finger strength"),
    ("I have really short fingers. Can I still learn guitar?", "knowledge", "music.gear.small_hands",
     "short-scale"),
    ("Which instrument is best for a kid with tiny hands?", "knowledge", "music.gear.small_hands", "flute"),
    ("Analog or digital synth for a beginner, which is better?", "knowledge", "music.gear.synth_analog_digital",
     "circuits"),
    ("What's a good beginner synthesizer?", "knowledge", "music.gear.first_synth", "MicroFreak"),
    ("Is it rude to push to the front at a concert?", "knowledge", "music.concert.short_view", "open space"),
    ("I'm pretty short and I can never see the stage at gigs. Any tricks?", "knowledge", "music.concert.short_view",
     "barrier"),
    ("We always get separated in the crowd at festivals. How do we stay together?", "knowledge",
     "music.concert.stay_together", "meeting spot"),
    ("Is it annoying if I film the entire concert on my phone?", "venues", None, "short videos"),
    ("Will they let me bring my DSLR camera into the arena concert?", "venues", None, "detachable"),
    ("The band is streaming their concert on Saturday. What do I need to watch it?", "venues", None, "internet"),
    ("It's my first stadium show. What should I bring?", "knowledge", "ent.outings.concert_bring", "ID"),
]

NEAR_MISSES = [
    "What's MIDI?",
    "Which free software should I use to make beats with my MIDI keyboard?",
    "What's a synthesizer?",
    "Who are the best synth pop bands?",
    "Our neighbor plays drums all night and it's too loud. What can I do?",
    "How do I take good concert photos with my phone?",
    "My kid has small hands and keeps dropping the basketball. Any drills?",
    "What should I watch on TV tonight? I can never decide on a show.",
    "I can't see the board from the back of the classroom. What should I do?",
    "What are the most famous stadiums in the world?",
]


class MusicGearConcertsTest(unittest.TestCase):
    def test_cases(self):
        for msg, module, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual(got.module, module, msg + " -> " + got.note + " " + got.text[:100])
            if want:
                self.assertEqual(got.note, want, msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith("music.gear.") or got.note.startswith("music.concert.short")
                             or got.note.startswith("music.concert.stay"), msg + " -> " + got.note)
        got = Bot(seed=0).respond("What are the most famous stadiums in the world?")
        self.assertIn("Wembley", got.text)


if __name__ == "__main__":
    unittest.main()
