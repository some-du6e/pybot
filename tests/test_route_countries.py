"""Task #57: a country names its main airport city for flight times only (knowledge/transport/route_countries.py)."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


class RouteCountriesTest(unittest.TestCase):
    def test_country_flights_are_timed_between_cities(self):
        rows = [
            ("I'm planning a trip to Australia from the UK. What's the typical flight duration?", "London", "Sydney"),
            ("I'm flying from Canada to the UK. How long is the flight?", "Toronto", "London"),
            ("How long does it take to fly from Germany to Thailand?", "Frankfurt", "Bangkok"),
        ]
        for msg, a, b in rows:
            c = ask(msg)
            self.assertEqual(c.note, "flight", msg)
            self.assertIn(a, c.text, msg)
            self.assertIn(b, c.text, msg)

    def test_us_origin_keeps_the_coast_cells(self):
        self.assertEqual(ask("I'm planning a trip to Japan from the US. What's the typical flight duration?").note,
                         "japan.flight_time")

    def test_countries_are_not_drive_or_rail_ends(self):
        for msg in ("I'm traveling from France to Italy by train. How long does it take?",
                    "I'm driving from Canada to Mexico. What's the best route?",
                    "How far is Australia from the UK?"):
            self.assertNotEqual(ask(msg).module, "routes", msg)
        # Real cities still get their train times.
        self.assertEqual(ask("How long is the train from Paris to Amsterdam?").note, "rail_time")


if __name__ == "__main__":
    unittest.main()
