"""Help with booking a trip (modules/trip_booking.py, task #241). All messages are invented."""

import unittest

from pybot import Bot

# (message, note, text the reply must contain)
HITS = [
    ("We're visiting Lisbon in May. Could you help us find a hotel?", "trip_booking.hotel", "a hotel in Lisbon"),
    ("Can you help me book a hotel in Rome for three nights?", "trip_booking.hotel", "Pantheon"),
    ("I'm off to Phoenix for a conference. Can you help me find a place to stay?", "trip_booking.hotel",
     "in Phoenix"),
    ("I need to book a flight to Dublin in June. Can you help me?", "trip_booking.flight", "a flight to Dublin"),
    ("We're heading to Salt Lake City. Could you help us rent a car?", "trip_booking.car", "in Salt Lake City"),
    ("Can you help me book a walking tour while I'm in Prague?", "trip_booking.tour", "tour"),
    ("Would you help me book a cruise for our anniversary?", "trip_booking.cruise", "Where would you like to sail"),
    ("Can you help me find a vacation package to Cancun?", "trip_booking.package", "package to Cancun"),
    ("We're going to Rome in April. Could you help us put together an itinerary?", "trip_booking.itinerary",
     "How many days do you have"),
    ("Can you plan out my trip to Lisbon? I've never been.", "trip_booking.itinerary", "trip to Lisbon"),
    ("Could you write me an itinerary for four days in Tokyo?", "trip_booking.itinerary",
     "What do you most want to see?"),
]

MISSES = [
    "Can you help me decide which room to paint first?",
    "Can you help me find a roommate for my apartment?",
    "My hotel room was noisy all night. Can you help me write a complaint?",
    "Can you help me book a table for dinner on Friday?",
    "Can you help me book a dentist appointment?",
    "Can you recommend a good beach resort in Mexico?",
    "I'm planning a trip to Paris. Can you help me find a flight?",
    "Can you help me plan a surprise birthday party?",
    "Can you help me make a weekly study schedule?",
]


class TripBookingTest(unittest.TestCase):
    def test_hits(self):
        for msg, note, part in HITS:
            c = Bot(seed=0).respond(msg)
            self.assertEqual(c.note, note, "%s -> %s %s" % (msg, c.module, c.note))
            self.assertIn(part, c.text, msg)
            self.assertNotIn("in Rome. In Rome", c.text)

    def test_misses(self):
        for msg in MISSES:
            c = Bot(seed=0).respond(msg)
            self.assertNotEqual(c.module, "trip_booking", "%s -> %s" % (msg, c.note))


if __name__ == "__main__":
    unittest.main()
