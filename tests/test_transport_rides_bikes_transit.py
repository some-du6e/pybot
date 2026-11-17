"""Task #564: taxi and ride asks (knowledge/transport/ride_aspects.py), bike-commute and walking
asks (bike_walk_aspects.py), and more bus, subway and road asks (transit_more.py).

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.taxi.", "transport.ride.", "transport.carpool.strangers", "transport.traffic_apps",
          "transport.bike.", "transport.walking.", "transport.subway.", "transport.bus.live_tracking",
          "transport.bus.bunching", "transport.bus.request_stop", "transport.bus.bike_on_bus",
          "transport.transit.paratransit", "transport.transit.construction_cost", "transport.driving.idling",
          "transport.driving.move_over", "transport.driving.light_sensors")

LANDS = [
    ("Can I pay for a cab with my debit card in New York?", "transport.taxi.card_payment"),
    ("The cab driver said my ride was too short and wouldn't take me. Can he do that?",
     "transport.taxi.refused_fare"),
    ("I forgot my wallet in a taxi last night. What should I do?", "transport.ride.lost_item"),
    ("I left my headphones on the bus this morning. How do I get them back?", "transport.ride.lost_item"),
    ("Can my dad's folding wheelchair go in a regular taxi?", "transport.taxi.wheelchair"),
    ("Is it safe to share a ride with people I've never met from a carpool app?", "transport.carpool.strangers"),
    ("Which is better for traffic, Waze or Google Maps?", "transport.traffic_apps"),
    ("What's the best way to carry work clothes when cycling to the office?", "transport.bike.carry_laptop"),
    ("A delivery truck keeps blocking the bike lane on my route. What do I do?", "transport.bike.blocked_lane"),
    ("How do I avoid getting sweaty when I bike to work?", "transport.bike.sweat_at_work"),
    ("Where can I keep my bike in a small apartment with no storage?", "transport.bike.small_space_storage"),
    ("Will my bike rust if I keep it outside in the rain?", "transport.bike.outdoor_winter"),
    ("What does a sharrow mean on the road?", "transport.bike.protected_lane"),
    ("What size trekking poles do I need for Nordic walking?", "transport.walking.pole_length"),
    ("What do I need to bring to my first walking club meetup?", "transport.walking.group_what_to_bring"),
    ("Is it dangerous to listen to music with earbuds when walking home in the dark?",
     "transport.walking.headphones_night"),
    ("How often does the metro come on Sundays?", "transport.subway.frequency"),
    ("Is there a live map that shows where my bus is?", "transport.bus.live_tracking"),
    ("Why do three buses show up at the same time after I've waited 30 minutes?", "transport.bus.bunching"),
    ("How do you tell the driver you want to get off the bus?", "transport.bus.request_stop"),
    ("Am I allowed to put my bicycle on the front rack of the bus?", "transport.bus.bike_on_bus"),
    ("What is paratransit and who can use it?", "transport.transit.paratransit"),
    ("How do they build subway tunnels under a city?", "transport.transit.construction_cost"),
    ("Does turning off the engine at a long light save gas?", "transport.driving.idling"),
    ("Do I need to change lanes for a tow truck on the side of the road with flashing lights?",
     "transport.driving.move_over"),
    ("Why does the traffic light never change when I'm on my motorcycle? Does it have a sensor?",
     "transport.driving.light_sensors"),
]

NEAR_MISSES = [
    "How do I carry my bike up the stairs to my apartment?",
    "Is Google Maps good for walking directions?",
    "How does my phone know when the signal is weak?",
    "Should I let my car idle to warm up in winter?",
    "How often should I train on weekends for a marathon?",
    "Is it faster to bike or take the bus to work?",
    "Is there a door to door shuttle service to the airport?",
    "Can I park in a bike lane for a minute to drop someone off?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class RidesBikesTransitTest(unittest.TestCase):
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
