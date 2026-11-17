"""The senses and parts of "theater" (pybot/topics/entertainment.py, task #185): a cinema, a home theater,
acting, opera and ballet each get their own fallback row instead of ent.theater's Broadway picks."""

import unittest

from pybot.core import registry
from pybot.core.bot import warm
from pybot.understanding.normalize import make_turn


def topic_id(msg):
    warm()
    fb = [m for m in registry.modules() if m.name == "fallback"][0]
    t = fb.topic(make_turn(msg))
    return t.id if t else None


class TheaterSensesTest(unittest.TestCase):
    CASES = [
        ("Which seats are best at the cinema for sound?", "ent.movie_theater"),
        ("We're building a home theatre in the basement. Where do we start?", "tech.home_theater"),
        ("Is surround sound worth it for a small living room?", "tech.home_theater"),
        ("My son wants to try out for the school play. How can he prepare?", "ent.acting"),
        ("I'm thinking of joining a drama class at 40. What happens in one?", "ent.acting"),
        ("Will I understand the opera if it's sung in German?", "ent.opera"),
        ("We're taking the kids to see Swan Lake. What is a ballet like?", "ent.ballet"),
        ("How did theater begin?", "ent.theater"),
    ]
    NOT = [
        ("My mom watches a soap opera every day. Why are they so popular?", "ent.opera"),
        ("Are ballet classes good for a shy 5 year old?", "ent.ballet"),
        ("Do ballet flats go with jeans?", "ent.ballet"),
        ("I'm looking for a movie theater with recliners.", "ent.theater"),
    ]

    def test_rows(self):
        for msg, want in self.CASES:
            self.assertEqual(topic_id(msg), want, msg)

    def test_near_misses(self):
        for msg, avoid in self.NOT:
            self.assertNotEqual(topic_id(msg), avoid, msg)


if __name__ == "__main__":
    unittest.main()


class OutingSensesTest(unittest.TestCase):
    """Other senses of the outing rows' triggers (museums, theme parks, concerts, festivals)."""
    NOT = [
        ("My son keeps exhibiting signs of stress before tests. How can I help?", "ent.museums"),
        ("Our puppy exhibits fear of strangers. What should we do?", "ent.museums"),
        ("This year has been an emotional roller coaster. How do I stay calm?", "ent.theme_parks"),
        ("Which Disney movies are best for a three year old?", "ent.theme_parks"),
        ("We're celebrating Holi with friends. What should I wear?", "ent.festival_packing"),
        ("Is gig work a good way to earn extra money?", "ent.concerts"),
    ]

    def test_near_misses(self):
        for msg, avoid in self.NOT:
            self.assertNotEqual(topic_id(msg), avoid, msg)

    def test_school_concert(self):
        self.assertEqual(topic_id("My daughter has her first piano recital on Friday. Any tips for us?"),
                         "ent.school_concert")
        self.assertEqual(topic_id("We're going to the museum's new dinosaur exhibition. Any tips?"), "ent.museums")
