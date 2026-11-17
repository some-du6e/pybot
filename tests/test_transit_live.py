"""Task #57: local transport asks get an honest pointer instead of the ask-for-details reply.

understanding/live.py now reads "Is there traffic on the highway?", "Will there be a lot of traffic in the
morning?", "Is there a bus that goes there?", "Is it still running?" and highway construction as live, and
pybot/live/transit_local.py adds the needs that had none (which line, departure times, service hours,
trip time from here, bike rental, driving schools). Messages are invented, none from the eval sets."""

import unittest

from pybot import Bot

MINE = ("transit.which_line", "transit.departure_time", "transit.service_hours", "transit.travel_time",
        "transit.bike_rental", "transit.driving_school")

LANDS = [
    ("I'm heading out now. Is there traffic on the highway?", "transit.traffic"),
    ("I'm leaving for work soon. How's the traffic on my route?", "transit.traffic"),
    ("I'm going to work tomorrow. Will there be a lot of traffic in the morning?", "transit.traffic"),
    ("I'm commuting tomorrow morning. Are the roads going to be icy?", "transit.roads"),
    ("I'm planning a trip to the city. Is there construction on the highway?", "transit.roads"),
    ("I'm trying to get to the train station. Which bus should I take?", "transit.which_line"),
    ("I'm going to the mall. Is there a bus that goes there?", "transit.which_line"),
    ("I'm looking for the closest subway station. Where is it?", "transit.which_line"),
    ("I'm trying to catch the ferry today. What time does it leave?", "transit.departure_time"),
    ("I'm planning to take the subway tonight. Is it running on the weekend schedule?", "transit.service_hours"),
    ("I'm going to a concert tonight. Is the subway still running after midnight?", "transit.service_hours"),
    ("I'm going to the airport tomorrow. How long does it take to get there from downtown?", "transit.travel_time"),
    ("I'm in a new city. Where can I rent a bike around here?", "transit.bike_rental"),
    ("I'm visiting this weekend. Is there a scooter rental nearby?", "transit.bike_rental"),
    ("I'm looking for a driving school in my area. Can you recommend one?", "transit.driving_school"),
    # unchanged neighbours
    ("I'm waiting at the bus stop. Is the bus running late?", "transit.delays"),
    ("I'm trying to get to downtown, do you know when the next train is?", "transit.next"),
]

# Not live, or answered by a place or another module: must keep away from the new needs.
NEAR_MISSES = [
    "How can I avoid traffic on my commute?",
    "What causes traffic jams?",
    "I'm learning to drive. How do traffic lights work?",
    "I'm in Rome. Is there a bus that goes to the Vatican?",
    "I'm visiting Paris. Is there a train from the airport to the city center?",
    "Does the New York subway run 24 hours?",
    "I'm training for a marathon. Is it ok to keep running when it's icy?",
    "I'm planning a road trip. How long does it take to drive from Chicago to Denver?",
    "I ordered a package yesterday. How long does it take to get here?",
    "I'm looking for a job at a driving school. Any tips?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class TransitLiveTest(unittest.TestCase):
    def test_local_asks_land(self):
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
