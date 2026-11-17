"""Task #143: music terms (glossary/music_terms.py), music field words as glossary qualifiers,
genre and instrument origins (knowledge/music/origins.py) and the "who are the best X" and
"which X should I start with" list shapes. Wordings differ from tests/probes_music.py."""

import unittest

from pybot import Bot

TERMS = [
    ("what does bpm stand for", "glossary.def:bpm"),
    ("What is common time in music?", "glossary.def:4 4 time"),
    ("My piano teacher keeps talking about the key signature. What is that?", "glossary.it:key signature"),
    ("What's a sharp in music?", "glossary.def:sharp"),
    ("What is a half step?", "glossary.def:semitone"),
    ("How does the circle of fifths work?", "glossary.explain:circle of fifths"),
    ("What's a pentatonic scale?", "glossary.def:pentatonic scale"),
    ("What is a barre chord?", "glossary.def:barre chord"),
    ("What does mezzo-soprano mean?", "glossary.def:mezzo soprano"),
    ("What's falsetto?", "glossary.def:falsetto"),
    ("What is an encore at a concert?", "glossary.def:encore"),
    ("What is a MIDI keyboard?", "glossary.def:midi"),
    ("What does a capo do?", "glossary.does:capo"),
    ("What exactly is an earworm?", "glossary.def:earworm"),
    ("What's a musical staff?", "glossary.def:staff"),
    ("What is a choir conductor?", "glossary.def:conductor"),
]

# The same words in other senses must not get the music definition.
NOT_TERMS = [
    ("What is a staff sergeant?", "glossary.def:staff"),
    ("What is a flat in London?", "glossary.def:flat"),
    ("What's a sharp turn?", "glossary.def:sharp"),
    ("What does single mean on a dating app?", "glossary.def:single"),
    ("What is the tenor of a mortgage?", "glossary.def:tenor"),
    ("What is a rest stop?", "glossary.def:rest"),
    ("What is a bar exam?", "glossary.def:measure"),
    ("What's an amp in electricity?", "glossary.def:amplifier"),
    ("What is a piano key made of?", "glossary.def:key"),
]

ORIGINS = [
    ("Where did the blues originate?", "music.origins.blues"),
    ("I'm doing a school project. How did hip-hop begin in New York?", "music.origins.hip_hop"),
    ("When did rock 'n' roll start?", "music.origins.rock_and_roll"),
    ("Who were the pioneers of techno?", "music.origins.techno"),
    ("What's the history of country music?", "music.origins.country"),
    ("Who started reggaeton?", "music.origins.reggaeton"),
    ("Who is known as the queen of soul?", "music.titles.queen_of_soul"),
    ("Who's called the king of the blues?", "music.titles.king_of_the_blues"),
    ("Why is Michael Jackson called the king of pop?", "music.titles.king_of_pop"),
    ("Where did opera originate?", "music.origins.opera"),
    ("How old is jazz?", "music.origins.jazz"),
    ("Who came up with the saxophone?", "music.origins.saxophone"),
    ("What's the history behind the violin?", "music.origins.violin"),
    ("Who made the first ukulele?", "music.origins.ukulele"),
]

NOT_ORIGINS = [
    "I'm new to jazz. Where should I begin?",
    "I began playing the violin last month. How often should I practice?",
    "Where does salsa come from? It's my favorite dip.",
    "My dad has a history of hearing loss. Can he still go to rock concerts?",
    "I developed a callus from playing guitar. Is that normal?",
    "Where did my piano's sticky keys come from?",
    "I'm going to my first opera tonight. What should I wear?",
]

LISTS = [
    ("Who are the greatest jazz musicians?", "music.jazz"),
    ("Who are some famous reggae singers?", "music.reggae"),
    ("Who are the top punk bands of all time?", "music.punk"),
    ("I want to get into grunge. Which albums should I start with?", "music.grunge"),
]


class MusicKnowledge(unittest.TestCase):
    def _note(self, bot, msg):
        bot.reset()
        got = bot.respond(msg)
        return got.note, got.text

    def test_terms(self):
        bot = Bot(seed=3)
        for msg, want in TERMS:
            note, text = self._note(bot, msg)
            self.assertEqual(note, want, msg + " -> " + text[:100])

    def test_terms_in_other_senses(self):
        bot = Bot(seed=3)
        for msg, wrong in NOT_TERMS:
            note, text = self._note(bot, msg)
            self.assertNotEqual(note, wrong, msg + " -> " + text[:100])

    def test_origins(self):
        bot = Bot(seed=3)
        for msg, want in ORIGINS:
            note, text = self._note(bot, msg)
            self.assertEqual(note, want, msg + " -> " + text[:100])

    def test_learning_and_trouble_asks_are_not_history(self):
        bot = Bot(seed=3)
        for msg in NOT_ORIGINS:
            note, text = self._note(bot, msg)
            self.assertFalse((note or "").startswith("music.origins."), msg + " -> " + note)

    def test_who_are_the_best_lists(self):
        bot = Bot(seed=3)
        for msg, want in LISTS:
            note, text = self._note(bot, msg)
            self.assertEqual(note, want, msg + " -> " + text[:100])


if __name__ == "__main__":
    unittest.main()
