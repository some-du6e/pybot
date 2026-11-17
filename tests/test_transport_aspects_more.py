"""Task #564: the last round of transport aspects (knowledge/transport/aspects_more.py).

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.rail.kids_alone", "transport.subway.delay_causes", "transport.walking.make_harder",
          "transport.carpool.pickup_spots", "transport.carpool.agreement", "vehicles.insurance.rate_rose",
          "transport.commute.benefits_use", "transport.road.roundabouts", "transport.walking.daily_distance",
          "transport.air.dreamliner", "transport.rideshare.instead_of_car", "transport.transit.cuts_traffic",
          "transport.rail.eurail_worth", "transport.subway.nyc_express_local", "transport.taxi.no_meter",
          "transport.bike.adult_learn")

LANDS = [
    ("Can my 14 year old take the train on her own to see her dad?", "transport.rail.kids_alone"),
    ("Why is the metro so often late during rush hour?", "transport.subway.delay_causes"),
    ("My daily walk feels too easy now. How do I make it harder?", "transport.walking.make_harder"),
    ("Where should our carpool meet if we all live far apart?", "transport.carpool.pickup_spots"),
    ("Do carpool members usually put their ground rules in writing?", "transport.carpool.agreement"),
    ("Why did my car insurance premium increase when I have a clean record?", "vehicles.insurance.rate_rose"),
    ("What can I spend my commuter benefits on?", "transport.commute.benefits_use"),
    ("How do I drive through a two-lane roundabout?", "transport.road.roundabouts"),
    ("How far can a normal person walk in one day when sightseeing?", "transport.walking.daily_distance"),
    ("Is an A350 nicer to fly on than an older plane?", "transport.air.dreamliner"),
    ("Would selling my car and using Lyft save money?", "transport.rideshare.instead_of_car"),
    ("Do new light rail lines actually ease congestion?", "transport.transit.cuts_traffic"),
    ("Is the Japan Rail Pass still worth it?", "transport.rail.eurail_worth"),
    ("In NYC how can I tell an express train from a local one?", "transport.subway.nyc_express_local"),
    ("The taxi driver never turned on the meter. Is that allowed?", "transport.taxi.no_meter"),
    ("I'm 35 and never learned to ride a bicycle. How do I start?", "transport.bike.adult_learn"),
]

NEAR_MISSES = [
    "Why does my insurance go up after a speeding ticket?",
    "My daughter is learning to ride a bike. Any tips?",
    "What are the rules of the carpool lane?",
    "How far should I walk a day to lose weight?",
    "Who has the right of way at a four-way stop?",
    "Is the subway faster than driving in New York?",
    "Can I leave my kid home alone for an hour?",
    "How do I pay a parking meter with my phone?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class AspectsMoreTest(unittest.TestCase):
    def test_unseen_phrasings_land(self):
        bad = []
        for msg, want in LANDS:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertEqual(bad, [])

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if (c.note or "").startswith(PREFIX):
                bad.append("%r -> %s: %s" % (msg, c.note, c.text[:60]))
        self.assertEqual(bad, [])


if __name__ == "__main__":
    unittest.main()
