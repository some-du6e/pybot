"""pybot/modules/routes.py: interstate routes, driving times and flight times between named cities."""

import unittest

from pybot import Bot
from pybot.modules import routes


def ask(msg):
    return Bot(seed=1).respond(msg)


class RoutesTest(unittest.TestCase):
    def says(self, msg, note, *needles):
        c = ask(msg)
        self.assertEqual((c.module, c.note), ("routes", note), "%s -> %s %s" % (msg, c.module, c.note))
        for n in needles:
            self.assertIn(n, c.text, msg)
        return c

    def test_routes(self):
        self.says("We're driving from Chicago to Miami next month. Which highways should we take?", "drive_route",
                  "I-65", "I-75", "miles")
        self.says("What's the best route to drive from San Francisco to Seattle?", "drive_route", "I-5", "Portland")
        self.says("I live in Chicago and want to drive to Denver. Which interstate do I take?", "drive_route", "I-80")
        self.says("Planning a road trip from Seattle to San Diego this summer.", "drive_route", "I-5 south")
        self.says("Which roads go from Los Angeles to Las Vegas?", "drive_route", "I-15 north")

    def test_times_and_distances(self):
        self.says("How long does it take to drive from Dallas to Houston?", "drive_time", "I-45", "hours")
        self.says("How far is Boston from New York by car?", "drive_time", "I-95")
        self.says("What's the driving distance between Atlanta and Nashville?", "drive_time", "miles")

    def test_flights(self):
        self.says("How long is the flight from New York to London?", "flight", "7 to 8 hours")
        self.says("I'm flying from LA to Tokyo. How many hours is the flight?", "flight", "11 to 12 hours")
        self.says("How long does it take to fly between Chicago and Denver?", "flight", "2 to 2.5 hours")
        self.assertIn("connection", routes.fly("london", "sydney"))

    def test_leaves_other_asks(self):
        for msg in ("I'm driving from Dallas to Houston tomorrow. What's the traffic like?",
                    "I'm flying from New York to London. How do I find cheap tickets?",
                    "I'm planning a road trip to Miami. What highways should I take?",
                    "I'm driving from Paris to Rome. What's the best route?",
                    "I'm flying from Chicago to Tokyo next month. Any tips for the long flight?",
                    "We're driving from Boston to New York with two kids. Any tips?",
                    "I'm moving from Florida to Texas. What's the best route?",
                    "My friend Tracy drove from my house to the mall. How long should that take?",
                    # Not a drive: by bike, on foot, by boat, or mail and freight.
                    "How many days would it take to cycle from Seattle to San Francisco?",
                    "How long would it take to walk from Dallas to Houston?",
                    "How long does a parcel take to get from Chicago to Miami?",
                    "How long does shipping take from Los Angeles to Seattle?"):
            c = ask(msg)
            self.assertNotEqual(c.module, "routes", "%s -> %s" % (msg, c.note))

    def test_route_data(self):
        # Directions follow the signs: odd interstates run north-south, even ones east-west.
        route = routes.drive("los angeles", "las vegas")[0]
        self.assertIn("I-15 north", route)
        # Distances stay close to real road distances (New York to Los Angeles is about 2,800 miles).
        self.assertIn("2,800 miles", routes.drive("new york", "los angeles")[1])
        # Pairs the corridors can't join sensibly get nothing.
        self.assertIsNone(routes.drive("new york", "london"))
        self.assertEqual(routes.endpoints("drive from st petersburg to miami".split()), None)


if __name__ == "__main__":
    unittest.main()
