"""Music asks in pybot/knowledge/music/twin_aspects.py (task #652): invented messages and near misses,
never dev prompts. One file, so the suite warms the bot once."""

import unittest

from pybot import Bot

# (message, entry the reply must come from, a word the reply must contain)
CASES = [
    ("Our gig is at a tiny bar downtown on Saturday. How early should we get there?", "music.concert.arrive_time",
     "doors"),
    ("We have reserved seats for the arena concert. What time should we arrive?", "music.concert.arrive_time",
     "opening act"),
    ("Is it annoying if I video the entire concert from the crowd?", "music.concert.filming_etiquette", "chest height"),
    ("Is it okay to record videos at a gig?", "music.concert.filming_etiquette", "phone-free"),
    ("When is the best time to buy merch at a concert, before or after?", "music.concert.merch", "opener"),
    ("I couldn't make the virtual concert last night. Is there a replay I can watch?", "music.concert.stream_replay",
     "on demand"),
    ("We're driving to the coast this summer. What songs should go on our road trip playlist?",
     "music.playlist.road_trip", "Life Is a Highway"),
    ("Do pop stars actually write their own songs?", "music.pop.songwriting", "Max Martin"),
    ("Does Taylor Swift write her own songs?", "music.pop.songwriting", "Taylor Swift"),
    ("Half my liked songs on Spotify are greyed out. Why?", "music.stream.greyed_out", "licens"),
    ("Should we buy an upright or a baby grand for our living room?", "music.piano.upright_vs_grand", "wall"),
    ("Which bands made synths popular?", "music.synth.early_artists", "Kraftwerk"),
    ("My nephew got a synthesizer and has no idea what the knobs do. Can you explain?", "music.synth.controls",
     "oscillator"),
    ("How much should I spend on my first electric guitar?", "music.gear.first_budget", "amp"),
    ("My daughter starts violin next month. How much should we spend on one?", "music.gear.first_budget", "rent"),
    ("What's the oldest song ever written?", "music.oldest_song", "Hurrian"),
    ("What was the first song ever recorded?", "music.oldest_song", "1860"),
    ("Which artist holds the record for the most Grammys?", "music.grammys.record", "Solti"),
    ("Which music streaming app pays artists the most per stream?", "music.stream.artist_pay", "per stream"),
    ("I heard a catchy song on the radio this morning. How can I find out what it is?", "music.listen.name_that_song",
     "Shazam"),
]

NEAR_MISSES = [
    "Can I film my son's school concert?",
    "How early should I get to the airport for an international flight?",
    "How early should I arrive for a job interview?",
    "Is it safe to drive alone on a long road trip?",
    "Should I sell merch at my band's first gig?",
    "Is it bad to sit upright in bed all night?",
    "What should I pack for a road trip with kids?",
    "How do I write my own song?",
    "My hair is going grey. Is that normal at 30?",
    "What's a good beginner synth?",
    "How much should I spend on guitar lessons?",
    "Who wrote the oldest book in the world?",
    "Is it okay to binge the whole show in one weekend?",
    "How early should I get to the movie theater on opening night?",
    "How much should I spend on a gaming keyboard?",
    "I can't remember the name of a movie with a great theme song. How do I find it?",
    "Where can I buy merch from my favorite anime?",
]


class MusicTwinAspectsTest(unittest.TestCase):
    def test_cases(self):
        for msg, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual((got.module, got.note), ("knowledge", want), msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        mine = ("music.concert.arrive_time", "music.concert.filming_etiquette", "music.concert.merch",
                "music.concert.stream_replay", "music.playlist.road_trip", "music.pop.songwriting",
                "music.stream.greyed_out", "music.piano.upright_vs_grand", "music.synth.", "music.gear.first_budget",
                "music.oldest_song", "music.grammys.record")
        for msg in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith(mine), msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
