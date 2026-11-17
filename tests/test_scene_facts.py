"""Theater roles, board game tournaments, game stories, food festivals, the top superhero film
(pybot/knowledge/entertainment/scene_facts.py) and kids' music classes (pybot/knowledge/music/kids_classes.py),
asked in words of my own, and near misses that must keep their own answers."""

import unittest

from pybot import Bot

# (message, a word the reply must contain)
HITS = [
    ("My son just joined the drama club. What does a theater director actually do?", "blocking"),
    ("I'm volunteering backstage at a community theater. What does a stage manager do?", "cue"),
    ("What kinds of jobs are there behind the scenes at a theater?", "stagehands"),
    ("Do people really compete in board game tournaments?", "world championships"),
    ("Are there competitive Scrabble tournaments near me?", "NASPA"),
    ("I love RPGs. What makes a great video game story?", "choices"),
    ("What are some famous food festivals in the US?", "Lobster"),
    ("What's the highest grossing superhero movie of all time?", "Endgame"),
    ("My daughter is 6 and loves singing. What music classes are good for kids?", "Kindermusik"),
    ("I'm going to a gig on Friday and I'm curious about the speaker system they use.", "line-array"),
]

# (message, a word the reply must not contain)
MISSES = [
    ("What's the best direction to face my desk?", "blocking"),
    ("How do I become a music producer?", "Broadway"),
    ("How do I get acting jobs in theater?", "stagehands"),
    ("Are there esports tournaments for Fortnite?", "NASPA"),
    ("What are some good games with great stories?", "cutscenes"),
    ("I'm planning a food truck at a food festival. How do I get a booth?", "Lobster"),
    ("Who is the most popular superhero character?", "Endgame"),
    ("I'm looking for music lessons for myself as an adult.", "Kindermusik"),
]


class SceneFactsTest(unittest.TestCase):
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
