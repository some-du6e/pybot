"""Task #57: airline-ticket asks get the facet they ask about, not one generic fare tip (and not a shopping
price tool or how planes fly). Invented phrasings; none from the eval sets."""

import unittest

from pybot import Bot

P = "transport.air_tickets."

LANDS = [
    ("I'm trying to save money on flights. Are flights cheaper on Tuesdays?", P + "cheapest_day"),
    ("I'm trying to find the cheapest day to fly. Is it really Tuesday?", P + "cheapest_day"),
    ("What's the best day of the week to book a flight?", P + "cheapest_day"),
    ("I'm looking for airline tickets. When is the best time to buy them?", P + "when_to_book"),
    ("How far in advance should I book a flight to Europe?", P + "when_to_book"),
    ("Are plane tickets cheaper if I wait until the last minute?", P + "when_to_book"),
    ("I'm flying soon. What are the different classes on a plane?", P + "cabin_classes"),
    ("What kinds of seats can you buy on a flight?", P + "cabin_classes"),
    ("I'm thinking of flying first class. Is it worth the money?", P + "upgrade_worth"),
    ("Is business class worth it on a long flight?", P + "upgrade_worth"),
    ("I'm booking a flight. What does a basic economy ticket include?", P + "basic_economy"),
    ("I'm looking at airline tickets. Can I get a refund if I cancel?", P + "refunds_changes"),
    ("I booked a nonrefundable flight. Can I change the date?", P + "refunds_changes"),
    ("I'm looking at flights. Are budget airlines worth it?", P + "budget_airlines"),
    ("I'm flying Spirit Airlines next week. Is it any good?", P + "budget_airlines"),
    ("I'm flying tomorrow. Do I need to print my boarding pass?", P + "boarding_pass"),
    ("What are airline miles and how do they work?", P + "miles"),
    ("Is it worth joining a frequent flyer program?", P + "miles"),
]

NEAR_MISSES = [
    "Should I upgrade my car? Is it worth it?",
    "I'm thinking about upgrading my phone. Is it worth it?",
    "I'm signing up for yoga. What are the different classes?",
    "I'm ordering online. Can I get a refund if I cancel?",
    "I'm booking a hotel. Is it cheaper to book in advance?",
    "I'm going to a concert. When is the best time to buy tickets?",
    "I'm taking the train. How far in advance should I book?",
    "I'm planning a party on Tuesday. Any ideas?",
    "I'm learning about space. What is the final frontier?",
    "Is a first class education worth the cost?",
    "I'm mailing a package. Is first class mail worth it?",
]


def ask(msg):
    return Bot(seed=1).respond(msg)


class AirTicketsTest(unittest.TestCase):
    def test_asks_land(self):
        bad = []
        for msg, want in LANDS:
            c = ask(msg)
            if c.note != want:
                bad.append("%r -> %s %s (want %s)" % (msg, c.module, c.note, want))
        self.assertFalse(bad, "\n".join(bad))

    def test_near_misses_stay_away(self):
        bad = ["%r -> %s" % (m, ask(m).note) for m in NEAR_MISSES if (ask(m).note or "").startswith(P)]
        self.assertFalse(bad, "\n".join(bad))


if __name__ == "__main__":
    unittest.main()
