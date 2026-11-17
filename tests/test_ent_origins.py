"""Entertainment origins and roles (pybot/knowledge/entertainment/origins.py): the first video game
and console, what a director does, book or film. Near misses: a person's own first console, becoming
a director, a company director, booking tickets."""

import unittest

from pybot import Bot

# (message, a word the reply must contain)
HITS = [
    ("I'm interested in the history of video games. What was the first video game?", "Pong"),
    ("Who invented the first video game?", "Pong"),
    ("What was the first home console ever made?", "Odyssey"),
    ("My son loves retro games. When did the first arcade game come out?", "Pong"),
    ("I'm curious about gaming history. How did video games begin?", "Spacewar"),
    ("I'm curious about how movies are made. What does a film director do?", "cinematographer"),
    ("What does the director of a play actually do?", "rehearses"),
    ("I'm a big fan of Harry Potter. Are the books better than the movies?", "novel"),
    ("Should I read the book first or watch the film?", "novel"),
    ("Is the movie better than the book for The Hunger Games?", "novel"),
]

MISSES = [
    ("I'm buying my first console for my son. Which one should I get?", "Pong"),
    ("I've never played video games. What should my first video game be?", "Pong"),
    ("I want to become a film director. Where do I start?", "cinematographer"),
    ("What does a managing director do in a company?", "cinematographer"),
    ("I need to book tickets for the movie tonight. Any tips?", "novel"),
]


class OriginsTest(unittest.TestCase):
    def test_hits(self):
        for msg, word in HITS:
            with self.subTest(msg=msg):
                self.assertIn(word, Bot(seed=0).respond(msg).text)

    def test_misses(self):
        for msg, word in MISSES:
            with self.subTest(msg=msg):
                self.assertNotIn(word, Bot(seed=0).respond(msg).text)


if __name__ == "__main__":
    unittest.main()
