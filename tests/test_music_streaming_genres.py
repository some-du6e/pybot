"""Streaming asks (pybot/knowledge/music/streaming.py), genre facts (knowledge/music/genre_facts.py)
and the genre terms beside them (drill, Afrobeat vs Afrobeats): invented messages and near misses,
never dev prompts. One file, so the suite warms the bot once."""

import unittest

from pybot import Bot

# (message, module, entry the reply must come from or None, a word the reply must contain)
CASES = [
    ("Should I bother paying for Spotify Premium or just put up with the ads?", "knowledge",
     "music.stream.premium_worth", "offline"),
    ("Is an Apple Music subscription worth it if I only listen on weekends?", "knowledge",
     "music.stream.premium_worth", "$12"),
    ("My kids' songs ruined my Spotify recommendations. How do I fix it?", "knowledge",
     "music.stream.recommendations", "Private Session"),
    ("Can I actually hear the difference with lossless audio on AirPods?", "knowledge", "music.stream.lossless",
     "Bluetooth"),
    ("Is a family plan on Spotify cheaper for five of us?", "knowledge", "music.stream.family_plan", "six"),
    ("Is there a student discount for Apple Music?", "knowledge", "music.stream.student_plan", "$6"),
    ("I'm switching to Spotify. Can I transfer my Apple Music playlists?", "knowledge",
     "music.stream.transfer_playlists", "TuneMyMusic"),
    ("Do musicians really make money from Spotify streams?", "knowledge", "music.stream.artist_pay", "per stream"),
    ("Everyone says world music, but what counts as world music exactly?", "knowledge",
     "music.genre.world_music_label", "label"),
    ("What sets K-pop apart from Western pop?", "knowledge", "music.genre.kpop_different", "choreography"),
    ("How long do K-pop trainees train before they debut?", "knowledge", "music.genre.kpop_training", "years"),
    ("How did BTS get so famous?", "knowledge", "music.genre.bts_popular", "ARMY"),
    ("Who's in BTS?", "knowledge", "music.genre.bts_members", "Jungkook"),
    ("Why did Tupac and Biggie have beef?", "knowledge", "music.genre.coastal_rap_feud", "Death Row"),
    ("Why does every pop song use the same four chords?", "knowledge", "music.genre.pop_sounds_same", "Max Martin"),
    ("What's UK drill?", "glossary", None, "Chicago"),
    ("What's the difference between Afrobeat and Afrobeats?", "compare", None, "Fela Kuti"),
]

NEAR_MISSES = [
    ("We're driving from the East Coast to the West Coast. Any tips?", "music."),
    ("How do I move a song to the top of my Spotify playlist?", "music.stream.transfer"),
    ("Can you recommend some new songs on Spotify?", "music.stream."),
    ("What are the most popular K-pop groups?", "music.genre."),
    ("What songs are popular right now?", "music.genre."),
    ("Can you recommend some world music artists?", "music.genre."),
    ("Which drill should I buy for putting up shelves?", "glossary.def:drill music"),
    ("I'm a student and need a cheap laptop. Any picks?", "music.stream."),
]


class MusicStreamingGenresTest(unittest.TestCase):
    def test_cases(self):
        for msg, module, want, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual(got.module, module, msg + " -> " + got.note + " " + got.text[:100])
            if want:
                self.assertEqual(got.note, want, msg + " -> " + got.text[:100])
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_near_misses(self):
        for msg, prefix in NEAR_MISSES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.note.startswith(prefix), msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
