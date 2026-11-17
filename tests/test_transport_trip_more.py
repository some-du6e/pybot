"""Task #564: airport, EV and family-walk asks (knowledge/transport/trip_more.py).

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.airport.cheap_early_ride", "transport.air.transit_visa", "transport.ev.",
          "transport.walking.kids_trail_kit", "transport.walking.teach_kids_crossing")

LANDS = [
    ("My flight leaves at 6am. What's a cheap way to get to the airport that early without a cab?",
     "transport.airport.cheap_early_ride"),
    ("Do I need a visa for a connecting flight in London if I don't leave the airport?",
     "transport.air.transit_visa"),
    ("We rent a condo with street parking only. Can we still own an EV and charge it?",
     "transport.ev.charge_without_garage"),
    ("How much range does a Tesla lose in the winter?", "transport.ev.cold_weather"),
    ("How much does maintenance cost on an electric car?", "transport.ev.maintenance"),
    ("We're doing a nature walk in the woods with our grandkids. What do we need to pack?",
     "transport.walking.kids_trail_kit"),
    ("How do I teach my son to cross the road safely on his own?", "transport.walking.teach_kids_crossing"),
]

NEAR_MISSES = [
    "What's the cheapest way to get from JFK to Manhattan?",
    "Do I need a visa to travel through Europe?",
    "How do I charge my phone on a plane?",
    "What should I pack for a camping trip with kids?",
    "Why did the chicken cross the road?",
    "Are electric cars cheaper than gas cars?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class TripMoreTest(unittest.TestCase):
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
