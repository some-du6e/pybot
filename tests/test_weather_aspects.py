"""Weather second aspects (task #700): invented asks must reach the right entry in
knowledge/weather/aspects.py, and near misses (a drizzle of honey, a rope knot, ripped jeans,
a snowy driveway) must not."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.weather import aspects
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn


def _aspects_only():
    k = Knowledge()
    real = registry.knowledge_entries
    try:
        registry.knowledge_entries = lambda: list(aspects.ENTRIES)
        k._load()
    finally:
        registry.knowledge_entries = real
    return k


_K = _aspects_only()


def route(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return (found[0].note, found[0].text) if found else ("", "")


HITS = [
    ("Is drizzle technically rain or something else?", "weather.rain.drizzle_vs_rain"),
    ("How come thunderstorms always roll in around 4 in the afternoon in summer?", "weather.rain.afternoon_storms"),
    ("Where in Europe can I get guaranteed sunshine in January?", "weather.sun.sunniest_by_region"),
    ("Which city in the UK gets the most sunshine?", "weather.sun.sunniest_by_region"),
    ("Why do I get sunburned so much faster at the lake?", "weather.sun.beach_burns_faster"),
    ("What are wind tunnels used for in Formula 1?", "weather.wind.tunnel_uses"),
    ("Which countries could end up underwater from rising sea levels?", "weather.climate.sea_level_cities"),
    ("Is it safe to ride my bike to work when it's really windy?", "weather.wind.cycling_limits"),
    ("Will my flight be cancelled because of strong winds tomorrow?", "weather.wind.flight_limits"),
    ("What are some fun fall activities for a family weekend?", "weather.seasons.autumn_outings"),
    ("Should I still run my sprinklers if it rained last night?", "weather.rain.lawn_watering"),
    ("Why are my allergies so bad on windy days?", "weather.allergy.pollen_weather"),
    ("Does rain wash pollen out of the air?", "weather.allergy.pollen_weather"),
    ("My toes go numb on winter walks, how do I keep them warm?", "weather.cold.warm_feet"),
    ("Have we already passed the 1.5 degree warming limit?", "weather.climate.one_point_five"),
    ("When's the best time of year to ski in Colorado?", "weather.snow.ski_snow_timing"),
    ("My pepper seedlings got white patches outside, did they get sunburned?", "weather.sun.plant_scorch"),
    ("How do I stop my umbrella flipping inside out in the wind?", "weather.rain.umbrella_wind"),
    ("What should I do if I get caught in a rip current?", "weather.wind.rip_currents"),
    ("How do weather stations measure how much snow fell?", "weather.snow.measuring"),
    ("What is a knot as a wind speed?", "weather.wind.knots"),
    ("We have huge icicles on our gutters, is that a problem?", "weather.snow.ice_dams"),
    ("Can you swim in an outdoor pool during a thunderstorm?", "weather.storms.swim_in_thunder"),
    ("How should I prepare my car for winter?", "weather.snow.car_prep"),
    ("Should I clear the heavy snow off my shed roof?", "weather.snow.roof_clearing"),
]

MISSES = [
    ("Should I drizzle honey on my yogurt?", "weather.rain.drizzle_vs_rain"),
    ("How do I tie a bowline knot?", "weather.wind.knots"),
    ("I have a knot in my shoulder that won't go away", "weather.wind.knots"),
    ("My jeans got a rip in the knee, can I fix it?", "weather.wind.rip_currents"),
    ("What's the best way to clear snow off my driveway?", "weather.snow.roof_clearing"),
    ("What is a wind tunnel?", "weather.wind.tunnel_uses"),
    ("What's the sunniest spot in my garden for tomatoes?", "weather.sun.sunniest_by_region"),
    ("What season is worst for allergies?", "weather.allergy.pollen_weather"),
    ("My feet are always cold in bed, what helps?", "weather.cold.warm_feet"),
    ("We got two feet of snow last night!", "weather.cold.warm_feet"),
    ("Is it safe to fly in a thunderstorm?", "weather.wind.flight_limits"),
    ("Can I fly a kite when it's this windy?", "weather.wind.flight_limits"),
    ("What should I wear in the fall?", "weather.seasons.autumn_outings"),
    ("Is it safe to swim right after eating?", "weather.storms.swim_in_thunder"),
    ("When should I take ski lessons?", "weather.snow.ski_snow_timing"),
    ("RIP to my old phone, what should I buy next?", "weather.wind.rip_currents"),
    ("Can I bring a wind chime on my flight?", "weather.wind.flight_limits"),
    ("Should I cancel our beach day if a storm is coming?", "weather.storms.swim_in_thunder"),
    ("Can I go fishing on the lake after a storm?", "weather.storms.swim_in_thunder"),
    ("What's the best time of day to ski?", "weather.snow.ski_snow_timing"),
]


class WeatherAspectsTest(unittest.TestCase):
    def test_hits(self):
        for msg, want in HITS:
            self.assertEqual(route(msg)[0], want, msg)

    def test_misses(self):
        for msg, avoid in MISSES:
            self.assertNotEqual(route(msg)[0], avoid, msg)

    def test_sunniest_answers_the_region_asked(self):
        self.assertIn("Canary", route("Where in Europe is sunny in February?")[1])
        self.assertIn("768", route("Did St. Petersburg really have a record run of sunny days?")[1])
        self.assertIn("Yuma", route("Which US city is the sunniest?")[1])

    def test_pollen_answer_follows_the_weather_named(self):
        self.assertIn("washes pollen", route("Does rain help my hay fever?")[1])
        self.assertIn("early morning", route("Why is pollen worse in the morning?")[1])


if __name__ == "__main__":
    unittest.main()
