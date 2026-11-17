"""Genre picks beat the plain crowd-pleaser lists: a TV genre (picks.py ent.picks.tv_by_genre), a film genre,
subject, place or era (movie_lists.py), feel-good films (screen.py). Near misses: the TV set, the law, drama in
someone's life, an age that looks like a decade, and plain "what's popular" asks, which keep their lists."""

import unittest

from pybot import Bot

# (message, a word the reply must contain)
HITS = [
    ("Can you recommend a good sci-fi series? I loved Stranger Things.", "Expanse"),
    ("I'm in the mood for a crime drama. Any suggestions?", "The Wire"),
    ("What are some good medical dramas to binge?", "Grey's Anatomy"),
    ("I want a new sitcom to watch with my roommate. Any ideas?", "Brooklyn Nine-Nine"),
    ("My husband and I love period dramas. What should we watch next?", "Downton"),
    ("Any good zombie shows on right now? I finished The Walking Dead.", "The Last of Us"),
    ("I'm looking for a psychological thriller series. Any recommendations?", "Mindhunter"),
    ("Can you suggest a miniseries I could finish in a weekend?", "Chernobyl"),
    ("I'm looking for a good war film for a history buff.", "Saving Private Ryan"),
    ("What are some great heist movies?", "Ocean's Eleven"),
    ("Can you recommend a feel-good movie for a rainy Sunday?", "Paddington"),
    ("I'd like to watch a French film tonight. Any suggestions?", "Amélie"),
    ("What are some good thriller movies that keep you on the edge of your seat?", "Se7en"),
    ("I'm a dog lover. Are there any good movies about dogs?", "Marley"),
    ("I'm looking for a movie musical to watch. Which ones are the best?", "Singin"),
    ("We're going to the theater for our anniversary. What's a romantic show to see?", "Moulin Rouge"),
    ("Can you recommend a good romance series?", "Bridgerton"),
    ("What are the best dating reality shows?", "Love Island"),
]

# (message, a word the reply must not contain)
MISSES = [
    ("My TV is making a funny noise. Any ideas why?", "Brooklyn Nine-Nine"),
    ("Is it legal to stream TV shows for free?", "Suits"),
    ("I'm dealing with a lot of drama at work. Any good advice?", "Succession"),
    ("I'm in my 60s. What are some good movies to watch with my grandkids?", "Great 60s films"),
    ("My daughter wants to join the drama club at school. Any tips?", "Succession"),
    ("I'm a huge thrill seeker. What are the best roller coasters?", "Se7en"),
    ("What are some romantic games to play on date night?", "Moulin Rouge"),
    ("What's a good romantic movie for date night at the cinema?", "Love Island"),
]


class GenrePicksTest(unittest.TestCase):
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
