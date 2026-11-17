"""Task #597: more travel snags (knowledge/transport/rider_snags_more.py) and kids crossing alone
(getting_around.py).

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.flight_day.missed_flight", "transport.walking.facing_traffic", "transport.driving.yellow_duration",
          "transport.rail.stuck_train", "transport.taxi.licensed_check", "transport.rail.couchette",
          "transport.driving.crosswalk_yield", "transport.walking.kids_hike_distance", "transport.cycling.with_traffic")

LANDS = [
    ("We got stuck in security and missed our flight to Denver. What happens now?",
     "transport.flight_day.missed_flight"),
    ("Is it safer to walk against traffic on a country road with no sidewalks?", "transport.walking.facing_traffic"),
    ("How many seconds do yellow lights stay on before turning red?", "transport.driving.yellow_duration"),
    ("The metro stopped in a tunnel and nobody's telling us anything. What should we do?",
     "transport.rail.stuck_train"),
    ("How can I tell if a cab at the train station is legit?", "transport.taxi.licensed_check"),
    ("What exactly is a couchette?", "transport.rail.couchette"),
    ("When I'm driving, am I required to stop for people waiting at a zebra crossing?",
     "transport.driving.crosswalk_yield"),
    ("How many miles can a 6 year old hike in a day?", "transport.walking.kids_hike_distance"),
    ("When can my son cross the road by himself?", "transport.walking.kids_to_school"),
    ("Is it okay to bike the wrong way down a one-way street?", "transport.cycling.with_traffic"),
    ("Which side of the road should cyclists ride on?", "transport.cycling.with_traffic"),
]

NEAR_MISSES = [
    "How long do yellow jackets live?",
    "How long does a red light last?",
    "How do I teach my daughter to use a crosswalk?",
    "How far should I walk my dog every day?",
    "Which side of the road do they drive on in Japan?",
    "My connecting flight was delayed and I missed the connection. What now?",
    "Do I need a license to drive for Uber?",
    "How long does it take to hike the Appalachian Trail?",
    "Our plane had to be evacuated on the runway. Is that common?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class RiderSnagsMoreTest(unittest.TestCase):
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
