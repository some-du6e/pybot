"""Task #597: traffic, ATC, taxi, bike and parking asks (knowledge/transport/road_air_asks.py), and the
live parking and ticket rules standing down for parking-ticket asks.

LANDS are invented phrasings (none from the eval sets), most with the kind of context sentence
people open with, that must reach the entry written for them; NEAR_MISSES must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.bus.bunching", "transport.traffic.day_of_week", "transport.traffic.rain",
          "transport.air.atc_tracking", "transport.air.atc_authority", "transport.transit.nearby_values",
          "transport.taxi.night_rates", "transport.cycling.must_use_lane", "transport.cars.body_style_safety",
          "transport.parking.avoid_tickets", "transport.parking.contest_ticket", "transport.road.beach_driving",
          "transport.walking.midblock_crossing", "transport.bike.hang_by_wheel")

LANDS = [
    ("I wait for the streetcar every morning. How come they always arrive in pairs?", "transport.bus.bunching"),
    ("We're planning to drive into the city next week. What's the worst day for traffic?",
     "transport.traffic.day_of_week"),
    ("My drive home takes forever lately. Why is rush hour so much slower when it's raining?",
     "transport.traffic.rain"),
    ("My son wants to know how a controller handles all the planes near a big airport.",
     "transport.air.atc_tracking"),
    ("Can a captain refuse an instruction from the control tower?", "transport.air.atc_authority"),
    ("A subway extension is coming to our neighborhood. Do home values usually rise near new stations?",
     "transport.transit.nearby_values"),
    ("Is there a surcharge for taking a cab after midnight?", "transport.taxi.night_rates"),
    ("I'm new to cycling in the city. Am I required to use the bike lane?", "transport.cycling.must_use_lane"),
    ("My daughter wants a small sedan for college. Are sedans safe enough?", "transport.cars.body_style_safety"),
    ("I keep getting parking tickets on my street. How do I stop getting them?", "transport.parking.avoid_tickets"),
    ("I got a parking ticket even though the meter was broken. Can I fight it?", "transport.parking.contest_ticket"),
    ("We rented a jeep for our beach vacation. Are we allowed to drive on the sand?", "transport.road.beach_driving"),
    ("Can you get a ticket for jaywalking?", "transport.walking.midblock_crossing"),
    ("Will hanging my road bike vertically by the wheel damage the rim?", "transport.bike.hang_by_wheel"),
]

NEAR_MISSES = [
    "Can I rent a bike at the train station?",
    "What's the best day of the week to fly?",
    "Is it safe to drive in the rain?",
    "How do I become an air traffic controller?",
    "How do I hang a picture on the wall?",
    "Why did my flight get delayed by air traffic control?",
    "Are SUVs safer than sedans?",
    "How do I fight a speeding ticket?",
    "We always take the bus together. Is that okay?",
    "Is it safe to take a taxi alone at night?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class RoadAirAsksTest(unittest.TestCase):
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

    def test_parking_ticket_is_not_an_event_ticket(self):
        c = ask("What's the fastest way to pay parking tickets online?")
        self.assertNotEqual(c.note, "shop.tickets")


if __name__ == "__main__":
    unittest.main()
