"""Trip situations (task #606 batch 2, knowledge/travel/trip_situations.py): room changes, late
arrivals, homestay rules, rental arrival checks and missing check-in details, delayed flights, the JR
Pass, trains out of London, eco and fragile souvenirs, food festivals, where locals eat, easy nature
walks and packing for fishing trips and retreats. Also itinerary and "which temple" asks for a
known place in travel_destinations.

LANDS are messages written for these entries; NEAR_MISSES share a trigger word with them but ask
something else."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


LANDS = [
    ("The room they gave us in Lisbon smells of smoke. Can we ask the front desk for another room?",
     "travel.hotel.change_room"),
    ("Our flight lands at 1 am. Should I tell the hotel we'll be checking in late?", "travel.hotel.late_arrival"),
    ("I start a homestay in Seville next week. Is it polite to help with chores?", "travel.homestay.house_rules"),
    ("We just rented a beach house for a week. What should we check when we get there?",
     "travel.rental.arrival_check"),
    ("Our Airbnb host has not responded and we land in two hours. What do we do?",
     "travel.rental.no_checkin_info"),
    ("My flight from Madrid was delayed five hours. Can I claim compensation?", "travel.flight.delay_rights"),
    ("Does the Japan Rail Pass pay off if we only go Tokyo to Kyoto and back?", "travel.japan.jr_pass_worth"),
    ("We live in London and want a quick getaway by train. Where can we go?", "travel.london.train_breaks"),
    ("What are some sustainable souvenirs to buy in Costa Rica?", "travel.souvenir.sustainable"),
    ("I bought a glass vase in Venice. How do I get it home in one piece?", "travel.souvenir.fragile_home"),
    ("First time going to a night market in Taipei. Any tips?", "travel.food.festival_tips"),
    ("How do I avoid tourist trap restaurants in Rome?", "travel.food.where_locals_eat"),
    ("Any easy hikes for a family with a 4 year old?", "travel.kids.easy_nature"),
    ("We're going on a fishing trip to Minnesota. What should we bring?", "travel.pack.fishing_trip"),
    ("What do I wear to a meditation retreat in the mountains?", "travel.pack.retreat"),
]

NEAR_MISSES = [
    "My kids spend too much time indoors. How do I get them outdoors more?",
    "My package was delayed. Can I get a refund?",
    "Our company retreat is next month. What should I pack?",
    "I'm a host on Airbnb and my guest hasn't responded. What do I do?",
    "My roommate wants to switch rooms with me. How do I say no?",
    "Is eco-friendly laundry detergent worth it?",
    "How do I plan my week to be more productive?",
    "I'm hosting a food festival booth. How do I price my dishes?",
]

PREFIXES = ("travel.hotel.change_room", "travel.hotel.late_arrival", "travel.homestay.", "travel.rental.arrival",
            "travel.rental.no_checkin", "travel.flight.delay", "travel.japan.jr_pass", "travel.london.train",
            "travel.souvenir.sustainable", "travel.souvenir.fragile", "travel.food.", "travel.kids.easy",
            "travel.pack.fishing", "travel.pack.retreat")


class TripSituationsTest(unittest.TestCase):
    def test_lands(self):
        for msg, want in LANDS:
            with self.subTest(msg=msg):
                self.assertEqual(ask(msg).note, want)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = ask(msg).note or ""
                self.assertFalse(note.startswith(PREFIXES), note)

    def test_itinerary_and_prioritize_asks(self):
        self.assertEqual(ask("What's the best way to spend three days in Barcelona?").note,
                         "barcelona.duration")
        self.assertEqual(ask("We're visiting Kyoto for one day. Which shrine should we see?").note,
                         "kyoto.attractions")


if __name__ == "__main__":
    unittest.main()
