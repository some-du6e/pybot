"""Task #597: third aspects of the dev Transportation topics (knowledge/transport/third_asks.py).

LANDS are invented phrasings that must reach the entry written for them; NEAR_MISSES share words
with those entries but ask something else, so they must not land on any of them."""

import unittest

from pybot import Bot

LANDS = [
    ("I like walking the trails near my town alone. What precautions should I take?",
     "transport.walk.trail_alone_safety"),
    ("Is it dangerous to walk a forest trail on my own early in the morning?", "transport.walk.trail_alone_safety"),
    ("How do I know how difficult a walking trail will be before I go?", "transport.walk.trail_difficulty"),
    ("What do the painted marks on trees along a trail mean?", "transport.walk.trail_blazes"),
    ("Is there an app that alerts me when my bus is about to arrive?", "transport.transit.arrival_alerts"),
    ("Should I raise my car insurance deductible to $1,000 to save money?",
     "transport.insurance.deductible_choice"),
    ("I'm new in town and have no idea which bus route goes where. How do I figure it out?",
     "transport.bus.which_route_howto"),
    ("What perks can a company offer employees who carpool?", "transport.carpool.employer_perks"),
    ("How much would I save a year by biking to work instead of driving?", "transport.bike.commute_savings"),
    ("We're exploring the city on foot all day Saturday. What should we bring?", "transport.walk.city_day_bag"),
    ("My friend speeds every time she drives us to work in our carpool. How do I bring it up?",
     "transport.carpool.driver_speeding"),
    ("Do I need seat reservations for trains in France and Spain?", "transport.rail.europe_book_ahead"),
    ("There's a rail replacement bus service this weekend on my line. How does that work?",
     "transport.subway.shuttle_buses"),
    ("What does a cab to the airport usually cost?", "transport.taxi.airport_fare"),
    ("How do I use Nordic walking poles properly?", "transport.walk.nordic_technique"),
    ("Is Haneda closer to the city than Narita?", "transport.air.tokyo_airports"),
    ("Who pays for new metro lines, the city or the government?", "transport.subway.funding"),
    ("The cab company quoted me a flat rate to the airport. Is that better than the meter?",
     "transport.taxi.flat_rate"),
    ("We're having our second baby. Is a small hatchback still enough room?", "transport.car.hatchback_family"),
    ("What's the best way to find a quiet bike route to my office?", "transport.bike.find_routes"),
    ("Are HOV lanes open to everyone at night?", "transport.carpool.lane_hours"),
    ("Is my employer legally required to offer commuter benefits?", "transport.commute.benefits_required"),
    ("Do senior citizens get cheaper bus fares?", "transport.bus.senior_fares"),
    ("Is the airport train quicker than a taxi into the city?", "transport.city.train_or_taxi_speed"),
    ("How much should I budget for gas on a drive across the country?", "transport.road_trip.gas_cost"),
    ("We're driving coast to coast this summer. What are the best places to stop?",
     "transport.road_trip.cross_country_stops"),
]

NEAR_MISSES = [
    "Is it safe to travel alone to Japan?",
    "What should I pack for a weekend hiking trip?",
    "What does a deductible mean?",
    "Should I choose a high deductible health plan?",
    "How much does a taxi cost in Paris?",
    "How much should I tip a taxi driver on the way to the airport?",
    "What are the benefits of carpooling to work?",
    "How can I save money on a new bike?",
    "What's the fastest train in the world?",
    "Can electric cars use the carpool lane?",
    "How do I get an airport shuttle from my hotel?",
    "What are the main types of car insurance?",
    "What should I pack for a flight to London?",
    "My son keeps speeding since he got his license. How do I talk to him?",
    "My friend talks way too fast. How do I tell her to slow down?",
    "Is there a shuttle bus from the train station to our hotel?",
    "I've been biking to work for a year and my knees hurt. What should I do?",
]

MINE = {want for _, want in LANDS}


class ThirdAsksTest(unittest.TestCase):
    def test_lands(self):
        bad = []
        for msg, want in LANDS:
            c = Bot(seed=1).respond(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s): %s" % (msg, c.module, c.note, want, c.text[:60]))
        self.assertFalse(bad, "\n".join(bad))

    def test_near_misses_stay_away(self):
        bad = []
        for msg in NEAR_MISSES:
            c = Bot(seed=1).respond(msg)
            if c.note in MINE:
                bad.append("%r -> %s" % (msg, c.note))
        self.assertFalse(bad, "\n".join(bad))

    def test_uber_wheelchair_ask_names_the_accessible_modes(self):
        c = Bot(seed=1).respond("Can I get a wheelchair accessible ride on Uber or Lyft?")
        self.assertIn("WAV", c.text)

    def test_cross_country_drive_from_new_york_is_not_a_city_car_question(self):
        c = Bot(seed=1).respond("I'm driving across the country from New York to Seattle. How many days will it take?")
        self.assertNotEqual(c.note, "travel.nyc.car_needed")


if __name__ == "__main__":
    unittest.main()
