"""Who a famous musician is (pybot/knowledge/music/artist_fame.py) and which instruments make up a band
or tradition (knowledge/music/ensembles.py): invented messages and near misses, never dev prompts.
One file, so the suite warms the bot once."""

import unittest

from pybot import Bot

# (message, entry the reply must come from, a word the reply must contain)
CASES = [
    ("Why is Taylor Swift such a big deal?", "music.fame.taylor_swift", "Eras Tour"),
    ("How did the Beatles get so famous?", "music.fame.beatles", "Lennon"),
    ("What was so special about Elvis?", "music.fame.elvis", "rock and roll"),
    ("Who was Bob Marley?", "music.fame.bob_marley", "reggae"),
    ("My grandson asked me who Beethoven was. Who was he?", "music.fame.beethoven", "deaf"),
    ("What is Mozart known for?", "music.fame.mozart", "prodigies"),
    ("Why do people love Dolly Parton so much?", "music.fame.dolly_parton", "Jolene"),
    ("Why is Queen considered such an iconic band?", "music.fame.queen.named", "Freddie Mercury"),
    ("Who was Tupac and why does he matter?", "music.fame.tupac", "Dear Mama"),
    ("Tell me about Johnny Cash.", "music.fame.johnny_cash", "Man in Black"),
    ("What instruments does a mariachi group use?", "music.ensemble.mariachi", "vihuela"),
    ("Which instruments are common in West African music?", "music.ensemble.african_music", "kora"),
    ("What instruments are in a Brazilian samba band?", "music.ensemble.samba", "surdo"),
    ("We want to form a bluegrass band. What instruments do we need?", "music.ensemble.bluegrass", "banjo"),
    ("How many musicians are in a big band?", "music.ensemble.big_band", "17"),
    ("What does a steel band play on?", "music.ensemble.steel_band", "oil drums"),
    ("What instruments are used in Chinese traditional music?", "music.ensemble.chinese_music", "erhu"),
    ("My daughter joined the school band. What instruments are in a concert band?",
     "music.ensemble.school_band", "clarinets"),
]

NEAR_MISSES = [
    "What are Taylor Swift's best songs?",
    "Is Taylor Swift touring this year?",
    "I love Taylor Swift. Who sounds like her?",
    "Who is Taylor Swift dating?",
    "Why is the Queen of England so famous?",
    "Why is Prince Harry famous?",
    "What is nirvana in Buddhism?",
    "Who was Sir Francis Drake?",
    "Which instrument should my son pick for school band?",
    "What's in a good salsa?",
    "How much does it cost to hire a mariachi band for a party?",
    "What instruments are in an orchestra?",
]


class MusicFameEnsemblesTest(unittest.TestCase):
    def test_cases(self):
        for msg, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual(got.note, want, msg + " -> " + got.note + " " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith("music.fame.") or got.note.startswith("music.ensemble."),
                             msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
