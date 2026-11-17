"""How theater, concerts and shows work (pybot/knowledge/entertainment/stage_facts.py), asked in words of
my own, and near misses that must keep their own answers: a performance review, a cover charge, a tour of
Europe, a golf swing, a flight on standby, a wedding speech, a person's first TV or board game."""

import unittest

from pybot import Bot

# (message, a word the reply must contain)
HITS = [
    ("My niece is in her first play tonight. Why do people tell actors to break a leg?", "good luck"),
    ("We saw a notice that an understudy was on tonight. What does that mean?", "lead role"),
    ("My friend got us off-Broadway tickets. What does off-Broadway mean?", "499"),
    ("How long does a Broadway musical rehearse before opening night?", "weeks"),
    ("Do Broadway actors make good money?", "$2,500"),
    ("What was the very first Broadway musical?", "Black Crook"),
    ("Where did theater originate? I'm writing a school report.", "Dionysus"),
    ("Which way is stage right when I'm sitting in the audience?", "facing the audience"),
    ("What's a matinee performance?", "afternoon"),
    ("How do stage crews move the scenery between scenes in a musical?", "stagehands"),
    ("How do actors memorize all their lines for a long play?", "repetition"),
    ("Why does the band always leave and come back for an encore?", "setlist"),
    ("How much do bands make on tour?", "ticket money"),
    ("What's the biggest concert tour ever?", "Eras Tour"),
    ("I'm going to a concert. What is general admission?", "standing floor"),
    ("Is a GA floor ticket better than a seat for a rock concert?", "standing floor"),
    ("How do singers prepare for a world tour?", "setlist"),
    ("My dad keeps talking about Woodstock. What was it?", "1969"),
    ("Just how big is Walt Disney World?", "25,000 acres"),
    ("Who built the first roller coaster in America?", "LaMarcus Thompson"),
    ("What is the oldest board game ever played?", "Senet"),
    ("Who invented the television?", "Baird"),
]

# (message, a word the reply must not contain)
MISSES = [
    ("Good luck on my performance review tomorrow! Any tips?", "Macbeth"),
    ("I'm going to a show tonight. What's the cover charge usually?", "understudy"),
    ("I'm planning a tour of Europe next summer. Any advice?", "setlist"),
    ("What's the biggest tourist attraction in Paris?", "Eras Tour"),
    ("How do I improve my golf swing?", "ensemble"),
    ("My flight is on standby. What does that mean?", "lead role"),
    ("How long should I rehearse my wedding speech?", "Broadway"),
    ("I'm buying my first TV. What size should I get?", "Baird"),
    ("What should be our first board game as a family?", "Senet"),
    ("I'm thinking of buying a Buick Encore. Is it reliable?", "setlist"),
    ("I'm going to a concert. What can I expect from a concert?", "ticket money"),
    ("What is general admission at the zoo?", "standing floor"),
]


class StageFactsTest(unittest.TestCase):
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
