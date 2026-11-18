"""Trip picks (pybot/knowledge/travel/trip_picks.py) and the dress-shirt packing branch: each entry fires on
its kind of ask in many wordings, answers for the place the message names, and stays off near misses.
Only these files' entries are loaded, so the test runs in well under a second. Every message is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.travel import packing, trip_picks
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _only(entries):
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: list(entries)
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only(trip_picks.ENTRIES + packing.ENTRIES)


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


class TripPicksTest(unittest.TestCase):
    def check(self, cases):
        for msg, note, word in cases:
            got, text = route(msg)
            self.assertEqual(got, note, msg)
            self.assertIn(word, text, msg)

    def test_dive_spots_follow_the_place(self):
        self.check([
            ("Where's a good place for complete beginners to get scuba certified?", "travel.dive.beginner_spots",
             "Koh Tao"),
            ("We're heading to Mexico and want to try diving for the first time. Where should we go?",
             "travel.dive.beginner_spots", "Cozumel"),
            ("Never been scuba diving. Which spot in Hawaii is best for a first dive?", "travel.dive.beginner_spots",
             "Kona"),
            ("Which Caribbean island is good for learning to dive, Bonaire or Aruba?", "travel.dive.beginner_spots",
             "Bonaire"),
        ])

    def test_aurora_easy_reach(self):
        self.check([
            ("We'd like to see the aurora but not travel too far. Where would you go?", "travel.aurora.easy_reach",
             "Tromso"),
            ("Is Iceland easy to get to for seeing the northern lights?", "travel.aurora.easy_reach", "Reykjavik"),
            ("What's the closest spot to see the northern lights from Alaska?", "travel.aurora.easy_reach",
             "Fairbanks"),
        ])

    def test_offbeat_region_and_variants(self):
        self.check([
            ("Can you suggest a lesser-known region in Europe for a relaxing trip?", "travel.offbeat.region", "Friuli"),
            ("Any underrated European cities for a weekend break?", "travel.offbeat.region", "Ljubljana"),
            ("Any hidden gem beaches in Europe for early summer?", "travel.offbeat.region", "Alentejo"),
            ("What are some hidden gems to visit in Southeast Asia?", "travel.offbeat.region", "Luang Prabang"),
            ("Off the beaten path places in South America we should visit?", "travel.offbeat.region", "Salento"),
        ])

    def test_warm_budget_follows_the_origin(self):
        self.check([
            ("Looking for an affordable tropical getaway this winter, any ideas?", "travel.warm.budget_escape",
             "Yucatan"),
            ("We live in the UK and want somewhere warm and cheap to go in January.", "travel.warm.budget_escape",
             "Canary Islands"),
            ("Cheap places to escape the cold from Canada in March?", "travel.warm.budget_escape", "Puerto Rico"),
        ])

    def test_souvenirs_and_kids_day_out(self):
        self.check([
            ("I brought back a pile of gifts from Italy. How do I figure out who gets what?", "travel.souvenir.who_gets_what",
             "person by person"),
            ("Got souvenirs for the office and my nieces. Which gift suits which person?",
             "travel.souvenir.who_gets_what", "kids"),
            ("We have a 3 and a 6 year old. Where should we go for a family day out on Sunday?",
             "travel.kids.outdoor_day_out", "creek"),
        ])

    def test_dress_shirts_are_not_dresses(self):
        self.check([
            ("How do I pack dress shirts in a carry on without wrinkles?", "travel.packing.wrinkles", "shirt board"),
            ("How do I pack a dress so it doesn't wrinkle?", "travel.packing.wrinkles", "Lay a dress flat"),
        ])

    def test_near_misses_stay_off(self):
        for msg in ["How do I dive into a pool safely?",
                    "Is it safe to fly after scuba diving?",
                    "What causes the northern lights?",
                    "How do I keep my house warm on a budget?",
                    "What should I pack for a warm beach vacation?",
                    "How do I get my kids to spend more time outdoors?",
                    "Is a cheap beach trip to Mexico a good idea in winter?",
                    "Which souvenirs are popular in Japan?",
                    "My neighbors are loud. How do I make my apartment quieter?",
                    "How do I decide which gift suits my boss?",
                    "Where should our family go for a day trip from London?",
                    "We're beginners. What gear do we need for our first dive trip?",
                    "How much does a beginner scuba course cost in Thailand?",
                    "Is it easy to see the northern lights in a weekend?",
                    "We want a quiet hotel in Europe. Any tips?",
                    "Where can we find cheap beach resorts that are warm in winter?"]:
            note, _ = route(msg)
            self.assertNotIn(note, {e["id"] for e in trip_picks.ENTRIES}, msg)


if __name__ == "__main__":
    unittest.main()
