"""Task #143: listening, mind, making, singing, playing and concert asks in knowledge/music/
(listening.py, brain.py, making.py, singing.py, playing.py, concerts.py). Wordings differ from
tests/probes_music.py; near misses use the same words for something else."""

import unittest

from pybot import Bot

CASES = [
    # listening
    ("Got any album recommendations? I want something new to listen to.", "music.listen.albums"),
    ("What do people think is the greatest album ever made?", "music.listen.greatest_album"),
    ("We're throwing a party on Friday. Any good party songs?", "music.listen.party"),
    ("I need some music for running, any ideas?", ("music.listen.workout", "music.workout_songs")),
    ("What's good music to fall asleep to?", ("music.listen.sleep", "sleep.sound_aids:tip")),
    ("I'm looking for something to listen to that helps me sleep. Any songs?", "music.listen.sleep"),
    ("Any suggestions for dinner music when friends come over?", "music.listen.dinner_party"),
    ("We're getting married in June. How do we pick our first dance song?", "music.listen.first_dance"),
    ("Which is better for me, Apple Music or Spotify?", ("music.listen.spotify_vs_apple",
                                                          "technology.apps.music_streaming")),
    ("How is Spotify different from Apple Music?", "music.listen.spotify_vs_apple"),
    ("Should I pay for Spotify Premium or stick with the free version?", "music.listen.spotify_premium"),
    ("How do I create a playlist on my iPhone in Apple Music?", "music.listen.make_playlist_app"),
    ("What makes a great playlist?", "music.listen.good_playlist"),
    ("Why are people buying vinyl records again?", "music.listen.vinyl_comeback"),
    ("Is a turntable worth buying in 2024?", "music.listen.record_player_worth"),
    # mind
    ("This one song has been stuck in my head all day. How do I stop it?", "music.brain.earworm_stop"),
    ("What causes songs to get stuck in your head?", "music.brain.earworm_why"),
    ("Why does certain music give me goosebumps?", "music.brain.chills"),
    ("Will playing classical music to my baby make her smarter?", "music.brain.mozart_smarter"),
    ("Does listening to music reduce stress and anxiety?", "music.brain.anxiety"),
    ("Is it better to listen to music while working, or does it hurt concentration?", "music.brain.focus_work"),
    # making and singing
    ("I want to start making my own beats. How do I get into it?", "music.making.start_producing"),
    ("Do I need an audio interface to record guitar?", "music.making.need_interface"),
    ("How can I tell what my vocal range is?", "music.singing.find_range"),
    ("I think I sing off key. Can I fix it?", "music.singing.in_tune"),
    ("Why does my voice crack when I sing high?", "music.singing.voice_cracks"),
    ("What's good to drink before a performance as a singer?", "music.singing.drinks"),
    ("I have an audition next week and get terrible stage fright. Help!", "music.singing.stage_fright"),
    ("I just joined my church choir. Any advice for a newbie?", "music.singing.choir"),
    # playing
    ("I'm struggling to switch between guitar chords quickly. Tips?", "music.play.chord_trouble"),
    ("How do I stay motivated to practice guitar every day?", "music.play.motivation"),
    ("Is there a way to practice drums quietly at night?", "music.play.quiet_drums"),
    ("How can I play my acoustic guitar quietly so I don't wake the baby?", "music.play.quiet_guitar"),
    ("My daughter plays the trumpet. How can she practice quietly?", "music.play.quiet_brass"),
    ("Is it possible to teach myself piano with online videos?", "music.play.learn_online"),
    ("Do I need 88 keys or are 61 keys enough?", "music.buy.keyboard_keys"),
    ("Keyboard or digital piano for a beginner, what's the difference?", "music.buy.keyboard_vs_digital_piano"),
    ("How much should I spend on a violin for my son?", "music.buy.violin_cost"),
    ("What size violin does an 8 year old need?", "music.buy.violin_size"),
    ("Are electronic drums good for a beginner?", "music.buy.electronic_drums"),
    ("What should I check when buying a used guitar?", "music.buy.used_guitar"),
    ("How do I find a good piano teacher?", "music.play.find_teacher"),
    # concerts
    ("How long does a symphony concert last?", "music.concert.orchestra_length"),
    ("What are the sections of an orchestra?", "music.concert.orchestra_instruments"),
    ("What's a jazz club like if you've never been?", "music.concert.jazz_club"),
    ("Packing list for a three-day music festival?", "music.concert.festival_packing"),
    ("I finally got tickets to see Coldplay!", "music.concert.got_tickets"),
]

NEAR_MISSES = [
    "My photo album is falling apart. How do I fix it?",
    "My neighbor plays drums at night. What can I do?",
    "I'm stressed about my piano exam next week.",
    "My coworker plays loud music and I can't focus at work.",
    "I'm nervous about my job interview tomorrow.",
    "I'm nervous about going to my first concert alone.",
    "How many keys does a piano have?",
    "How much do violin lessons cost?",
    "I developed a callus on my finger from guitar. Is that normal?",
    "What's the world record for the longest concert?",
    "How do I become a music teacher?",
    "Why do I get chills when I have a fever?",
    "My son's voice keeps cracking. Is it puberty?",
    "What should I drink when I have a sore throat?",
    "I got tickets to the game tonight. How early should I get there?",
    "What should I pack for a film festival?",
]


class MusicAsks(unittest.TestCase):
    def test_cases_reach_their_entry(self):
        bot = Bot(seed=3)
        for msg, want in CASES:
            bot.reset()
            got = bot.respond(msg)
            want = want if isinstance(want, tuple) else (want,)
            self.assertIn(got.note, want, msg + " -> " + (got.note or "") + ": " + got.text[:90])

    def test_near_misses_stay_away(self):
        bot = Bot(seed=3)
        for msg in NEAR_MISSES:
            bot.reset()
            note = bot.respond(msg).note or ""
            self.assertFalse(note.startswith(("music.listen.", "music.brain.", "music.making.", "music.singing.",
                                              "music.play.", "music.buy.", "music.concert.")), msg + " -> " + note)


if __name__ == "__main__":
    unittest.main()
