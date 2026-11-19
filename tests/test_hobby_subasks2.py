"""Hobby sub-asks, round 2 (task #690): buckling watercolor paper, blending acrylics, first brushes, what
acrylics go on, street photography nerves, the night sky, cluttered compositions, used camera gear,
phone-only genres, choking in close games and resetting after a mistake, with near misses from other
areas. Every message here is invented for the test.

Like test_hobby_subasks.py, it indexes only the files under test and their knowledge rivals so it loads
in about a second. A near miss passes when none of the tested entries answers it."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.hobbies import art_how, art_paints, paint_asks, photo_asks, photo_more, photography, sport_nerves
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

_OURS = (paint_asks, photo_more, photo_asks, sport_nerves)
_RIVALS = (art_how, art_paints, photography)
_OUR_IDS = frozenset(e["id"] for m in _OURS for e in m.ENTRIES)


def _index():
    entries = [dict(e, source=m.__name__) for m in _OURS + _RIVALS for e in m.ENTRIES]
    k = Knowledge()
    saved = registry.knowledge_entries
    registry.knowledge_entries = lambda: entries
    try:
        k.warm()
    finally:
        registry.knowledge_entries = saved
    return k


_K = _index()


def pick(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0] if found else None


ROUTES = [
    ("Why does my watercolor sheet ripple so much once the wash goes on?", "hobbies.paint.paper_buckling"),
    ("Should I be stretching watercolor paper before a big painting?", "hobbies.paint.paper_buckling"),
    ("How do you get a smooth gradient with acrylic paint?", "hobbies.paint.blend_acrylics"),
    ("Any tips for blending two colors together with acrylics on canvas?", "hobbies.paint.blend_acrylics"),
    ("I'm starting oil painting. What brush sizes do I actually need?", "hobbies.paint.first_brushes"),
    ("Are synthetic brushes fine for acrylics or should I get natural hair?", "hobbies.paint.first_brushes"),
    ("Is it ok to use acrylics on cardboard instead of canvas?", "hobbies.paint.acrylic_surfaces"),
    ("What surfaces can I use for acrylic painting besides canvas?", "hobbies.paint.acrylic_surfaces"),
    ("I'm too shy to photograph strangers on the street. How do street photographers do it?",
     "hobbies.photo.street_nerves"),
    ("Is it rude to take pictures of strangers for street photography?", "hobbies.photo.street_nerves"),
    ("What settings should I use to shoot the stars?", "hobbies.photo.night_sky"),
    ("I'm going camping somewhere dark. How do I get photos of the milky way?", "hobbies.photo.night_sky"),
    ("My pictures look flat and amateurish. How do I compose them better?", "hobbies.photo.composition"),
    ("How do I get rid of a busy background in my photos?", "hobbies.photo.composition"),
    ("What should I check before buying a second-hand lens?", "hobbies.photo.used_gear"),
    ("Is a used mirrorless camera from eBay a bad idea?", "hobbies.photo.used_gear"),
    ("What kinds of photography can I do with just a smartphone?", "hobbies.photo.phone_genres"),
    ("Which genres of photography suit an iPhone best?", "hobbies.photo.phone_genres"),
    ("My putts fall apart whenever the match is close. How do I handle the pressure?", "hobbies.sport.choking"),
    ("I always miss my tennis serves when it counts. Why does that happen in big moments?", "hobbies.sport.choking"),
    ("After one bad point in volleyball I spiral. How do I move on quickly?", "hobbies.sport.reset"),
    ("I get so frustrated after a bad hole in golf that my whole round falls apart. Help?", "hobbies.sport.reset"),
]

NEAR_MISSES = [
    "How do I blend a smoothie without chunks?",
    "What brush should I use to paint my bedroom walls?",
    "How do I clean my acrylic brushes?",
    "Where can I see shooting stars tonight?",
    "How do I keep my garage from getting cluttered?",
    "Should I buy a used phone or a new one?",
    "What genres of podcasts are good to listen to on my phone?",
    "I miss playing soccer games with my old team.",
    "My blended family argues a lot. How do we get along?",
    "My wallpaper is bubbling near the window. How do I fix it?",
    "I keep making mistakes at work and get frustrated. What should I do?",
    "What camera body should I buy for wildlife?",
]


class RouteTest(unittest.TestCase):
    def test_routes(self):
        for msg, want in ROUTES:
            with self.subTest(msg=msg):
                got = pick(msg)
                self.assertEqual(got.note if got else None, want)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                got = pick(msg)
                self.assertNotIn(got.note if got else None, _OUR_IDS)


if __name__ == "__main__":
    unittest.main()
