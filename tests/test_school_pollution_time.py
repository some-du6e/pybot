"""Pollution and time facets (task #771): pybot/knowledge/school/pollution_facets.py and
time_facets.py, and routes.py stepping aside for "how long to get over jet lag".

Messages are invented; near misses from other areas must keep their own answers."""

import unittest

from pybot import Bot


def ask(msg):
    return Bot(seed=1).respond(msg)


ROUTES = [
    ("Does living right next to a freeway make a kid's asthma worse?", "school.pollution.traffic_asthma"),
    ("What does PM2.5 mean on my air quality app?", "school.pollution.pm25"),
    ("How do I get my garden soil tested for lead?", "school.pollution.soil_test"),
    ("Are plastic bag bans actually worth it?", "school.pollution.bag_bans"),
    ("Is noise pollution actually bad for your health?", "school.pollution.noise"),
    ("What causes thermal pollution in rivers?", "school.pollution.thermal"),
    ("How does light pollution affect birds?", "school.pollution.light_wildlife"),
    ("Is runoff from farms point source or nonpoint source pollution?", "school.pollution.point_nonpoint"),
    ("Why does the air quality get worse when it's hot outside?", "school.pollution.smog_heat"),
    ("Is air pollution better than it was a few decades ago?", "school.pollution.cleaner_than_before"),
    ("Do snake plants really purify the air?", "school.pollution.houseplants"),
    ("Are gas stoves bad for your health?", "school.pollution.gas_stove"),
    ("Why can't I see the Milky Way from my city?", "school.pollution.milky_way_city"),
    ("What makes somewhere a dark sky park?", "school.pollution.dark_sky_parks"),
    ("Is it true that time passes differently in space?", "school.time.dilation"),
    ("Why is all of China on Beijing time?", "school.time.china_one_zone"),
    ("Does Hawaii change the clocks for daylight saving?", "school.time.no_dst_places"),
]

AVOID = [
    "My son has asthma. Is it safe for him to play soccer?",
    "What are the best houseplants for a dark apartment?",
    "My dog is scared of loud noises from fireworks.",
    "What time is it in Beijing right now?",
    "How do I test my soil pH?",
    "How do I keep bugs from eating my vegetables?",
]


class PollutionTimeTest(unittest.TestCase):
    def test_routes(self):
        for msg, note in ROUTES:
            c = ask(msg)
            self.assertEqual((c.module, c.note), ("knowledge", note), "%r -> %s %s: %s" % (
                msg, c.module, c.note, c.text[:80]))

    def test_near_misses(self):
        new = set(n for _, n in ROUTES)
        for msg in AVOID:
            c = ask(msg)
            self.assertNotIn(c.note, new, "%r -> %s: %s" % (msg, c.note, c.text[:80]))

    def test_jet_lag_is_not_a_flight_time(self):
        c = ask("We're flying from London to Sydney next week. How long does it take to recover from jet lag?")
        self.assertNotEqual(c.module, "routes", c.text[:80])
        c = ask("How long is the flight from London to Sydney?")
        self.assertEqual(c.module, "routes", c.text[:80])


if __name__ == "__main__":
    unittest.main()
