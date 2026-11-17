"""Task #564: commute, carpool-money, ticket and transit aspects (knowledge/transport/commute_aspects.py,
transit_aspects.py, knowledge/vehicles/tickets.py).

LANDS are invented phrasings (none from the eval sets) that must reach the entry written for them;
NEAR_MISSES share the words but ask something else and must not."""

import unittest

from pybot import Bot

PREFIX = ("transport.commute.rush_hour_timing", "transport.commute.least_crowded_car", "transport.carpool.",
          "vehicles.tickets.", "transport.transit.holiday_service", "transport.transit.platform_safety",
          "transport.bus.", "transport.transit.student_fares", "transport.transit.weekend_work_why",
          "transport.transit.project_timeline")

LANDS = [
    ("When is rush hour in most cities?", "transport.commute.rush_hour_timing"),
    ("What's the best time to drive to avoid traffic on a Friday afternoon?", "transport.commute.rush_hour_timing"),
    ("I take the subway every morning. Which carriage should I stand near to get a seat?",
     "transport.commute.least_crowded_car"),
    ("My friend and I are doing a road trip. How do we split gas fairly?", "transport.carpool.split_gas"),
    ("My neighbor drives me to work every day. How much should I pay her for gas?", "transport.carpool.split_gas"),
    ("How do I ask my carpool buddies to chip in for gas without being rude?", "transport.carpool.ask_for_gas_money"),
    ("Is my transit pass from work taxable?", "transport.carpool.benefit_tax"),
    ("My boss drives way too fast when we carpool. How do I tell him without being rude?",
     "transport.carpool.unsafe_driver"),
    ("Will a parking ticket affect my car insurance?", "vehicles.tickets.insurance_rates"),
    ("I got a ticket for running a red light. How long will it affect my insurance rates?",
     "vehicles.tickets.insurance_rates"),
    ("Do trains still run on Christmas Day?", "transport.transit.holiday_service"),
    ("I'm worried about my daughter standing too close to the edge of the subway platform. What should I teach her?",
     "transport.transit.platform_safety"),
    ("Does the bus stop automatically at every stop or do I need to signal?", "transport.bus.flag_down"),
    ("Is the express bus more expensive than the local one?", "transport.bus.express_fare"),
    ("Are there student discounts on the metro in Paris?", "transport.transit.student_fares"),
    ("Why does the tube close lines for engineering work on weekends?", "transport.transit.weekend_work_why"),
    ("Why is it taking so long to build the new light rail line?", "transport.transit.project_timeline"),
]

NEAR_MISSES = [
    "I'm going on holiday next week and taking the train. Any tips?",
    "I got a speeding ticket. How do I fight it?",
    "I got into an accident. Will my insurance go up?",
    "How long does the train take from Rome to Florence?",
    "Is it safe to take the train at night?",
    "How do I ask my roommate to split the electric bill?",
    "Is there wifi signal on the bus?",
    "Is the express train worth the extra cost?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class TransportTwinsTest(unittest.TestCase):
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
