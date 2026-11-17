"""Task #450: knowledge/transport/street_and_service.py. Invented messages, none from the eval sets."""

import unittest

from pybot import Bot

LANDS = [
    ("Is sitting in rush hour traffic bad for the planet?", "transport.street.traffic_environment"),
    ("Do traffic jams make pollution worse?", "transport.street.traffic_environment"),
    ("I'm curious. What do the different colors on a traffic light mean?", "transport.street.light_colors"),
    ("I'm learning to drive. What does a green arrow at a traffic light mean?", "transport.street.light_colors"),
    ("Why do some stoplights have four sections instead of three?", "transport.street.light_colors"),
    ("Why are traffic lights red, yellow and green?", "transport.street.light_color_choice"),
    ("I'm driving tonight. What does a flashing red light mean at an intersection?", "transport.street.flashing_red"),
    ("What should I do if the traffic lights are out at an intersection?", "transport.street.flashing_red"),
    ("I need a taxi to the airport tomorrow morning. Can you recommend a good service?",
     "transport.street.ride_to_airport"),
    ("I'm looking for a reliable car service to the airport. Any suggestions?", "transport.street.ride_to_airport"),
    ("I'm taking the subway this weekend. Is there any track work planned?", "transport.street.transit_maintenance"),
    ("I'm commuting by train tomorrow. Are there any planned closures on my line?",
     "transport.street.transit_maintenance"),
    ("I'm going sightseeing downtown all day. What should I wear for all that walking around?",
     "transport.street.walking_outfit"),
    ("I'm looking for a carpool to my office. Could you help me find one?", "transport.commute.carpool_apps"),
]

MINE = tuple(sorted(set(w for _, w in LANDS) - {"transport.commute.carpool_apps"}))

NEAR_MISSES = [
    "Who invented the traffic light?",
    "Why do traffic lights take so long to change?",
    "My car's dashboard has a flashing red light. What does it mean?",
    "Is website traffic good for SEO?",
    "I'm going hiking tomorrow. What should I wear?",
    "How much does a taxi to the airport cost?",
    "Is Uber cheaper than a taxi to the airport?",
    "Are there any new subway lines being built in my city?",
    "How often does my car need maintenance?",
    "I'm going to a wedding downtown. What should I wear?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class TransportStreetTest(unittest.TestCase):
    def test_asks_land(self):
        bad = []
        for msg, want in LANDS:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s)" % (msg, c.module, c.note, want))
        self.assertFalse(bad, "\n".join(bad))

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = ask(msg)
            if c.note in MINE:
                bad.append("%r -> %s" % (msg, c.note))
        self.assertFalse(bad, "\n".join(bad))


if __name__ == "__main__":
    unittest.main()
