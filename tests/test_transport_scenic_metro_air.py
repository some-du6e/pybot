"""Task #564: scenic train routes and upgrades (knowledge/transport/rail_scenic.py), metro stations
worth a look (metro_world.py) and flight operations (air_ops.py).

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.rail.scenic_routes", "transport.rail.named_scenic_route", "transport.rail.sleeper_worth_it",
          "transport.rail.first_class_worth_it", "transport.metro.", "transport.air.")

LANDS = [
    ("We'd love to see the autumn leaves in New England by rail. Which train should we take?",
     "transport.rail.scenic_routes"),
    ("Which train journey in Norway has the best views?", "transport.rail.scenic_routes"),
    ("Can you suggest a beautiful railway trip in Scotland?", "transport.rail.scenic_routes"),
    ("How long is the Coast Starlight from Seattle to LA?", "transport.rail.named_scenic_route"),
    ("Should we book the Bernina Express or just take a regular train?", "transport.rail.named_scenic_route"),
    ("Is a roomette worth the extra money on a two-night Amtrak trip?", "transport.rail.sleeper_worth_it"),
    ("Is first class on the Eurostar worth paying more for?", "transport.rail.first_class_worth_it"),
    ("Which Moscow subway stations have the best mosaics?", "transport.metro.art_stations"),
    ("Are there any famous metro stations in Naples I should see?", "transport.metro.art_stations"),
    ("What's the deepest metro station in the world?", "transport.metro.deepest_station"),
    ("How deep is the deepest tube station in London?", "transport.metro.deepest_station"),
    ("Which is the busiest railway station in the world?", "transport.metro.busiest_station_world"),
    ("We sat on the tarmac for an hour because of air traffic control. Why does that happen?",
     "transport.air.atc_delays"),
    ("Why was our plane circling over the airport for 20 minutes?", "transport.air.holding_pattern"),
    ("What language do pilots use when they talk to the tower?", "transport.air.pilot_radio"),
    ("What's the salary of an air traffic controller?", "transport.air.controller_career"),
]

NEAR_MISSES = [
    "I'm pretty nervous about taking the train alone for the first time. Any tips?",
    "My game controller keeps disconnecting, should I wait for an update?",
    "Is the Louvre museum near a metro station?",
    "How deep is the ocean?",
    "I want to train for a marathon on scenic trails. Where do I start?",
    "Why do birds fly in circles?",
    "What is air traffic control?",
    "What's the busiest airport in the world?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class ScenicMetroAirTest(unittest.TestCase):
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
