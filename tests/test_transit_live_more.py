"""Task #450: local transit asks the live gate missed now get the honest pointer.

Statement order ("wondering if the trains are running on time"), closing times ("what time does the
subway stop running"), a stop near a place, transit or a bike path to it, and what the user's city has
("does my city have a train to the airport") are live; transit.airport_link answers rail and shuttle
links to the airport. Messages are invented, none from the eval sets."""

import unittest

from pybot import Bot

LANDS = [
    ("I'm going out late tonight. What time does the subway stop running?", "transit.service_hours"),
    ("I'm at a bar downtown. When does the last bus stop running?", "transit.service_hours"),
    ("I want to know if the buses are running today because of the snow.", "transit.service_hours"),
    ("I'm wondering if the trains are running on time today.", "transit.delays"),
    ("Can you tell me if the subway is running late this morning?", "transit.delays"),
    ("I'm going to the mall. Is there a bus that stops near it?", "transit.which_line"),
    ("I'm going to the beach this weekend. Is there public transportation to get there?", "transit.which_line"),
    ("Is there an express bus to the stadium?", "transit.which_line"),
    ("I'm planning to ride my bike to the park. Is there a bike path that goes there?", "transit.bike"),
    ("I'm going on a business trip. Does my city have a train to the airport?", "transit.airport_link"),
    ("Is there a shuttle bus to the airport from my hotel?", "transit.airport_link"),
]

NOT_MINE = ("transit.service_hours", "transit.delays", "transit.which_line", "transit.bike", "transit.airport_link")

# Not live, or answered by a place cell or another module.
NEAR_MISSES = [
    "I'm going for a run tonight. What time does the sun set?",
    "My legs are sore after running today. What should I do?",
    "I'm running late for work today. Any tips to get ready faster?",
    "I'm in Rome. Is there a bus that goes to the Vatican?",
    "I'm curious about the history of the subway. When did the first subway open?",
    "My dog keeps running away. How do I stop it?",
    "I'm thinking of getting a bike. What's the difference between a road bike and a mountain bike?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class TransitLiveMoreTest(unittest.TestCase):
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
            if c.note in NOT_MINE:
                bad.append("%r -> %s" % (msg, c.note))
        self.assertFalse(bad, "\n".join(bad))

    def test_carpool_partners_get_matching(self):
        c = ask("I'm looking for carpool partners for my commute. How can I find them?")
        self.assertEqual(c.note, "transport.commute.carpool_apps")


if __name__ == "__main__":
    unittest.main()
