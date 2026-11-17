"""An artist's best-known songs (pybot/knowledge/music/artist_songs.py) and what famous songs are
about (knowledge/music/song_meanings.py): invented messages and near misses, never dev prompts.
One file, so the suite warms the bot once."""

import unittest

from pybot import Bot

# (message, entry the reply must come from, a word the reply must contain)
CASES = [
    ("My grandpa loves Johnny Cash. Which of his songs should I put on a playlist for him?",
     "music.artist_songs.johnny_cash", "Ring of Fire"),
    ("Mom's a huge Dolly Parton fan. What are Dolly Parton's best songs?", "music.artist_songs.dolly_parton",
     "Jolene"),
    ("Where do I start with Fleetwood Mac?", "music.artist_songs.fleetwood_mac", "Rumours"),
    ("What are Queen's best songs?", "music.artist_songs.queen", "Bohemian Rhapsody"),
    ("I want a playlist of Sinatra songs for my grandparents' 50th anniversary. Which ones?",
     "music.artist_songs.frank_sinatra", "Fly Me to the Moon"),
    ("We're doing a birthday party for my aunt, who adores ABBA. Which ABBA songs should we play?",
     "music.artist_songs.abba", "Dancing Queen"),
    ("What does the song Imagine by John Lennon mean?", "music.song_meaning.imagine", "possessions"),
    ("Is Every Breath You Take actually a love song?", "music.song_meaning.every_breath_you_take", "obsession"),
    ("What's the story behind Jolene?", "music.song_meaning.jolene", "bank teller"),
    ("What is American Pie by Don McLean about?", "music.song_meaning.american_pie", "Buddy Holly"),
    ("Is Born in the U.S.A. a patriotic song?", None, "Vietnam"),
    ("Is Hotel California a real place?", "music.song_meaning.hotel_california", "isn't real"),
]

NEAR_MISSES = [
    "I love Taylor Swift. Can you recommend similar artists?",
    "What songs did Queen Elizabeth like?",
    "Can you imagine a world without music?",
    "My son Dylan loves songs about trucks. Any ideas?",
    "What is the movie Bohemian Rhapsody about?",
    "How do I play Wonderwall on guitar?",
    "What are some good birthday songs for a party?",
    "Prince Harry's wedding songs, what were they?",
    "Are the Eagles playing in the Super Bowl this year?",
    "I want to cook my wife a special birthday dinner at home. What should I make?",
]


class MusicSongsTest(unittest.TestCase):
    def test_cases(self):
        for msg, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual(got.module, "knowledge", msg + " -> " + got.note + " " + got.text[:100])
            if want:
                self.assertEqual(got.note, want, msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith("music.artist_songs.") or got.note.startswith("music.song_meaning."),
                             msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
