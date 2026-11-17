"""Task #597: everyday travel snags (knowledge/transport/rider_snags.py), wider phantom-jam triggers
(driving.py), and transport_modes keeping its EV safety cell off carpool-lane rule asks.

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.transit.dropped_on_tracks", "transport.bus.passed_by", "transport.carpool.late_partner",
          "transport.insurance.bundle", "transport.road.too_slow", "transport.street.flashing_signal",
          "transport.walking.night_safety", "transport.walking.steps_target", "transport.air.turbulence_seat",
          "transport.driving.traffic_jams_why")

LANDS = [
    ("My earbuds fell onto the subway tracks this morning. Can I get them back?", "transport.transit.dropped_on_tracks"),
    ("I dropped my wallet between the train and the platform, what now?", "transport.transit.dropped_on_tracks"),
    ("The bus drove straight past me even though I was at the stop. Who do I tell?", "transport.bus.passed_by"),
    ("Why would a bus driver skip my stop when I'm clearly waiting?", "transport.bus.passed_by"),
    ("The guy I carpool with keeps me waiting every single morning. How do I bring it up?",
     "transport.carpool.late_partner"),
    ("Will I save money if I bundle my renters and auto insurance?", "transport.insurance.bundle"),
    ("Is it illegal to drive way under the speed limit on the freeway?", "transport.road.too_slow"),
    ("What am I supposed to do at a blinking yellow light?", "transport.street.flashing_signal"),
    ("Why do some stoplights just flash red after midnight?", "transport.street.flashing_signal"),
    ("Is it dangerous to walk home by myself at night after a late shift?", "transport.walking.night_safety"),
    ("Is 10,000 steps a day really the right goal?", "transport.walking.steps_target"),
    ("Which row on a plane feels the least turbulence?", "transport.air.turbulence_seat"),
    ("How come the highway grinds to a halt when there's no crash ahead?", "transport.driving.traffic_jams_why"),
]

NEAR_MISSES = [
    "How do I track my stolen phone?",
    "Why does my car beep when backing up?",
    "Why is my bathroom sink backed up?",
    "My coworker is always late to our team meetings. What should I do?",
    "My ex is always late picking up the kids. How do I handle it?",
    "Why do my Christmas lights keep blinking red?",
    "Why is my router light blinking orange?",
    "How many steps are there to the top of the Eiffel Tower?",
    "Is it safe to walk my dog alone at night?",
    "Is it safe to go running at night?",
    "My internet is too slow. How do I fix it?",
    "Why do traffic lights use red, yellow and green?",
    "Can I bring my dog on the bus?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class RiderSnagsTest(unittest.TestCase):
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

    def test_ev_carpool_lane_is_a_lane_rule(self):
        c = ask("Am I allowed in the HOV lane alone if my car is electric?")
        self.assertNotEqual(c.note, "ev.safety")
        self.assertIn("lane", c.text.lower())


if __name__ == "__main__":
    unittest.main()
