"""Genre people asks, genre definitions and learning facts (task #143): invented messages, never dev
prompts. knowledge/music/genre_who.py, glossary/music_genres.py, knowledge/music/lessons.py."""

import unittest

from pybot import Bot

# message -> the entry (Candidate.note) that should answer it
EXPECT = [
    ("I've been listening to a lot of country music lately. Who are some good country singers?",
     "music.genre_who.country"),
    ("Who are some famous blues musicians I should know?", "music.genre_who.blues"),
    ("Who are the greatest jazz saxophonists?", "music.genre_who.jazz"),
    ("Who were the biggest rock bands of the 70s?", "music.genre_who.seventies"),
    ("Who are some good heavy metal bands?", "music.genre_who.metal"),
    ("I'm getting into folk. Who are some artists worth hearing?", "music.genre_who.folk"),
    ("Who is the best rapper of all time?", "music.genre_who.hip_hop"),
    ("Who are the most famous opera singers?", "music.genre_who.opera_singers"),
    ("Who are the greatest musicians in history?", "music.genre_who.famous_musicians"),
    ("What is reggaeton?", "glossary.def:reggaeton"),
    ("What's dubstep?", "glossary.def:dubstep"),
    ("My friend loves ska. What is ska exactly?", "glossary.def:ska"),
    ("What is trap music?", "glossary.def:trap music"),
    ("What is bossa nova?", "glossary.def:bossa nova"),
    ("What's a barbershop quartet?", "glossary.def:barbershop music"),
    ("My daughter is obsessed with anime songs. What is J-pop?", "glossary.def:j pop"),
    ("What age can a child start cello lessons?", "music.learn.kids_age"),
    ("Is 5 too young for my son to take guitar lessons?", "music.learn.kids_age"),
    ("Should a beginner guitarist learn tablature or standard notation?", "music.learn.tabs_or_sheet_music"),
    ("Is it possible to develop perfect pitch as an adult?", "music.pitch.perfect_pitch_learn"),
    ("Is perfect pitch something you're born with?", "music.pitch.perfect_pitch_why"),
    ("How many players are in a symphony orchestra?", "music.concert.orchestra_size"),
    ("Who are the best DJs in the world?", "music.genre_who.electronic"),
    ("My dad swears his turntable has better sound quality. Is he right?", "music.listen.vinyl_sound"),
    ("How can I train my ear to figure out songs on guitar?", "music.learn.play_by_ear"),
    ("We're going to the philharmonic. What does the conductor do?", "glossary.does:conductor"),
    ("What is a music video?", "glossary.def:music video"),
    ("What does an audio engineer do?", "glossary.does:sound engineer"),
    ("I took up the violin at 40. How many years until I sound decent?", "hobby.violin.time"),
    ("How many months does it take to learn guitar?", "hobby.guitar.time"),
    ("How quickly can an adult learn piano?", "hobby.piano.time"),
]

# Shares words with the rows above but asks something else.
NEAR_MISSES = [
    ("Who are the best soccer players in the country?", "music.genre_who"),
    ("Who are some famous rock climbers?", "music.genre_who"),
    ("Who is the best-selling country artist ever?", "music.genre_who"),
    ("Who are the most popular country singers right now?", "music.genre_who"),
    ("I've been in a funk all week. How do I get out of it?", "glossary.def:funk"),
    ("What is a trap in football?", "glossary.def:trap music"),
    ("What is grime on a bathtub made of?", "glossary.def:grime music"),
    ("How do I close a tab in my browser?", "music.learn.tabs_or_sheet_music"),
    ("How many people go to the symphony each year?", "music.concert.orchestra_size"),
    ("What age should my kid get a phone?", "music.learn.kids_age"),
    ("Am I too old to learn the violin at 50?", "music.learn.kids_age"),
    ("Who are some good DJs to hire near me for a wedding?", "music.genre_who"),
    ("Should I keep my tax records on paper or digital?", "music.listen.vinyl_sound"),
    ("Is copper a good conductor of heat?", "glossary.does:conductor"),
    ("Do I need to learn music theory to play by ear?", "music.learn.play_by_ear"),
    ("How fast can you play the drums?", "hobby.drums.time"),
]


class MusicGenreWhoTest(unittest.TestCase):
    def reply(self, msg):
        return Bot(seed=1).respond(msg)

    def test_expected_entries(self):
        for msg, note in EXPECT:
            self.assertEqual(self.reply(msg).note, note, msg)

    def test_near_misses(self):
        for msg, avoid in NEAR_MISSES:
            self.assertFalse(self.reply(msg).note.startswith(avoid), msg)

    def test_answers_lead_with_names(self):
        self.assertIn("B.B. King", self.reply("Who are some famous blues musicians?").text)
        self.assertIn("Pavarotti", self.reply("Who are some famous opera singers?").text)
        self.assertIn("70 to 100", self.reply("How big is a symphony orchestra?").text)


if __name__ == "__main__":
    unittest.main()
