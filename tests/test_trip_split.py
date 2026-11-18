"""Trip splits (pybot/modules/trip_split.py) and trip facets (pybot/knowledge/travel/trip_facets.py).
Every message here is invented."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.travel import trip_facets
from pybot.modules import trip_split as ts
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def split(msg):
    found = ts.MODULE.propose(make_turn(msg), None)
    return found[0].text if found else ""


def _only(entries):
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: list(entries)
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _only(trip_facets.ENTRIES)


def facet(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0].note if found else ""


class TripSplitTest(unittest.TestCase):
    def test_allocate_by_largest_remainder(self):
        self.assertEqual(ts.allocate(10, [4, 3.5, 2]), [4, 4, 2])
        self.assertEqual(ts.allocate(7, [3.5, 3, 2]), [3, 2, 2])
        self.assertEqual(ts.allocate(3, [4, 1, 1]), [1, 1, 1])
        self.assertEqual(sum(ts.allocate(14, [3, 3, 2.5])), 14)

    def test_day_counts(self):
        self.assertEqual(ts.day_count("we have two weeks"), (14, "days"))
        self.assertEqual(ts.day_count("a 10 day trip"), (10, "days"))
        self.assertEqual(ts.day_count("five nights in total"), (5, "nights"))
        self.assertEqual(ts.day_count("a fortnight in italy"), (14, "days"))

    def test_split_asks(self):
        text = split("We have a week in Italy. How should we divide it between Rome, Florence and Venice?")
        self.assertIn("3 in Rome", text)
        self.assertIn("Florence to Venice", text)
        text = split("Spending 9 days in Japan, how many days in each of Osaka, Kyoto and Tokyo?")
        self.assertIn("Tokyo", text)
        self.assertIn("day trip", text)
        text = split("Six nights total for Lisbon and Sintra, how should I split them?")
        self.assertIn("6 nights", text)
        self.assertIn("Sintra is only 40 minutes from Lisbon", text)
        text = split("Two weeks between Bangkok and Chiang Mai, how do we split it?")
        self.assertNotIn("day trip", text)  # a flight is not a day trip

    def test_split_near_misses(self):
        for msg in ["How do we split the cost between Paris and London?",
                    "What's the time difference between Tokyo and Paris?",
                    "We have 10 days in Japan. What should we see?",
                    "How should we split our time between Paris and London?",
                    "Is it nice to split a week between the beach and the mountains?"]:
            self.assertEqual(split(msg), "", msg)


class TripFacetsTest(unittest.TestCase):
    def test_facets(self):
        cases = [
            ("Which telephoto lens should I pack for photographing birds in Peru?", "travel.photo.wildlife_lens"),
            ("Is there an app that keeps all my bookings in one place?", "travel.apps.itinerary_one_place"),
            ("Is staying near Times Square too noisy to sleep?", "travel.nyc.times_square_stay"),
            ("Is a capsule hotel in Tokyo worth trying for a night?", "travel.japan.capsule_hotel"),
            ("What's it like to stay at a ryokan?", "travel.japan.ryokan"),
            ("How far in advance should I book a lodge in Yellowstone?", "travel.parks.lodging_ahead"),
            ("How much does a yoga retreat usually cost?", "travel.retreat.cost"),
            ("Do we need a rental car in New York City or is the subway enough?", "travel.nyc.car_needed"),
            ("What should I wear on safari in Tanzania?", "travel.safari.what_to_wear"),
            ("Our friend group can't agree on where to go for our trip. How do we decide?",
             "travel.group.pick_destination"),
            ("I'm traveling solo next month. How can I meet people along the way?", "travel.solo.meet_people"),
        ]
        for msg, note in cases:
            self.assertEqual(facet(msg), note, msg)

    def test_facet_near_misses(self):
        ids = {e["id"] for e in trip_facets.ENTRIES}
        for msg in ["What's the best contact lens for dry eyes?",
                    "How do I build a capsule wardrobe?",
                    "How much does it cost to host a corporate retreat?",
                    "What's the best way to get from JFK to Manhattan by car?",
                    "Where can I buy tickets for a Broadway show near Times Square?",
                    "I just moved to a new city alone. How do I make friends?",
                    "What animals will we see on safari?"]:
            self.assertNotIn(facet(msg), ids, msg)


if __name__ == "__main__":
    unittest.main()
