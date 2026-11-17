"""Task #143: asks for music like an artist the user names (modules/music_similar.py) and picks for
genres, decades and styles without their own row before (knowledge/lists/music_genres.py).
Wordings differ from tests/probes_music.py."""

import unittest

from pybot import Bot

SIMILAR = [
    ("Can you suggest some singers like Ariana Grande?", "music_similar.ariana_grande"),
    ("My son is really into Eminem lately. Who else would he like?", "music_similar.eminem"),
    ("I've had Bad Bunny on repeat all week. What should I listen to next?", "music_similar.bad_bunny"),
    ("Bands that sound like Arctic Monkeys?", "music_similar.arctic_monkeys"),
    ("I'm a huge fan of Johnny Cash. Any recommendations for similar music?", "music_similar.johnny_cash"),
    ("We love Queen in our house. What other bands have that big theatrical sound?", "music_similar.queen"),
    ("If you like Nirvana, what else should you listen to?", "music_similar.nirvana"),
    ("Recommend me some artists in the style of Lana Del Rey.", "music_similar.lana_del_rey"),
    ("I'm looking for new music. My favorite band is Linkin Park.", "music_similar.linkin_park"),
    ("Something like Daft Punk for a long drive?", "music_similar.daft_punk"),
    ("I like AC/DC and Guns N' Roses. Any more bands like that?", "music_similar.ac_dc"),
    ("Who else sounds like Beyoncé?", "music_similar.beyonce"),
]

# Mentions of an artist that are not asks for more music like them.
NOT_SIMILAR = [
    "I love Taylor Swift. When is her next tour?",
    "I like Coldplay. What are their most popular songs?",
    "Is Ed Sheeran married?",
    "My kid loves Billie Eilish. Are her lyrics okay for a 10 year old?",
    "Can you recommend a good documentary about Elvis?",
    "The Eagles lost again. What other teams are good this year?",
    "I like Prince William. Who else is in the royal family?",
    "Queen Elizabeth was amazing. Who else ruled that long?",
    "What chords does Ed Sheeran use in Perfect?",
    "I love Drake. How tall is he?",
]

GENRES = [
    ("I'm into reggae. Can you suggest some artists?", "music.reggae"),
    ("Any good blues albums you'd recommend?", "music.blues"),
    ("Can you suggest some old school disco songs?", "music.disco"),
    ("I want to get into bluegrass. Which bands should I listen to?", ("music.bluegrass",
                                                                         "music.genre_listen.bluegrass")),
    ("What are some good grunge bands besides Nirvana?", "music.grunge"),
    ("Can you recommend some 90s songs for a throwback playlist?", "music.nineties"),
    ("What are some good worship songs for church?", "music.gospel"),
    ("Can you suggest some famous opera singers to listen to?", "music.genre_who.opera_singers"),
    ("Can you suggest some operas to listen to?", "music.opera"),
    ("What are the best Afrobeats songs to start with?", "music.afrobeats"),
    ("Can you recommend some emo bands from the 2000s?", "music.emo"),
    ("I need some lo-fi playlists for working from home.", "music.lofi"),
    ("What are some great Broadway cast albums?", "music.musicals"),
]

# A stated taste, then an ask that names no category noun.
TASTE_THEN_ASK = [
    ("I've been really into country lately. What should I listen to next?", "music.genre_listen.country"),
    ("I'm a big fan of blues. What can I listen to?", "music.genre_listen.blues"),
    ("I love 90s music. Anything good to listen to?", "music.genre_listen.nineties"),
    ("I'm into metal. Who should I listen to?", ("music.metal", "music.genre_listen.metal")),
    ("I've gotten into classical recently. Who should I listen to?", ("music.classical_listen",
                                                                        "music.genre_listen.classical_composers")),
    ("I'm really into rock. Who should I check out?", ("music.rock_listen", "music.genre_listen.rock")),
    ("Can you recommend some jazz bands?", "music.jazz"),
    ("Any good hip hop groups you'd recommend?", "music.hip_hop"),
]

NOT_TASTE = [
    ("I'm into rock climbing. What should I listen to while I climb?", "music.genre_listen.rock"),
    ("I'm tired of jazz. What else should I listen to?", "music.genre_listen.jazz"),
    ("I love classical guitar. What should I listen to?", "music.genre_listen.classical_composers"),
]

NOT_GENRES = [
    ("I've had the Monday blues all week. How do I perk up?", "music.blues"),
    ("Should I use the Opera browser or Chrome?", "music.opera"),
    ("Is the 70s style coming back in fashion?", "music.seventies"),
    ("How can I improve my golf swing?", "music.swing"),
    ("My kitchen has a funky smell. What could it be?", "music.funk"),
]


class MusicListening(unittest.TestCase):
    def test_similar_artists(self):
        bot = Bot(seed=3)
        for msg, want in SIMILAR:
            bot.reset()
            got = bot.respond(msg)
            self.assertEqual((got.module, got.note), ("music_similar", want), msg + " -> " + got.text[:100])
            self.assertLess(len(got.text), 450, msg)

    def test_named_artists_are_left_out_of_the_reply(self):
        bot = Bot(seed=3)
        got = bot.respond("I like Billie Eilish and Lorde. Who else should I listen to?")
        self.assertEqual(got.module, "music_similar")
        self.assertNotIn("Lorde", got.text.split("Eilish", 1)[1])

    def test_other_mentions_of_artists(self):
        bot = Bot(seed=3)
        for msg in NOT_SIMILAR:
            bot.reset()
            got = bot.respond(msg)
            self.assertNotEqual(got.module, "music_similar", msg + " -> " + got.text[:100])

    def test_genre_picks(self):
        bot = Bot(seed=3)
        for msg, want in GENRES:
            bot.reset()
            got = bot.respond(msg)
            self.assertIn(got.note, want if isinstance(want, tuple) else (want,), msg + " -> " + got.text[:100])

    def test_taste_then_ask(self):
        bot = Bot(seed=3)
        for msg, want in TASTE_THEN_ASK:
            bot.reset()
            got = bot.respond(msg)
            self.assertIn(got.note, want if isinstance(want, tuple) else (want,), msg + " -> " + got.text[:100])
        for msg, wrong in NOT_TASTE:
            bot.reset()
            self.assertNotEqual(bot.respond(msg).note, wrong, msg)

    def test_genre_words_in_other_senses(self):
        bot = Bot(seed=3)
        for msg, wrong in NOT_GENRES:
            bot.reset()
            self.assertNotEqual(bot.respond(msg).note, wrong, msg)


if __name__ == "__main__":
    unittest.main()
