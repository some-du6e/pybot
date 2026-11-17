"""Famous entertainment names in the glossary (pybot/glossary/entertainment_names.py): "tell me about",
"have you heard of" and "what is" asks, and everyday uses of the same words that must not fire."""

import unittest

from pybot import Bot

# (message, glossary term the reply must come from, a word the reply must contain)
CASES = [
    ("I love animated films. Can you tell me about Pixar?", "pixar", "Toy Story"),
    ("Have you heard of Studio Ghibli?", "studio ghibli", "Miyazaki"),
    ("I'm getting into classic films. Can you tell me about Alfred Hitchcock?", "alfred hitchcock", "Psycho"),
    ("What do you know about Christopher Nolan?", "christopher nolan", "Inception"),
    ("I want to see a musical in New York. Can you tell me about Wicked?", "wicked", "Elphaba"),
    ("Can you tell me a bit about the Phantom of the Opera?", "the phantom of the opera", "Lloyd Webber"),
    ("My kids are obsessed with Pokémon. What is it exactly?", "pokemon", "Pikachu"),
    ("Can you tell me about the TV show Friends?", "friends", "Chandler"),
    ("Tell me about Saturday Night Live.", "saturday night live", "sketch"),
    ("Can you tell me about Walt Disney World?", "walt disney world", "Magic Kingdom"),
    ("Do you know anything about Coachella?", "coachella", "April"),
    ("Have you heard of Squid Game?", "squid game", "Netflix"),
]

# Everyday words that share a name with a show or musical.
NOT_NAMES = [
    "My friends and I want to go camping. Any tips?",
    "I'm a survivor of breast cancer. Any advice on exercise?",
    "That movie was wicked! Can you recommend similar ones?",
    "What is the capital of Hamilton county?",
    "I'm going to Hamilton, Ontario next week. What's the weather like?",
    "I work in an office. How can I stay active at my desk?",
]


class EntertainmentNamesTest(unittest.TestCase):
    def test_names(self):
        for msg, term, word in CASES:
            got = Bot(seed=0).respond(msg)
            self.assertEqual(got.module, "glossary", msg + " -> " + got.note)
            self.assertTrue(got.note.endswith(":" + term), msg + " -> " + got.note)
            self.assertIn(word.lower(), got.text.lower(), msg)

    def test_everyday_words_stay_away(self):
        for msg in NOT_NAMES:
            got = Bot(seed=0).respond(msg)
            self.assertFalse(got.module == "glossary" and got.note.split(":")[-1] in
                             ("friends", "survivor", "wicked", "hamilton", "the office"), msg + " -> " + got.note)


if __name__ == "__main__":
    unittest.main()
