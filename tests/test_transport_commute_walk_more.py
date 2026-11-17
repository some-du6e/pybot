"""Task #564: more commute and transit asks (knowledge/transport/commute_more.py) and more walking,
cycling, train, plane and car asks (walk_ride_more.py).

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.commute.leave_for_meeting", "transport.commute.train_or_drive", "transport.parking.book_ahead",
          "transport.road.state_speed_limits", "transport.transit.monthly_pass_worth", "transport.subway.hours",
          "transport.bus.which_side", "transport.bus.where_is_it", "transport.bike.sidewalk_riding",
          "transport.bike.commute_distance", "transport.walking.start_group", "transport.walking.be_seen_at_night",
          "transport.walking.nordic_benefits", "transport.rail.high_speed_vs_regional", "transport.air.a380_size",
          "transport.air_tickets.name_typo", "vehicles.cars.hatchback_vs_suv")

LANDS = [
    ("I have a job interview across town at 10. How much extra time should I leave for traffic?",
     "transport.commute.leave_for_meeting"),
    ("Is the commuter train faster than driving to work at rush hour?", "transport.commute.train_or_drive"),
    ("Should I reserve parking with SpotHero before the game?", "transport.parking.book_ahead"),
    ("How different are speed limits from state to state on the interstate?", "transport.road.state_speed_limits"),
    ("Would a weekly pass save me money if I ride the metro twice a day?", "transport.transit.monthly_pass_worth"),
    ("What time does the metro stop running at night?", "transport.subway.hours"),
    ("How do I know I'm waiting at the right stop for the bus going downtown?", "transport.bus.which_side"),
    ("The bus never came this morning. How do I find out where it is?", "transport.bus.where_is_it"),
    ("Can I ride my bicycle on the pavement if the road feels too busy?", "transport.bike.sidewalk_riding"),
    ("How far is too far to cycle to the office every day?", "transport.bike.commute_distance"),
    ("How do I organize a walking group for retirees in my town?", "transport.walking.start_group"),
    ("I jog early in the morning when it's still dark. How do I make sure drivers see me?",
     "transport.walking.be_seen_at_night"),
    ("Is Nordic walking good for someone with arthritis in the hips?", "transport.walking.nordic_benefits"),
    ("Should I take a regional train or the high speed train from Rome to Florence?",
     "transport.rail.high_speed_vs_regional"),
    ("How many people fit on an Airbus A380?", "transport.air.a380_size"),
    ("My last name is spelled wrong on my plane ticket. What do I do?", "transport.air_tickets.name_typo"),
    ("Is a hatchback or a crossover better for a new driver in the city?", "vehicles.cars.hatchback_vs_suv"),
]

NEAR_MISSES = [
    "Is the subway close to my hotel?",
    "Should I teach my kid to bike on the sidewalk first?",
    "How early should I get to the airport for an international flight?",
    "Is a gym monthly pass worth it?",
    "How do I change the name on my Netflix account?",
    "What's the difference between a hatchback and a sedan?",
    "How do I find a walking group near me?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class CommuteWalkMoreTest(unittest.TestCase):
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
